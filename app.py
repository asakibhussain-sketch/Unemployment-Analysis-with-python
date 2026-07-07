import streamlit as st
import pandas as pd
from src.data_loader import load_data
from src.cleaning import clean_data
from src.dashboard import (
    render_summary_cards, 
    render_state_analysis, 
    render_trend_analysis, 
    render_area_analysis,
    render_forecast
)
from src.analysis import get_business_insights

# Set Streamlit page config
st.set_page_config(page_title="Unemployment Analysis Dashboard", layout="wide")

def main():
    st.title("📊 Unemployment Analysis Dashboard")
    st.markdown("An interactive dashboard to explore unemployment trends, regional differences, and the impact of COVID-19.")
    
    # Data Loading
    raw_df = load_data("dataset/unemployment.csv")
    if raw_df is None:
        st.error("Dataset not found. Please place 'unemployment.csv' in the 'dataset' folder.")
        st.stop()
        
    df = clean_data(raw_df)
    
    # Sidebar Filters
    st.sidebar.header("Dashboard Filters")
    
    # State Filter
    if 'State' in df.columns:
        states = ['All'] + sorted(df['State'].dropna().unique().tolist())
        selected_state = st.sidebar.selectbox("Select State", states)
        if selected_state != 'All':
            df = df[df['State'] == selected_state]
            
    # Region Filter
    if 'Region' in df.columns:
        regions = ['All'] + sorted(df['Region'].dropna().unique().tolist())
        selected_region = st.sidebar.selectbox("Select Region", regions)
        if selected_region != 'All':
            df = df[df['Region'] == selected_region]
            
    # Date Range Filter
    if 'Date' in df.columns:
        min_date = df['Date'].min().date()
        max_date = df['Date'].max().date()
        date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
        
        if len(date_range) == 2:
            start_date, end_date = date_range
            df = df[(df['Date'].dt.date >= start_date) & (df['Date'].dt.date <= end_date)]

    # Main Content
    render_summary_cards(df)
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        render_trend_analysis(df)
    with col2:
        render_state_analysis(df)
        
    st.markdown("---")
    col3, col4 = st.columns(2)
    with col3:
        render_area_analysis(df)
    with col4:
        render_forecast(df)
        
    st.markdown("---")
    st.markdown("### Business Insights")
    insights = get_business_insights(df)
    st.markdown(insights)
    
    # Download cleaned data
    st.sidebar.markdown("---")
    st.sidebar.download_button(
        label="Download Cleaned Data",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name='cleaned_unemployment_data.csv',
        mime='text/csv'
    )

if __name__ == "__main__":
    main()
