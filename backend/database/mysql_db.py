import os
import logging
from typing import Dict, Any, List
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from backend.models.sql_models import Base, FarmModel, SoilHealthModel, MandiBidModel, CarbonTokenModel, TractorTelemetryModel

logger = logging.getLogger("agrinexus.mysql")

# MySQL Environment Configurations
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER", "agrinexus_user")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "agrinexus_pass")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "agrinexus_db")

MYSQL_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"
SQLITE_FALLBACK_URL = "sqlite:///./agrinexus_local.db"

class DatabaseManager:
    """
    Production-grade MySQL RDBMS Connection Manager with automatic fallback and self-healing tables.
    """
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self.is_connected = False
        self.dialect = "unknown"
        self._init_connection()

    def _init_connection(self):
        try:
            # Try connecting to MySQL with 2-second timeout
            self.engine = create_engine(
                MYSQL_URL,
                pool_size=10,
                max_overflow=20,
                pool_recycle=3600,
                connect_args={"connect_timeout": 2}
            )
            # Test connection
            with self.engine.connect() as conn:
                pass
            self.is_connected = True
            self.dialect = "mysql"
            logger.info("Successfully connected to MySQL database engine.")
        except Exception as e:
            logger.warning(f"MySQL not reachable ({e}). Falling back to local persistent SQLite engine.")
            self.engine = create_engine(SQLITE_FALLBACK_URL, connect_args={"check_same_thread": False})
            self.is_connected = True
            self.dialect = "sqlite_fallback"

        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        # Create all tables if not exists
        Base.metadata.create_all(bind=self.engine)
        self.seed_initial_data()

    def get_db(self):
        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()

    def seed_initial_data(self):
        """Seed baseline records if database is empty."""
        db = self.SessionLocal()
        try:
            if db.query(FarmModel).count() == 0:
                demo_farms = [
                    FarmModel(farm_id="AP-GNT-001", name="Guntur Black Soil Cotton Pilot", farmer_name="Ramesh Reddy", crop="Cotton", area_acres=5.0, latitude=16.5062, longitude=80.6480, state="Andhra Pradesh", soil_type="Deep Vertisol Black Soil"),
                    FarmModel(farm_id="TS-WGL-002", name="Warangal Red Sandy Loam Chillies", farmer_name="Suresh Rao", crop="Chilli", area_acres=3.5, latitude=17.9689, longitude=79.5941, state="Telangana", soil_type="Red Alfisol Sandy Loam"),
                    FarmModel(farm_id="PB-LDH-003", name="Ludhiana Direct Seeded Rice (DSR)", farmer_name="Gurpreet Singh", crop="Rice", area_acres=10.0, latitude=30.9010, longitude=75.8573, state="Punjab", soil_type="Alluvial Loam"),
                    FarmModel(farm_id="MP-BPL-004", name="Malwa Organic Soybean & Wheat", farmer_name="Vikram Patel", crop="Soybean", area_acres=8.0, latitude=23.2599, longitude=77.4126, state="Madhya Pradesh", soil_type="Medium Black Soil")
                ]
                db.add_all(demo_farms)

            if db.query(SoilHealthModel).count() == 0:
                shc = SoilHealthModel(
                    farm_id="AP-GNT-001", ph=7.3, ec_ds_m=0.42, organic_carbon_pct=0.68,
                    available_nitrogen_kg_ha=185.0, available_phosphorus_kg_ha=14.2, available_potassium_kg_ha=290.0,
                    available_sulphur_ppm=11.5, zinc_ppm=0.55, iron_ppm=4.8, copper_ppm=0.28, manganese_ppm=2.4, boron_ppm=0.42,
                    overall_health_score=72.0, is_regenerative_compliant=True
                )
                db.add(shc)

            if db.query(CarbonTokenModel).count() == 0:
                token = CarbonTokenModel(
                    token_id="AGRIN-C-2026-AP001", farm_id="AP-GNT-001", iso_standard="ISO-14064-2",
                    co2e_sequestered_tonnes=5.37, price_per_tonne_usd=32.0, total_token_value_usd=171.76,
                    total_token_value_inr=14342.0, cryptographic_hash="0x8f2d4e1a7b9c3e5f0d2a4b6c8e0f1a3d5b7c9e2f"
                )
                db.add(token)

            db.commit()
        except Exception as e:
            db.rollback()
            logger.error(f"Error seeding database: {e}")
        finally:
            db.close()

    def get_status(self) -> Dict[str, Any]:
        return {
            "status": "online",
            "dialect": self.dialect,
            "connected": self.is_connected,
            "pool_configured": True,
            "models_registered": ["farms", "soil_health_records", "mandi_bids", "carbon_credit_tokens", "tractor_telemetry"]
        }

db_manager = DatabaseManager()
