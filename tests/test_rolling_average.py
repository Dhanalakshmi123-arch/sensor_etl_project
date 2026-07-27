import pandas as pd

from etl.transformer import calculate_rolling_average


def test_calculate_rolling_average():

    # Create sample data
    df = pd.DataFrame({
        "machine_id": [1, 1, 1],
        "sensor_type": ["Temperature", "Temperature", "Temperature"],
        "value": [10, 20, 30],
        "timestamp": [
            "2026-01-01 10:00:00",
            "2026-01-01 10:05:00",
            "2026-01-01 10:10:00"
        ]
    })

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Call the function
    result = calculate_rolling_average(df)

    # Verify rolling averages
    assert result.loc[0, "rolling_avg"] == 10
    assert result.loc[1, "rolling_avg"] == 15
    assert result.loc[2, "rolling_avg"] == 20