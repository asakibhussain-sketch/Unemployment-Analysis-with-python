# CodeAlpha Task 2: Unemployment Analysis with Python

## 📊 Project Overview
This project is an internship-level data analysis pipeline designed to explore, analyze, and visualize unemployment data. The main objective is to discover trends, patterns, regional differences, and the impact of the COVID-19 pandemic on the unemployment rate. It includes a fully functional interactive Streamlit dashboard.

## 🎯 Objectives
- **Data Cleaning**: Handle missing values, outliers, and incorrect data types.
- **Exploratory Data Analysis (EDA)**: Understand the distribution and trends of unemployment over time.
- **Visualizations**: Generate professional charts and graphs using Matplotlib, Seaborn, and Plotly.
- **COVID-19 Impact Analysis**: Compare pre-COVID and during-COVID employment scenarios.
- **Interactive Dashboard**: Provide an intuitive web application to filter and explore data dynamically.
- **Forecasting**: Predict short-term unemployment trends using Linear Regression.

## 📁 Dataset Description
The project expects an `unemployment.csv` file in the `dataset/` directory. The dataset should contain fields similar to:
- `State` / `Region`
- `Date`
- `Estimated Unemployment Rate`
- `Estimated Employed`
- `Estimated Labour Participation Rate`
- `Area` (Urban/Rural)

*(Note: The dataset must be placed manually before running the scripts.)*

## 🛠 Technologies Used
- **Language**: Python 3.11+
- **Data Manipulation**: Pandas, NumPy
- **Machine Learning**: Scikit-Learn
- **Data Visualization**: Matplotlib, Seaborn, Plotly
- **Web Dashboard**: Streamlit
- **Environment**: Jupyter Notebook

## ⚙️ Project Workflow
1. **Load Dataset**: Read the CSV file locally, with robust error handling.
2. **Data Cleaning**: Strip whitespace, handle missing values, drop duplicates, standardize column names, and parse dates.
3. **Statistical Analysis**: Calculate mean, median, mode, standard deviation, variance, and percentiles.
4. **Data Visualization**: Export high-quality PNGs of bar charts, line graphs, heatmaps, and boxplots to the `outputs/` folder.
5. **Dashboard Generation**: Launch an interactive Streamlit app to explore data across states, regions, and dates.
6. **Insight Extraction**: Generate data-driven business insights and policy recommendations.

## 📥 Installation Guide
1. Clone this repository or download the project folder.
2. Navigate to the project directory:
   ```bash
   cd CodeAlpha_Unemployment_Analysis
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Place your `unemployment.csv` file inside the `dataset/` directory.

## 🚀 How to Run
### 1. Run the CLI Data Pipeline
To execute the end-to-end data processing and generate static charts in the `outputs/` folder, run:
```bash
python main.py
```

### 2. Launch the Interactive Dashboard
To launch the Streamlit dashboard in your web browser, run:
```bash
streamlit run app.py
```

### 3. Explore the Jupyter Notebook
For a step-by-step walkthrough of the EDA process, open the notebook:
```bash
jupyter notebook notebooks/unemployment_analysis.ipynb
```

## 📱 Dashboard Features
- **Sidebar Filters**: Dynamically filter data by State, Region, and Date Range.
- **KPI Summary Cards**: View average unemployment, highest/lowest unemployment states, and record counts.
- **Interactive Charts**: Hover, zoom, and pan through Plotly line charts and bar graphs.
- **Predictive Modeling**: View a simple 6-month forecast using Linear Regression.
- **Data Export**: Download the cleaned and processed dataset directly from the sidebar.

## 📈 Results & Insights
- **Regional Disparities**: Certain states consistently exhibit higher unemployment rates, highlighting the need for targeted policy interventions.
- **COVID-19 Shock**: A significant spike in unemployment is typically observable starting March 2020.
- **Urban vs Rural**: Differences in labor participation and unemployment highlight the structural variance in local economies.
- **Seasonality**: Monthly trends indicate varying labor demands throughout the year.

*(Actual metrics will depend on the provided dataset)*

## 🔮 Future Improvements
- Integrate advanced time-series forecasting models (ARIMA, Prophet).
- Connect to live APIs (e.g., World Bank, local government portals) for real-time updates.
- Include geospatial mapping for a clearer regional perspective.
- Build a user authentication system for personalized dashboard views.

## 📷 Screenshots
*After running the project, your generated visualizations will be saved in the `outputs/` directory.*
- `outputs/state_comparison.png`
- `outputs/monthly_trend.png`
- `outputs/unemployment_trend.png`
- `outputs/covid_impact.png`
- `outputs/heatmap.png`
- `outputs/region_analysis.png`

## 📜 License
This project is created for the CodeAlpha Internship Task 2 and is open-source under the MIT License.
