import pandas as pd
import sys

# Read the Excel file
df = pd.read_excel(r'C:\Users\mahen\Downloads\archive\Univeristy_Results.xls')

# Display basic info
print("Dataset Overview")
print("=" * 80)
print(f"Shape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nData Types:\n{df.dtypes}")
print(f"\nFirst 10 rows:\n{df.head(10)}")
print(f"\nMissing Values:\n{df.isnull().sum()}")
print(f"\nBasic Statistics:\n{df.describe()}")
print(f"\nUnique values per column:\n{df.nunique()}")
