import pandas as pd
import logging

from etl.extractor import load_machines
from etl.loader import (
    load_dim_machine,
    load_to_postgres,
    load_etl_audit
)

from etl.transformer import (
    validate_schema,
    clean_machine_data,
    remove_duplicate_readings,
    sort_sensor_readings,
    join_machine_metadata,
    handle_missing_values,
    detect_threshold_anomalies,
    calculate_rolling_average,
    aggregate_machine_metrics,
    flag_high_risk_machines
)
from etl.loader import (
    clear_tables,
    load_dim_machine,
    load_to_postgres,
    load_etl_audit
)

class SensorETL:

    def __init__(self, machines_file, sensor_readings_file):
        """
        Initialize file paths and DataFrames.
        """

        self.machines_file = machines_file
        self.sensor_readings_file = sensor_readings_file

        self.machines_df = None
        self.sensor_df = None
        self.aggregated_df = None

        # ETL Metrics
        self.etl_metrics = {
            "rows_extracted": 0,
            "rows_transformed": 0,
            "rows_loaded": 0,
            "missing_values_removed": 0,
            "duplicate_rows_removed": 0,
            "out_of_order_timestamps": 0,
            "anomalies_detected": 0
        }

    def extract(self):
        """
        Extract data from CSV files.
        """

        logging.info("Loading datasets...")

        self.machines_df = load_machines(self.machines_file)
        self.sensor_df = pd.read_csv(self.sensor_readings_file)

        # Track rows extracted
        self.etl_metrics["rows_extracted"] = len(self.sensor_df)

    def validate(self):
        """
        Validate input schemas.
        """

        validate_schema(self.sensor_df, self.machines_df)

    def transform(self):
        """
        Perform data cleaning and preprocessing.
        """

        self.machines_df = clean_machine_data(self.machines_df)

        # Duplicate tracking
        before = len(self.sensor_df)

        self.sensor_df = remove_duplicate_readings(self.sensor_df)

        self.etl_metrics["duplicate_rows_removed"] = (
            before - len(self.sensor_df)
        )

        # Sort timestamps
        self.sensor_df, out_of_order = sort_sensor_readings(self.sensor_df)

        self.etl_metrics["out_of_order_timestamps"] = out_of_order

        # Missing values tracking
        before = len(self.sensor_df)

        self.sensor_df = handle_missing_values(self.sensor_df)

        self.etl_metrics["missing_values_removed"] = (
            before - len(self.sensor_df)
        )

        # Rows transformed
        self.etl_metrics["rows_transformed"] = len(self.sensor_df)

    def enrich(self):
        """
        Join metadata and calculate additional metrics.
        """

        self.sensor_df = join_machine_metadata(
            self.sensor_df,
            self.machines_df
        )

        self.sensor_df = detect_threshold_anomalies(
            self.sensor_df
        )

        # Count anomalies
        self.etl_metrics["anomalies_detected"] = (
            self.sensor_df["threshold_anomaly"].sum()
        )

        self.sensor_df = calculate_rolling_average(
            self.sensor_df
        )

        self.aggregated_df = aggregate_machine_metrics(
            self.sensor_df
        )

        self.aggregated_df = flag_high_risk_machines(
            self.aggregated_df
        )

    def load(self):

        clear_tables()

        load_dim_machine(self.machines_df)

        load_to_postgres(self.sensor_df, "fact_sensor_reading")

        load_to_postgres(self.aggregated_df, "agg_machine_metrics")

        self.etl_metrics["rows_loaded"] = len(self.sensor_df)

        load_etl_audit(self.etl_metrics)

    def run(self):
        """
        Execute the complete ETL pipeline.
        """

        logging.info("Starting Sensor ETL Pipeline...")

        try:

            self.extract()
            self.validate()
            self.transform()
            self.enrich()
            self.load()

            logging.info(
                "Sensor ETL Pipeline completed successfully."
            )

        except Exception as e:

            logging.error(f"ETL Pipeline failed: {e}")
            raise
