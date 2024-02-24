import os


class Config:
    INFLUXDB_HOST = os.getenv('INFLUXDB_HOST', 'localhost')
    INFLUXDB_PORT = int(os.getenv('INFLUXDB_PORT', 8086))
    INFLUXDB_USERNAME = os.getenv('INFLUXDB_USERNAME', 'admin')
    INFLUXDB_PASSWORD = os.getenv('INFLUXDB_PASSWORD', 'admin')
    INFLUXDB_DATABASE = os.getenv('INFLUXDB_DATABASE', 'anomaly_db')
