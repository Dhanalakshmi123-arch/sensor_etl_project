import pandas as pd
from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg2://postgres:Admin123@localhost:5433/sensor_etl_db"

engine = create_engine(DATABASE_URL)


def clear_tables():
    """
    Delete existing data while keeping table structure and constraints.
    """
    with engine.begin() as conn:
        # Child tables first
        conn.execute(text("DELETE FROM fact_sensor_reading_hourly"))
        conn.execute(text("DELETE FROM fact_sensor_reading_partitioned"))
        conn.execute(text("DELETE FROM fact_sensor_reading"))
        conn.execute(text("DELETE FROM agg_machine_metrics"))

        # Parent table last
        conn.execute(text("DELETE FROM dim_machine"))


def load_dim_machine(machines_df):
    print("\nLoading data into 'dim_machine'...")

    machines_df.to_sql(
        name="dim_machine",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"✓ Loaded {len(machines_df)} rows into dim_machine")


def load_to_postgres(df, table_name):
    print(f"\nLoading data into '{table_name}'...")

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"✓ Loaded {len(df)} rows into {table_name}")


def load_etl_audit(metrics):
    print("\nSaving ETL audit log...")

    audit_df = pd.DataFrame([metrics])

    audit_df.to_sql(
        name="etl_audit_log",
        con=engine,
        if_exists="append",
        index=False
    )

    print("✓ ETL audit log saved successfully.")