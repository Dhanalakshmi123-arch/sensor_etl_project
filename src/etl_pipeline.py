from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import pandas as pd

from src.utils import calculate_rolling_average, detect_anomalies


ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "data" / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class SensorETL:
    raw_dir: Path = RAW_DIR
    output_dir: Path = OUTPUT_DIR

    def run(self) -> pd.DataFrame:
        machines = pd.read_csv(self.raw_dir / "machine.csv")
        readings = pd.read_csv(self.raw_dir / "sensor_reading.csv")

        if readings.empty:
            return pd.DataFrame(columns=["machine_id", "rolling_avg", "anomaly"])

        readings = readings.sort_values("timestamp").copy()
        readings["rolling_avg"] = calculate_rolling_average(readings["value"].tolist(), window=3)
        readings["anomaly"] = detect_anomalies(readings["value"].tolist(), threshold=3.0)

        enriched = readings[["machine_id", "timestamp", "value", "rolling_avg", "anomaly"]]
        enriched.to_csv(self.output_dir / "sensor_quality_report.csv", index=False)
        return enriched
