import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_set = pd.read_csv("SuperStoreOrders.csv")

print(data_set.head())
print(data_set.tail())
print(data_set.shape)
print(data_set.columns)
print(data_set.dtypes)
print(data_set.info())
print(data_set.describe())

# phase 2

# Total Missing Values in each column
print(data_set.isnull().sum())

# Total duplicate rows
print(data_set.duplicated().sum())

# Total Missing Values in the whole dataset
print(data_set.isnull().sum().sum())

# Percentage of Missing Values in each column
missing_rows = data_set[data_set.isnull().any(axis=1)]
print(missing_rows)

# missing percentage
missing_percentage = (data_set.isnull().sum()/len(data_set))*100
print(missing_percentage)

# Display only the rows that contain missing values
print(data_set[data_set.isnull().any(axis=1)])


# phase 3
print(" phase 3")
# How many numeric columns are there?
numeric_columns = data_set.select_dtypes(include="number")
print("Number of Numeric Columns :", numeric_columns.shape[1])

# How many categorical (object) columns are there?
obj_data = data_set.select_dtypes(include="object")
print("Number of Object Columns are :", obj_data.shape[1])

# list all numeric columns
print(list(numeric_columns.columns))

# List all object columns
print(list(obj_data.columns))

# Number of unique values in every column
print(data_set.nunique())

# Which column has the highest number of unique values?
print(data_set.nunique().idxmax())

# Which column has the lowest number of unique values?
print(data_set.nunique().idxmin())

# frequency of categories
print(data_set["sub_category"].value_counts())

#  frequency of region
print(data_set["region"].value_counts())

# frequency of ship modes
print(data_set["ship_mode"].value_counts())


# data cleaning phase - 3

print("shape before remob=ving duplicates")
print(data_set.shape)

print("No, of duplicate rows are :")
print(data_set.duplicated().sum())

print("Removing dupliucated rows . . . ")
print(data_set.drop_duplicates())

print("shape after deleting duplicates :")
print(data_set.shape)

print("Duplicated rows after cleaning :")
print(data_set.duplicated().sum())

# concvertig order date and ship date
data_set["order_date"] = pd.to_datetime(data_set["order_date"], format="mixed", dayfirst= True)

data_set["ship_date"] = pd.to_datetime(data_set["ship_date"], format="mixed", dayfirst= True)

print(data_set[["order_date", "ship_date"]].dtypes)


# creating Year Month Month Name Quarter Weekday Day column
data_set["year"] = data_set["order_date"].dt.year
data_set["month"] = data_set["order_date"].dt.month
data_set["month_name"] = data_set["order_date"].dt.month_name()
data_set["quarter"] = data_set["order_date"].dt.quarter
data_set["weekday"] = data_set["order_date"].dt.day_name()
data_set["day"] = data_set["order_date"].dt.day

# conerting sales data types to int
data_set["profit"] = pd.to_numeric(data_set["profit"], errors="coerce")
data_set["sales"] = pd.to_numeric(data_set["sales"], errors="coerce")

# creatingt profit margin columns

data_set["profit_margin"] = ((data_set["profit"]/data_set["sales"])*100).round(2)

data_set.dropna(inplace=True)

print(data_set[["sales","profit",'profit_margin']].head())


# phase 5 
# total sales
total_sales = data_set["sales"].sum()
print("total sales is :", total_sales)

# total profit
total_profit = data_set["profit"].sum()
print("Total Profit is :", total_profit)

# total orders
total_orders = data_set["order_id"].count()
print("Total orders are :",total_orders )

# average sales
average_sales = (total_sales/total_orders).round(2)
print("average sales :",average_sales)

#  average profit
average_profit = (total_profit/total_orders).round(2)
print("Average profit ",average_profit)

# category with highest sales

category_sales = data_set.groupby("category")["sales"].sum()

top_category = category_sales.idxmax()

print(f"Top Category: {top_category}")
print(f"Total Sales: {category_sales[top_category]}")


