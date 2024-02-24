from influxdb import InfluxDBClient


class InfluxDBHandler:
    def __init__(self, host='localhost', port=8086, username='admin', password='admin', database='anomaly_db'):
        self.client = InfluxDBClient(host=host, port=port, username=username, password=password, database=database)

    def write_data(self, data):
        try:
            self.client.write_points(data)
            print('Data written to InfluxDB successfully.')
        except Exception as e:
            print(f'Error writing data to InfluxDB: {e}')

    def read_data(self, query):
        try:
            result = self.client.query(query)
            return result
        except Exception as e:
            print(f'Error reading data from InfluxDB: {e}')
