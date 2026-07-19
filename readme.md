# 📊 Retail Sales Analytics using Python

A complete end-to-end Data Analytics project built using **Python, Pandas, NumPy, and Matplotlib**. This project focuses on cleaning, analyzing, and visualizing retail sales data to extract meaningful business insights.

---

## 📌 Project Overview

This project performs:

- Data Loading
- Data Cleaning
- Feature Engineering
- Exploratory Data Analysis (EDA)
- KPI Calculation
- Data Visualization

The goal is to understand sales performance, profit trends, customer purchasing patterns, and identify business opportunities through data analysis.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

---

## 📂 Dataset

Dataset: **SuperStoreOrders.csv**

The dataset contains information such as:

- Order ID
- Order Date
- Ship Date
- Customer Details
- Category
- Sub Category
- Region
- Sales
- Profit
- Shipping Cost

---

## 📊 Data Cleaning

Performed the following preprocessing steps:

- Removed duplicate records
- Handled missing values
- Converted date columns into datetime format
- Converted Sales and Profit into numeric datatype
- Created new features:
  - Year
  - Month
  - Month Name
  - Quarter
  - Weekday
  - Day
  - Profit Margin

---

## 📈 Key Performance Indicators (KPIs)

Calculated:

- Total Sales
- Total Profit
- Total Orders
- Average Sales
- Average Profit
- Highest Sales Category
- Highest Profit Category
- Highest Sales Sub-category
- Highest Sales Region
- Sales by Year

---

## 📉 Visualizations

Created the following visualizations:

- 📊 Bar Chart – Sales by Category
- 🥧 Pie Chart – Category-wise Sales Distribution
- 📈 Line Chart – Sales by Year
- 📉 Histogram – Sales Distribution
- 🔵 Scatter Plot – Sales vs Profit
- 📦 Box Plot – Sales Outlier Detection

---

## 📁 Project Structure

```
Retail-Sales-Analytics/
│
├── SuperStoreOrders.csv
├── retail_sales_analysis.py
├── images/
│   ├── sales_by_category.png
│   ├── sales_distribution.png
│   ├── sales_by_year.png
│   ├── scatter_plot.png
│   ├── box_plot.png
│   └── pie_chart.png
├── README.md
## 📚 Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Feature Engineering
- Exploratory Data Analysis (EDA)
- Business KPI Analysis
- Data Visualization using Matplotlib
- Writing clean and structured Python code

---

## 🎯 Future Improvements

- Add Seaborn visualizations
- Build an interactive Power BI Dashboard
- Perform Sales Forecasting using Machine Learning
- Create an interactive dashboard using Plotly