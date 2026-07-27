# Industrial Sensor Data ETL Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline for industrial sensor data using Python and PostgreSQL. The pipeline extracts raw machine and sensor datasets, performs data cleaning and validation, detects anomalies, computes aggregate metrics, and loads the processed data into a PostgreSQL database for reporting and analysis.

---

## Project Architecture

Raw CSV Files
        │
        ▼
Extraction (Python)
        │
        ▼
Transformation
    • Schema validation
    • Remove duplicates
    • Handle missing values
    • Sort timestamps
    • Join machine metadata
    • Detect anomalies
    • Rolling averages
    • Aggregation
        │
        ▼
Loading
    • dim_machine
    • fact_sensor_reading
    • agg_machine_metrics
    • etl_audit_log
        │
        ▼
SQL Analytics & Reporting

---

## Technologies Used

- Python 3.x
- Pandas
- NumPy
- SQLAlchemy
- PostgreSQL
- Psycopg2
- pgAdmin
- PyCharm

---

## Database Schema

### Dimension Table

**dim_machine**

Stores machine information including:

- Machine ID
- Machine Name
- Location
- Machine Type

---

### Fact Table

**fact_sensor_reading**

Stores sensor readings.

Columns include:

- Reading ID
- Machine ID
- Sensor Type
- Timestamp
- Sensor Value
- Rolling Average
- Threshold Anomaly

---

### Aggregate Table

**agg_machine_metrics**

Stores hourly aggregated statistics.

Includes:

- Average Sensor Value
- Maximum Sensor Value
- Minimum Sensor Value
- Anomaly Count
- Machine Status

---

### Audit Table

**etl_audit_log**

Tracks ETL execution metrics.

Includes:

- Rows Extracted
- Rows Transformed
- Rows Loaded
- Missing Values Removed
- Duplicate Rows Removed
- Out-of-Order Timestamps
- Threshold Anomalies Detected

---

## ETL Workflow

### Extraction

- Read machine metadata CSV
- Read sensor readings CSV

### Transformation

- Validate schema
- Remove duplicate readings
- Remove missing values
- Detect out-of-order timestamps
- Sort timestamps
- Join machine metadata
- Detect threshold anomalies
- Calculate rolling averages
- Aggregate machine metrics
- Flag high-risk machines

### Loading

Load processed data into:

- dim_machine
- fact_sensor_reading
- agg_machine_metrics
- etl_audit_log

---

## Data Quality Checks

Implemented checks include:

- Duplicate reading removal
- Missing value handling
- Out-of-order timestamp detection
- Threshold anomaly detection
- Audit logging
- SQL validation queries

---

## Assumptions

- Machine IDs are unique.
- Sensor timestamps are stored in UTC.
- Thresholds used:

| Sensor | Range |
|----------|--------|
| Temperature | 0–100 |
| Pressure | 20–80 |
| Vibration | 0–50 |

Sensor values outside these ranges are flagged as anomalies instead of being removed.

---

## How to Run

1. Clone the repository.
2. Install dependencies:

```
pip install -r requirements.txt
```

3. Start PostgreSQL.

4. Create the database.

5. Update the database connection in `loader.py`.

6. Run:

```
python load.py
```

---

## Outputs

The project produces:

- Clean sensor dataset
- Machine dimension table
- Fact sensor table
- Aggregate metrics
- ETL audit log
- Analytical SQL reports
- Data quality report