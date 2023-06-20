import os

class Config:
    DATABASE_URL = os.getenv('DATABASE_URL', 'http://localhost:8086')
    DATABASE_TOKEN = os.getenv('DATABASE_TOKEN', 'my-token')
    DATABASE_ORG = os.getenv('DATABASE_ORG', 'my-org')
    DATABASE_BUCKET = os.getenv('DATABASE_BUCKET', 'my-bucket')
