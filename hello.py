from sqlalchemy import create_engine
import pandas as pd
import streamlit as st

# DB connection
engine = create_engine("mysql+pymysql://root:@127.0.0.1/firstproject")

st.title("📊 Sales Dashboard")

try:
    # Read data
    df = pd.read_sql("SELECT * FROM sales;", engine)

    # Ensure total_amount is correct (recompute if needed)
    df["total_amount"] = df["quantity"] * df["price"]

    # --- Product Name Filter ---
    product_list = df["product_name"].unique()
    selected_product = st.selectbox("Filter by Product Name", ["All"] + list(product_list))

    if selected_product != "All":
        df_filtered = df[df["product_name"] == selected_product]
    else:
        df_filtered = df

    st.write("### Filtered Data")
    st.dataframe(df_filtered)

    # --- Summary Totals ---
    total_quantity = df_filtered["quantity"].sum()
    total_sales = df_filtered["total_amount"].sum()

    st.write("### Summary")
    st.write(f"**Total Quantity Sold:** {total_quantity}")
    st.write(f"**Total Sales Amount:** ${total_sales:,.2f}")

    # --- Line Chart ---
    st.write("### Sales Trend")
    st.line_chart(df_filtered[["total_amount"]])

except Exception as e:
    st.error(f"Error: {e}")
