from __future__ import annotations

import pandas as pd
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def generate_sample_data() -> None:
    """Create simple sample CSV files for the ETL project."""
    machines = pd.DataFrame(
        [
            {"machine_id": "M-001", "machine_name": "Mixer", "site": "A"},
            {"machine_id": "M-002", "machine_name": "Conveyor", "site": "B"},
        ]
    )
    readings = pd.DataFrame(
        [
            {"reading_id": 1, "machine_id": "M-001", "timestamp": "2026-07-25T00:00:00", "value": 10.0},
            {"reading_id": 2, "machine_id": "M-001", "timestamp": "2026-07-25T00:05:00", "value": 11.0},
            {"reading_id": 3, "machine_id": "M-002", "timestamp": "2026-07-25T00:10:00", "value": 200.0},
        ]
    )

    machines.to_csv(RAW_DIR / "machine.csv", index=False)
    readings.to_csv(RAW_DIR / "sensor_reading.csv", index=False)
