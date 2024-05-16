from typing import List

import pandas as pd


class DataLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_data(self) -> pd.DataFrame:
        """Load time-series data from a file.

        Returns:
            pd.DataFrame: Loaded time-series data.
        """
        return pd.read_csv(self.file_path)

    def preprocess_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """Preprocess the loaded time-series data.

        Args:
            data (pd.DataFrame): Raw time-series data.

        Returns:
            pd.DataFrame: Preprocessed time-series data.
        """
        # Example preprocessing steps
        data['timestamp'] = pd.to_datetime(data['timestamp'])
        data.set_index('timestamp', inplace=True)
        return data