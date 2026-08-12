import pandas as pd
import os

base = r'C:\Users\mahen\Downloads\archive (1)'
files = [
    'olist_customers_dataset.csv',
    'olist_geolocation_dataset.csv',
    'olist_orders_dataset.csv',
    'olist_order_items_dataset.csv',
    'olist_order_payments_dataset.csv',
    'olist_order_reviews_dataset.csv',
    'olist_products_dataset.csv',
    'olist_sellers_dataset.csv',
    'product_category_name_translation.csv',
]

with open('dataset_summary.txt', 'w', encoding='utf-8') as out:
    out.write('E-commerce Dataset Summary\n')
    out.write('=' * 80 + '\n')
    for fn in files:
        path = os.path.join(base, fn)
        out.write(f'FILE: {fn}\n')
        df = pd.read_csv(path, low_memory=False)
        out.write(f'  shape: {df.shape}\n')
        out.write(f'  columns: {df.columns.tolist()}\n')
        out.write(f'  missing: {df.isnull().sum().to_dict()}\n')
        out.write('  head:\n')
        out.write(df.head().to_string() + '\n')
        out.write('-' * 80 + '\n')

print('Summary written to dataset_summary.txt')
