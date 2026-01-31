import pandas as pd


def clean_data(file_path=None):
    # If custom path is given, use it
    if file_path:
        df = pd.read_csv(file_path)
    else:
        df = pd.read_csv(r"E:\appi documents\archive\ecommerce_transactions.csv")

    # Preview data
    print("🔍 Dataset Preview:")
    print(df.head())

    # Convert Date column if exists
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Month"] = df["Date"].dt.month_name()

    # Handle missing values
    df.fillna(method="ffill", inplace=True)

    print("✅ Data loaded & cleaned successfully")
    return df