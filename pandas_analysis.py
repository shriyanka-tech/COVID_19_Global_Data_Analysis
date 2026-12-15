
import pandas as pd
import numpy as np

# ==========================================
# COVID-19 GLOBAL DATA ANALYSIS
# PHASE 5: ADVANCED PANDAS ANALYSIS
# ==========================================

# Load dataset
file_path = "data/processed/covid_numpy_analysis.csv"

df = pd.read_csv(file_path)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

print("=" * 60)
print("COVID-19 ADVANCED PANDAS ANALYSIS")
print("=" * 60)

print("\nDataset Shape:", df.shape)
print("Total Countries/Territories:", df["country"].nunique())

# ==========================================
# STEP 1: LATEST RECORD FOR EACH COUNTRY
# ==========================================

latest_cases = (
    df.dropna(subset=["total_cases"])
      .sort_values("date")
      .groupby("country", as_index=False)
      .tail(1)
)

print("\nLatest country-level records:")
print(latest_cases[["country", "date", "total_cases"]].head(10))

# ==========================================
# STEP 2: TOP 10 COUNTRIES BY CASES
# ==========================================

top_10_cases = latest_cases.nlargest(10, "total_cases")

print("\nTOP 10 COUNTRIES BY TOTAL CASES")
print(
    top_10_cases[
        ["country", "total_cases", "total_deaths"]
    ].to_string(index=False)
)

# ==========================================
# STEP 3: TOP 10 COUNTRIES BY DEATHS
# ==========================================

latest_deaths = latest_cases.dropna(subset=["total_deaths"])

top_10_deaths = latest_deaths.nlargest(10, "total_deaths")

print("\nTOP 10 COUNTRIES BY TOTAL DEATHS")
print(
    top_10_deaths[
        ["country", "total_cases", "total_deaths"]
    ].to_string(index=False)
)

print("\nPhase 5 Step 1-3 completed!")


# ==========================================
# STEP 4: TOP 10 COUNTRIES BY CASE FATALITY RATE
# ==========================================

latest_cfr = latest_cases.dropna(
    subset=["case_fatality_rate", "total_cases"]
).copy()

# Avoid unreliable rankings from very small case counts
latest_cfr = latest_cfr[
    latest_cfr["total_cases"] >= 10000
]

top_10_cfr = latest_cfr.nlargest(
    10,
    "case_fatality_rate"
)

print("\nTOP 10 COUNTRIES BY CASE FATALITY RATE")
print(
    top_10_cfr[
        [
            "country",
            "total_cases",
            "total_deaths",
            "case_fatality_rate"
        ]
    ].to_string(index=False)
)

print("\nPhase 5 Step 4 completed!")


# ==========================================
# STEP 5: INDIA VS USA VS UK
# ==========================================

selected_countries = [
    "India",
    "United States",
    "United Kingdom"
]

comparison = latest_cases[
    latest_cases["country"].isin(selected_countries)
].copy()

comparison = comparison[
    [
        "country",
        "date",
        "total_cases",
        "total_deaths",
        "case_fatality_rate",
        "calculated_cases_per_million",
        "calculated_deaths_per_million",
        "calculated_vaccination_percentage"
    ]
]

comparison = comparison.sort_values(
    "total_cases",
    ascending=False
)

print("\nINDIA VS USA VS UK COMPARISON")

print(
    comparison.to_string(index=False)
)

print("\nPhase 5 Step 5 completed!")


# ==========================================
# STEP 6: CONTINENT-WISE ANALYSIS
# ==========================================

continent_data = latest_cases.dropna(
    subset=["continent", "total_cases", "total_deaths"]
).copy()

continent_analysis = (
    continent_data
    .groupby("continent")
    .agg(
        total_cases=("total_cases", "sum"),
        total_deaths=("total_deaths", "sum"),
        total_locations=("country", "nunique"),
        average_cfr=("case_fatality_rate", "mean")
    )
    .reset_index()
)

continent_analysis["case_fatality_rate"] = (
    continent_analysis["total_deaths"]
    / continent_analysis["total_cases"]
    * 100
)

continent_analysis = continent_analysis.sort_values(
    "total_cases",
    ascending=False
)

print("\nCONTINENT-WISE COVID-19 ANALYSIS")

print(
    continent_analysis.to_string(index=False)
)

print("\nPhase 5 Step 6 completed!")



# ==========================================
# STEP 7: YEAR-WISE COVID-19 ANALYSIS
# ==========================================

df["year"] = df["date"].dt.year

yearly_analysis = (
    df.groupby("year")
    .agg(
        total_new_cases=("new_cases", "sum"),
        total_new_deaths=("new_deaths", "sum"),
        average_daily_cases=("new_cases", "mean"),
        average_daily_deaths=("new_deaths", "mean"),
        reporting_records=("date", "count")
    )
    .reset_index()
)

yearly_analysis = yearly_analysis.sort_values("year")

