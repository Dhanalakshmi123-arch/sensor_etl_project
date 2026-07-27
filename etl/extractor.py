import pandas as pd
import numpy as np


def read_sensor_data_in_chunks(file_path, chunk_size=5000):
    return pd.read_csv(file_path, chunksize=chunk_size)


def load_machines(file_path):
    return pd.read_csv(file_path)


def validate_schema(df, expected_columns, file_name):
    actual_columns = list(df.columns)

    missing_columns = [
        column
        for column in expected_columns
        if column not in actual_columns
    ]

    if missing_columns:
        raise ValueError(
            f"{file_name} is missing columns: {missing_columns}"
        )

    print(f"✓ {file_name} schema validation passed.")

    return True

def validate_machine_data_types(df, file_name):
    """
    Validates data types of machines.csv
    """

    print(f"\nChecking data types for {file_name}...")

    # machine_id
    if not pd.api.types.is_integer_dtype(df["machine_id"]):
        print("❌ machine_id should be integer")

    # machine_name
    if not pd.api.types.is_string_dtype(df["machine_name"]):
        print("❌ machine_name should be string")

    # location
    if not pd.api.types.is_string_dtype(df["location"]):
        print("❌ location should be string")

    # machine_type
    if not pd.api.types.is_string_dtype(df["machine_type"]):
        print("❌ machine_type should be string")

    print("✓ Machine data type validation completed.\n")


def validate_sensor_data_types(df, file_name):
    """
    Validates data types of sensor_readings.csv
    """

    print(f"\nChecking data types for {file_name}...")

    # reading_id
    if not pd.api.types.is_integer_dtype(df["reading_id"]):
        print("❌ reading_id should be integer")

    # machine_id
    if not pd.api.types.is_integer_dtype(df["machine_id"]):
        print("❌ machine_id should be integer")

    # sensor_type
    if not pd.api.types.is_string_dtype(df["sensor_type"]):
        print("❌ sensor_type should be string")

    # value
    if not pd.api.types.is_numeric_dtype(df["value"]):
        print("❌ value should be numeric")

    # timestamp
    invalid_timestamps = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    ).isna().sum()

    if invalid_timestamps > 0:
        print(f"❌ Invalid timestamps found: {invalid_timestamps}")
    else:
        print("✓ All timestamps are valid.")

    print("✓ Sensor data type validation completed.\n")

    # Return the count for Data Quality Report
    return invalid_timestamps

def check_missing_values(df, file_name):
    """
    Checks missing values in a DataFrame.
    """

    print(f"\nChecking missing values for {file_name}...")

    missing_values = df.isnull().sum()

    total_missing = missing_values.sum()

    if total_missing == 0:
        print("✓ No missing values found.\n")
    else:
        print("Missing values by column:")

        for column, count in missing_values.items():
            if count > 0:
                print(f"{column}: {count}")

        print(f"\nTotal Missing Values: {total_missing}\n")

    return missing_values
def handle_missing_sensor_values(df):
    """
    Replaces missing sensor values with the mean value
    using NumPy.
    """

    print("\nHandling missing sensor values...")

    missing_before = df["value"].isnull().sum()

    if missing_before == 0:
        print("✓ No missing sensor values found.")
        return df

    # Calculate mean ignoring NaN values
    mean_value = np.nanmean(df["value"])

    print(f"Mean Sensor Value: {mean_value:.2f}")

    # Fill missing values
    df["value"] = df["value"].fillna(mean_value)

    missing_after = df["value"].isnull().sum()

    print(f"Missing values before: {missing_before}")
    print(f"Missing values after : {missing_after}")

    print("✓ Missing sensor values handled.\n")

    return df

def detect_duplicates(df, file_name):
    """
    Detects duplicate rows and duplicate reading_ids.
    """

    print(f"\nChecking duplicates for {file_name}...")

    # -----------------------------------
    # 1. Duplicate Rows
    # -----------------------------------
    duplicate_rows = df.duplicated()

    duplicate_row_count = duplicate_rows.sum()

    if duplicate_row_count == 0:
        print("✓ No duplicate rows found.")
    else:
        print(f"❌ Duplicate rows found: {duplicate_row_count}")

        print("\nSample Duplicate Rows:")

        print(df[duplicate_rows].head())

    # -----------------------------------
    # 2. Duplicate Reading IDs
    # -----------------------------------
    duplicate_reading_ids = df["reading_id"].duplicated()

    duplicate_reading_id_count = duplicate_reading_ids.sum()

    if duplicate_reading_id_count == 0:
        print("✓ No duplicate reading_id values found.")
    else:
        print(f"❌ Duplicate reading_id values found: {duplicate_reading_id_count}")

        print("\nSample Duplicate Reading IDs:")

        print(
            df[duplicate_reading_ids][
                [
                    "reading_id",
                    "machine_id",
                    "sensor_type",
                    "timestamp",
                    "value"
                ]
            ].head()
        )

    return duplicate_row_count, duplicate_reading_id_count
def detect_orphan_readings(sensor_df, machines_df):
    """
    Detects sensor readings whose machine_id
    does not exist in machines.csv.
    """

    print("\nChecking for orphan readings...")

    # Get all valid machine IDs
    valid_machine_ids = machines_df["machine_id"]

    # Find orphan records
    orphan_records = sensor_df[
        ~sensor_df["machine_id"].isin(valid_machine_ids)
    ]

    orphan_count = len(orphan_records)

    if orphan_count == 0:
        print("✓ No orphan readings found.")
    else:
        print(f"❌ Orphan readings found: {orphan_count}")

        print("\nSample Orphan Records:")

        print(
            orphan_records[
                [
                    "reading_id",
                    "machine_id",
                    "sensor_type",
                    "timestamp",
                    "value"
                ]
            ].head()
        )

    return orphan_count
def log_out_of_order_readings(sensor_df):
    """
    Detects out-of-order sensor readings for each machine.
    """

    print("\nChecking for out-of-order readings...")

    # Convert timestamp column to datetime
    sensor_df["timestamp"] = pd.to_datetime(
        sensor_df["timestamp"],
        format="%Y-%m-%d %H:%M:%S.%f",
        errors="coerce"
    )

    # Remove rows with invalid timestamps
    valid_data = sensor_df.dropna(subset=["timestamp"])

    out_of_order_records = []

    # Check each machine separately
    for machine_id, group in valid_data.groupby("machine_id"):

        # Compare current timestamp with previous timestamp
        mask = group["timestamp"] < group["timestamp"].shift(1)

        if mask.any():
            out_of_order_records.append(group[mask])

    if out_of_order_records:

        out_of_order_df = pd.concat(out_of_order_records)

        print(f"❌ Out-of-order readings found: {len(out_of_order_df)}")

        print("\nSample Out-of-Order Readings:")

        print(
            out_of_order_df[
                [
                    "reading_id",
                    "machine_id",
                    "timestamp",
                    "value"
                ]
            ].head()
        )

        return len(out_of_order_df)

    else:
        print("✓ No out-of-order readings found.")

        return 0
def track_missing_sensor_values(df):
    """
    Tracks rows where the sensor value is missing.
    """

    print("\nTracking missing sensor values...")

    missing_records = df[df["value"].isnull()]

    if missing_records.empty:
        print("✓ No missing sensor values found.")
        return 0

    print(f"❌ Missing sensor values found: {len(missing_records)}")

    print("\nSample Missing Records:")

    print(
        missing_records[
            [
                "reading_id",
                "machine_id",
                "sensor_type",
                "timestamp",
                "value"
            ]
        ].head()
    )

    return len(missing_records)