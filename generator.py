import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
np.random.seed(42)

# -----------------------------
# Machines
# -----------------------------
machines = []

for i in range(1, 51):      # Generate 50 machines
    machines.append({
        "machine_id": i,
        "machine_name": f"Machine_{i}",
        "location": fake.city(),
        "machine_type": random.choice(["CNC", "Lathe", "Press", "Drill"])
    })

machines_df = pd.DataFrame(machines)
machines_df.to_csv("data/raw/machines.csv", index=False)

# -----------------------------
# Sensor Readings
# -----------------------------
sensor_types = ["Temperature", "Vibration", "Pressure", "Humidity"]

readings = []

start_time = datetime.now() - timedelta(days=30)

for i in range(1, 20001):

    machine_id = random.randint(1, 50)      # Valid machine IDs only

    sensor_type = random.choice(sensor_types)

    timestamp = start_time + timedelta(
        minutes=random.randint(0, 43200)
    )

    value = round(random.uniform(10, 100), 2)

    # Missing values
    if random.random() < 0.05:
        value = None

    # Anomalies
    if value is not None and random.random() < 0.02:
        value = round(value * random.uniform(1.5, 3), 2)

    # Invalid timestamps
    if random.random() < 0.01:
        timestamp = "invalid_timestamp"

    readings.append({
        "reading_id": i if random.random() > 0.03 else random.randint(1, 500),
        "machine_id": machine_id,
        "sensor_type": sensor_type,
        "timestamp": timestamp,
        "value": value
    })

sensor_df = pd.DataFrame(readings)

sensor_df.to_csv("data/raw/sensor_readings.csv", index=False)

print("IoT sensor sample CSV files generated successfully!")