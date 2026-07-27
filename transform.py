from etl.extractor import load_machines
from etl.transformer import (
    remove_duplicate_readings,
    sort_sensor_readings,
    join_machine_metadata,
    detect_threshold_anomalies,
    calculate_rolling_average,
    aggregate_machine_metrics,
    flag_high_risk_machines
)

import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

# Load datasets
machines_df = load_machines("data/raw/machines.csv")
sensor_df = pd.read_csv("data/raw/sensor_readings.csv")

# Run transformations
sensor_df = remove_duplicate_readings(sensor_df)
sensor_df = sort_sensor_readings(sensor_df)
sensor_df = join_machine_metadata(sensor_df, machines_df)
sensor_df = detect_threshold_anomalies(sensor_df)
sensor_df = calculate_rolling_average(sensor_df)

aggregated_df = aggregate_machine_metrics(sensor_df)
aggregated_df = flag_high_risk_machines(aggregated_df)

# Display results
print("\n===== Transformed Sensor Data =====")
print(sensor_df.head())

print("\n===== Aggregated Machine Metrics =====")
print(aggregated_df.head())