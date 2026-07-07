import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def generate_statistics(df: pd.DataFrame) -> dict:
    """
    Generate statistical summary of the dataset.
    """
    stats = {}
    if 'Estimated Unemployment Rate' in df.columns:
        rate = df['Estimated Unemployment Rate']
        stats['Average Unemployment Rate'] = rate.mean()
        stats['Median Unemployment Rate'] = rate.median()
        stats['Mode Unemployment Rate'] = rate.mode()[0] if not rate.mode().empty else np.nan
        stats['Std Dev Unemployment Rate'] = rate.std()
        stats['Variance Unemployment Rate'] = rate.var()
        stats['25th Percentile'] = rate.quantile(0.25)
        stats['75th Percentile'] = rate.quantile(0.75)
        
    if 'State' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        state_avg = df.groupby('State')['Estimated Unemployment Rate'].mean()
        stats['Highest Unemployment State'] = state_avg.idxmax()
        stats['Lowest Unemployment State'] = state_avg.idxmin()
        
    if 'Estimated Labour Participation Rate' in df.columns and 'State' in df.columns:
        labour_state = df.groupby('State')['Estimated Labour Participation Rate'].mean()
        stats['Highest Labour Participation State'] = labour_state.idxmax()
        
    return stats

def get_correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the correlation matrix for numeric columns.
    """
    numeric_df = df.select_dtypes(include=[np.number])
    # Drop year/month for correlation if they exist as they might skew interpretation
    cols_to_drop = [col for col in ['Year', 'Month'] if col in numeric_df.columns]
    numeric_df = numeric_df.drop(columns=cols_to_drop)
    return numeric_df.corr()

def analyze_covid_impact(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze the impact of COVID-19 on unemployment.
    Assuming pre-COVID is before March 2020, during COVID is March 2020 to Dec 2020, 
    and post-COVID is after Dec 2020.
    """
    if 'Date' not in df.columns or 'Estimated Unemployment Rate' not in df.columns:
        return pd.DataFrame()
        
    df = df.copy()
    
    # Define COVID periods
    df['Period'] = 'Other'
    df.loc[df['Date'] < '2020-03-01', 'Period'] = 'Pre-COVID'
    df.loc[(df['Date'] >= '2020-03-01') & (df['Date'] <= '2020-12-31'), 'Period'] = 'During-COVID'
    df.loc[df['Date'] > '2020-12-31', 'Period'] = 'Post-COVID'
    
    # Filter out 'Other' if we only want these 3 periods
    df = df[df['Period'] != 'Other']
    
    if df.empty:
        return pd.DataFrame()
        
    impact = df.groupby('Period')['Estimated Unemployment Rate'].mean().reset_index()
    # Sort logically
    impact['Order'] = impact['Period'].map({'Pre-COVID': 1, 'During-COVID': 2, 'Post-COVID': 3})
    impact = impact.sort_values('Order').drop('Order', axis=1)
    
    return impact

def forecast_unemployment(df: pd.DataFrame, months: int = 6) -> pd.DataFrame:
    """
    Forecast unemployment rate for the next N months using a simple Linear Regression model.
    """
    if 'Date' not in df.columns or 'Estimated Unemployment Rate' not in df.columns:
        return pd.DataFrame()
        
    # Aggregate monthly data
    monthly_data = df.groupby(df['Date'].dt.to_period('M'))['Estimated Unemployment Rate'].mean().reset_index()
    monthly_data['Date'] = monthly_data['Date'].dt.to_timestamp()
    
    if len(monthly_data) < 3:
        return pd.DataFrame() # Not enough data
        
    # Prepare features for regression (convert date to ordinal)
    monthly_data['Time_Index'] = np.arange(len(monthly_data))
    
    X = monthly_data[['Time_Index']]
    y = monthly_data['Estimated Unemployment Rate']
    
    model = LinearRegression()
    model.fit(X, y)
    
    # Forecast
    future_indices = np.arange(len(monthly_data), len(monthly_data) + months)
    future_X = pd.DataFrame({'Time_Index': future_indices})
    future_y = model.predict(future_X)
    
    # Create future dates
    last_date = monthly_data['Date'].iloc[-1]
    future_dates = [last_date + pd.DateOffset(months=i) for i in range(1, months + 1)]
    
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Forecasted_Unemployment_Rate': future_y
    })
    
    return forecast_df

def get_business_insights(df: pd.DataFrame) -> str:
    """
    Generate written business insights based on the data.
    """
    insights = []
    
    if 'State' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        state_avg = df.groupby('State')['Estimated Unemployment Rate'].mean().sort_values(ascending=False)
        top_10_high = state_avg.head(10).index.tolist()
        top_10_low = state_avg.tail(10).index.tolist()
        
        insights.append(f"### Regional Differences")
        insights.append(f"- **Top 10 States with Highest Unemployment**: {', '.join(top_10_high)}.")
        insights.append(f"- **Top 10 States with Lowest Unemployment**: {', '.join(top_10_low)}.")
        
    if 'Area' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        area_avg = df.groupby('Area')['Estimated Unemployment Rate'].mean()
        if len(area_avg) > 1:
            insights.append(f"### Urban vs Rural Differences")
            insights.append(f"- On average, **{area_avg.idxmax()}** areas exhibit a higher unemployment rate ({area_avg.max():.2f}%) compared to **{area_avg.idxmin()}** areas ({area_avg.min():.2f}%).")
            
    if 'Month_Name' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        month_avg = df.groupby('Month_Name')['Estimated Unemployment Rate'].mean().sort_values(ascending=False)
        insights.append(f"### Seasonality & Monthly Trends")
        insights.append(f"- The month with the highest average unemployment historically is **{month_avg.index[0]}** ({month_avg.iloc[0]:.2f}%).")
        
    insights.append("### Policy Recommendations")
    insights.append("- Focus skill development, stimulus packages, and job creation programs in the top 10 highest unemployment states.")
    insights.append("- Target policies to assist the specific 'Area' (Urban/Rural) that shows structurally higher unemployment.")
    
    return '\n'.join(insights)
