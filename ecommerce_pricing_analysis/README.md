# Brazilian Ecommerce Pricing Analysis

This project performs end-to-end data cleaning, exploratory analysis, and dashboard generation for the Olist Brazilian e-commerce dataset.

## What it does
- Loads the raw Olist CSV datasets from a local folder
- Cleans and validates order, payment, product, customer, and review data
- Computes pricing, revenue, delivery, payment, and customer region metrics
- Creates an Excel dashboard with summary tables and charts

## Setup
1. Ensure the dataset files are available in the local folder:
   `C:\Users\mahen\Downloads\archive (1)`
2. Install Python dependencies in the repo virtual environment:
   ```powershell
   .venv\Scripts\python.exe -m pip install -r ecommerce_pricing_analysis\requirements.txt
   ```

## Run the analysis
```powershell
.venv\Scripts\python.exe ecommerce_pricing_analysis\run_analysis.py
```

## Output
- `ecommerce_pricing_analysis/output/ecommerce_pricing_dashboard.xlsx`

## Notes
- The script is intentionally configured to read directly from the dataset path you provided.
- If you move the raw data, update `ecommerce_pricing_analysis/config.py`.