# category with highest profit
category_profit = data_set.groupby("category")["profit"].sum().round(2)
top_profit_category = category_profit.idxmax()

print(f"Top Category:{top_profit_category}")
print(f"Total profit:{category_profit[top_profit_category]}")


# Sub-category with highest sales
sub_category_sales = data_set.groupby("sub_category")["sales"].sum()
top_sales_sub_category = sub_category_sales.idxmax()

print(f"Top sub category with highest sales :, {top_sales_sub_category}")
print(f"Total sales :{sub_category_sales[top_sales_sub_category]}")

# Region with highest sales
region_total_sales = data_set.groupby("region")["sales"].sum()
top_region_sales = region_total_sales.idxmax()

print(f"Top region by sales:{top_region_sales}")
print(f"Total sales:{region_total_sales[top_region_sales]}")

# sales by year
sales_by_year = data_set.groupby("year")["sales"].sum()
print(f"sales by year :{sales_by_year}")

# monthly sales
monthly_sales = data_set.groupby("month_name")["sales"].sum()
print(monthly_sales)

#  HIGHEST REVENUE PRODUCTS

top_product = (
    data_set.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(10)
)
print(f"Top 10 products with highest sales :{top_product}")

# phase 6: data visualization


# barchart sales_by_category
plt.figure(figsize=(8,5))
plt.bar(category_sales.index,category_sales.values, color = "steelblue")
plt.xlabel("Category", fontsize = 12, fontweight ="bold")
plt.ylabel("Total Sales", fontsize = 12, fontweight ="bold")
plt.title("Sales By Categories", fontsize = 20, fontweight ="bold")
plt.grid(axis="y", linestyle ="--", alpha =0.7)
plt.tight_layout()
plt.savefig("images/sales_by_category.png")
plt.show()

# pie chart for What percentage of total sales comes from each category?
plt.figure(figsize=(8,5))
explode = [0]* len(category_sales)
max_index = category_sales.argmax()
explode[max_index] = 0.1
plt.pie(category_sales.values, labels=category_sales.index,
        autopct='%1.0f%%',
        explode = explode,
        shadow= True, 
        startangle=90,
        textprops={
    "fontsize": 11,
    "fontweight": "bold"
})
plt.title("Category wise distribution of sales", 
          fontweight = "bold", 
          fontsize=15)
plt.axis("equal")
plt.savefig("images/Category_wise_distribution_of_sales.png")
plt.show()


# line chart to show (How did total sales change over the years?)
plt.figure(figsize=(8,5))
plt.plot(sales_by_year.index, sales_by_year.values, marker="o", linewidth=2, markersize=8)
plt.title("SALES BY YEAR", fontweight = "bold", fontsize = 20)
plt.xlabel("YEAR", fontweight = "bold", fontsize = 15)
plt.ylabel("TOTAL SALES", fontweight = "bold", fontsize = 15)
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("images/sales_by_year.png")
plt.show()

# histogram for (How are sales amounts distributed?)
plt.figure(figsize=(8,5))
plt.hist(data_set["sales"],bins=20, color="blue", edgecolor = "black", alpha=0.8)
plt.title("Distribution of Sales Amounts",fontweight = "bold", fontsize = 20)
plt.xlabel("sales",fontweight = "bold", fontsize = 15)
plt.ylabel("Frequency",fontweight = "bold", fontsize = 15)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("images/sale_amount_distribution.png")
plt.show()

