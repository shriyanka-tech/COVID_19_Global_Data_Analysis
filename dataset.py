
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Create data folders
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Dataset URL
url = (
    "https://catalog.ourworldindata.org/"
    "garden/covid/latest/compact/compact.csv"
)

# Download dataset
print("Downloading COVID-19 dataset...")

df = pd.read_csv(url)

# Save original dataset
file_path = RAW_DIR / "covid_global_data.csv"
df.to_csv(file_path, index=False)

print("\nDataset downloaded successfully!")
print("File location:", file_path)
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("\nFirst 5 records:")
print(df.head())
