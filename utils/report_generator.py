import os
from datetime import datetime
from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)

def generate_sales_report(transactions, enriched_transactions, output_file='output/sales_report.txt'):
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # HEADER
    report_lines = []
    report_lines.append("="*50)
    report_lines.append("SALES ANALYTICS REPORT")
    report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append(f"Records Processed: {len(transactions)}")
    report_lines.append("="*50)
    report_lines.append("")

    # OVERALL SUMMARY
    total_revenue = calculate_total_revenue(transactions)
    avg_order = total_revenue / len(transactions) if transactions else 0
    dates = sorted([t['Date'] for t in transactions])
    date_range = f"{dates[0]} to {dates[-1]}" if dates else "N/A"

    report_lines.append("OVERALL SUMMARY")
    report_lines.append("-"*50)
    report_lines.append(f"Total Revenue: ₹{total_revenue:,.2f}")
    report_lines.append(f"Total Transactions: {len(transactions)}")
    report_lines.append(f"Average Order Value: ₹{avg_order:,.2f}")
    report_lines.append(f"Date Range: {date_range}")
    report_lines.append("")

    # REGION-WISE PERFORMANCE
    region_data = region_wise_sales(transactions)
    report_lines.append("REGION-WISE PERFORMANCE")
    report_lines.append("-"*50)
    report_lines.append(f"{'Region':<10}{'Sales':>15}{'% of Total':>15}{'Transactions':>15}")
    for region, data in region_data.items():
        report_lines.append(
            f"{region:<10}₹{data['total_sales']:>14,.2f}{data['percentage']:>15.2f}%{data['transaction_count']:>15}"
        )
    report_lines.append("")

    # TOP 5 PRODUCTS
    report_lines.append("TOP 5 PRODUCTS")
    report_lines.append("-"*50)
    report_lines.append(f"{'Rank':<5}{'Product':<25}{'Quantity':>10}{'Revenue':>15}")
    top_products = top_selling_products(transactions, n=5)
    for i, (name, qty, revenue) in enumerate(top_products, 1):
        report_lines.append(f"{i:<5}{name:<25}{qty:>10}{revenue:>15,.2f}")
    report_lines.append("")

    # DAILY SALES TREND
    report_lines.append("DAILY SALES TREND")
    report_lines.append("-"*50)
    report_lines.append(f"{'Date':<12}{'Revenue':>14}{'Transactions':>15}{'Unique Customers':>18}")
    daily_data = daily_sales_trend(transactions)
    for date, d in daily_data.items():
        report_lines.append(
            f"{date:<12}₹{d['revenue']:>14,.2f}{d['transaction_count']:>15}{d['unique_customers']:>18}"
        )
    report_lines.append("")

    # PRODUCT PERFORMANCE ANALYSIS
    peak_day, peak_revenue, peak_transactions = find_peak_sales_day(transactions)
    low_products = low_performing_products(transactions, threshold=10)
    report_lines.append("PRODUCT PERFORMANCE ANALYSIS")
    report_lines.append("-"*50)
    report_lines.append(f"Best Selling Day: {peak_day} | Revenue: ₹{peak_revenue:,.2f} | Transactions: {peak_transactions}")
    if low_products:
        report_lines.append("Low Performing Products:")
        for name, qty in low_products:
            report_lines.append(f"- {name}: {qty} sold")
    else:
        report_lines.append("No low performing products.")
    report_lines.append("")

    # API ENRICHMENT SUMMARY
    enriched_count = sum(1 for t in enriched_transactions if t.get('API_Match'))
    failed_products = [t['ProductName'] for t in enriched_transactions if not t.get('API_Match')]
    success_rate = (enriched_count / len(enriched_transactions) * 100) if enriched_transactions else 0
    report_lines.append("API ENRICHMENT SUMMARY")
    report_lines.append("-"*50)
    report_lines.append(f"Total Products Enriched: {enriched_count}")
    report_lines.append(f"Success Rate: {success_rate:.2f}%")
    if failed_products:
        report_lines.append("Products Not Enriched:")
        for p in failed_products:
            report_lines.append(f"- {p}")
    else:
        report_lines.append("All products enriched successfully.")

    # SAVE REPORT
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in report_lines:
            f.write(line + "\n")

    print(f"Sales report saved to {output_file}")

