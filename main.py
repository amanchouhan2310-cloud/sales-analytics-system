import os
import sys

# Add utils folder to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
utils_path = os.path.join(current_dir, "utils")
if utils_path not in sys.path:
    sys.path.append(utils_path)

# Imports from utils
from file_handler import read_sales_data
from data_processor import clean_sales_data
from sales_analyzer import analyze_sales
from api_handler import fetch_all_products, create_product_mapping, enrich_sales_data, save_enriched_data
from report_generator import generate_sales_report

def main():
    # File path
    file_path = os.path.join(current_dir, "data", "sales_data.txt")

    # Step 1: Read and clean sales data
    raw_lines = read_sales_data(file_path)
    clean_data = clean_sales_data(raw_lines)

    # Step 2: Analyze sales
    analyze_sales(clean_data)

    # Step 3: API enrichment
    api_products = fetch_all_products()
    product_map = create_product_mapping(api_products)
    enriched_data = enrich_sales_data(clean_data, product_map)
    save_enriched_data(enriched_data)  # save enriched data to file

    # Step 4: Generate final report
    generate_sales_report(clean_data, enriched_data)

if __name__ == "__main__":
    main()


