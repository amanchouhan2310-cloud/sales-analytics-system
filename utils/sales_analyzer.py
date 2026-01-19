def analyze_sales(transactions):
    total_revenue = 0
    revenue_by_region = {}

    for record in transactions:
        revenue = record["Quantity"] * record["UnitPrice"]
        total_revenue += revenue

        region = record["Region"].strip()  # remove whitespace

        if not region:  # skip empty regions
            continue

        if region in revenue_by_region:
            revenue_by_region[region] += revenue
        else:
            revenue_by_region[region] = revenue

    print("===== SALES ANALYSIS =====")
    print(f"Total Revenue: {total_revenue}")
    print("Revenue by Region:")

    for region, revenue in revenue_by_region.items():
        print(f"{region}: {revenue}")
