import pandas as pd

from etl.transformer import detect_threshold_anomalies


def test_detect_threshold_anomalies():

    # Step 1: Create sample data
    df = pd.DataFrame({
        "sensor_type": ["Temperature", "Temperature", "Pressure", "Vibration"],
        "value": [120, 80, 90, 30]
    })

    # Step 2: Call the function
    result = detect_threshold_anomalies(df)

    # Step 3: Verify the output
    assert result.loc[0, "threshold_anomaly"] == True
    assert result.loc[1, "threshold_anomaly"] == False
    assert result.loc[2, "threshold_anomaly"] == True
    assert result.loc[3, "threshold_anomaly"] == False