# scatter plot to show (Is there a relationship between Sales and Profit?)
plt.figure(figsize=(8,5))
plt.scatter(data_set["sales"], data_set["profit"],cmap="royalblue", s=40, alpha=0.7)
plt.title("relationship between Sales and Profit",fontweight = "bold", fontsize = 20)
plt.xlabel("Sales",fontweight = "bold", fontsize = 13)
plt.ylabel("Profit",fontweight = "bold", fontsize = 13)
plt.grid(axis="both", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("images/relationship_between Sales_and_Profit.png")
plt.show()

# box plot for (Are there any outliers in the Sales column?)

plt.figure(figsize=(8,5))
box = plt.boxplot(
    data_set["sales"],
    patch_artist=True,
    showmeans=True
)
plt.title("Sales Distribution and Outliers",fontweight = "bold", fontsize = 20)
plt.ylabel("Sales",fontweight = "bold", fontsize = 13)
plt.grid(axis="both", linestyle="--", alpha=0.6)
box["boxes"][0].set_facecolor("skyblue")
plt.tight_layout()
plt.savefig("images/Sales_Distribution_and_Outliers.png")
plt.show()

# line chart to show months with highest sales 
plt.figure(figsize=(8,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker ="o", color = "lightgreen")
for xi, yi in zip(monthly_sales.index, monthly_sales.values):
    plt.annotate(f'({xi},{yi})',
                 (xi,yi),
                 textcoords="offset points",
                 xytext=(0,10),
                    ha = "center"

    )
plt.title("Month-Wise Sales",fontweight = "bold", fontsize = 20)
plt.xlabel("Months",fontweight = "bold", fontsize = 13)
plt.ylabel("Sales",fontweight = "bold", fontsize = 13)
plt.grid(axis="both", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("images/month-wise-sales.png")
plt.show()

# bar chart to show (top 10 product by sales)
plt.figure(figsize=(8,5))
plt.barh(top_product.index, top_product.values, color = "green")
plt.title("Top 10 Product By Sales",
          fontweight = "bold",
          fontsize = 12)
plt.xlabel("Total Sales", fontsize=12, fontweight="bold")
plt.ylabel("Product Name",fontsize=12, fontweight="bold")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("images/top_sold_prd.png")
plt.show()

# ===============================
# Retail Sales Analytics Dashboard
# ===============================

# chart 1
plt.figure(figsize=(15,10))
plt.subplot(2,2,1)
plt.bar(category_sales.index,category_sales.values, color = "steelblue")
plt.xlabel("Category", fontsize = 12, fontweight ="bold")
plt.ylabel("Total Sales", fontsize = 12, fontweight ="bold")
plt.title("Sales by Category", fontsize = 14, fontweight ="bold")
plt.grid(axis="y", linestyle ="--", alpha =0.7)

# chart 2
plt.subplot(2,2,2)
plt.plot(sales_by_year.index, sales_by_year.values, marker="o", linewidth=2, markersize=8)
plt.title("SALES BY YEAR", fontweight = "bold", fontsize = 14)
plt.xlabel("YEAR", fontweight = "bold", fontsize = 15)
plt.ylabel("TOTAL SALES", fontweight = "bold", fontsize = 15)
plt.grid(True, linestyle="--", alpha=0.6)

# chart 3
plt.subplot(2,2,3)
plt.hist(data_set["sales"],bins=20, color="blue", edgecolor = "black", alpha=0.8)
plt.title("Distribution of Sales Amounts",fontweight = "bold", fontsize = 14)
plt.xlabel("sales",fontweight = "bold", fontsize = 15)
plt.ylabel("Frequency",fontweight = "bold", fontsize = 15)
plt.grid(axis="y", linestyle="--", alpha=0.6)

# chart 4
plt.subplot(2,2,4)
plt.scatter(data_set["sales"], data_set["profit"],cmap="royalblue", s=40, alpha=0.7)
plt.title("Relationship between Sales and Profit",fontweight = "bold", fontsize = 14)
plt.xlabel("Sales",fontweight = "bold", fontsize = 13)
plt.ylabel("Profit",fontweight = "bold", fontsize = 13)
plt.grid(axis="both", linestyle="--", alpha=0.6)

plt.suptitle("Retail Sales Analytical Dashboard",
             fontsize = 24,
             fontweight = "bold")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(
    "images/retail_sales_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()