import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CHARTS_DIR = os.path.join(BASE_DIR, "output", "charts")
REPORT_DIR = os.path.join(BASE_DIR, "output", "report")

os.makedirs(CHARTS_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Load Dataset
df = pd.read_csv(r"c:\Users\ADMIN\Downloads\Amazon Sale Report (1).csv")

# First 5 Rows
print(df.head())

# ==========================================
# DATA UNDERSTANDING
# ==========================================

print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== COLUMN NAMES ==========")
print(df.columns)

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== SUMMARY STATISTICS ==========")
print(df.describe())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())
# ==========================================
# DATA UNDERSTANDING
# ==========================================

# Dataset Shape
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# Column Names
print("\n========== COLUMN NAMES ==========")
print(df.columns)

# Dataset Information
print("\n========== DATASET INFORMATION ==========")
df.info()

# Summary Statistics
print("\n========== SUMMARY STATISTICS ==========")
print(df.describe())

# Missing Values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Duplicate Records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())
# ==========================================
# DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Remove duplicate records
print("\nRemoving Duplicate Records...")
print("Shape Before:", df.shape)

df = df.drop_duplicates()

print("Shape After :", df.shape)

# Remove unnecessary columns
df.drop(columns=["New", "PendingS"], inplace=True)

print("\nRemoved Columns: New, PendingS")

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%m-%d-%y",
    errors="coerce"
)

print("Date column converted successfully.")

# Fill missing Amount values
df["Amount"] = df["Amount"].fillna(0)

# Fill missing Currency values
df["currency"] = df["currency"].fillna("INR")

# Fill missing shipping details
df["ship-city"] = df["ship-city"].fillna("Unknown")
df["ship-state"] = df["ship-state"].fillna("Unknown")
df["ship-country"] = df["ship-country"].fillna("Unknown")

# Fill missing postal codes
df["ship-postal-code"] = df["ship-postal-code"].fillna(0)
df["ship-postal-code"] = df["ship-postal-code"].astype(int)

# Fill missing fulfilled-by values
df["fulfilled-by"] = df["fulfilled-by"].fillna("Merchant")

# Check missing values after cleaning
print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())

# Display dataset information after cleaning
print("\n========== CLEANED DATASET INFORMATION ==========")
df.info()

# Save cleaned dataset
df.to_csv("output/cleaned_amazon_sales.csv", index=False)

print("\n✅ Cleaned dataset saved successfully.")
print("\n========================================")
print("        SALES OVERVIEW ANALYSIS")
print("========================================")

# Total Revenue
total_revenue = df["Amount"].sum()
print(f"\nTotal Revenue : ₹{total_revenue:,.2f}")

# Total Orders
total_orders = df["Order ID"].nunique()
print(f"Total Orders : {total_orders}")

# Total Quantity Sold
total_quantity = df["Qty"].sum()
print(f"Total Quantity Sold : {total_quantity}")

# Average Order Value
average_order_value = df["Amount"].mean()
print(f"Average Order Value : ₹{average_order_value:.2f}")

# Highest Order Value
highest_order = df["Amount"].max()
print(f"Highest Order Value : ₹{highest_order:.2f}")

# Lowest Order Value
lowest_order = df["Amount"].min()
print(f"Lowest Order Value : ₹{lowest_order:.2f}")

# Monthly Sales
df["Month"] = df["Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Amount"].sum()

print("\n========== MONTHLY SALES ==========")
print(monthly_sales.sort_values(ascending=False))
plt.figure(figsize=(10,5))
monthly_sales.plot(kind="bar")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "monthly_sales.png"))
plt.close()
# ==========================================
# PRODUCT ANALYSIS
# ==========================================

print("\n========================================")
print("        PRODUCT ANALYSIS")
print("========================================")

# Orders by Category
category_orders = df["Category"].value_counts()

print("\nOrders by Category")
print(category_orders)

# Quantity Sold by Category
category_quantity = df.groupby("Category")["Qty"].sum().sort_values(ascending=False)

print("\nQuantity Sold by Category")
print(category_quantity)

# Revenue by Category
category_revenue = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

print("\nRevenue by Category")
print(category_revenue)

# Most Popular Sizes
print("\nMost Popular Sizes")
print(df["Size"].value_counts())

# Top 10 Products by Revenue
top_products = (
    df.groupby("Category")["Amount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop Product Categories by Revenue")
print(top_products)
# Revenue by Category
plt.figure(figsize=(10,6))
category_revenue.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "category_revenue.png"))
plt.close()

# Quantity by Category
plt.figure(figsize=(10,6))
category_quantity.plot(kind="bar")
plt.title("Quantity Sold by Category")
plt.xlabel("Category")
plt.ylabel("Quantity")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "category_quantity.png"))
plt.close()

# Product Sizes
plt.figure(figsize=(8,5))
df["Size"].value_counts().plot(kind="bar")
plt.title("Product Size Distribution")
plt.xlabel("Size")
plt.ylabel("Orders")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "product_sizes.png"))
plt.close()
# ==========================================
# FULFILLMENT ANALYSIS
# ==========================================

