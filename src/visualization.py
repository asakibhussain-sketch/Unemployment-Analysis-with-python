import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os
import numpy as np

# Ensure outputs directory exists
os.makedirs("outputs", exist_ok=True)

# Set global aesthetics for matplotlib/seaborn
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (12, 6)

def plot_state_wise_unemployment(df: pd.DataFrame):
    """Generates and saves a bar chart for average unemployment rate by state."""
    if 'State' not in df.columns or 'Estimated Unemployment Rate' not in df.columns:
        return
        
    state_avg = df.groupby('State')['Estimated Unemployment Rate'].mean().sort_values(ascending=False).reset_index()
    
    plt.figure(figsize=(14, 8))
    sns.barplot(data=state_avg, x='Estimated Unemployment Rate', y='State', palette='viridis')
    plt.title('Average Unemployment Rate by State', fontsize=16)
    plt.xlabel('Estimated Unemployment Rate (%)', fontsize=12)
    plt.ylabel('State', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/state_comparison.png', dpi=300)
    plt.close()
    print("Saved outputs/state_comparison.png")

def plot_monthly_trend(df: pd.DataFrame):
    """Generates and saves a line chart for monthly unemployment trend."""
    if 'Date' not in df.columns or 'Estimated Unemployment Rate' not in df.columns:
        return
        
    monthly_avg = df.groupby(df['Date'].dt.to_period('M'))['Estimated Unemployment Rate'].mean().reset_index()
    monthly_avg['Date'] = monthly_avg['Date'].dt.to_timestamp()
    
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=monthly_avg, x='Date', y='Estimated Unemployment Rate', marker='o', color='b', linewidth=2)
    plt.title('Monthly Unemployment Trend', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Average Unemployment Rate (%)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('outputs/monthly_trend.png', dpi=300)
    plt.close()
    print("Saved outputs/monthly_trend.png")

def plot_yearly_trend(df: pd.DataFrame):
    """Generates and saves a boxplot for year-wise unemployment trend."""
    if 'Year' not in df.columns or 'Estimated Unemployment Rate' not in df.columns:
        return
        
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Year', y='Estimated Unemployment Rate', palette='Set2')
    plt.title('Year-wise Unemployment Rate Distribution', fontsize=16)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Unemployment Rate (%)', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/unemployment_trend.png', dpi=300)
    plt.close()
    print("Saved outputs/unemployment_trend.png")

def plot_covid_impact(df: pd.DataFrame, impact_df: pd.DataFrame):
    """Generates and saves a bar chart comparing pre, during, and post COVID-19 impact."""
    if impact_df.empty:
        return
        
    plt.figure(figsize=(8, 6))
    sns.barplot(data=impact_df, x='Period', y='Estimated Unemployment Rate', palette='Reds')
    plt.title('COVID-19 Impact on Unemployment Rate', fontsize=16)
    plt.xlabel('Period', fontsize=12)
    plt.ylabel('Average Unemployment Rate (%)', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/covid_impact.png', dpi=300)
    plt.close()
    print("Saved outputs/covid_impact.png")

def plot_correlation_heatmap(df: pd.DataFrame):
    """Generates and saves a correlation heatmap."""
    numeric_df = df.select_dtypes(include=[np.number])
    cols_to_drop = [col for col in ['Year', 'Month'] if col in numeric_df.columns]
    numeric_df = numeric_df.drop(columns=cols_to_drop)
    
    corr = numeric_df.corr()
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
    plt.title('Correlation Heatmap', fontsize=16)
    plt.tight_layout()
    plt.savefig('outputs/heatmap.png', dpi=300)
    plt.close()
    print("Saved outputs/heatmap.png")

def plot_region_analysis(df: pd.DataFrame):
    """Generates and saves a pie chart or bar chart for Region/Area comparison."""
    if 'Region' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        region_avg = df.groupby('Region')['Estimated Unemployment Rate'].mean().reset_index()
        
        plt.figure(figsize=(10, 6))
        sns.barplot(data=region_avg, x='Region', y='Estimated Unemployment Rate', palette='pastel')
        plt.title('Average Unemployment Rate by Region', fontsize=16)
        plt.xlabel('Region', fontsize=12)
        plt.ylabel('Unemployment Rate (%)', fontsize=12)
        plt.tight_layout()
        plt.savefig('outputs/region_analysis.png', dpi=300)
        plt.close()
        print("Saved outputs/region_analysis.png")
    
    # Save a placeholder for dashboard_preview since it's a screenshot
    with open('outputs/dashboard_preview.png', 'w') as f:
        f.write("Placeholder for actual dashboard screenshot.")

def generate_all_plots(df: pd.DataFrame, impact_df: pd.DataFrame):
    """Helper to run all plots."""
    print("\n--- Generating Visualizations ---")
    plot_state_wise_unemployment(df)
    plot_monthly_trend(df)
    plot_yearly_trend(df)
    plot_covid_impact(df, impact_df)
    plot_correlation_heatmap(df)
    plot_region_analysis(df)
    print("--- Visualizations Complete ---\n")
