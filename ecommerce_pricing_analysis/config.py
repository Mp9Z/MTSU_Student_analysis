from pathlib import Path

# Local path where the Olist dataset CSV files are stored.
DATA_DIR = Path(r'C:\Users\mahen\Downloads\archive (1)')

# Output location for generated files.
OUTPUT_DIR = Path(__file__).resolve().parent / 'output'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / 'ecommerce_pricing_dashboard.xlsx'
