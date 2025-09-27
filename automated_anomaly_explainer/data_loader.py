import logging
import pandas as pd
from typing import Dict, Any


logger = logging.getLogger(__name__)


class DataLoader:
    """
    A class to handle loading and preprocessing of time-series data.
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the DataLoader with configuration settings.
        """
        self.config = config
        self.data = None
        
    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        Load time-series data from a file.
        """
        try:
            self.data = pd.read_csv(file_path)
            logger.info(f'Data loaded successfully from {file_path}')
        except Exception as e:
            logger.error(f'Error loading data from {file_path}: {e}')
            raise
        return self.data
    
    def preprocess_data(self) -> pd.DataFrame:
        """
        Preprocess the loaded data.
        """
        if self.data is None:
            logger.error('No data loaded to preprocess.')
            raise ValueError('No data loaded to preprocess.')
        
        # Example preprocessing steps
        self.data.fillna(method='ffill', inplace=True)
        self.data.fillna(method='bfill', inplace=True)
        logger.info('Data preprocessing completed.')
        
        return self.data
