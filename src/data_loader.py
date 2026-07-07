import os
import pandas as pd
from typing import Optional

def load_data(file_path: str = "dataset/unemployment.csv") -> Optional[pd.DataFrame]:
    """
    Load the unemployment dataset from the given file path.
    
    Args:
        file_path (str): The path to the CSV file.
        
    Returns:
        pd.DataFrame or None: Returns the dataframe if successful, otherwise None.
    """
    if not os.path.exists(file_path):
        print(f"Error: Dataset not found at '{file_path}'.")
        print("Please ensure the 'unemployment.csv' file is placed in the 'dataset' directory.")
        return None
    
    try:
        df = pd.read_csv(file_path)
        print(f"Dataset successfully loaded from '{file_path}'.")
        print(f"Dataset Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"An error occurred while loading the dataset: {e}")
        return None

def display_basic_info(df: pd.DataFrame) -> None:
    """
    Display basic information about the dataset.
    
    Args:
        df (pd.DataFrame): The dataframe to analyze.
    """
    if df is None or df.empty:
        print("Dataframe is empty or None. Cannot display info.")
        return
        
    print("\n--- First 10 Rows ---")
    print(df.head(10))
    print("\n--- Last 10 Rows ---")
    print(df.tail(10))
    print("\n--- Dataset Shape ---")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    print("\n--- Columns ---")
    print(list(df.columns))
    print("\n--- Data Types ---")
    print(df.dtypes)
    print("\n--- Missing Values ---")
    print(df.isnull().sum())
    print("\n--- Duplicate Rows ---")
    print(f"Total Duplicate Rows: {df.duplicated().sum()}")
    print("\n--- Statistical Summary ---")
    print(df.describe(include='all'))
