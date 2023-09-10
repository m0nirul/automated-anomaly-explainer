import logging

from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

class DatabaseConnector:
    def __init__(self, connection_string):
        self.engine = create_engine(connection_string)
        self.logger = logging.getLogger(__name__)

    def connect(self):
        try:
            self.connection = self.engine.connect()
            self.logger.info('Database connection established.')
        except SQLAlchemyError as e:
            self.logger.error(f'Error connecting to the database: {e}')
            raise

    def execute_query(self, query):
        try:
            with self.engine.connect() as connection:
                result = connection.execute(query)
                return result.fetchall()
        except SQLAlchemyError as e:
            self.logger.error(f'Error executing query: {e}')
            raise

    def close(self):
        if self.connection:
            self.connection.close()
            self.logger.info('Database connection closed.')