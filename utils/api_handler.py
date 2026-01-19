import requests
import os

# -----------------------------
# Task 3.1a: Fetch All Products from DummyJSON API
# -----------------------------
def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    """
    try:
        response = requests.get('https://dummyjson.com/products?limit=100')
        response.raise_for_status()
        data = response.json()
        return data.get('products', [])
    except requests.RequestException as e:
        print(f"Error fetching products from API: {e}")
        return []


# -----------------------------
# Task 3.1b: Create Product Mapping
# -----------------------------
def create_product_mapping(api_products):
    """
    Creates a mapping of product IDs to product info
    Returns: dict {id: {'title', 'category', 'brand', 'rating'}}
    """
    mapping = {}
    for p in api_products:
        mapping[p['id']] = {
            'title': p.get('title', ''),
            'category': p.get('category', None),
            'brand': p.get('brand', None),
            'rating': p.get('rating', None)
        }
    return mapping


# -----------------------------
# Task 3.2: Enrich Sales Data with API info
# -----------------------------
def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information
    Returns: list of enriched transaction dictionaries
    """
    enriched = []
    for t in transactions:
        # Extract numeric ID from ProductID (P101 -> 101)
        try:
            pid_num = int(t['ProductID'].lstrip('P'))
        except ValueError:
            pid_num = None

        api_info = product_mapping.get(pid_num, None)
        if api_info:
            t['API_Category'] = api_info.get('category')
            t['API_Brand'] = api_info.get('brand')
            t['API_Rating'] = api_info.get('rating')
            t['API_Match'] = True
        else:
            t['API_Category'] = None
            t['API_Brand'] = None
            t['API_Rating'] = None
            t['API_Match'] = False

        enriched.append(t)
    return enriched


# -----------------------------
# Task 3.2: Save Enriched Data to File
# -----------------------------
def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched transactions to a pipe-delimited file
    """
    if not enriched_transactions:
        print("No enriched data to save.")
        return

    # Create header
    headers = list(enriched_transactions[0].keys())
    try:
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('|'.join(headers) + '\n')
            for t in enriched_transactions:
                line = '|'.join(str(t.get(h, '')) for h in headers)
                f.write(line + '\n')
        print(f"Enriched sales data saved to {filename}")
    except Exception as e:
        print(f"Error saving enriched data: {e}")

