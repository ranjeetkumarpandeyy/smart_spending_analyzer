import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

# ---------- DARK THEME STYLE ----------
st.markdown("""
<style>
    .stApp { background-color: #0f172a; color: white; }
    div[data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ---------- LOAD DATA ----------
df = pd.read_csv("data/ecommerce_transactions.csv")
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])
df["Year"] = df["Transaction_Date"].dt.year
df["Month"] = df["Transaction_Date"].dt.month_name()
df["Month_Num"] = df["Transaction_Date"].dt.month

# ---------- SIDEBAR FILTERS ----------
st.sidebar.header("📅 Dashboard Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect("Select Year(s)", years, default=years)
df = df[df["Year"].isin(selected_years)]

months = ["All"] + list(df.sort_values("Month_Num")["Month"].unique())
selected_month = st.sidebar.selectbox("Select Month", months)

if selected_month != "All":
    df = df[df["Month"] == selected_month]

use_custom = st.sidebar.checkbox("Use Custom Date Range")

if use_custom:
    min_date = df["Transaction_Date"].min()
    max_date = df["Transaction_Date"].max()

    start_date, end_date = st.sidebar.date_input(
        "Select Date Range",
        [min_date, max_date],
        min_value=min_date,
        max_value=max_date
    )

    df = df[(df["Transaction_Date"] >= pd.to_datetime(start_date)) &
            (df["Transaction_Date"] <= pd.to_datetime(end_date))]

# ---------- KPIs ----------
total_revenue = df["Purchase_Amount"].sum()
total_orders = len(df)
total_customers = df["User_Name"].nunique()
aov = total_revenue / total_orders if total_orders > 0 else 0

st.title("📊 E-commerce Sales Dashboard")

k1, k2, k3, k4 = st.columns(4)
k1.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
k2.metric("🛒 Orders", f"{total_orders:,}")
k3.metric("👤 Customers", f"{total_customers:,}")
k4.metric("📦 Avg Order Value", f"${aov:,.2f}")

st.markdown("---")

# ---------- ROW 1 ----------
c1, c2, c3 = st.columns([1.2, 1.2, 1])

with c1:
    st.subheader("Revenue by Category")
    cat_rev = df.groupby("Product_Category")["Purchase_Amount"].sum().reset_index()
    fig_cat = px.bar(cat_rev, x="Product_Category", y="Purchase_Amount")
    st.plotly_chart(fig_cat, use_container_width=True)

with c2:
    st.subheader("Monthly Revenue Trend")
    mon_rev = df.groupby("Month_Num")["Purchase_Amount"].sum().reset_index()
    mon_rev["Month"] = pd.to_datetime(mon_rev["Month_Num"], format='%m').dt.strftime('%b')
    fig_mon = px.line(mon_rev.sort_values("Month_Num"), x="Month", y="Purchase_Amount", markers=True)
    st.plotly_chart(fig_mon, use_container_width=True)

with c3:
    st.subheader("Payment Distribution")
    pay_rev = df.groupby("Payment_Method")["Purchase_Amount"].sum().reset_index()
    fig_pay = px.pie(pay_rev, names="Payment_Method", values="Purchase_Amount")
    st.plotly_chart(fig_pay, use_container_width=True)

# ---------- ROW 2 ----------
c4, c5 = st.columns([1, 1.5])

with c4:
    st.subheader("Country-wise Revenue")
    country_rev = df.groupby("Country")["Purchase_Amount"].sum().reset_index().sort_values(by="Purchase_Amount", ascending=False)
    st.dataframe(country_rev, height=300)

with c5:
    st.subheader("Top Categories by Revenue")
    top_cat = cat_rev.sort_values(by="Purchase_Amount", ascending=True)
    fig_top = px.bar(top_cat, x="Purchase_Amount", y="Product_Category", orientation="h")
    st.plotly_chart(fig_top, use_container_width=True)