-- Remove all records before reloading ETL

DELETE FROM fact_sensor_reading_hourly;

DELETE FROM fact_sensor_reading_partitioned;

DELETE FROM fact_sensor_reading;

DELETE FROM agg_machine_metrics;

DELETE FROM dim_machine;

-- View audit log

SELECT *
FROM etl_audit_log;

-- Reset audit log (optional)

DELETE FROM etl_audit_log;