# 🌍 COVID-19 Global Data Analysis | Python, NumPy, Pandas & Matplotlib

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![NumPy](https://img.shields.io/badge/NumPy-Analysis-blue?logo=numpy)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

## 📌 Project Overview

The **COVID-19 Global Data Analysis** project is an end-to-end data analytics project developed using Python, NumPy, Pandas, and Matplotlib.

The objective is to analyze global COVID-19 data, identify trends and patterns, compare countries and continents, examine vaccination statistics, and generate meaningful insights through data visualization.

The project analyzes **591,999 records across 239 countries and territories**.

## 🎯 Project Objectives

- Analyze global COVID-19 cases and deaths.
- Identify the top 10 countries by confirmed cases and deaths.
- Calculate Case Fatality Rate (CFR).
- Compare COVID-19 statistics for India, USA, and UK.
- Perform continent-wise analysis.
- Analyze yearly and monthly COVID-19 trends.
- Examine vaccination percentages and vaccinated populations.
- Create professional data visualizations and an analytics dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| NumPy | Numerical calculations |
| Pandas | Data cleaning and manipulation |
| Matplotlib | Data visualization |
| CSV | Data storage and reporting |

## 📂 Project Structure

```text
COVID_19_Global_Data_Analysis/
│
├── data/
│   ├── raw/
│   │   └── covid_global_data.csv
│   │
│   └── processed/
│       ├── covid_cleaned_data.csv
│       ├── covid_numpy_analysis.csv
│       └── missing_values_report.csv
│
├── reports/
│   ├── top_10_countries_by_cases.csv
│   ├── top_10_countries_by_deaths.csv
│   ├── top_10_countries_by_cfr.csv
│   ├── india_usa_uk_comparison.csv
│   ├── continent_wise_analysis.csv
│   ├── yearly_analysis.csv
│   ├── monthly_analysis.csv
│   ├── top_10_vaccination_percentage.csv
│   ├── top_10_vaccinated_population.csv
│   └── vaccination_comparison.csv
│
├── visualizations/
│   ├── covid_visualizations.py
│   ├── covid_dashboard.py
│   └── [Generated PNG charts]
│
├── notebooks/
│
├── download_dataset.py
├── data_inspection.py
├── data_cleaning.py
├── data_cleaning_final.py
├── numpy_analysis.py
├── pandas_analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Dataset Information

**Dataset Source:** [Our World in Data – COVID-19 Dataset](https://github.com/owid/covid-19-data)

- Original dataset records: 638,583
- Cleaned dataset records: 591,999
- Countries and territories: 239
- Original columns: 61
- Final cleaned and engineered columns: 65
- Analysis dataset columns: 71
- Data period: January 2020 – November 2026

## 🔍 Project Workflow

### 1. Data Collection
- Downloaded global COVID-19 data.
- Stored the original dataset in CSV format.
- Organized raw and processed data.

### 2. Data Inspection
- Checked dataset shape and data types.
- Identified missing values.
- Checked duplicate records.
- Examined country and date information.

### 3. Data Cleaning
- Converted date columns into datetime format.
- Removed aggregate and unclassified locations from the country-level analysis.
- Checked duplicate country-date records.
- Investigated negative values.
- Generated missing-value reports.
- Created year, month, and month-name columns.

### 4. NumPy Analysis
Performed numerical calculations:

- Case Fatality Rate (CFR).
- COVID-19 cases per million.
- COVID-19 deaths per million.
- Daily infection growth rate.
- Vaccination percentage.
- Mean, median, standard deviation, minimum, maximum, and percentiles.

### 5. Advanced Pandas Analysis
Performed:

- Top 10 countries by total cases.
- Top 10 countries by total deaths.
- Top 10 countries by CFR.
- India vs USA vs UK comparison.
- Continent-wise COVID-19 analysis.
- Year-wise cases and deaths analysis.
- Monthly cases and deaths analysis.
- Vaccination percentage analysis.
- People vaccinated comparison.

### 6. Data Visualization
Created 14 visual outputs using Matplotlib, including:

- Top 10 countries by COVID-19 cases.
- Top 10 countries by COVID-19 deaths.
- Top 10 countries by CFR.
- Year-wise cases trend.
- Year-wise deaths trend.
- Monthly cases trend.
- Continent-wise cases.
- Continent-wise deaths.
- India vs USA vs UK cases.
- India vs USA vs UK deaths.
- India vs USA vs UK CFR.
- Top 10 vaccination percentage.
- Top 10 people vaccinated.
- Global COVID-19 analytics dashboard.

## 📈 Dashboard Preview

![COVID-19 Global Analytics Dashboard](visualizations/covid_global_dashboard.png)

## 📌 Key Insights

1. The United States recorded the highest reported cumulative COVID-19 cases in the analyzed country-level records.
2. The United States also recorded the highest reported cumulative deaths.
3. India ranked among the top three countries by total reported cases and deaths.
4. Asia had the highest continent-wise reported cumulative cases.
5. Europe had the highest continent-wise reported cumulative deaths.
6. The year 2022 recorded the highest reported new cases.
7. The year 2021 recorded the highest reported new deaths.
8. January 2022 recorded the highest monthly reported new cases.
9. January 2021 recorded the highest monthly reported new deaths.
10. China and India had the highest numbers of people vaccinated in the country-level vaccination comparison.

## ⚙️ Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/COVID_19_Global_Data_Analysis.git
```

### Step 2: Navigate to the project folder

```bash
cd COVID_19_Global_Data_Analysis
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the dataset

```bash
python download_dataset.py
```

### Step 5: Run data inspection

```bash
python data_inspection.py
```

### Step 6: Perform data cleaning

```bash
python data_cleaning.py
```

Run the final cleaning script if it is the script that generates your final cleaned dataset:

```bash
python data_cleaning_final.py
```

### Step 7: Run NumPy analysis

```bash
python numpy_analysis.py
```

### Step 8: Run Pandas analysis

```bash
python pandas_analysis.py
```

### Step 9: Generate visualizations

```bash
python visualizations/covid_visualizations.py
```

### Step 10: Generate the global dashboard

```bash
python visualizations/covid_dashboard.py
```

## ⚠️ Important Notes

- Reported cases and deaths may be affected by differences in testing, reporting, and data revisions.
- CFR is the ratio of reported deaths to confirmed cases, not the infection fatality rate.
- Vaccination percentages represent people who received at least one dose.
- Vaccination records are not available for every country on the same date.
- The 2026 yearly data is incomplete.
- Continent-level results are based on the latest available country-level records and may not represent synchronized dates.

## 🚀 Skills Demonstrated

- Python Programming
- NumPy Numerical Analysis
- Advanced Pandas
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Aggregation and Grouping
- Time-Series Analysis
- Data Visualization
- Analytical Thinking
- Report Generation

## 👩‍💻 Author

**Shriyanka Bhardwaj**

Aspiring Data Analyst | Python | SQL | Excel | Power BI

- GitHub: https://github.com/shriyanka-tech
- LinkedIn: https://www.linkedin.com/in/shriyanka-bhardwaj-1103583a5/
- Email: shriyankarajbhar@gmail.com

---

⭐ If you find this project useful, consider giving this repository a star!

**Project Status:** Completed ✅
