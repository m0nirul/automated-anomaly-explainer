# Automated Anomaly Explainer

An AI-driven tool for explaining anomalies in time-series data.

## Features
- Automated anomaly detection
- Explainable AI for anomaly insights
- Integration with popular time-series databases

## Modules
- [Detector](docs/detector.md): Anomaly detection module
- [Explainer](docs/explainer.md): Anomaly explanation module
- [Data Loader](docs/data_loader.md): Data loading and preprocessing module

## Getting Started

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

Configure the tool using the `config.py` file. See the documentation for each module for specific configuration details.

### Usage

```python
from automated_anomaly_explainer import main

if __name__ == '__main__':
    main()
```

## Documentation

- [Detector](docs/detector.md)
- [Explainer](docs/explainer.md)
- [Data Loader](docs/data_loader.md)