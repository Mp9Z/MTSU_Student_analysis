import pandas as pd
import numpy as np
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.chart import BarChart, PieChart, LineChart, Reference
from openpyxl.styles import Font, Alignment
from .config import DATA_DIR, OUTPUT_FILE

DATA_FILES = {
    'customers': 'olist_customers_dataset.csv',
    'geolocation': 'olist_geolocation_dataset.csv',
    'orders': 'olist_orders_dataset.csv',
    'order_items': 'olist_order_items_dataset.csv',
    'order_payments': 'olist_order_payments_dataset.csv',
    'order_reviews': 'olist_order_reviews_dataset.csv',
    'products': 'olist_products_dataset.csv',
    'sellers': 'olist_sellers_dataset.csv',
    'product_translation': 'product_category_name_translation.csv',
}

DATE_COLUMNS = {
    'orders': [
        'order_purchase_timestamp',
        'order_approved_at',
        'order_delivered_carrier_date',
        'order_delivered_customer_date',
        'order_estimated_delivery_date',
    ],
    'order_items': ['shipping_limit_date'],
    'order_reviews': ['review_creation_date', 'review_answer_timestamp'],
}


def load_csv(name: str) -> pd.DataFrame:
    path = DATA_DIR / DATA_FILES[name]
    if not path.exists():
        raise FileNotFoundError(f'Missing dataset file: {path}')
    return pd.read_csv(path, low_memory=False)


