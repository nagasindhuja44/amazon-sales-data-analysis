# Amazon Sales Data Analysis Report

## 📌 Project Overview

This project performs a comprehensive analysis of Amazon sales transaction data using Python. The objective is to discover meaningful business insights by analyzing sales trends, customer behavior, product performance, fulfillment methods, and geographical distribution.

The analysis helps businesses make data-driven decisions to improve sales, inventory management, and customer satisfaction.

---

## 🎯 Problem Statement

Analyze Amazon Sales Report and provide actionable insights for business decision-making.

---

## 🎯 Objectives

- Analyze overall sales trends.
- Identify top-performing product categories.
- Analyze product sizes and quantities sold.
- Evaluate fulfillment methods.
- Segment customers based on purchase behavior.
- Perform geographical sales analysis.
- Generate business insights and recommendations.

---

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Visual Studio Code

---

## 📂 Project Structure

```
ATASK/
│
├── analysis.py
├── README.md
├── requirements.txt
│
├── data/
│
├── output/
│   ├── cleaned_amazon_sales.csv
│   ├── charts/
│   │   ├── monthly_sales.png
│   │   ├── category_revenue.png
│   │   ├── category_quantity.png
│   │   ├── product_sizes.png
│   │   ├── fulfillment.png
│   │   ├── courier_status.png
│   │   ├── order_status.png
│   │   ├── customer_type.png
│   │   ├── top_cities.png
│   │   ├── top_states.png
│   │   ├── state_revenue.png
│   │   └── city_revenue.png
│   │
│   └── report/
```

---

## 📊 Dataset Information

The dataset contains Amazon sales transaction details, including:

- Order ID
- Order Date
- Order Status
- Fulfillment Method
- Sales Channel
- Product Category
- Product Size
- Quantity
- Sales Amount
- Customer Type (B2B/B2C)
- Shipping City
- Shipping State
- Shipping Country

---

## 🧹 Data Cleaning

The following preprocessing steps were performed:

- Removed duplicate records.
- Removed unnecessary columns (`New`, `PendingS`).
- Converted the Date column into datetime format.
- Filled missing values in Amount, Currency, Shipping details, and Fulfillment columns.
- Converted Postal Code into integer format.
- Saved the cleaned dataset.

---

## 📈 Analysis Performed

### 1. Sales Overview

- Total Revenue
- Total Orders
- Total Quantity Sold
- Average Order Value
- Highest and Lowest Order Value
- Monthly Sales Trend

---

### 2. Product Analysis

- Orders by Category
- Revenue by Category
- Quantity Sold by Category
- Product Size Distribution
- Top Product Categories

---

### 3. Fulfillment Analysis

- Orders by Fulfillment Method
- Revenue by Fulfillment Method
- Courier Status Analysis
- Order Status Analysis

---

### 4. Customer Segmentation

- B2B vs B2C Customers
- Top 10 Cities by Orders
- Top 10 States by Orders

---

### 5. Geographical Analysis

- Top 10 States by Revenue
- Top 10 Cities by Revenue

---

### 6. Business Insights

- Highest Revenue Category
- Highest Revenue Month
- Most Popular Product Size
- Best Fulfillment Method
- Top Revenue State
- Top Revenue City

---

## 📉 Visualizations Generated

The project automatically generates the following charts:

- Monthly Sales
- Revenue by Category
- Quantity by Category
- Product Size Distribution
- Orders by Fulfillment Method
- Courier Status Distribution
- Order Status Distribution
- Customer Type (B2B vs B2C)
- Top 10 Cities by Orders
- Top 10 States by Orders
- Top 10 States by Revenue
- Top 10 Cities by Revenue

All charts are stored inside:

```
output/charts/
```

---

## 💡 Business Recommendations

- Increase inventory for high-selling product categories.
- Maintain sufficient stock for popular product sizes.
- Improve fulfillment efficiency to reduce order cancellations.
- Focus marketing campaigns in top-performing states and cities.
- Promote low-selling product categories using discounts and offers.
- Analyze zero-value orders to identify operational issues.
- Improve delivery performance in low-performing regions.

---

## ▶️ How to Run the Project

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Open the Project in Visual Studio Code

Open the **ATASK** folder in VS Code.

### Step 3: Update Dataset Path

Update the dataset path inside `analysis.py` if necessary.

### Step 4: Run the Project

```bash
python analysis.py
```

---

## 📁 Output

The project generates:

- Cleaned dataset (`cleaned_amazon_sales.csv`)
- 12 visualization charts
- Sales insights
- Product analysis
- Customer segmentation
- Geographical analysis
- Business recommendations

---

## 🚀 Future Enhancements

- Interactive dashboards using Power BI or Tableau.
- Predict future sales using Machine Learning.
- Build an automated reporting dashboard.
- Add customer lifetime value analysis.
- Perform sales forecasting.

---

## 👩‍💻 Author

**A. Naga Sindhuja**

**B.Tech – Computer Science Engineering**

**Data Analyst Internship Project**

---

## ⭐ Conclusion

This project demonstrates the complete data analysis workflow, including data cleaning, exploratory data analysis (EDA), visualization, and business insight generation. The findings can help businesses optimize sales strategies, improve inventory management, enhance fulfillment processes, and make informed, data-driven decisions.A