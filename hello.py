import pandas as pd
import streamlit as st

st.title("📊 Sales Dashboard (Local Data – No Database)")

# ---- Manually Inserted Data ----
data = {
    "sales_id": [1, 2, 3],
    "sale_date": ["2025-01-01", "2025-01-03", "2025-01-05"],
    "customer_name": ["John Doe", "Alice Smith", "Michael Lee"],
    "product_name": ["Laptop", "Headphones", "Smartphone"],
    "quantity": [1, 2, 1],
    "price": [1200.00, 50.00, 899.99]
}

df = pd.DataFrame(data)

# Compute total amount
df["total_amount"] = df["quantity"] * df["price"]

# ---- Product Name Filter ----
product_list = df["product_name"].unique()
selected_product = st.selectbox("Filter by Product Name", ["All"] + list(product_list))

if selected_product != "All":
    df_filtered = df[df["product_name"] == selected_product]
else:
    df_filtered = df

st.write("### Filtered Data")
st.dataframe(df_filtered)

# ---- Summary ----
total_quantity = df_filtered["quantity"].sum()
total_sales = df_filtered["total_amount"].sum()

st.write("### Summary")
st.write(f"**Total Quantity Sold:** {total_quantity}")
st.write(f"**Total Sales Amount:** ${total_sales:,.2f}")

# ---- Chart ----
st.write("### Sales Trend (Total Amount)")
st.line_chart(df_filtered[["total_amount"]])

