import logging
import pandas as pd

logger = logging.getLogger(__name__)

class DataLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
    
    def load_data(self) -> pd.DataFrame:
        try:
            data = pd.read_csv(self.file_path)
            logger.info(f'Data loaded successfully from {self.file_path}')
            return data
        except FileNotFoundError:
            logger.error(f'File not found: {self.file_path}')
            raise
        except pd.errors.EmptyDataError:
            logger.error(f'No data found in file: {self.file_path}')
            raise
        except pd.errors.ParserError:
            logger.error(f'Error parsing file: {self.file_path}')
            raise
        except Exception as e:
            logger.error(f'An unexpected error occurred: {e}')
            raise
