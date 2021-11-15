from typing import List

import numpy as np
from scipy.stats import zscore

class AnomalyDetector:
    def __init__(self, threshold: float = 3.0):
        self.threshold = threshold

    def detect(self, data: List[float]) -> List[bool]:
        """Detect anomalies in the time-series data.

        Args:
            data (List[float]): The time-series data.

        Returns:
            List[bool]: A list of boolean values indicating anomalies.
        """
        z_scores = zscore(data)
        anomalies = np.abs(z_scores) > self.threshold
        return anomalies.tolist()