import pandas as pd

# Read the Excel file with different approaches
df = pd.read_excel(r'C:\Users\mahen\Downloads\archive\Univeristy_Results.xls', sheet_name=None)

print("Available Sheets:")
print(df.keys())
print("\n" + "=" * 80)

# Print info about each sheet
for sheet_name in df.keys():
    data = df[sheet_name]
    print(f"\nSheet: '{sheet_name}'")
    print(f"Shape: {data.shape}")
    print(f"Columns: {data.columns.tolist()}")
    print(f"First few rows:\n{data.head()}")
    print("-" * 80)
