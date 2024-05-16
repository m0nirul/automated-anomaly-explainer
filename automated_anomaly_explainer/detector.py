from automated_anomaly_explainer.data_loader import DataLoader

class AnomalyDetector:
    def __init__(self, data_loader: DataLoader):
        self.data_loader = data_loader

    def detect_anomalies(self) -> List[int]:
        """Detect anomalies in the time-series data.

        Returns:
            List[int]: Indices of detected anomalies.
        """
        data = self.data_loader.load_data()
        preprocessed_data = self.data_loader.preprocess_data(data)
        # Dummy anomaly detection logic
        anomalies = [i for i in range(len(preprocessed_data)) if i % 10 == 0]
        return anomalies