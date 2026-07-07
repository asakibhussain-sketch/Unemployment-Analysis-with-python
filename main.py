import os
from src.data_loader import load_data, display_basic_info
from src.cleaning import clean_data
from src.analysis import generate_statistics, get_business_insights, analyze_covid_impact
from src.visualization import generate_all_plots

def main():
    print("=" * 50)
    print("🚀 UNEMPLOYMENT ANALYSIS PIPELINE")
    print("=" * 50)
    
    # Step 1: Load Data
    print("\n[STEP 1] Loading Data...")
    df = load_data("dataset/unemployment.csv")
    if df is None:
        print("Pipeline stopped due to missing dataset.")
        return
        
    display_basic_info(df)
    
    # Step 2: Clean Data
    print("\n[STEP 2] Cleaning Data...")
    df = clean_data(df)
    
    # Step 3: Statistical Analysis
    print("\n[STEP 3] Generating Statistics...")
    stats = generate_statistics(df)
    for k, v in stats.items():
        if isinstance(v, float):
            print(f"{k}: {v:.2f}")
        else:
            print(f"{k}: {v}")
            
    # Step 4: COVID-19 Impact
    print("\n[STEP 4] Analyzing COVID-19 Impact...")
    impact_df = analyze_covid_impact(df)
    if not impact_df.empty:
        print(impact_df.to_string(index=False))
    else:
        print("Not enough date information to analyze COVID-19 impact.")
        
    # Step 5: Visualizations
    print("\n[STEP 5] Generating Visualizations...")
    generate_all_plots(df, impact_df)
    
    # Step 6: Business Insights
    print("\n[STEP 6] Business Insights...")
    insights = get_business_insights(df)
    print(insights)
    
    print("\n" + "=" * 50)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY")
    print("Check the 'outputs/' folder for generated charts.")
    print("To view the interactive dashboard, run: streamlit run app.py")
    print("=" * 50)

if __name__ == "__main__":
    main()
