import logging

from etl.sensor_etl import SensorETL


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("Running ETL from SensorETL class...")
def main():
    try:
        etl = SensorETL(
            "data/raw/machines.csv",
            "data/raw/sensor_readings.csv"
        )

        etl.run()

    except Exception as e:
        logging.error("ETL Pipeline failed.")
        logging.exception(e)


if __name__ == "__main__":
    main()