import logging
import pandas as pd


def validate_schema(sensor_df, machines_df):
    """
    Validates that required columns exist in both datasets.
    """

    logging.info("Validating input schema...")

    required_sensor_columns = [
        "reading_id",
        "machine_id",
        "sensor_type",
        "value",
        "timestamp"
    ]

    required_machine_columns = [
        "machine_id",
        "machine_name",
        "location",
        "machine_type"
    ]

    missing_sensor = set(required_sensor_columns) - set(sensor_df.columns)
    missing_machine = set(required_machine_columns) - set(machines_df.columns)

    if missing_sensor:
        raise ValueError(f"Missing sensor columns: {missing_sensor}")

    if missing_machine:
        raise ValueError(f"Missing machine columns: {missing_machine}")

    logging.info("Schema validation passed.")


def clean_machine_data(df):
    """
    Removes duplicate machine IDs.
    """

    logging.info("Cleaning machine metadata...")

    before = len(df)

    df = df.drop_duplicates(subset=["machine_id"])

    after = len(df)

    logging.info(f"Rows before: {before}")
    logging.info(f"Rows after : {after}")
    logging.info(f"Removed    : {before - after}")

    return df


def remove_duplicate_readings(df):
    """
    Removes duplicate rows and duplicate reading_ids.
    """

    logging.info("Removing duplicate readings...")

    before = len(df)

    # Remove complete duplicate rows
    df = df.drop_duplicates()

    # Remove duplicate reading_ids
    df = df.drop_duplicates(
        subset=["machine_id", "timestamp"],
        keep="first"
    )
    after = len(df)

    logging.info(f"Rows before: {before}")
    logging.info(f"Rows after : {after}")
    logging.info(f"Removed    : {before - after}")

    return df


def sort_sensor_readings(df):
    """
    Counts out-of-order timestamps and sorts sensor readings.
    """

    logging.info("Sorting sensor readings...")

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    # Count out-of-order timestamps
    out_of_order = (
        df.groupby("machine_id")["timestamp"]
          .diff()
          .dt.total_seconds()
          .lt(0)
          .sum()
    )

    logging.info(f"Out-of-order timestamps: {out_of_order}")

    # Sort the data
    df = df.sort_values(
        by=["machine_id", "timestamp"]
    ).reset_index(drop=True)

    logging.info("Sensor readings sorted.")

    return df, int(out_of_order)

def join_machine_metadata(sensor_df, machines_df):
    """
    Joins sensor readings with machine information.
    """

    logging.info("Joining machine metadata...")

    merged_df = sensor_df.merge(
        machines_df,
        on="machine_id",
        how="left"
    )

    logging.info("Join completed.")

    return merged_df


def handle_missing_values(df):
    """
    Removes rows with missing sensor values or timestamps.
    """

    logging.info("Handling missing values...")

    before = len(df)

    df = df.dropna(subset=["value", "timestamp"])

    after = len(df)

    logging.info(f"Rows before: {before}")
    logging.info(f"Rows after : {after}")
    logging.info(f"Removed    : {before - after}")

    return df


def detect_threshold_anomalies(df):
    """
    Flags sensor values outside acceptable ranges.
    """

    logging.info("Detecting threshold anomalies...")

    df["threshold_anomaly"] = False

    # Temperature
    df.loc[
        (df["sensor_type"] == "Temperature") &
        ((df["value"] < 0) | (df["value"] > 100)),
        "threshold_anomaly"
    ] = True

    # Pressure
    df.loc[
        (df["sensor_type"] == "Pressure") &
        ((df["value"] < 20) | (df["value"] > 80)),
        "threshold_anomaly"
    ] = True

    # Vibration
    df.loc[
        (df["sensor_type"] == "Vibration") &
        ((df["value"] < 0) | (df["value"] > 50)),
        "threshold_anomaly"
    ] = True

    logging.info(
        f"Threshold anomalies detected: {df['threshold_anomaly'].sum()}"
    )

    return df


def calculate_rolling_average(df, window=5):
    """
    Calculates rolling average for each machine and sensor.
    """

    logging.info("Calculating rolling averages...")

    df = df.sort_values(
        ["machine_id", "sensor_type", "timestamp"]
    )

    df["rolling_avg"] = (
        df.groupby(
            ["machine_id", "sensor_type"]
        )["value"]
        .transform(
            lambda x: x.rolling(window, min_periods=1).mean()
        )
    )

    logging.info("Rolling averages calculated.")

    return df


def aggregate_machine_metrics(df):
    """
    Aggregates sensor metrics per machine per hour.
    """

    logging.info("Aggregating machine metrics...")

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    df["hour"] = df["timestamp"].dt.floor("h")

    aggregated_df = (
        df.groupby(["machine_id", "hour"])
        .agg(
            average_sensor_value=("value", "mean"),
            maximum_sensor_value=("value", "max"),
            minimum_sensor_value=("value", "min"),
            anomaly_count=("threshold_anomaly", "sum")
        )
        .reset_index()
    )

    logging.info("Machine metrics aggregated.")

    return aggregated_df


def flag_high_risk_machines(aggregated_df):
    """
    Flags machines with frequent anomalies.
    """

    logging.info("Flagging high-risk machines...")

    aggregated_df["machine_status"] = "Normal"

    aggregated_df.loc[
        aggregated_df["anomaly_count"] >= 3,
        "machine_status"
    ] = "High Risk"

    logging.info("Machine status assigned.")

    return aggregated_df