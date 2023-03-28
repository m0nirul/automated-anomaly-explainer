from typing import List

def detect_anomalies(data: List[float], threshold: float = 3.0) -> List[bool]:
    """Detect anomalies in the time-series data.

    Args:
        data (List[float]): The time-series data.
        threshold (float): The z-score threshold for anomaly detection.

    Returns:
        List[bool]: A list of booleans indicating anomalies."""
    from scipy.stats import zscore
    z_scores = zscore(data)
    anomalies = [abs(z) > threshold for z in z_scores]
    return anomalies