-- ============================================
-- Create Dimension Table
-- ============================================

CREATE TABLE dim_machine (
    machine_id INT PRIMARY KEY,
    machine_name VARCHAR(100),
    location VARCHAR(100),
    machine_type VARCHAR(100)
);

-- ============================================
-- Create Fact Table
-- ============================================

CREATE TABLE fact_sensor_reading (
    reading_id INT PRIMARY KEY,
    machine_id INT,
    sensor_type VARCHAR(50),
    timestamp TIMESTAMP,
    value NUMERIC,
    rolling_avg NUMERIC,
    threshold_anomaly BOOLEAN,
    CONSTRAINT fk_machine
        FOREIGN KEY(machine_id)
        REFERENCES dim_machine(machine_id)
);

-- ============================================
-- Aggregate Table
-- ============================================

CREATE TABLE agg_machine_metrics (
    machine_id INT,
    hour TIMESTAMP,
    average_sensor_value NUMERIC,
    maximum_sensor_value NUMERIC,
    minimum_sensor_value NUMERIC,
    anomaly_count INT,
    high_risk BOOLEAN
);

-- ============================================
-- Audit Table
-- ============================================

CREATE TABLE etl_audit_log (
    audit_id SERIAL PRIMARY KEY,
    run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    rows_extracted INT,
    rows_transformed INT,
    rows_loaded INT,
    missing_values_removed INT,
    duplicate_rows_removed INT,
    out_of_order_timestamps INT,
    anomalies_detected INT
);

-- ============================================
-- Foreign Key
-- ============================================

ALTER TABLE agg_machine_metrics
ADD CONSTRAINT fk_agg_machine
FOREIGN KEY(machine_id)
REFERENCES dim_machine(machine_id);

-- ============================================
-- Indexes
-- ============================================

CREATE INDEX idx_sensor_timestamp
ON fact_sensor_reading(timestamp);

CREATE INDEX idx_sensor_machine
ON fact_sensor_reading(machine_id);