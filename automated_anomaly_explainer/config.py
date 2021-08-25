class DatabaseConfig:
    def __init__(self):
        self.database_type = None
        self.connection_string = None
        self.time_series_table = None
    
    def set_database(self, database_type, connection_string, time_series_table):
        self.database_type = database_type
        self.connection_string = connection_string
        self.time_series_table = time_series_table
    
    def get_config(self):
        return {
            'database_type': self.database_type,
            'connection_string': self.connection_string,
            'time_series_table': self.time_series_table
        }
