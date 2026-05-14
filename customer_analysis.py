import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# ======================================================
# LOAD DATASETS
# ======================================================

try:
    sales_df = pd.read_csv("data/Sales_data.csv")
    customer_df = pd.read_csv("data/customer_churn.csv")

    print("Datasets Loaded Successfully!\n")

except FileNotFoundError:
    print("Dataset files not found!")
    exit()

# ======================================================
# DISPLAY DATASET INFORMATION
# ======================================================

print("Sales Dataset:\n")
print(sales_df.head())

print("\nCustomer Dataset:\n")
print(customer_df.head())

print("\nMissing Values in Sales Dataset:\n")
print(sales_df.isnull().sum())

print("\nMissing Values in Customer Dataset:\n")
print(customer_df.isnull().sum())

# ======================================================
# DATA CLEANING
# ======================================================

sales_df.dropna(inplace=True)
customer_df.dropna(inplace=True)

# ======================================================
# DATE CONVERSION
# ======================================================

sales_df['Date'] = pd.to_datetime(sales_df['Date'])

sales_df['Month'] = sales_df['Date'].dt.month_name()

# ======================================================
# AGGREGATION 1 - TOTAL REVENUE
# ======================================================

total_revenue = sales_df['Total_Sales'].sum()

print("\nTotal Revenue:", total_revenue)

# ======================================================
# AGGREGATION 2 - AVERAGE ORDER VALUE
# ======================================================

average_order_value = sales_df['Total_Sales'].mean()

print("Average Order Value:", round(average_order_value, 2))

# ======================================================
# AGGREGATION 3 - REGION-WISE SALES
# ======================================================

region_sales = sales_df.groupby('Region')['Total_Sales'].sum()

print("\nRegion-wise Sales:\n")
print(region_sales)

# ======================================================
# TOP CUSTOMERS ANALYSIS
# ======================================================

top_customers = sales_df.groupby('Customer_ID')['Total_Sales'].sum()

top_customers = top_customers.sort_values(ascending=False).head(10)

print("\nTop Customers:\n")
print(top_customers)

# ======================================================
# BEST SELLING PRODUCTS
# ======================================================

best_products = sales_df.groupby('Product')['Total_Sales'].sum()

print("\nBest Selling Products:\n")
print(best_products)

# ======================================================
# MONTHLY SALES TREND
# ======================================================

monthly_sales = sales_df.groupby('Month')['Total_Sales'].sum()

# ======================================================
# DATA MERGING / JOINING
# ======================================================

merged_data = pd.merge(
    sales_df,
    customer_df,
    left_on='Customer_ID',
    right_on='CustomerID',
    how='inner'
)

print("\nMerged Dataset:\n")
print(merged_data.head())

# ======================================================
# PIVOT TABLE
# ======================================================

pivot_table = pd.pivot_table(
    sales_df,
    values='Total_Sales',
    index='Region',
    columns='Product',
    aggfunc='sum'
)

print("\nPivot Table:\n")
print(pivot_table)

# ======================================================
# CREATE VISUALIZATION FOLDER
# ======================================================

os.makedirs("visualizations", exist_ok=True)

# ======================================================
# CHART 1 - BAR CHART
# ======================================================

fig1 = plt.figure(figsize=(10,5))
fig1.canvas.manager.set_window_title("Top Customers Bar Chart")

top_customers.plot(kind='bar')

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("visualizations/top_customers_bar_chart.png")

# ======================================================
# CHART 2 - PIE CHART
# ======================================================

fig2 = plt.figure(figsize=(7,7))
fig2.canvas.manager.set_window_title("Regional Sales Pie Chart")

region_sales.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Regional Sales Distribution")

plt.ylabel("")

plt.tight_layout()

plt.savefig("visualizations/regional_sales_pie_chart.png")

# ======================================================
# CHART 3 - DONUT CHART
# ======================================================

fig3 = plt.figure(figsize=(7,7))
fig3.canvas.manager.set_window_title("Customer Distribution Donut Chart")

plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct='%1.1f%%'
)

# Create donut hole
centre_circle = plt.Circle((0,0), 0.70, fc='white')

fig = plt.gcf()

fig.gca().add_artist(centre_circle)

plt.title("Customer Distribution Donut Chart")

plt.tight_layout()

plt.savefig("visualizations/customer_distribution_donut_chart.png")

# ======================================================
# CHART 4 - LINE CHART
# ======================================================

fig4 = plt.figure(figsize=(10,5))
fig4.canvas.manager.set_window_title("Monthly Sales Trend")

monthly_sales.plot(
    kind='line',
    marker='o'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("visualizations/monthly_sales_line_chart.png")

# ======================================================
# CHART 5 - REVENUE DASHBOARD
# ======================================================

fig5 = plt.figure(figsize=(8,5))
fig5.canvas.manager.set_window_title("Revenue Dashboard")

best_products.plot(kind='bar')

plt.title("Revenue Dashboard - Product Performance")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("visualizations/revenue_dashboard.png")

# ======================================================
# SHOW ALL CHARTS TOGETHER
# ======================================================

plt.show()

# ======================================================
# FINAL INSIGHTS
# ======================================================

print("\n================ INSIGHTS ================")

print("\n1. Total Revenue Generated:")
print(total_revenue)

print("\n2. Average Order Value:")
print(round(average_order_value, 2))

print("\n3. Top Customer:")
print(top_customers.idxmax())

print("\n4. Region with Highest Sales:")
print(region_sales.idxmax())

print("\n5. Best Selling Product:")
print(best_products.idxmax())

print("\nAnalysis Completed Successfully!")