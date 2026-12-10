"""Interactive Streamlit dashboard for loaded NepalMart sales data."""
import sqlite3
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from src.config import DATABASE_PATH  # noqa: E402

st.set_page_config(page_title="NepalMart Sales Dashboard", page_icon="🛍️", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load the pipeline output; cache it for responsive filter changes."""
    if not DATABASE_PATH.exists():
        return pd.DataFrame()
    with sqlite3.connect(DATABASE_PATH) as connection:
        data = pd.read_sql_query("SELECT * FROM sales", connection)
    data["order_date"] = pd.to_datetime(data["order_date"])
    return data


def money(value: float) -> str:
    return f"Rs. {value:,.2f}"


st.title("NepalMart Sales Dashboard")
st.caption("A fictional Nepal e-commerce sales portfolio project")
data = load_data()
if data.empty:
    st.warning("No sales data found. Run `python main.py` from the project root first.")
    st.stop()

st.sidebar.header("Filters")
def choose(label: str, options: list[str]) -> list[str]:
    return st.sidebar.multiselect(label, options=sorted(options), default=sorted(options))

cities = choose("City", data["city"].dropna().unique().tolist())
categories = choose("Category", data["category"].dropna().unique().tolist())
payments = choose("Payment method", data["payment_method"].dropna().unique().tolist())
filtered = data[data["city"].isin(cities) & data["category"].isin(categories) & data["payment_method"].isin(payments)].copy()

revenue = filtered["total_sales"].sum()
orders = len(filtered)
units = filtered["quantity"].sum()
average = revenue / orders if orders else 0
for column, (label, value) in zip(st.columns(4), [("Total Revenue", money(revenue)), ("Total Orders", f"{orders:,}"), ("Average Order Value", money(average)), ("Total Units Sold", f"{units:,.0f}")]):
    column.metric(label, value)

def revenue_chart(group: str, title: str, chart_type: str = "bar"):
    chart_data = filtered.groupby(group, as_index=False)["total_sales"].sum().sort_values("total_sales", ascending=False)
    if chart_type == "pie":
        return px.pie(chart_data, names=group, values="total_sales", title=title, hole=0.4)
    return px.bar(chart_data, x=group, y="total_sales", title=title, text_auto=".2s")

left, right = st.columns(2)
left.plotly_chart(revenue_chart("category", "Revenue by Category"), use_container_width=True)
right.plotly_chart(revenue_chart("city", "Revenue by City"), use_container_width=True)
left, right = st.columns(2)
top_products = filtered.groupby("product_name", as_index=False)["total_sales"].sum().nlargest(5, "total_sales")
left.plotly_chart(px.bar(top_products, x="total_sales", y="product_name", orientation="h", title="Top 5 Products by Revenue"), use_container_width=True)
right.plotly_chart(revenue_chart("payment_method", "Payment Method Revenue", "pie"), use_container_width=True)

monthly = filtered.assign(month=filtered["order_date"].dt.to_period("M").astype(str)).groupby("month", as_index=False)["total_sales"].sum()
st.plotly_chart(px.line(monthly, x="month", y="total_sales", markers=True, title="Monthly Sales"), use_container_width=True)
st.subheader("Sales Data")
st.dataframe(filtered.sort_values("order_date", ascending=False), use_container_width=True, hide_index=True)
