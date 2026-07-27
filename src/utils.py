from __future__ import annotations

from typing import Iterable, List


def calculate_rolling_average(values: Iterable[float], window: int = 3) -> List[float]:
    """Calculate a rolling average using the previous values in the window."""
    values_list = list(values)
    if window <= 0:
        raise ValueError("window must be positive")
    if not values_list:
        return []

    result: List[float] = []
    for index in range(len(values_list)):
        start = max(0, index - window + 1)
        window_values = values_list[start:index + 1]
        result.append(sum(window_values) / len(window_values))
    return result


def detect_anomalies(values: Iterable[float], threshold: float = 3.0) -> List[bool]:
    """Flag values that are more than threshold standard deviations from the mean."""
    values_list = list(values)
    if not values_list:
        return []

    mean = sum(values_list) / len(values_list)
    variance = sum((value - mean) ** 2 for value in values_list) / len(values_list)
    std_dev = variance ** 0.5

    if std_dev == 0:
        return [False] * len(values_list)

    return [abs(value - mean) > threshold * std_dev for value in values_list]
