import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

API_BASE = "http://localhost:8000"

st.title("E-Commerce Sales Analysis Dashboard")

# Sidebar for filters
st.sidebar.header("Filters")
website = st.sidebar.selectbox("Website", ["All", "Amazon", "Flipkart"])
date_range = st.sidebar.date_input("Date Range", [])

# Fetch data
@st.cache_data
def get_products():
    response = requests.get(f"{API_BASE}/products")
    return pd.DataFrame(response.json())

@st.cache_data
def get_sales():
    response = requests.get(f"{API_BASE}/sales")
    return pd.DataFrame(response.json())

@st.cache_data
def get_insights():
    response = requests.get(f"{API_BASE}/insights")
    return response.json()

products_df = get_products()
sales_df = get_sales()
insights = get_insights()

# Filter products
if website != "All":
    products_df = products_df[products_df["website"] == website]

# KPIs
st.header("Sales Overview KPIs")
col1, col2, col3 = st.columns(3)
col1.metric("Total Products", insights["total_products"])
col2.metric("Total Revenue", f"₹{insights['total_revenue']:.2f}")
col3.metric("Average Rating", f"{insights['average_rating']:.2f}")

# Product Performance
st.header("Product Performance")
if not products_df.empty and 'name' in products_df.columns and 'rating' in products_df.columns:
    fig = px.bar(products_df, x="name", y="rating", title="Product Ratings")
    st.plotly_chart(fig)
else:
    st.write("No product data available yet. Scrape some products first!")

# Sales Trend (placeholder)
st.header("Sales Trend")
if not sales_df.empty and 'date' in sales_df.columns and 'revenue' in sales_df.columns:
    sales_df["date"] = pd.to_datetime(sales_df["date"])
    fig2 = px.line(sales_df, x="date", y="revenue", title="Sales Over Time")
    st.plotly_chart(fig2)
else:
    st.write("No sales data available")

# Scrape new product
st.header("Scrape New Product")
url = st.text_input("Enter Product URL")
if st.button("Scrape"):
    if url:
        response = requests.post(f"{API_BASE}/scrape", json={"url": url})
        if response.status_code == 200:
            st.success("Product scraped successfully!")
            st.cache_data.clear()
        else:
            st.error("Failed to scrape product")

# Update sentiments
if st.button("Update Review Sentiments"):
    requests.post(f"{API_BASE}/update_sentiments")
    st.success("Sentiments updated!")