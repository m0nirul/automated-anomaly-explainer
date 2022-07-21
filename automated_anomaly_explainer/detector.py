from typing import List

import numpy as np
from .config import Config

class AnomalyDetector:
    def __init__(self, config: Config):
        self.config = config

    def detect_anomalies(self, data: List[float]) -> List[bool]:
        mean = np.mean(data)
        std_dev = np.std(data)
        threshold = mean + self.config.anomaly_threshold * std_dev
        anomalies = [value > threshold for value in data]
        return anomalies
