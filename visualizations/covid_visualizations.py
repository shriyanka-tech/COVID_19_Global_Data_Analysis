
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output directory
os.makedirs("visualizations", exist_ok=True)

# Load report
df = pd.read_csv(
    "reports/top_10_countries_by_cases.csv"
)

# Sort data
df = df.sort_values(
    "total_cases",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    df["country"],
    df["total_cases"]
)

plt.title(
    "Top 10 Countries by Total COVID-19 Cases",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total COVID-19 Cases")
plt.ylabel("Country")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_countries_by_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 1 completed: COVID-19 Cases Chart Created!")


# ==========================================
# STEP 2: TOP 10 COUNTRIES BY TOTAL DEATHS
# ==========================================

# Load death report
deaths_df = pd.read_csv(
    "reports/top_10_countries_by_deaths.csv"
)

# Sort data
deaths_df = deaths_df.sort_values(
    "total_deaths",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    deaths_df["country"],
    deaths_df["total_deaths"]
)

plt.title(
    "Top 10 Countries by Total COVID-19 Deaths",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total COVID-19 Deaths")
plt.ylabel("Country")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_countries_by_deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 2 completed: COVID-19 Deaths Chart Created!")


# ==========================================
# STEP 3: TOP 10 COUNTRIES BY CFR
# ==========================================

# Load CFR report
cfr_df = pd.read_csv(
    "reports/top_10_countries_by_cfr.csv"
)

# Sort data
cfr_df = cfr_df.sort_values(
    "case_fatality_rate",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    cfr_df["country"],
    cfr_df["case_fatality_rate"]
)

plt.title(
    "Top 10 Countries by COVID-19 Case Fatality Rate",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Case Fatality Rate (%)")
plt.ylabel("Country")

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_countries_by_cfr.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 3 completed: COVID-19 CFR Chart Created!")


# ==========================================
# STEP 4: YEAR-WISE CASES AND DEATHS TREND
# ==========================================

# Load yearly report
yearly_df = pd.read_csv(
    "reports/yearly_analysis.csv"
)

# ------------------------------------------
# Chart 1: Year-wise New Cases
# ------------------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    yearly_df["year"],
    yearly_df["total_new_cases"],
    marker="o",
    linewidth=2
)

plt.title(
    "Year-wise COVID-19 New Cases (2020-2026)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Total New Cases")

plt.xticks(yearly_df["year"])

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

plt.savefig(
    "visualizations/yearly_covid_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ------------------------------------------
# Chart 2: Year-wise New Deaths
# ------------------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    yearly_df["year"],
    yearly_df["total_new_deaths"],
    marker="o",
    linewidth=2
)

plt.title(
    "Year-wise COVID-19 New Deaths (2020-2026)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Total New Deaths")

plt.xticks(yearly_df["year"])

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

plt.savefig(
    "visualizations/yearly_covid_deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 4 completed: Year-wise Cases and Deaths Charts Created!")


# ==========================================
# STEP 5: MONTHLY COVID-19 CASES TREND
# ==========================================

# Load monthly report
monthly_df = pd.read_csv(
    "reports/monthly_analysis.csv"
)

# Convert year_month into datetime
monthly_df["year_month"] = pd.to_datetime(
    monthly_df["year_month"]
)

# Sort by month
monthly_df = monthly_df.sort_values(
    "year_month"
)

# Create chart
plt.figure(figsize=(15, 7))

plt.plot(
    monthly_df["year_month"],
    monthly_df["total_new_cases"],
    marker="o",
    linewidth=1.5
)

plt.title(
    "Monthly COVID-19 New Cases Trend",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Month")
plt.ylabel("Total New Cases")

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.xticks(rotation=45)

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/monthly_covid_cases_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 5 completed: Monthly COVID-19 Cases Chart Created!")


# ==========================================
# STEP 6: CONTINENT-WISE COVID-19 CASES
# ==========================================

# Load continent report
continent_df = pd.read_csv(
    "reports/continent_wise_analysis.csv"
)

# Sort by total cases
continent_df = continent_df.sort_values(
    "total_cases",
    ascending=False
)

# Create chart
plt.figure(figsize=(12, 7))

plt.bar(
    continent_df["continent"],
    continent_df["total_cases"]
)

plt.title(
    "Continent-wise Total COVID-19 Cases",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Continent")
plt.ylabel("Total COVID-19 Cases")

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.xticks(rotation=30)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/continent_wise_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 6 completed: Continent-wise Cases Chart Created!")


# ==========================================
# STEP 7: CONTINENT-WISE COVID-19 DEATHS
# ==========================================

# Sort by total deaths
continent_deaths = continent_df.sort_values(
    "total_deaths",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    continent_deaths["continent"],
    continent_deaths["total_deaths"]
)

plt.title(
    "Continent-wise Total COVID-19 Deaths",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total COVID-19 Deaths")
plt.ylabel("Continent")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/continent_wise_deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 7 completed: Continent-wise Deaths Chart Created!")



# ==========================================
# STEP 8: INDIA VS USA VS UK COMPARISON
# ==========================================

# Load comparison report
comparison_df = pd.read_csv(
    "reports/india_usa_uk_comparison.csv"
)

# Arrange countries
comparison_df = comparison_df.set_index("country")

# ------------------------------------------
# Chart 1: Total Cases Comparison
# ------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    comparison_df.index,
    comparison_df["total_cases"]
)

plt.title(
    "COVID-19 Total Cases: India vs USA vs UK",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Country")
plt.ylabel("Total Cases")

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

plt.savefig(
    "visualizations/india_usa_uk_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ------------------------------------------
# Chart 2: Total Deaths Comparison
# ------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    comparison_df.index,
    comparison_df["total_deaths"]
)

plt.title(
    "COVID-19 Total Deaths: India vs USA vs UK",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Country")
plt.ylabel("Total Deaths")

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

plt.savefig(
    "visualizations/india_usa_uk_deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ------------------------------------------
# Chart 3: Case Fatality Rate Comparison
# ------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    comparison_df.index,
    comparison_df["case_fatality_rate"]
)

plt.title(
    "COVID-19 Case Fatality Rate: India vs USA vs UK",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Country")
plt.ylabel("Case Fatality Rate (%)")

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

plt.savefig(
    "visualizations/india_usa_uk_cfr.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 8 completed: India vs USA vs UK Charts Created!")


# ==========================================
# STEP 9: TOP 10 COUNTRIES BY VACCINATION %
# ==========================================

# Load vaccination report
vaccination_df = pd.read_csv(
    "reports/top_10_vaccination_percentage.csv"
)

# Sort data
vaccination_df = vaccination_df.sort_values(
    "calculated_vaccination_percentage",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    vaccination_df["country"],
    vaccination_df["calculated_vaccination_percentage"]
)

plt.title(
    "Top 10 Countries by COVID-19 Vaccination Percentage",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("People Vaccinated (% of Population)")
plt.ylabel("Country")

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_vaccination_percentage.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 9 completed: Vaccination Percentage Chart Created!")



# ==========================================
# STEP 10: TOP 10 COUNTRIES BY PEOPLE VACCINATED
# ==========================================

# Load vaccination population report
vaccinated_population_df = pd.read_csv(
    "reports/top_10_vaccinated_population.csv"
)

# Sort data
vaccinated_population_df = vaccinated_population_df.sort_values(
    "people_vaccinated",
    ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    vaccinated_population_df["country"],
    vaccinated_population_df["people_vaccinated"]
)

plt.title(
    "Top 10 Countries by Number of People Vaccinated",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of People Vaccinated")
plt.ylabel("Country")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_people_vaccinated.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 10 completed: People Vaccinated Chart Created!")
