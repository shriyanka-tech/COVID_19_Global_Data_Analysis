
import pandas as pd
import numpy as np
from pathlib import Path

# Load original dataset
df = pd.read_csv("data/raw/covid_global_data.csv")

print("=" * 60)
print("COVID-19 DATA CLEANING")
print("=" * 60)

# 1. Convert date into datetime
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("\n1. DATE CONVERSION")
print(df["date"].dtype)

# 2. Check invalid dates
print("\n2. INVALID DATES")
print(df["date"].isna().sum())

# 3. Check country-date duplicates
print("\n3. DUPLICATE COUNTRY-DATE RECORDS")
print(df.duplicated(
    subset=["country", "date"]
).sum())

# 4. Separate country/territory records
# Exclude regional and global aggregates
country_df = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

print("\n4. COUNTRY / TERRITORY RECORDS")
print("Total locations:", country_df["country"].nunique())
print("Total records:", len(country_df))

# 5. Identify regional aggregates
aggregate_df = df[
    df["code"].isna() |
    df["continent"].isna()
].copy()

print("\n5. AGGREGATE / UNCLASSIFIED RECORDS")
print("Total locations:", aggregate_df["country"].nunique())

# 6. Missing value percentage
missing_report = pd.DataFrame({
    "Missing_Count": country_df.isnull().sum(),
    "Missing_Percentage": (
        country_df.isnull().mean() * 100
    ).round(2)
})

missing_report = missing_report.sort_values(
    by="Missing_Percentage",
    ascending=False
)

print("\n6. TOP 15 MISSING VALUE COLUMNS")
print(missing_report.head(15))

# 7. Check negative values in numeric columns
numeric_cols = country_df.select_dtypes(
    include=np.number
).columns

negative_report = (
    country_df[numeric_cols].lt(0).sum()
)

print("\n7. NEGATIVE VALUES")
print(negative_report[negative_report > 0])

# 8. Check records with missing important values
print("\n8. IMPORTANT MISSING VALUES")

important_cols = [
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "population"
]

print(country_df[important_cols].isnull().sum())

print("\nInitial cleaning inspection completed!")
