from setuptools import setup, find_packages

setup(
	name='automated-anomaly-explainer',
	version='0.1',
	packages=find_packages(),
	install_requires=[
		'numpy',
		'pandas',
		'scikit-learn',
		'matplotlib',
		'seaborn'
	],
	entry_points={
		'console_scripts': [
			'automated-anomaly-explainer=main:main',
		]
	}
)