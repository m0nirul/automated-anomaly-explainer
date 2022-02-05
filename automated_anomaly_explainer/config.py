import os

DATABASE_CONFIG = {
    'type': os.getenv('DATABASE_TYPE', 'influxdb'),
    'host': os.getenv('DATABASE_HOST', 'localhost'),
    'port': int(os.getenv('DATABASE_PORT', 8086)),
    'username': os.getenv('DATABASE_USER', 'admin'),
    'password': os.getenv('DATABASE_PASSWORD', 'admin'),
    'database': os.getenv('DATABASE_NAME', 'anomaly_db'),
}
