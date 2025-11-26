import os

# Set the Kaggle config path for Windows
os.environ['KAGGLE_CONFIG_DIR'] = os.path.join(os.environ['USERPROFILE'], '.kaggle')

# Import the Kaggle API
from kaggle.api.kaggle_api_extended import KaggleApi

# Initialize the Kaggle API and authenticate
api = KaggleApi()
api.authenticate()

# Download the dataset
api.dataset_download_files('rohanrao/nifty50-stock-market-data', path='data', unzip=True)
