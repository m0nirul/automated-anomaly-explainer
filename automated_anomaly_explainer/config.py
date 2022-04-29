import os

class Config:
    DATABASE_TYPE = os.getenv('DATABASE_TYPE', 'default')
    DATABASE_URL = os.getenv('DATABASE_URL', 'http://localhost:8000')
    ANOMALY_THRESHOLD = float(os.getenv('ANOMALY_THRESHOLD', 2.0))
    EXPLAINER_MODEL_PATH = os.getenv('EXPLAINER_MODEL_PATH', './models/explainer_model.pkl')
    
    @staticmethod
    def get_config():
        return {
            'database_type': Config.DATABASE_TYPE,
            'database_url': Config.DATABASE_URL,
            'anomaly_threshold': Config.ANOMALY_THRESHOLD,
            'explainer_model_path': Config.EXPLAINER_MODEL_PATH
        }