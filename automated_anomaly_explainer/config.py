import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Config:
    def __init__(self, config_path: str):
        self.config_path = config_path
    
    def load_config(self):
        try:
            with open(self.config_path, 'r') as file:
                config = file.read()
                logger.info(f'Config loaded successfully from {self.config_path}')
                return config
        except FileNotFoundError:
            logger.error(f'Config file not found: {self.config_path}')
            raise
        except Exception as e:
            logger.error(f'An error occurred while loading config: {e}')
            raise
