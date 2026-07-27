-- ===================================
-- Orphan Records
-- ===================================

SELECT *
FROM fact_sensor_reading f
LEFT JOIN dim_machine d
ON f.machine_id = d.machine_id
WHERE d.machine_id IS NULL;


-- ===================================
-- Duplicate Readings
-- ===================================

SELECT
    machine_id,
    timestamp,
    COUNT(*)
FROM fact_sensor_reading
GROUP BY machine_id,
         timestamp
HAVING COUNT(*) > 1;


-- ===================================
-- Invalid Sensor Values
-- ===================================

SELECT *
FROM fact_sensor_reading
WHERE
(sensor_type='Temperature' AND (value<0 OR value>100))
OR
(sensor_type='Pressure' AND (value<20 OR value>80))
OR
(sensor_type='Vibration' AND (value<0 OR value>50));


-- ===================================
-- Missing Values
-- ===================================

SELECT *
FROM fact_sensor_reading
WHERE value IS NULL;


-- ===================================
-- Total Rows
-- ===================================

SELECT COUNT(*)
FROM dim_machine;

SELECT COUNT(*)
FROM fact_sensor_reading;

SELECT COUNT(*)
FROM agg_machine_metrics;


-- ===================================
-- Audit Log
-- ===================================

SELECT *
FROM etl_audit_log;