print("\n========================================")
print("       FULFILLMENT ANALYSIS")
print("========================================")

# Fulfillment Methods
fulfillment = df["Fulfilment"].value_counts()

print("\nOrders by Fulfillment Method")
print(fulfillment)

# Revenue by Fulfillment Method
fulfillment_revenue = (
    df.groupby("Fulfilment")["Amount"]
      .sum()
      .sort_values(ascending=False)
)

print("\nRevenue by Fulfillment Method")
print(fulfillment_revenue)

# Courier Status
print("\nCourier Status")
courier = df["Courier Status"].value_counts()
print(courier)

# Order Status
print("\nOrder Status")
status = df["Status"].value_counts()
print(status)
# Fulfillment Chart
plt.figure(figsize=(8,5))
fulfillment.plot(kind="bar")

plt.title("Orders by Fulfillment Method")
plt.xlabel("Fulfillment")
plt.ylabel("Orders")

plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "fulfillment.png"))
plt.close()

# Courier Status Chart
plt.figure(figsize=(10,6))
courier.plot(kind="bar")

plt.title("Courier Status Distribution")
plt.xlabel("Courier Status")
plt.ylabel("Orders")

plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "courier_status.png"))
plt.close()

# Order Status Chart
plt.figure(figsize=(10,6))
status.plot(kind="bar")

plt.title("Order Status Distribution")
plt.xlabel("Status")
plt.ylabel("Orders")

plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "order_status.png"))
plt.close()
# ==========================================
# CUSTOMER SEGMENTATION
# ==========================================

print("\n========================================")
print("      CUSTOMER SEGMENTATION")
print("========================================")

# Customer Type
customer_type = df["B2B"].value_counts()

print("\nCustomer Type")
print(customer_type)

# Top 10 Cities
top_cities = df["ship-city"].value_counts().head(10)

print("\nTop 10 Cities")
print(top_cities)

# Top 10 States
top_states = df["ship-state"].value_counts().head(10)

print("\nTop 10 States")
print(top_states)

# Customer Type Chart
plt.figure(figsize=(6,5))
customer_type.plot(kind="bar")
plt.title("Customer Type (B2B vs B2C)")
plt.xlabel("Customer Type")
plt.ylabel("Orders")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "customer_type.png"))
plt.close()

# Top Cities Chart
plt.figure(figsize=(10,6))
top_cities.plot(kind="bar")
plt.title("Top 10 Cities by Orders")
plt.xlabel("City")
plt.ylabel("Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "top_cities.png"))
plt.close()

# Top States Chart
plt.figure(figsize=(10,6))
top_states.plot(kind="bar")
plt.title("Top 10 States by Orders")
plt.xlabel("State")
plt.ylabel("Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "top_states.png"))
plt.close()


# ==========================================
# GEOGRAPHICAL ANALYSIS
# ==========================================

print("\n========================================")
print("      GEOGRAPHICAL ANALYSIS")
print("========================================")

# Revenue by State
state_revenue = (
    df.groupby("ship-state")["Amount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 States by Revenue")
print(state_revenue)

# Revenue by City
city_revenue = (
    df.groupby("ship-city")["Amount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Cities by Revenue")
print(city_revenue)

# State Revenue Chart
plt.figure(figsize=(10,6))
state_revenue.plot(kind="bar")
plt.title("Top 10 States by Revenue")
plt.xlabel("State")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "state_revenue.png"))
plt.close()

# City Revenue Chart
plt.figure(figsize=(10,6))
city_revenue.plot(kind="bar")
plt.title("Top 10 Cities by Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "city_revenue.png"))
plt.close()


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

print("\n========================================")
print("       BUSINESS INSIGHTS")
print("========================================")

print(f"Total Revenue               : ₹{total_revenue:,.2f}")
print(f"Total Orders                : {total_orders}")
print(f"Total Quantity Sold         : {total_quantity}")

print(f"\nHighest Revenue Category    : {category_revenue.idxmax()}")
print(f"Highest Revenue Month       : {monthly_sales.idxmax()}")
print(f"Most Popular Size           : {df['Size'].value_counts().idxmax()}")
print(f"Best Fulfillment Method     : {fulfillment.idxmax()}")
print(f"Top Revenue State           : {state_revenue.idxmax()}")
print(f"Top Revenue City            : {city_revenue.idxmax()}")


# ==========================================
# RECOMMENDATIONS
# ==========================================

print("\n========================================")
print("        RECOMMENDATIONS")
print("========================================")

recommendations = [
    "1. Increase inventory for the highest-selling product category.",
    "2. Focus marketing campaigns in the top-performing states.",
    "3. Improve fulfillment efficiency to reduce cancelled orders.",
    "4. Promote slow-selling product categories using discounts.",
    "5. Maintain sufficient stock for the most popular clothing sizes.",
    "6. Analyze zero-value orders and reduce operational issues.",
    "7. Improve delivery performance in low-performing regions.",
    "8. Continue investing in the best-performing fulfillment method."
]

for recommendation in recommendations:
    print(recommendation)

print("\n========================================")
print(" AMAZON SALES DATA ANALYSIS COMPLETED ")
print("========================================")