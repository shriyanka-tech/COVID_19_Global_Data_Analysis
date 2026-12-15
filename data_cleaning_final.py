
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "data" / "raw" / "covid_global_data.csv"

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(RAW_FILE)

print("Original dataset:", df.shape)

# ==========================================
# 3. DATE CONVERSION
# ==========================================

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["date"]).copy()

# ==========================================
# 4. SEPARATE COUNTRY DATA
# ==========================================

country_df = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

# ==========================================
# 5. REMOVE DUPLICATE COUNTRY-DATE ROWS
# ==========================================

country_df = country_df.drop_duplicates(
    subset=["country", "date"],
    keep="first"
).copy()

# ==========================================
# 6. SORT DATA
# ==========================================

country_df = country_df.sort_values(
    by=["country", "date"]
).reset_index(drop=True)

# ==========================================
# 7. CHECK NEGATIVE REPRODUCTION RATE
# ==========================================

country_df["negative_reproduction_flag"] = (
    country_df["reproduction_rate"] < 0
)

# Preserve these records for investigation.

# ==========================================
# 8. ADD DATE FEATURES
# ==========================================

country_df["year"] = country_df["date"].dt.year

country_df["month"] = country_df["date"].dt.month

country_df["month_name"] = (
    country_df["date"].dt.month_name()
)

# ==========================================
# 9. DATA QUALITY REPORT
# ==========================================

quality_report = pd.DataFrame({
    "Missing_Count": country_df.isnull().sum(),
    "Missing_Percentage": (
        country_df.isnull().mean() * 100
    ).round(2)
})

quality_report.to_csv(
    OUTPUT_DIR / "missing_values_report.csv"
)

# ==========================================
# 10. SAVE CLEANED DATA
# ==========================================

cleaned_file = OUTPUT_DIR / "covid_cleaned_data.csv"

country_df.to_csv(
    cleaned_file,
    index=False
)

# ==========================================
# 11. FINAL SUMMARY
# ==========================================

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED")
print("=" * 50)

print("Original rows:", len(df))
print("Cleaned rows:", len(country_df))
print("Total countries/territories:",
      country_df["country"].nunique())

print("Total columns:", len(country_df.columns))

print("Duplicate records:",
      country_df.duplicated(
          subset=["country", "date"]
      ).sum())

print("Missing values:", country_df.isnull().sum().sum())

print("Negative reproduction rate records:",
      country_df["negative_reproduction_flag"].sum())

print("\nCleaned file saved at:")
print(cleaned_file)

print("\nQuality report saved successfully!")
