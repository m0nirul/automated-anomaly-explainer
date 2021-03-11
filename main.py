import argparse
import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
import seaborn as sns


def detect_anomalies(data, contamination=0.01):
	model = IsolationForest(contamination=contamination)
	data['anomaly'] = model.fit_predict(data)
	return data


def plot_anomalies(data, timestamp_column, value_column):
	plt.figure(figsize=(14, 7))
	sns.lineplot(data=data, x=timestamp_column, y=value_column, hue='anomaly', palette={1: 'green', -1: 'red'})
	plt.title('Time-Series Data with Anomalies')
	plt.show()


def main():
	parser = argparse.ArgumentParser(description='Automated Anomaly Explainer')
	parser.add_argument('--data', type=str, required=True, help='Path to the time-series data CSV file')
	parser.add_argument('--timestamp', type=str, default='timestamp', help='Timestamp column name')
	parser.add_argument('--value', type=str, default='value', help='Value column name')
	args = parser.parse_args()

	data = pd.read_csv(args.data)
	data[args.timestamp] = pd.to_datetime(data[args.timestamp])
	data.set_index(args.timestamp, inplace=True)

	data_with_anomalies = detect_anomalies(data)
	plot_anomalies(data_with_anomalies, args.timestamp, args.value)


if __name__ == '__main__':
	main()