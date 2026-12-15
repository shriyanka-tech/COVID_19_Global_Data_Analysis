
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(
    "data/raw/covid_global_data.csv"
)

# Display dataset information
print("=" * 60)
print("COVID-19 GLOBAL DATA ANALYSIS")
print("=" * 60)

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. FIRST 10 RECORDS")
print(df.head(10))

print("\n3. LAST 10 RECORDS")
print(df.tail(10))

print("\n4. COLUMN NAMES")
print(df.columns.tolist())

print("\n5. DATA TYPES")
print(df.dtypes)

print("\n6. DATASET INFORMATION")
df.info()

print("\n7. STATISTICAL SUMMARY")
print(df.describe())

print("\n8. MISSING VALUES")
print(df.isnull().sum().sort_values(ascending=False))

print("\n9. DUPLICATE RECORDS")
print(df.duplicated().sum())



print("\n10. TOTAL COUNTRIES")
print(df["country"].nunique())

print("\n11. COUNTRY NAMES")
print(df["country"].unique()[:30])

print("\n12. DATE RANGE")
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("Starting Date:", df["date"].min())
print("Ending Date:", df["date"].max())

print("\n13. RECORDS PER COUNTRY")
print(
    df.groupby("country")
    .size()
    .sort_values(ascending=False)
    .head(10)
)
