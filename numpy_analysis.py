
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/covid_cleaned_data.csv"
)

df["date"] = pd.to_datetime(df["date"])

print("COVID-19 NUMPY ANALYSIS")
print("=" * 60)

print("Dataset shape:", df.shape)



# Calculate Case Fatality Rate

df["case_fatality_rate"] = np.where(
    df["total_cases"] > 0,
    (df["total_deaths"] / df["total_cases"]) * 100,
    np.nan
)

print("\n1. CASE FATALITY RATE")

print(
    df[
        ["country", "total_cases",
         "total_deaths", "case_fatality_rate"]
    ].tail(10)
)

df["calculated_cases_per_million"] = np.where(
    df["population"] > 0,
    (df["total_cases"] / df["population"]) * 1000000,
    np.nan
)

print("\n2. CASES PER MILLION")

print(
    df[
        ["country", "total_cases",
         "population", "calculated_cases_per_million"]
    ].tail(10)
)


df["calculated_deaths_per_million"] = np.where(
    df["population"] > 0,
    (df["total_deaths"] / df["population"]) * 1000000,
    np.nan
)

print("\n3. DEATHS PER MILLION")

print(
    df[
        ["country", "total_deaths",
         "population", "calculated_deaths_per_million"]
    ].tail(10)
)


df = df.sort_values(
    ["country", "date"]
).copy()

df["previous_new_cases"] = (
    df.groupby("country")["new_cases"].shift(1)
)

df["daily_growth_rate"] = np.where(
    df["previous_new_cases"] > 0,
    (
        (df["new_cases"] - df["previous_new_cases"])
        / df["previous_new_cases"]
    ) * 100,
    np.nan
)

print("\n4. DAILY INFECTION GROWTH RATE")

print(
    df[
        ["country", "date", "new_cases",
         "previous_new_cases", "daily_growth_rate"]
    ].tail(10)
)


df["calculated_vaccination_percentage"] = np.where(
    df["population"] > 0,
    (
        df["people_vaccinated"] /
        df["population"]
    ) * 100,
    np.nan
)

print("\n5. VACCINATION PERCENTAGE")

print(
    df[
        ["country", "people_vaccinated",
         "population", "calculated_vaccination_percentage"]
    ].tail(10)
)


# Select valid total case observations
cases = df["total_cases"].dropna().to_numpy()

print("\n6. STATISTICAL ANALYSIS")

print("Mean Cases:", np.mean(cases))
print("Median Cases:", np.median(cases))
print("Standard Deviation:", np.std(cases))
print("Minimum Cases:", np.min(cases))
print("Maximum Cases:", np.max(cases))

print("25th Percentile:", np.percentile(cases, 25))
print("50th Percentile:", np.percentile(cases, 50))
print("75th Percentile:", np.percentile(cases, 75))

df.to_csv(
    "data/processed/covid_numpy_analysis.csv",
    index=False
)

print("\nNumPy analysis completed!")
print("Calculated dataset saved successfully!")


print("\n" + "=" * 60)
print("NUMPY ANALYSIS VALIDATION")
print("=" * 60)

# 1. Valid growth rate records
print("\n1. Valid Daily Growth Rate Records")

print(
    df.loc[
        df["daily_growth_rate"].notna(),
        ["country", "date", "new_cases",
         "previous_new_cases", "daily_growth_rate"]
    ].tail(10).to_string(index=False)
)

# 2. Valid vaccination records
print("\n2. Valid Vaccination Records")

print(
    df.loc[
        df["calculated_vaccination_percentage"].notna(),
        ["country", "date", "people_vaccinated",
         "population", "calculated_vaccination_percentage"]
    ].tail(10).to_string(index=False)
)

# 3. Missing calculated values
print("\n3. Missing Calculated Values")

print(
    df[[
        "case_fatality_rate",
        "calculated_cases_per_million",
        "calculated_deaths_per_million",
        "daily_growth_rate",
        "calculated_vaccination_percentage"
    ]].isna().sum()
)

# 4. Check maximum vaccination percentage
print("\n4. Highest Vaccination Percentage")

print(
    df["calculated_vaccination_percentage"].max()
)

# 5. Check India records
print("\n5. INDIA COVID-19 DATA")

india = df[df["country"] == "India"]

print(
    india[[
        "date", "total_cases", "total_deaths",
        "case_fatality_rate",
        "calculated_vaccination_percentage"
    ]].tail(10).to_string(index=False)
)
