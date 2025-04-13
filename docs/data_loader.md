# Data Loader Module

The `data_loader` module is responsible for loading and preprocessing time-series data from various sources. This module ensures that the data is in the correct format and ready for anomaly detection and explanation.

## Features
- Loads data from CSV, JSON, and database sources.
- Preprocesses data to handle missing values and outliers.
- Integrates with popular time-series databases.

## Usage

```python
from automated_anomaly_explainer.data_loader import DataLoader

# Initialize the data loader
loader = DataLoader(source='csv', file_path='data.csv')

# Load the data
data = loader.load_data()

# Preprocess the data
processed_data = loader.preprocess_data(data)
```

## Configuration

The data loader can be configured using the `config.py` file. The following parameters can be set:
- `source`: The source of the data (e.g., 'csv', 'json', 'database').
- `file_path`: The path to the data file (if applicable).
- `database_config`: Configuration for the database connection (if applicable).

## Example Configuration

```python
# config.py
DATA_LOADER_CONFIG = {
    'source': 'csv',
    'file_path': 'data.csv',
    'database_config': {
        'host': 'localhost',
        'port': 5432,
        'database': 'timeseries_db',
        'user': 'user',
        'password': 'password'
    }
}
```