from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def connect(self):
        pass
    
    @abstractmethod
    def query(self, query: str):
        pass
    
    @abstractmethod
    def close(self):
        pass