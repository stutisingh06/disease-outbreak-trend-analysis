# Disease Outbreak Trend Analysis Using Public Health Data
### COVID-19 Analysis in India | Python | Data Analytics | Power BI

## Project Overview
This project focuses on analysing COVID-19 outbreak trends in India using public health data. It explores the spread of COVID-19, identifies changes in infection patterns over time, compares state-wise case distributions and examines recovery and mortality trends.

Python was used for data cleaning, preprocessing, exploratory data analysis (EDA), statistical analysis and visualization. Power BI was used to develop an interactive dashboard for presenting key findings.

## Project Objectives
- Identify COVID-19 outbreak trends over time.
- Analyse daily, monthly and yearly case patterns.
- Compare COVID-19 cases across Indian states.
- Identify states with the highest confirmed cases, recoveries and deaths.
- Evaluate recovery rates and death rates.
- Examine relationships between confirmed, recovered, deceased and active cases.
- Present analytical findings through visualizations and a Power BI dashboard.

## Tools and Technologies

| Category | Tools |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Data Analysis | Exploratory Data Analysis, Statistical Correlation |
| Dashboard | Microsoft Power BI |
| Data Formats | CSV, Excel |

## Project Structure

```text
disease-outbreak-trend-analysis/
│
├── data/
│   ├── covid_main_cleaned.xlsx
│   ├── covid_daily_india.csv
│   ├── covid_state_summary.csv
│   ├── covid_monthly_cases.csv
│   ├── covid_monthly_pattern.csv
│   └── covid_yearly_cases.csv
│
├── visualizations/
│   └── COVID-19 analysis graphs
│
├── dashboard/
│   └── Covid dashboard.pbix
│
├── disease_outbreak_analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Methodology

### 1. Data Collection and Preparation
- Loaded the COVID-19 datasets using Pandas.
- Examined dataset structure, columns and missing values.
- Converted date columns into appropriate datetime formats.
- Converted numerical fields into numeric data types.
- Removed unnecessary national and unassigned state records from the state-level dataset.

### 2. Data Cleaning and Feature Engineering
- Created Active Cases using confirmed, recovered and deceased cases.
- Calculated Recovery Rate and Death Rate.
- Extracted year, month, month name and quarter from dates.
- Prepared daily national-level datasets by aggregating state-level records.

### 3. Exploratory Data Analysis
Performed analysis to understand:
- Daily COVID-19 case trends.
- Monthly and yearly outbreak patterns.
- State-wise distribution of confirmed cases.
- Recovery and mortality patterns.
- Average active cases by month.
- Relationships between different COVID-19 indicators.

### 4. Data Visualization
Developed line charts, bar charts and correlation heatmaps to communicate trends and comparisons.

### 5. Dashboard Development
Created a Power BI dashboard to present COVID-19 trends and analytical findings in an interactive format.

## Key Areas of Analysis

| Analysis | Purpose |
|---|---|
| Daily Case Analysis | Understand changes in daily reported cases |
| Monthly Analysis | Identify monthly outbreak patterns |
| Year-wise Analysis | Compare annual case trends |
| State-wise Analysis | Identify highly affected states |
| Recovery Rate | Examine recovery performance |
| Death Rate | Compare reported mortality rates |
| Correlation Analysis | Examine relationships between case indicators |
| Active Cases | Understand the number of unresolved cases |

## Visualizations

The `visualizations/` folder contains graphical outputs covering:

- Active COVID-19 cases in India.
- Average active cases by month.
- Confirmed cases, recoveries and deaths.
- Daily and monthly new cases.
- Year-wise new cases.
- State-wise confirmed cases, recoveries and deaths.
- State-wise recovery and death rates.
- Correlation heatmap.

## Technologies and Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Data Aggregation and Grouping
- Feature Engineering
- Time-Series Analysis
- Statistical Correlation
- Data Visualization
- Dashboard Development
- Analytical Interpretation

## Project Outcomes

The project provides an analytical overview of COVID-19 trends in India. It helps examine outbreak patterns, understand geographical differences in reported cases, compare recovery and mortality indicators, and communicate public health trends through visual analytics.

## Limitations

- The findings depend on the completeness and accuracy of the available dataset.
- Reporting variations and revisions may affect daily case estimates.
- Correlation analysis identifies statistical relationships and does not establish causation.
- The analysis represents the period covered by the available dataset, not current COVID-19 conditions.

## How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/disease-outbreak-trend-analysis.git
```

### Step 2: Navigate to the project folder

```bash
cd disease-outbreak-trend-analysis
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Python script

```bash
python disease_outbreak_analysis.py
```

Ensure that the dataset paths in the Python script point to the correct files in the `data/` directory.

## Author
**Stuti Singh**

B.Tech Biotechnology | Data Analytics Enthusiast

**Areas of Interest:** Data Analytics, Business Analytics, Data Visualization and Python.
