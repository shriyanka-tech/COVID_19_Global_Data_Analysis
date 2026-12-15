
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("visualizations", exist_ok=True)

# Load reports
cases = pd.read_csv(
    "reports/top_10_countries_by_cases.csv"
)

deaths = pd.read_csv(
    "reports/top_10_countries_by_deaths.csv"
)

yearly = pd.read_csv(
    "reports/yearly_analysis.csv"
)

continent = pd.read_csv(
    "reports/continent_wise_analysis.csv"
)

# Create dashboard
fig, axes = plt.subplots(
    3, 2,
    figsize=(18, 18)
)

fig.suptitle(
    "COVID-19 GLOBAL ANALYTICS DASHBOARD",
    fontsize=22,
    fontweight="bold"
)

# ------------------------------------------
# Chart 1: Top 10 Cases
# ------------------------------------------

cases = cases.sort_values(
    "total_cases",
    ascending=True
)

axes[0, 0].barh(
    cases["country"],
    cases["total_cases"]
)

axes[0, 0].set_title(
    "Top 10 Countries by Cases"
)

axes[0, 0].ticklabel_format(
    style="plain",
    axis="x"
)

# ------------------------------------------
# Chart 2: Top 10 Deaths
# ------------------------------------------

deaths = deaths.sort_values(
    "total_deaths",
    ascending=True
)

axes[0, 1].barh(
    deaths["country"],
    deaths["total_deaths"]
)

axes[0, 1].set_title(
    "Top 10 Countries by Deaths"
)

axes[0, 1].ticklabel_format(
    style="plain",
    axis="x"
)

# ------------------------------------------
# Chart 3: Yearly Cases
# ------------------------------------------

axes[1, 0].plot(
    yearly["year"],
    yearly["total_new_cases"],
    marker="o"
)

axes[1, 0].set_title(
    "Year-wise New Cases"
)

axes[1, 0].set_xlabel("Year")
axes[1, 0].set_ylabel("New Cases")
axes[1, 0].grid(True, alpha=0.4)

# ------------------------------------------
# Chart 4: Yearly Deaths
# ------------------------------------------

axes[1, 1].plot(
    yearly["year"],
    yearly["total_new_deaths"],
    marker="o"
)

axes[1, 1].set_title(
    "Year-wise New Deaths"
)

axes[1, 1].set_xlabel("Year")
axes[1, 1].set_ylabel("New Deaths")
axes[1, 1].grid(True, alpha=0.4)

# ------------------------------------------
# Chart 5: Continent Cases
# ------------------------------------------

continent_cases = continent.sort_values(
    "total_cases",
    ascending=True
)

axes[2, 0].barh(
    continent_cases["continent"],
    continent_cases["total_cases"]
)

axes[2, 0].set_title(
    "Continent-wise Cases"
)

axes[2, 0].ticklabel_format(
    style="plain",
    axis="x"
)

# ------------------------------------------
# Chart 6: Continent Deaths
# ------------------------------------------

continent_deaths = continent.sort_values(
    "total_deaths",
    ascending=True
)

axes[2, 1].barh(
    continent_deaths["continent"],
    continent_deaths["total_deaths"]
)

axes[2, 1].set_title(
    "Continent-wise Deaths"
)

axes[2, 1].ticklabel_format(
    style="plain",
    axis="x"
)

# Dashboard layout
plt.tight_layout(
    rect=[0, 0, 1, 0.96]
)

# Save dashboard
plt.savefig(
    "visualizations/covid_global_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Step 11 completed: COVID-19 Global Dashboard Created!")
