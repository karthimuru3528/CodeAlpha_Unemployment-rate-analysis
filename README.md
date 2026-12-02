Unemployment in India – COVID-19 Impact, Seasonality and Policy Insights

📌 Project Overview

This project focuses on analysing unemployment trends in India, particularly the impact of the COVID-19 pandemic on employment patterns between May 2019 and October 2020.

Using Python and data science libraries, the project examines unemployment rates across different states, rural and urban areas, and geographical regions. It also explores seasonal patterns, labour force participation and changes in employment during the pandemic.

The analysis transforms raw unemployment datasets into meaningful insights through statistical analysis and data visualisation.

🎯 Project Objectives

- Analyse unemployment trends in India before, during and after the COVID-19 lockdown.
- Study the impact of COVID-19 on unemployment rates.
- Compare unemployment rates between rural and urban areas.
- Identify state-wise and regional unemployment patterns.
- Analyse monthly unemployment variations and seasonality.
- Examine the relationship between unemployment and labour force participation.
- Generate meaningful visualisations and statistical insights.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Pandas| Data manipulation and cleaning
NumPy| Numerical computations
Matplotlib| Data visualisation
SciPy| Statistical analysis
VS Code| Development environment

📂 Project Structure

unemployment_project/
│
├── input/
│   ├── Unemployment in India.csv
│   └── Unemployment_Rate_upto_11_2020.csv
│
├── output/
│   ├── charts/
│   │   ├── 01_national_trend.png
│   │   ├── 02_rural_vs_urban.png
│   │   ├── 03_state_baseline_vs_peak.png
│   │   ├── 04_state_heatmap_2020.png
│   │   ├── 05_regional_zones.png
│   │   ├── 06_seasonality.png
│   │   └── 07_unemployment_vs_participation.png
│   │
│   ├── national_monthly_unemployment.csv
│   ├── state_covid_shock.csv
│   ├── state_precovid_levels.csv
│   └── results.json
│
├── analysis.py
└── README.md

📊 Dataset Description

The project uses two unemployment datasets:

1. Unemployment in India.csv

- Contains unemployment information across Indian states and union territories.
- Includes rural and urban employment observations.
- Used for rural–urban comparisons and national trend analysis.

2. Unemployment_Rate_upto_11_2020.csv

- Contains state-wise unemployment information.
- Includes regional classifications.
- Used for state-level and regional analysis during 2020.

Dataset Sources

The datasets used in this project are publicly available for educational and analytical purposes.

1. Unemployment in India.csv
   "Download Dataset" (https://github.com/hithaswigs-dev/CodeAlpha_Unemployment_Analysis)

2. Unemployment_Rate_upto_11_2020.csv
   "Download Dataset" (https://github.com/hithaswigs-dev/CodeAlpha_Unemployment_Analysis)

Source: GitHub – CodeAlpha Unemployment Analysis Dataset Repository.

⚙️ Installation and Setup

Prerequisites

- Python 3.x
- Visual Studio Code
- Basic knowledge of Python

Step 1: Clone the Repository

git clone 

Step 2: Navigate to the Project Folder

cd unemployment_project

Step 3: Install Required Libraries

python -m pip install pandas numpy matplotlib scipy

Step 4: Add the Datasets

Place both original CSV datasets inside the "input" folder.

Step 5: Run the Project

Execute the following command in the VS Code terminal:

python analysis.py input output

After successful execution, the generated CSV files, JSON results and visualisation charts will be available inside the "output" folder.

🔍 Project Methodology

The project follows these major stages:

1. Data Collection: Import the two unemployment datasets.
2. Data Cleaning: Handle missing records, duplicate entries, inconsistent column names and date formatting.
3. Data Preprocessing: Standardise data and prepare it for analysis.
4. Exploratory Data Analysis (EDA): Examine unemployment trends and distributions.
5. Statistical Analysis: Calculate weighted unemployment estimates, perform statistical tests and examine correlations.
6. Data Visualisation: Generate charts to understand unemployment patterns.
7. Result Interpretation: Identify important findings and understand the impact of COVID-19.

📈 Visualisations Generated

The project generates seven visualisations:

Chart| Description
01 – National Trend| Monthly unemployment trends in India
02 – Rural vs Urban| Comparison of rural and urban unemployment
03 – State Baseline vs Peak| State-wise comparison of baseline and peak unemployment
04 – State Heatmap| State-wise monthly unemployment patterns
05 – Regional Zones| Comparison of unemployment across geographical regions
06 – Seasonality| Analysis of monthly unemployment variations
07 – Unemployment vs Participation| Relationship between unemployment and labour force participation

📊 Project Visualizations

The following visualizations highlight unemployment trends in India, the impact of COVID-19, regional differences, and labour participation patterns.

1. National Unemployment Trend

"National Unemployment Trend" (output/charts/01_national_trend.png)

2. Rural vs Urban Unemployment

"Rural vs Urban Unemployment" (output/charts/02_rural_vs_urban.png)

3. State Baseline vs Peak Unemployment

"State Baseline vs Peak" (output/charts/03_state_baseline_vs_peak.png)

4. State-wise Unemployment Heatmap – 2020

"State Unemployment Heatmap" (output/charts/04_state_heatmap_2020.png)

5. Regional Unemployment Comparison

"Regional Zones" (output/charts/05_regional_zones.png)

6. Unemployment Seasonality

"Unemployment Seasonality" (output/charts/06_seasonality.png)

7. Unemployment vs Labour Participation

"Unemployment vs Participation" (output/charts/07_unemployment_vs_participation.png)

📋 Key Findings

Based on the project's calculated results:

- The estimated pre-COVID unemployment average was approximately 7.30%.
- The unemployment estimate reached approximately 21.74% in April 2020.
- The April–May 2020 average was approximately 20.99%.
- The June–October 2020 average was approximately 7.61%.
- Urban unemployment was higher than rural unemployment in the reported comparison periods.
- Significant variations were observed across Indian states and geographical regions.
- The seasonality analysis did not identify statistically significant monthly variation in the available pre-COVID observations.

Note: These values are project-calculated employed-person-weighted estimates based on the supplied datasets. They should not be interpreted as official government national unemployment statistics.

📁 Generated Outputs

After executing the Python program, the following files are generated:

- "national_monthly_unemployment.csv" – Monthly unemployment estimates.
- "state_covid_shock.csv" – State-wise COVID-19 impact analysis.
- "state_precovid_levels.csv" – Pre-COVID state unemployment levels.
- "results.json" – Statistical analysis results.
- "charts/" – Seven generated visualisation images.

💡 Conclusion

This project demonstrates how data science techniques can be used to analyse real-world unemployment data and identify meaningful employment trends.

The analysis highlights the significant changes in unemployment during the COVID-19 period, differences between rural and urban employment patterns, and variations across states and regions.

By combining data preprocessing, statistical analysis and visualisation, this project provides a structured approach to understanding unemployment patterns in India.

🎓 Skills Gained

- Python Programming
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Data Manipulation using Pandas
- Numerical Computing using NumPy
- Statistical Analysis using SciPy
- Data Visualisation using Matplotlib
- Data Interpretation and Reporting

👨‍💻 Author

Karthikeyan M

B.Tech – Artificial Intelligence and Data Science

Sri Venkateswara College of Engineering

Project Type: Data Science Internship Project

---

This project was developed for learning and practical application of Data Science concepts using Python.