def parse_dates(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    return df


def build_clean_dataset() -> dict[str, pd.DataFrame]:
    customers = load_csv('customers')
    geolocation = load_csv('geolocation')
    orders = load_csv('orders')
    order_items = load_csv('order_items')
    payments = load_csv('order_payments')
    reviews = load_csv('order_reviews')
    products = load_csv('products')
    sellers = load_csv('sellers')
    translation = load_csv('product_translation')

    orders = parse_dates(orders, DATE_COLUMNS['orders'])
    order_items = parse_dates(order_items, DATE_COLUMNS['order_items'])
    reviews = parse_dates(reviews, DATE_COLUMNS['order_reviews'])

    products = products.merge(
        translation,
        how='left',
        on='product_category_name',
    )
    products['product_category_name_english'] = products['product_category_name_english'].fillna(
        products['product_category_name'].fillna('unknown')
    )

    order_item_metrics = (
        order_items.groupby('order_id', as_index=False)
        .agg(
            order_revenue=('price', 'sum'),
            freight_total=('freight_value', 'sum'),
            item_count=('order_item_id', 'count'),
            avg_item_price=('price', 'mean'),
        )
    )

    payments_by_order = (
        payments.groupby('order_id', as_index=False)
        .agg(
            payment_total=('payment_value', 'sum'),
            payment_installments=('payment_installments', 'mean'),
            payment_method=('payment_type', lambda x: x.mode().iat[0] if not x.mode().empty else x.iloc[0]),
            payment_method_count=('payment_type', 'nunique'),
        )
    )

    reviews_by_order = (
        reviews.groupby('order_id', as_index=False)
        .agg(
            review_score=('review_score', 'mean'),
            review_count=('review_id', 'count'),
        )
    )

    orders = orders.merge(order_item_metrics, how='left', on='order_id')
    orders = orders.merge(payments_by_order, how='left', on='order_id')
    orders = orders.merge(reviews_by_order, how='left', on='order_id')
    orders = orders.merge(customers[['customer_id', 'customer_state']], how='left', on='customer_id')

    orders = orders.merge(
        order_items[['order_id', 'product_id', 'seller_id']].drop_duplicates('order_id'),
        how='left',
        on='order_id',
    )
    orders = orders.merge(sellers[['seller_id', 'seller_state']], how='left', on='seller_id')
    orders = orders.merge(
        products[['product_id', 'product_category_name_english']],
        how='left',
        on='product_id',
    )

    orders['delivery_days'] = (
        orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']
    ).dt.days
    orders['approval_hours'] = (
        orders['order_approved_at'] - orders['order_purchase_timestamp']
    ).dt.total_seconds() / 3600
    orders['estimated_to_delivered_days'] = (
        orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']
    ).dt.days
    orders['on_time_delivery'] = orders['estimated_to_delivered_days'] <= 0

    orders['purchase_month'] = orders['order_purchase_timestamp'].dt.to_period('M').dt.to_timestamp()
    orders['is_paid_match'] = np.isclose(orders['order_revenue'], orders['payment_total'], equal_nan=True)

    orders['order_revenue'] = orders['order_revenue'].fillna(0.0)
    orders['freight_total'] = orders['freight_total'].fillna(0.0)
    orders['item_count'] = orders['item_count'].fillna(0).astype(int)
    orders['avg_item_price'] = orders['avg_item_price'].fillna(0.0)
    orders['payment_total'] = orders['payment_total'].fillna(0.0)

    return {
        'customers': customers,
        'geolocation': geolocation,
        'orders': orders,
        'order_items': order_items,
        'payments': payments,
        'reviews': reviews,
        'products': products,
        'sellers': sellers,
        'translation': translation,
    }


def build_summaries(orders: pd.DataFrame) -> dict[str, pd.DataFrame]:
    summary_metrics = {
        'Total orders': len(orders),
        'Delivered orders': int(orders['order_status'].eq('delivered').sum()),
        'Total revenue': orders['order_revenue'].sum(),
        'Average order value': orders['order_revenue'].mean(),
        'Average item price': orders['avg_item_price'].mean(),
        'Average freight per order': orders['freight_total'].mean(),
        'Average review score': orders['review_score'].mean(),
        'On-time delivery rate': orders['on_time_delivery'].mean(),
        'Approval hours (avg)': orders['approval_hours'].mean(),
        'Delivery days (avg)': orders['delivery_days'].mean(),
    }
    summary_df = pd.DataFrame.from_dict(summary_metrics, orient='index', columns=['Value']).reset_index()
    summary_df.columns = ['Metric', 'Value']

    category_summary = (
        orders.groupby('product_category_name_english', as_index=False)
        .agg(
            revenue=('order_revenue', 'sum'),
            orders=('order_id', 'count'),
            avg_price=('avg_item_price', 'mean'),
        )
        .sort_values('revenue', ascending=False)
        .head(20)
    )

    region_summary = (
        orders.groupby('customer_state', as_index=False)
        .agg(
            revenue=('order_revenue', 'sum'),
            orders=('order_id', 'count'),
            avg_delivery_days=('delivery_days', 'mean'),
        )
        .sort_values('revenue', ascending=False)
        .head(20)
    )

    payment_summary = (
        orders.groupby('payment_method', as_index=False)
        .agg(
            revenue=('payment_total', 'sum'),
            orders=('order_id', 'count'),
            avg_installments=('payment_installments', 'mean'),
        )
        .sort_values('orders', ascending=False)
    )

    monthly_summary = (
        orders.groupby('purchase_month', as_index=False)
        .agg(
            revenue=('order_revenue', 'sum'),
            orders=('order_id', 'count'),
            avg_review_score=('review_score', 'mean'),
        )
        .sort_values('purchase_month')
    )

    delivery_summary = (
        orders.groupby('on_time_delivery', as_index=False)
        .agg(
            orders=('order_id', 'count'),
            revenue=('order_revenue', 'sum'),
            avg_delivery_days=('delivery_days', 'mean'),
        )
    )
    delivery_summary['on_time_delivery'] = delivery_summary['on_time_delivery'].map({True: 'On time', False: 'Late'})

    price_bins = [0, 50, 100, 200, 500, 1000, np.inf]
    price_labels = ['0-50', '50-100', '100-200', '200-500', '500-1000', '1000+']
    price_band_summary = (
        orders.assign(price_band=pd.cut(orders['avg_item_price'], bins=price_bins, labels=price_labels, include_lowest=True))
        .groupby('price_band', as_index=False)
        .agg(
            orders=('order_id', 'count'),
            revenue=('order_revenue', 'sum'),
            avg_price=('avg_item_price', 'mean'),
            avg_review_score=('review_score', 'mean'),
            on_time_rate=('on_time_delivery', 'mean'),
        )
    )

    orders['freight_ratio'] = np.where(orders['order_revenue'] > 0, orders['freight_total'] / orders['order_revenue'], np.nan)
    freight_ratio_summary = (
        orders.groupby('product_category_name_english', as_index=False)
        .agg(
            revenue=('order_revenue', 'sum'),
            avg_freight_ratio=('freight_ratio', 'mean'),
            avg_delivery_days=('delivery_days', 'mean'),
        )
        .sort_values('revenue', ascending=False)
        .head(20)
    )

    seller_summary = (
        orders.groupby('seller_id', as_index=False)
        .agg(
            revenue=('order_revenue', 'sum'),
            orders=('order_id', 'count'),
            avg_price=('avg_item_price', 'mean'),
            avg_review_score=('review_score', 'mean'),
        )
        .sort_values('revenue', ascending=False)
        .head(20)
    )

    state_price_summary = (
        orders.groupby('customer_state', as_index=False)
        .agg(
            avg_price=('avg_item_price', 'mean'),
            revenue=('order_revenue', 'sum'),
            avg_review_score=('review_score', 'mean'),
            orders=('order_id', 'count'),
        )
        .sort_values('avg_price', ascending=False)
    )

    return {
        'summary': summary_df,
        'categories': category_summary,
        'regions': region_summary,
        'payments': payment_summary,
        'monthly': monthly_summary,
        'delivery': delivery_summary,
        'price_bands': price_band_summary,
        'freight_ratio': freight_ratio_summary,
        'sellers': seller_summary,
        'state_price': state_price_summary,
    }


def write_workbook(summaries: dict[str, pd.DataFrame]) -> None:
    with pd.ExcelWriter(OUTPUT_FILE, engine='openpyxl') as writer:
        summaries['summary'].to_excel(writer, sheet_name='Summary', index=False)
        summaries['categories'].to_excel(writer, sheet_name='Category Analysis', index=False)
        summaries['regions'].to_excel(writer, sheet_name='Regional Analysis', index=False)
        summaries['payments'].to_excel(writer, sheet_name='Payment Analysis', index=False)
        summaries['monthly'].to_excel(writer, sheet_name='Monthly Trends', index=False)
        summaries['delivery'].to_excel(writer, sheet_name='Delivery Analysis', index=False)
        summaries['price_bands'].to_excel(writer, sheet_name='Price Band Analysis', index=False)
        summaries['freight_ratio'].to_excel(writer, sheet_name='Freight Ratio Analysis', index=False)
        summaries['sellers'].to_excel(writer, sheet_name='Seller Analysis', index=False)
        summaries['state_price'].to_excel(writer, sheet_name='State Price Analysis', index=False)

    workbook = load_workbook(OUTPUT_FILE)
    dashboard = workbook.create_sheet('Dashboard')
    dashboard.sheet_view.showGridLines = False

    title = dashboard.cell(row=1, column=1, value='E-commerce Pricing Dashboard')
    title.font = Font(size=18, bold=True)
    dashboard.merge_cells(start_row=1, start_column=1, end_row=1, end_column=6)
    dashboard.row_dimensions[1].height = 30

    dashboard.cell(row=3, column=1, value='Key Metrics').font = Font(size=14, bold=True)
    metrics_ws = workbook['Summary']
    for i in range(1, len(summaries['summary']) + 1):
        metric = metrics_ws.cell(row=i + 1, column=1).value
        value = metrics_ws.cell(row=i + 1, column=2).value
        dashboard.cell(row=4 + i, column=1, value=metric).font = Font(bold=True)
        dashboard.cell(row=4 + i, column=2, value=value)

    cat_ws = workbook['Category Analysis']
    chart1 = BarChart()
    chart1.title = 'Top Categories by Revenue'
    chart1.y_axis.title = 'Revenue'
    chart1.x_axis.title = 'Category'
    categories = Reference(cat_ws, min_col=1, min_row=2, max_row=min(11, len(summaries['categories']) + 1))
    values = Reference(cat_ws, min_col=2, min_row=2, max_row=min(11, len(summaries['categories']) + 1))
    chart1.add_data(values, titles_from_data=False)
    chart1.set_categories(categories)
    chart1.shape = 4
    dashboard.add_chart(chart1, 'H3')

    reg_ws = workbook['Regional Analysis']
    chart2 = BarChart()
    chart2.title = 'Top States by Revenue'
    chart2.y_axis.title = 'Revenue'
    chart2.x_axis.title = 'State'
    categories = Reference(reg_ws, min_col=1, min_row=2, max_row=min(11, len(summaries['regions']) + 1))
    values = Reference(reg_ws, min_col=2, min_row=2, max_row=min(11, len(summaries['regions']) + 1))
    chart2.add_data(values, titles_from_data=False)
    chart2.set_categories(categories)
    chart2.shape = 4
    dashboard.add_chart(chart2, 'H20')

    price_ws = workbook['Price Band Analysis']
    chart3 = BarChart()
    chart3.title = 'Revenue by Price Band'
    chart3.y_axis.title = 'Revenue'
    chart3.x_axis.title = 'Price Band'
    categories = Reference(price_ws, min_col=1, min_row=2, max_row=len(summaries['price_bands']) + 1)
    values = Reference(price_ws, min_col=2, min_row=2, max_row=len(summaries['price_bands']) + 1)
    chart3.add_data(values, titles_from_data=False)
    chart3.set_categories(categories)
    chart3.shape = 4
    dashboard.add_chart(chart3, 'B18')

    freight_ws = workbook['Freight Ratio Analysis']
    chart4 = LineChart()
    chart4.title = 'Average Freight Ratio by Category'
    chart4.y_axis.title = 'Freight / Revenue'
    chart4.x_axis.title = 'Category'
    categories = Reference(freight_ws, min_col=1, min_row=2, max_row=min(11, len(summaries['freight_ratio']) + 1))
    values = Reference(freight_ws, min_col=2, min_row=2, max_row=min(11, len(summaries['freight_ratio']) + 1))
    chart4.add_data(values, titles_from_data=False)
    chart4.set_categories(categories)
    chart4.width = 20
    chart4.height = 10
    dashboard.add_chart(chart4, 'B34')

    workbook.save(OUTPUT_FILE)


def main() -> None:
    print('Loading raw datasets from:', DATA_DIR)
    datasets = build_clean_dataset()
    print('Datasets loaded and merged successfully.')
    summaries = build_summaries(datasets['orders'])
    print('Analysis summaries created.')
    write_workbook(summaries)
    print('Dashboard written to:', OUTPUT_FILE)


if __name__ == '__main__':
    main()
