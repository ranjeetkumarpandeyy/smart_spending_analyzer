import matplotlib.pyplot as plt
import seaborn as sns
import os


def create_charts(df):
    os.makedirs("outputs/charts", exist_ok=True)

    # Revenue by Product Category
    plt.figure()
    sns.barplot(
        x=df["Product_Category"],
        y=df["Purchase_Amount"],
        estimator=sum
    )
    plt.title("Revenue by Product Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/charts/category_revenue.png")
    plt.close()

    # Monthly Revenue Trend
    monthly_revenue = df.groupby("Month")["Purchase_Amount"].sum()

    plt.figure()
    monthly_revenue.plot(kind="line", marker="o")
    plt.title("Monthly Revenue Trend")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/charts/monthly_revenue.png")
    plt.close()

    # Payment Method Pie Chart
    payment = df.groupby("Payment_Method")["Purchase_Amount"].sum()

    plt.figure()
    payment.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Payment Method Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("outputs/charts/payment_distribution.png")
    plt.close()

    print("📈 Charts saved successfully in outputs/charts/")