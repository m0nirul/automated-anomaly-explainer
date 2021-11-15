class Config:
    ANOMALY_THRESHOLD = 3.0
    TIME_SERIES_DATABASE = 'default_db'

    @staticmethod
    def get_anomaly_threshold() -> float:
        return Config.ANOMALY_THRESHOLD

    @staticmethod
    def get_time_series_database() -> str:
        return Config.TIME_SERIES_DATABASE