from etl.extractor import (
    load_machines,
    read_sensor_data_in_chunks,
    validate_schema,
    validate_machine_data_types,
    validate_sensor_data_types,
    check_missing_values,
    track_missing_sensor_values,
    handle_missing_sensor_values,
    detect_duplicates,
    detect_orphan_readings,
    log_out_of_order_readings
)

# -----------------------------
# Expected Columns
# -----------------------------
expected_machine_columns = [
    "machine_id",
    "machine_name",
    "location",
    "machine_type"
]

expected_sensor_columns = [
    "reading_id",
    "machine_id",
    "sensor_type",
    "timestamp",
    "value"
]

# ---------------
# --------------
# Load Machines Dataset
# -----------------------------
machines = load_machines("data/raw/machines.csv")

print("Machines Dataset")
print(machines.head())

# -----------------------------
# Validate Machine Schema
# -----------------------------
validate_schema(
    machines,
    expected_machine_columns,
    "machines.csv"
)

# -----------------------------
# Validate Machine Data Types
# -----------------------------
validate_machine_data_types(
    machines,
    "machines.csv"
)

# -----------------------------
# Check Missing Values
# -----------------------------
check_missing_values(
    machines,
    "machines.csv"
)

print("\nReading Sensor Data in Chunks...\n")

# -----------------------------
# Data Quality Counters
# -----------------------------
# -----------------------------
# Data Quality Counters
# -----------------------------
total_invalid_timestamps = 0
total_missing_values = 0
total_missing_values_fixed = 0
total_duplicate_rows = 0
total_duplicate_reading_ids = 0
total_orphan_readings = 0
total_out_of_order_readings = 0
# -----------------------------
# Read Sensor Data in Chunks
# -----------------------------
for chunk_number, chunk in enumerate(
        read_sensor_data_in_chunks(
            "data/raw/sensor_readings.csv"
        ),
        start=1):

    print("\n" + "=" * 50)
    print(f"Processing Chunk {chunk_number}")
    print("=" * 50)

    print(chunk.head())

    print(f"Rows in Chunk: {len(chunk)}")

    # -----------------------------
    # Validate Sensor Schema
    # -----------------------------
    validate_schema(
        chunk,
        expected_sensor_columns,
        "sensor_readings.csv"
    )

    # -----------------------------
    # Validate Sensor Data Types
    # -----------------------------
    invalid_timestamp_count = validate_sensor_data_types(
        chunk,
        "sensor_readings.csv"
    )

    total_invalid_timestamps += invalid_timestamp_count

    # -----------------------------
    # Check Missing Values
    # -----------------------------
    missing_values = check_missing_values(
        chunk,
        "sensor_readings.csv"
    )

    # Track total missing values
    total_missing_values += missing_values.sum()

    # -----------------------------
    # Track Missing Sensor Values
    # -----------------------------
    track_missing_sensor_values(chunk)

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    chunk = handle_missing_sensor_values(chunk)

    # -----------------------------
    # Detect Duplicates
    # -----------------------------
    detect_duplicates(
        chunk,
        "sensor_readings.csv"
    )

    # -----------------------------
    # Detect Orphan Readings
    # -----------------------------
    detect_orphan_readings(
        chunk,
        machines
    )

    # -----------------------------
    # Log Out-of-Order Readings
    # -----------------------------
    log_out_of_order_readings(chunk)

    print("-" * 50)

# -----------------------------
# Final Data Quality Summary
# -----------------------------
print("\n" + "=" * 60)
print("               DATA QUALITY REPORT")
print("=" * 60)

print(f"Invalid Timestamps        : {total_invalid_timestamps}")
print(f"Missing Values Found      : {total_missing_values}")
print(f"Missing Values Fixed      : {total_missing_values_fixed}")
print(f"Duplicate Rows            : {total_duplicate_rows}")
print(f"Duplicate Reading IDs     : {total_duplicate_reading_ids}")
print(f"Orphan Readings           : {total_orphan_readings}")
print(f"Out-of-Order Readings     : {total_out_of_order_readings}")

print("=" * 60)

if (
    total_invalid_timestamps == 0
    and total_duplicate_rows == 0
    and total_duplicate_reading_ids == 0
    and total_orphan_readings == 0
    and total_out_of_order_readings == 0
):
    print("Overall Status : Dataset Passed All Quality Checks")
else:
    print("Overall Status : Dataset Contains Data Quality Issues")

print("=" * 60)