import streamlit as st
import plotly.express as px
import pandas as pd
from .analysis import forecast_unemployment

def render_summary_cards(df: pd.DataFrame):
    """Render KPI summary cards."""
    st.markdown("### Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_unemployment = df['Estimated Unemployment Rate'].mean()
        st.metric("Avg Unemployment", f"{avg_unemployment:.2f}%")
        
    with col2:
        if 'State' in df.columns:
            state_avg = df.groupby('State')['Estimated Unemployment Rate'].mean()
            highest_state = state_avg.idxmax()
            st.metric("Highest Unemployment State", highest_state)
        else:
            st.metric("Highest Unemployment State", "N/A")
            
    with col3:
        if 'State' in df.columns:
            lowest_state = state_avg.idxmin()
            st.metric("Lowest Unemployment State", lowest_state)
        else:
            st.metric("Lowest Unemployment State", "N/A")
            
    with col4:
        if 'State' in df.columns:
            st.metric("Total States", df['State'].nunique())
        else:
            st.metric("Total Records", len(df))

def render_state_analysis(df: pd.DataFrame):
    """Render state-wise analysis charts."""
    st.markdown("### State-wise Unemployment Analysis")
    if 'State' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        state_avg = df.groupby('State')['Estimated Unemployment Rate'].mean().reset_index()
        fig = px.bar(
            state_avg, 
            x='State', 
            y='Estimated Unemployment Rate', 
            color='Estimated Unemployment Rate',
            color_continuous_scale='Reds',
            title='Average Unemployment Rate by State'
        )
        st.plotly_chart(fig, use_container_width=True)

def render_trend_analysis(df: pd.DataFrame):
    """Render temporal trend analysis charts."""
    st.markdown("### Temporal Trend Analysis")
    if 'Date' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        monthly_avg = df.groupby(df['Date'].dt.to_period('M'))['Estimated Unemployment Rate'].mean().reset_index()
        monthly_avg['Date'] = monthly_avg['Date'].dt.to_timestamp()
        
        fig = px.line(
            monthly_avg, 
            x='Date', 
            y='Estimated Unemployment Rate', 
            markers=True,
            title='Monthly Unemployment Trend'
        )
        st.plotly_chart(fig, use_container_width=True)
        
def render_area_analysis(df: pd.DataFrame):
    """Render Urban vs Rural comparison."""
    if 'Area' in df.columns and 'Estimated Unemployment Rate' in df.columns:
        st.markdown("### Area Analysis (Urban vs Rural)")
        fig = px.pie(
            df, 
            names='Area', 
            values='Estimated Unemployment Rate', 
            title='Unemployment Rate Contribution by Area',
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)

def render_forecast(df: pd.DataFrame):
    """Render simple linear regression forecast."""
    st.markdown("### Simple Forecast (Next 6 Months)")
    st.info("This is a simple Linear Regression forecast based on historical data.")
    
    forecast_df = forecast_unemployment(df, months=6)
    if not forecast_df.empty:
        fig = px.line(
            forecast_df, 
            x='Date', 
            y='Forecasted_Unemployment_Rate', 
            markers=True,
            title='Forecasted Unemployment Rate',
            color_discrete_sequence=['orange']
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Not enough data to generate forecast.")
