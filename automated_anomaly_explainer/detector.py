from typing import List

import numpy as np
from .config import ANOMALY_THRESHOLD

class AnomalyDetector:
    def __init__(self, data: List[float]):
        self.data = data
        self.anomalies = []

    def detect_anomalies(self) -> List[int]:
        mean = np.mean(self.data)
        std_dev = np.std(self.data)
        for i, value in enumerate(self.data):
            if abs(value - mean) > ANOMALY_THRESHOLD * std_dev:
                self.anomalies.append(i)
        return self.anomalies