from abc import ABC, abstractmethod

class DatabaseConnection(ABC):
    @abstractmethod
    def connect(self):
        pass
    
    @abstractmethod
    def disconnect(self):
        pass
    
    @abstractmethod
    def query(self, query: str):
        pass
    
class InfluxDBConnection(DatabaseConnection):
    def __init__(self, url, token, org, bucket):
        self.url = url
        self.token = token
        self.org = org
        self.bucket = bucket
        self.client = None
    
    def connect(self):
        from influxdb_client import InfluxDBClient
        self.client = InfluxDBClient(url=self.url, token=self.token, org=self.org)
    
    def disconnect(self):
        if self.client:
            self.client.close()
    
    def query(self, query: str):
        if not self.client:
            raise Exception("Database not connected")
        query_api = self.client.query_api()
        return query_api.query(org=self.org, query=query)
