-- Average sensor value per machine

SELECT
    machine_id,
    AVG(value) AS average_sensor_value
FROM fact_sensor_reading
GROUP BY machine_id;


-- Maximum sensor value

SELECT
    machine_id,
    MAX(value) AS maximum_sensor_value
FROM fact_sensor_reading
GROUP BY machine_id;


-- Minimum sensor value

SELECT
    machine_id,
    MIN(value) AS minimum_sensor_value
FROM fact_sensor_reading
GROUP BY machine_id;


-- Total anomalies

SELECT
    machine_id,
    COUNT(*) AS anomaly_count
FROM fact_sensor_reading
WHERE threshold_anomaly = TRUE
GROUP BY machine_id;


-- Hourly average

SELECT
    machine_id,
    DATE_TRUNC('hour', timestamp) AS hour,
    AVG(value)
FROM fact_sensor_reading
GROUP BY machine_id,
         DATE_TRUNC('hour', timestamp);


-- Daily average

SELECT
    DATE(timestamp),
    AVG(value)
FROM fact_sensor_reading
GROUP BY DATE(timestamp);


-- High-risk machines

SELECT
    machine_id,
    anomaly_count
FROM agg_machine_metrics
WHERE high_risk = TRUE;


-- Top 10 machines with highest anomalies

SELECT
    machine_id,
    COUNT(*) AS anomalies
FROM fact_sensor_reading
WHERE threshold_anomaly = TRUE
GROUP BY machine_id
ORDER BY anomalies DESC
LIMIT 10;