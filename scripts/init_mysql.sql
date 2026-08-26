-- AgriNexus (AgriN) MySQL 8.0 Database Initialization DDL
CREATE DATABASE IF NOT EXISTS agrinexus_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE agrinexus_db;

-- 1. Farms & Plots Table
CREATE TABLE IF NOT EXISTS farms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    farm_id VARCHAR(64) UNIQUE NOT NULL,
    name VARCHAR(128) NOT NULL,
    farmer_name VARCHAR(128) DEFAULT 'Kisan Sathi',
    crop VARCHAR(64) NOT NULL DEFAULT 'Cotton',
    area_acres FLOAT NOT NULL DEFAULT 5.0,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    state VARCHAR(64) DEFAULT 'Andhra Pradesh',
    soil_type VARCHAR(64) DEFAULT 'Deep Black Soil (Vertisol)',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_farm_coords (latitude, longitude)
) ENGINE=InnoDB;

-- 2. 12-Parameter Soil Health Records
CREATE TABLE IF NOT EXISTS soil_health_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    farm_id VARCHAR(64) NOT NULL,
    sample_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ph FLOAT DEFAULT 7.2,
    ec_ds_m FLOAT DEFAULT 0.45,
    organic_carbon_pct FLOAT DEFAULT 0.68,
    available_nitrogen_kg_ha FLOAT DEFAULT 185.0,
    available_phosphorus_kg_ha FLOAT DEFAULT 14.2,
    available_potassium_kg_ha FLOAT DEFAULT 290.0,
    available_sulphur_ppm FLOAT DEFAULT 11.5,
    zinc_ppm FLOAT DEFAULT 0.55,
    iron_ppm FLOAT DEFAULT 4.8,
    copper_ppm FLOAT DEFAULT 0.28,
    manganese_ppm FLOAT DEFAULT 2.4,
    boron_ppm FLOAT DEFAULT 0.42,
    overall_health_score FLOAT DEFAULT 72.0,
    is_regenerative_compliant BOOLEAN DEFAULT TRUE,
    INDEX idx_shc_farm (farm_id)
) ENGINE=InnoDB;

-- 3. APMC Mandi Bids & Real-time Prices
CREATE TABLE IF NOT EXISTS mandi_bids (
    id INT AUTO_INCREMENT PRIMARY KEY,
    crop VARCHAR(64) NOT NULL,
    mandi_name VARCHAR(128) NOT NULL,
    state VARCHAR(64) DEFAULT 'Andhra Pradesh',
    distance_km FLOAT DEFAULT 15.0,
    modal_price_inr_q FLOAT NOT NULL,
    transport_cost_inr_q FLOAT DEFAULT 52.5,
    net_realized_price_inr_q FLOAT NOT NULL,
    msp_inr_q FLOAT DEFAULT 7121.0,
    bid_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_mandi_crop (crop)
) ENGINE=InnoDB;

-- 4. Sovereign ISO-14064 Carbon Credit Tokens
CREATE TABLE IF NOT EXISTS carbon_credit_tokens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    token_id VARCHAR(128) UNIQUE NOT NULL,
    farm_id VARCHAR(64) NOT NULL,
    iso_standard VARCHAR(32) DEFAULT 'ISO-14064-2',
    co2e_sequestered_tonnes FLOAT NOT NULL,
    price_per_tonne_usd FLOAT DEFAULT 32.0,
    total_token_value_usd FLOAT NOT NULL,
    total_token_value_inr FLOAT NOT NULL,
    cryptographic_hash VARCHAR(128) NOT NULL,
    minted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_carbon_farm (farm_id)
) ENGINE=InnoDB;

-- 5. High-Frequency Tractor Telemetry
CREATE TABLE IF NOT EXISTS tractor_telemetry (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tractor_id VARCHAR(64) DEFAULT 'JD-8R-ISOBUS',
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    speed_kmh FLOAT DEFAULT 7.2,
    engine_rpm FLOAT DEFAULT 1850.0,
    fuel_rate_l_h FLOAT DEFAULT 14.8,
    spray_rate_l_ha FLOAT DEFAULT 153.0,
    isobus_task_active BOOLEAN DEFAULT TRUE,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_telemetry_tractor (tractor_id, timestamp)
) ENGINE=InnoDB;
