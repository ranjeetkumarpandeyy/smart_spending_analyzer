def analyze_data(df):
    print("\n📊 E-COMMERCE ANALYSIS\n")

    # Total Revenue
    total_revenue = df["Purchase_Amount"].sum()
    print(f"💰 Total Revenue: ₹{total_revenue}")

    # Revenue by Product Category
    category_revenue = df.groupby("Product_Category")["Purchase_Amount"].sum()
    print("\n🛒 Revenue by Product Category:")
    print(category_revenue)

    # Revenue by Country
    country_revenue = df.groupby("Country")["Purchase_Amount"].sum()
    print("\n🌍 Revenue by Country:")
    print(country_revenue)

    # Payment Method Distribution
    payment_distribution = df.groupby("Payment_Method")["Purchase_Amount"].sum()
    print("\n💳 Payment Method Distribution:")
    print(payment_distribution)

    return {
        "category_revenue": category_revenue,
        "country_revenue": country_revenue,
        "payment_distribution": payment_distribution,
    }