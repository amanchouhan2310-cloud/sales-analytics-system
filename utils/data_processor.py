# -------------------------
# DATA PROCESSOR
# -------------------------

def clean_sales_data(raw_lines):
    """
    Cleans and parses raw sales data into list of dictionaries.
    Returns only valid transactions.
    """
    transactions = []

    for line in raw_lines:
        parts = line.strip().split('|')
        if len(parts) != 8:
            continue  # Skip invalid rows

        tid, date, pid, pname, qty, price, cid, region = parts

        try:
            pname = pname.replace(',', '')
            qty = int(qty.replace(',', ''))
            price = float(price.replace(',', ''))
        except ValueError:
            continue  # Skip rows with invalid numbers

        # Validate IDs
        if not (tid.startswith('T') and pid.startswith('P') and cid.startswith('C')):
            continue

        if qty <= 0 or price <= 0:
            continue

        transaction = {
            'TransactionID': tid,
            'Date': date,
            'ProductID': pid,
            'ProductName': pname,
            'Quantity': qty,
            'UnitPrice': price,
            'CustomerID': cid,
            'Region': region
        }

        transactions.append(transaction)

    return transactions


# -------------------------
# TRANSACTION ANALYSIS
# -------------------------
def calculate_total_revenue(transactions):
    return sum(t['Quantity'] * t['UnitPrice'] for t in transactions)


def region_wise_sales(transactions):
    region_data = {}
    total_revenue = calculate_total_revenue(transactions)

    for t in transactions:
        region = t['Region']
        revenue = t['Quantity'] * t['UnitPrice']

        if region not in region_data:
            region_data[region] = {'total_sales': 0, 'transaction_count': 0}

        region_data[region]['total_sales'] += revenue
        region_data[region]['transaction_count'] += 1

    for region in region_data:
        region_data[region]['percentage'] = round(
            (region_data[region]['total_sales'] / total_revenue) * 100, 2
        )

    return dict(sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True))


def top_selling_products(transactions, n=5):
    product_data = {}
    for t in transactions:
        name = t['ProductName']
        revenue = t['Quantity'] * t['UnitPrice']

        if name not in product_data:
            product_data[name] = {'quantity': 0, 'revenue': 0}

        product_data[name]['quantity'] += t['Quantity']
        product_data[name]['revenue'] += revenue

    sorted_products = sorted(product_data.items(), key=lambda x: x[1]['quantity'], reverse=True)

    return [(name, data['quantity'], data['revenue']) for name, data in sorted_products[:n]]


# -------------------------
# CUSTOMER ANALYSIS
# -------------------------
def customer_analysis(transactions):
    customer_data = {}
    for t in transactions:
        cid = t['CustomerID']
        if cid not in customer_data:
            customer_data[cid] = {'total_spent': 0, 'purchase_count': 0, 'products_bought': set()}

        customer_data[cid]['total_spent'] += t['Quantity'] * t['UnitPrice']
        customer_data[cid]['purchase_count'] += 1
        customer_data[cid]['products_bought'].add(t['ProductName'])

    # Convert sets to lists and calculate average order value
    for cid in customer_data:
        data = customer_data[cid]
        data['avg_order_value'] = round(data['total_spent'] / data['purchase_count'], 2)
        data['products_bought'] = sorted(list(data['products_bought']))

    return dict(sorted(customer_data.items(), key=lambda x: x[1]['total_spent'], reverse=True))


# -------------------------
# DATE-BASED ANALYSIS
# -------------------------
def daily_sales_trend(transactions):
    daily_data = {}
    for t in transactions:
        date = t['Date']
        if date not in daily_data:
            daily_data[date] = {'revenue': 0, 'transaction_count': 0, 'unique_customers': set()}

        daily_data[date]['revenue'] += t['Quantity'] * t['UnitPrice']
        daily_data[date]['transaction_count'] += 1
        daily_data[date]['unique_customers'].add(t['CustomerID'])

    # Convert sets to counts
    for date in daily_data:
        daily_data[date]['unique_customers'] = len(daily_data[date]['unique_customers'])

    return dict(sorted(daily_data.items()))


def find_peak_sales_day(transactions):
    daily_data = daily_sales_trend(transactions)
    peak_date, peak_revenue, peak_transactions = None, 0, 0

    for date, d in daily_data.items():
        if d['revenue'] > peak_revenue:
            peak_date = date
            peak_revenue = d['revenue']
            peak_transactions = d['transaction_count']

    return peak_date, peak_revenue, peak_transactions


# -------------------------
# LOW-PERFORMING PRODUCTS
# -------------------------
def low_performing_products(transactions, threshold=10):
    product_sales = {}
    for t in transactions:
        name = t['ProductName']
        product_sales[name] = product_sales.get(name, 0) + t['Quantity']

    low_products = [(name, qty) for name, qty in product_sales.items() if qty < threshold]
    low_products.sort(key=lambda x: x[1])
    return low_products
