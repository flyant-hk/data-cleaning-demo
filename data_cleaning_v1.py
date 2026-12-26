import pandas as pd
import numpy as np
import os

# ============== CONFIGURATION SECTION (Modify as needed) ==============
# Raw input file path
RAW_FILE_PATH = 'raw_data.csv'
# Cleaned output file path
OUTPUT_FILE_PATH = 'cleaned_data.csv'
# Define columns that should be numeric type
NUMERIC_COLUMNS = ['age', 'salary', 'score']
# Define columns that need string standardization
TEXT_COLUMNS = ['name', 'city', 'email']
# Define columns with datetime values
DATE_COLUMNS = ['register_date']
# Threshold: drop rows if missing values exceed this proportion (0.5 = 50%)
MISSING_ROW_DROP_THRESHOLD = 0.5
# =====================================================================

def load_row_data(file_path: str) -> pd.DataFrame:
    """
    Load raw dataset from CSV file.
    Args:
        file_path: path to raw csv file
    Returns:
        Raw pandas DataFrame
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f'Raw data file not found: {file_path}')
    df = pd.read_csv(file_path)
    print(f"Original raw data shape: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Step 1: Handle missing values (NaN, empty strings, placeholder values like 'unknown', 'null')
    1. Remove rows with too many missing fields
    2. Fill missing numeric values with median
    3. Fill missing text values with 'Unknown' 
    """
    # Replace common dirty placeholder values with real NaN
    df = df.replace(['', ' ', 'NaN', 'nan', 'NULL', 'null', 'unknown', 'N/A'], np.nan)

    # Drop rows
    missing_ratio = df.isnull().sum(axis=1) / df.shape[1]
    df = df[missing_ratio < MISSING_ROW_DROP_THRESHOLD].copy() 
    print(f'After dropping highly incomplete rows: {df.shape[0]} rows remain')

    # Fill missing numeric columns with median(robust to outliers)
    for col in NUMERIC_COLUMNS:
        if col in df.columns:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)

    # Fill missing text columns with 'Unknown'
    for col in TEXT_COLUMNS:
        if col in df.columns:
            df[col] = df[col].fillna('Unknown')

    return df

def standardize_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Step 2: Convert columns to correct data types:
    - Convert specified columns to numeric
    - Convert specified columns to datetime
    """
    # Convert to numeric, invalid values will be set as NaN and then handled
    for col in NUMERIC_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    # Convert to datetime format  
    for col in DATE_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df

def standardize_text_fields(df: pd.DataFrame) -> pd.DataFrame:
    """
    Step 3: Standardize text data
    - Strip extra space
    - Unify case format (capitalize names, lowercase emails)
    - Remove leading/trailing special characters 
    """
    print(TEXT_COLUMNS)
    for col in TEXT_COLUMNS:
        print(col, df[col].dtype)
        if col in df.columns and pd.api.types.is_string_dtype(df[col]):
            # Remove leading and trailing whitespace
            df[col] = df[col].astype(str).str.strip()
            # Capitalize first letter for name/city
            if col in ['name', 'city']:
                df[col] = df[col].str.title()
            # Lowercase for email
            if col == 'email':
                df[col] = df[col].str.lower()
    return df

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Step 4: Remove duplicate rows based on all columns:
    Keep the first occurrence, drop rest duplicate records
    """
    before_rows = df.shape[0]
    df = df.drop_duplicates().copy()
    after_rows = df.shape[0]
    print(f'Removed {before_rows - after_rows} duplicate rows')
    return df;

def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Step 5: Handle extreme outliers for numeric columns using IQR method
    Values beyond Q1 - 1.5*IQR and Q3 + 1.5 * IQR will be capped(winsorization)
    """
    for col in NUMERIC_COLUMNS:
        if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
            # record if dtype is integer
            original_is_integer = pd.api.types.is_integer_dtype(df[col])
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            # Cap outliers instead of deleting rows to preserve data volume
            clipped = df[col].clip(lower=lower_bound, upper=upper_bound) # type: ignore

            if original_is_integer:
                df[col] = clipped.round().astype('Int64')
            else:
                df[col] = clipped

    return df

def save_cleaned_data(df: pd.DataFrame, output_path: str) -> None:
    """
    Save cleaned DataFrame to CSV file
    """
    df.to_csv(output_path, index=False)
    print(f'Cleaned data saved to: {output_path}')
    print(f'Final Cleaned data shape: {df.shape[0]} rows, {df.shape[1]} columns')

def main ():
    """Main pipeline execution"""
    # 1. Load raw data
    raw_df = load_row_data(RAW_FILE_PATH)

    # 2. Execute cleaning steps on sequence
    df = handle_missing_values(raw_df)
    df = standardize_data_types(df)
    df = standardize_text_fields(df)
    df = remove_duplicates(df)
    df = remove_outliers(df)
    
    # 3. Export cleaned dataset 
    save_cleaned_data(df, OUTPUT_FILE_PATH)
if __name__ == '__main__':
    main()