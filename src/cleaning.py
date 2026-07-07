import pandas as pd
import numpy as np

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the unemployment dataset.
    - Removes whitespace from column names.
    - Standardizes column names.
    - Removes whitespace from string values.
    - Handles missing values.
    - Removes duplicate rows.
    - Converts Date column to datetime.
    - Extracts Year and Month.
    """
    if df is None or df.empty:
        return df
        
    print("\n--- Starting Data Cleaning ---")
    
    # 1. Strip whitespace from column names
    df.columns = df.columns.str.strip()
    print("1. Stripped whitespace from column names.")
    
    # 2. Rename columns to standard names
    # Handling variations in column names (e.g. from kaggle datasets)
    column_mapping = {
        'States': 'State',
        'Region': 'State', # In some datasets, the first column is Region meaning State
        'Estimated Unemployment Rate (%)': 'Estimated Unemployment Rate',
        'Estimated Employed': 'Estimated Employed',
        'Estimated Labour Participation Rate (%)': 'Estimated Labour Participation Rate',
        'Area': 'Area' # Urban/Rural
    }
    
    # Check current columns and rename if a substring matches
    for col in df.columns:
        for key, val in column_mapping.items():
            if key.lower() in col.lower() and val not in df.columns:
                df.rename(columns={col: val}, inplace=True)
                break
                
    # Specific fix: if 'State' exists but we also have another 'Region' column, we keep it as Region.
    # If the original file had 'Region' meaning 'State', and 'Region.1' meaning 'Direction/Region', let's handle it.
    if 'Region.1' in df.columns:
        df.rename(columns={'Region.1': 'Region'}, inplace=True)
        
    print(f"2. Standardized column names: {list(df.columns)}")
    
    # 3. Strip whitespace from string columns
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
    print("3. Stripped whitespace from string column values.")
        
    # 4. Handle Missing Values
    # Replace any empty strings or 'nan' strings with actual np.nan
    df.replace('', np.nan, inplace=True)
    df.replace('nan', np.nan, inplace=True)
    
    missing_before = df.isnull().sum().sum()
    df.dropna(inplace=True)
    missing_after = df.isnull().sum().sum()
    print(f"4. Handled missing values. Removed {missing_before - missing_after} missing values.")
    
    # 5. Handle Duplicate Rows
    dupes_before = df.duplicated().sum()
    df.drop_duplicates(inplace=True)
    print(f"5. Removed {dupes_before} duplicate rows.")
    
    # 6. Date Conversion
    if 'Date' in df.columns:
        try:
            df['Date'] = pd.to_datetime(df['Date'])
            df['Month'] = df['Date'].dt.month
            df['Year'] = df['Date'].dt.year
            df['Month_Name'] = df['Date'].dt.month_name()
            print("6. Converted 'Date' column to datetime and extracted Month/Year.")
        except Exception as e:
            print(f"6. Could not convert 'Date' column to datetime: {e}")
    else:
        print("6. 'Date' column not found for datetime conversion.")
        
    # 7. Convert numeric columns to numeric types just in case
    numeric_cols = ['Estimated Unemployment Rate', 'Estimated Employed', 'Estimated Labour Participation Rate']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    # Drop any new NaNs introduced by numeric conversion (e.g. invalid strings)
    df.dropna(inplace=True)
    print("7. Ensured target columns are numeric and dropped invalid parsing rows.")
    
    print("--- Data Cleaning Complete ---")
    print(f"Cleaned Dataset Shape: {df.shape}\n")
    return df
