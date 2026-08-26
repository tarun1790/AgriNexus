import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class FarmModel(Base):
    __tablename__ = "farms"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    farm_id = Column(String(64), unique=True, index=True, nullable=False)
    name = Column(String(128), nullable=False)
    farmer_name = Column(String(128), default="Kisan Sathi")
    crop = Column(String(64), nullable=False, default="Cotton")
    area_acres = Column(Float, nullable=False, default=5.0)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    state = Column(String(64), default="Andhra Pradesh")
    soil_type = Column(String(64), default="Deep Black Soil (Vertisol)")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class SoilHealthModel(Base):
    __tablename__ = "soil_health_records"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    farm_id = Column(String(64), index=True, nullable=False)
    sample_date = Column(DateTime, default=datetime.datetime.utcnow)
    ph = Column(Float, default=7.2)
    ec_ds_m = Column(Float, default=0.45)
    organic_carbon_pct = Column(Float, default=0.68)
    available_nitrogen_kg_ha = Column(Float, default=185.0)
    available_phosphorus_kg_ha = Column(Float, default=14.2)
    available_potassium_kg_ha = Column(Float, default=290.0)
    available_sulphur_ppm = Column(Float, default=11.5)
    zinc_ppm = Column(Float, default=0.55)
    iron_ppm = Column(Float, default=4.8)
    copper_ppm = Column(Float, default=0.28)
    manganese_ppm = Column(Float, default=2.4)
    boron_ppm = Column(Float, default=0.42)
    overall_health_score = Column(Float, default=72.0)
    is_regenerative_compliant = Column(Boolean, default=True)

class MandiBidModel(Base):
    __tablename__ = "mandi_bids"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    crop = Column(String(64), index=True, nullable=False)
    mandi_name = Column(String(128), nullable=False)
    state = Column(String(64), default="Andhra Pradesh")
    distance_km = Column(Float, default=15.0)
    modal_price_inr_q = Column(Float, nullable=False)
    transport_cost_inr_q = Column(Float, default=52.5)
    net_realized_price_inr_q = Column(Float, nullable=False)
    msp_inr_q = Column(Float, default=7121.0)
    bid_timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class CarbonTokenModel(Base):
    __tablename__ = "carbon_credit_tokens"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    token_id = Column(String(128), unique=True, index=True, nullable=False)
    farm_id = Column(String(64), index=True, nullable=False)
    iso_standard = Column(String(32), default="ISO-14064-2")
    co2e_sequestered_tonnes = Column(Float, nullable=False)
    price_per_tonne_usd = Column(Float, default=32.0)
    total_token_value_usd = Column(Float, nullable=False)
    total_token_value_inr = Column(Float, nullable=False)
    cryptographic_hash = Column(String(128), nullable=False)
    minted_at = Column(DateTime, default=datetime.datetime.utcnow)

class TractorTelemetryModel(Base):
    __tablename__ = "tractor_telemetry"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    tractor_id = Column(String(64), index=True, default="JD-8R-ISOBUS")
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    speed_kmh = Column(Float, default=7.2)
    engine_rpm = Column(Float, default=1850.0)
    fuel_rate_l_h = Column(Float, default=14.8)
    spray_rate_l_ha = Column(Float, default=153.0)
    isobus_task_active = Column(Boolean, default=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