print("\nYEAR-WISE COVID-19 ANALYSIS")

print(
    yearly_analysis.to_string(index=False)
)

print("\nPhase 5 Step 7 completed!")



# ==========================================
# STEP 8: MONTHLY COVID-19 ANALYSIS
# ==========================================

df["year_month"] = df["date"].dt.to_period("M")

monthly_analysis = (
    df.groupby("year_month")
    .agg(
        total_new_cases=("new_cases", "sum"),
        total_new_deaths=("new_deaths", "sum"),
        average_daily_cases=("new_cases", "mean"),
        average_daily_deaths=("new_deaths", "mean"),
        reporting_records=("date", "count")
    )
    .reset_index()
)

# Convert period to string for clean display
monthly_analysis["year_month"] = (
    monthly_analysis["year_month"].astype(str)
)

print("\nMONTHLY COVID-19 ANALYSIS")

print("\nLatest 12 Months:")
print(
    monthly_analysis.tail(12).to_string(index=False)
)

print("\nTOP 10 MONTHS BY NEW CASES:")
print(
    monthly_analysis.nlargest(10, "total_new_cases")[
        ["year_month", "total_new_cases", "total_new_deaths"]
    ].to_string(index=False)
)

print("\nTOP 10 MONTHS BY NEW DEATHS:")
print(
    monthly_analysis.nlargest(10, "total_new_deaths")[
        ["year_month", "total_new_cases", "total_new_deaths"]
    ].to_string(index=False)
)

print("\nPhase 5 Step 8 completed!")


# ==========================================
# STEP 9: VACCINATION ANALYSIS
# ==========================================

vaccination_data = (
    df.dropna(
        subset=[
            "people_vaccinated",
            "calculated_vaccination_percentage"
        ]
    )
    .sort_values("date")
    .groupby("country", as_index=False)
    .tail(1)
    .copy()
)

# Top 10 countries by vaccination percentage
top_vaccination = vaccination_data.nlargest(
    10,
    "calculated_vaccination_percentage"
)

print("\nTOP 10 COUNTRIES BY VACCINATION PERCENTAGE")

print(
    top_vaccination[
        [
            "country",
            "date",
            "people_vaccinated",
            "population",
            "calculated_vaccination_percentage"
        ]
    ].to_string(index=False)
)

# Top 10 countries by number of vaccinated people
top_vaccinated_population = vaccination_data.nlargest(
    10,
    "people_vaccinated"
)

print("\nTOP 10 COUNTRIES BY PEOPLE VACCINATED")

print(
    top_vaccinated_population[
        [
            "country",
            "people_vaccinated",
            "calculated_vaccination_percentage"
        ]
    ].to_string(index=False)
)

# India vs USA vs UK
selected_countries = [
    "India",
    "United States",
    "United Kingdom"
]

vaccination_comparison = vaccination_data[
    vaccination_data["country"].isin(selected_countries)
]

print("\nINDIA VS USA VS UK VACCINATION COMPARISON")

print(
    vaccination_comparison[
        [
            "country",
            "date",
            "people_vaccinated",
            "calculated_vaccination_percentage"
        ]
    ].to_string(index=False)
)

print("\nPhase 5 Step 9 completed!")



# ==========================================
# STEP 10: EXPORT ANALYSIS REPORTS
# ==========================================

import os

os.makedirs("reports", exist_ok=True)

# 1. Top 10 countries by cases
top_10_cases.to_csv(
    "reports/top_10_countries_by_cases.csv",
    index=False
)

# 2. Top 10 countries by deaths
top_10_deaths.to_csv(
    "reports/top_10_countries_by_deaths.csv",
    index=False
)

# 3. Top 10 countries by CFR
top_10_cfr.to_csv(
    "reports/top_10_countries_by_cfr.csv",
    index=False
)

# 4. India vs USA vs UK
comparison.to_csv(
    "reports/india_usa_uk_comparison.csv",
    index=False
)

# 5. Continent-wise analysis
continent_analysis.to_csv(
    "reports/continent_wise_analysis.csv",
    index=False
)

# 6. Year-wise analysis
yearly_analysis.to_csv(
    "reports/yearly_analysis.csv",
    index=False
)

# 7. Monthly analysis
monthly_analysis.to_csv(
    "reports/monthly_analysis.csv",
    index=False
)

# 8. Top countries by vaccination percentage
top_vaccination.to_csv(
    "reports/top_10_vaccination_percentage.csv",
    index=False
)

# 9. Top countries by vaccinated population
top_vaccinated_population.to_csv(
    "reports/top_10_vaccinated_population.csv",
    index=False
)

# 10. Vaccination comparison
vaccination_comparison.to_csv(
    "reports/vaccination_comparison.csv",
    index=False
)

print("\n" + "=" * 60)
print("ALL ANALYSIS REPORTS EXPORTED SUCCESSFULLY")
print("=" * 60)

print("\nTotal Reports Exported: 10")
print("Location: reports/")
