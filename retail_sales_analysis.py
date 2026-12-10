# =====================================================
# PROJECT: RETAIL SALES PERFORMANCE ANALYSIS
# Dataset: Sample Superstore
# Tools: Python, Pandas, Matplotlib
# Objective: Analyse sales, profit, customers and
# regional performance to identify business insights.
# =====================================================

# 1. IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt


# 2. LOAD AND PREPARE DATASET

df = pd.read_csv(
    r"C:\Users\mohdt\Downloads\archive (2)\Sample - Superstore.csv",
    encoding="cp1252"
)

# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Extract year from Order Date
df["Year"] = df["Order Date"].dt.year

# Calculate shipping duration in days
df["Shipping Duration"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)



# 3. DATASET EXPLORATION

print("\n--- DATASET OVERVIEW ---")

# Display first five rows
print("\nFirst Five Rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())


# 4. EXPLORATORY DATA ANALYSIS (EDA)

# Sales and Profit by Category
category_analysis = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\nSales and Profit by Category:")
print(category_analysis)


# Sales and Profit by Region
region_analysis = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\nSales and Profit by Region:")
print(region_analysis)


# Sales and Profit by Customer Segment
segment_analysis = df.groupby("Segment").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\nSales and Profit by Customer Segment:")
print(segment_analysis)

# 5. KEY BUSINESS PERFORMANCE METRICS

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

overall_profit_margin = (
    total_profit / total_sales
) * 100

average_order_value = (
    df.groupby("Order ID")["Sales"].sum().mean()
)

print("\n--- KEY BUSINESS METRICS ---")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Overall Profit Margin:", round(overall_profit_margin, 2), "%")
print("Average Order Value:", round(average_order_value, 2))

# Convert date columns

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Extract year from Order Date

df["Year"] = df["Order Date"].dt.year

# Convert date columns into datetime format

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Top 10 products by sales

#top_products = df.groupby("Product Name")["Sales"].sum()

#top_products = top_products.sort_values(ascending=False)

#print(top_products.head(10))

# Top 10 products by profit

#top_profit_products = df.groupby("Product Name")["Profit"].sum()

#top_profit_products = top_profit_products.sort_values(ascending=False)

#print(top_profit_products.head(10))

# print("ASSIGNMENT 038 STARTED")

# yearly_data = df.groupby("Year").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# yearly_data["Profit Margin (%)"] = (
#     yearly_data["Profit"] / yearly_data["Sales"]
# ) * 100

# print(yearly_data["Profit Margin (%)"])

# print("ASSIGNMENT 038 COMPLETED")

# Sales by customer segment

# segment_sales = df.groupby("Segment")["Sales"].sum()

# print("Sales by Segment:")
# print(segment_sales)

# Profit by customer segment

# segment_profit = df.groupby("Segment")["Profit"].sum()

# print("Profit by Segment:")
# print(segment_profit)

# Calculate sales and profit by segment

# segment_analysis = df.groupby("Segment").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# # # Calculate profit margin

# # segment_analysis["Profit Margin"] = (
# #     segment_analysis["Profit"] / segment_analysis["Sales"]
# # ) * 100

# # print(segment_analysis)


# # Extract month and year from Order Date

# df["Month"] = df["Order Date"].dt.month
# df["Year"] = df["Order Date"].dt.year

# # Calculate monthly sales

# monthly_sales = df.groupby(["Year", "Month"])["Sales"].sum()

# # Display monthly sales

# print("Monthly Sales:")
# print(monthly_sales)

# # Calculate total sales by year

# yearly_sales = df.groupby("Year")["Sales"].sum()

# print("Yearly Sales:")
# print(yearly_sales) 

# # Calculate monthly profit

# monthly_profit = df.groupby(["Year", "Month"])["Profit"].sum()

# print("Monthly Profit:")
# print(monthly_profit)
# # Find months with negative profit

# loss_months = monthly_profit[monthly_profit < 0]

# print("Months with Losses:")
# print(loss_months)
# # Find the month with the highest profit

# best_month = monthly_profit.idxmax()

# best_profit = monthly_profit.max()

# print("Most Profitable Month:", best_month)
# print("Highest Monthly Profit:", best_profit)

# # Sales by Region

# region_sales = df.groupby("Region")["Sales"].sum()

# print("Sales by Region:")
# print(region_sales)


# # Profit by Region

# region_profit = df.groupby("Region")["Profit"].sum()

# print("Profit by Region:")
# print(region_profit)

# # Calculate sales and profit by region

# region_analysis = df.groupby("Region").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# # Calculate profit margin

# region_analysis["Profit Margin"] = (
#     region_analysis["Profit"] / region_analysis["Sales"]
# ) * 100

# print("Regional Profit Margin Analysis:")
# print(region_analysis)



# # Calculate total profit by sub-category

# subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

# # Sort from highest to lowest profit

# subcategory_profit = subcategory_profit.sort_values(ascending=False)

# print("Profit by Sub-Category:")
# print(subcategory_profit)# Calculate total profit by sub-category

# subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

# # Sort from highest to lowest profit

# subcategory_profit = subcategory_profit.sort_values(ascending=False)

# print("Profit by Sub-Category:")
# print(subcategory_profit)

# # Calculate total profit for each product

# product_profit = df.groupby("Product Name")["Profit"].sum()

# # Sort products from highest to lowest profit

# top_10_products = product_profit.sort_values(
#     ascending=False
# ).head(10)

# print("Top 10 Most Profitable Products:")
# print(top_10_products)# Calculate total profit for each product

# product_profit = df.groupby("Product Name")["Profit"].sum()

# # Sort from lowest to highest profit

# bottom_10_products = product_profit.sort_values(
#     ascending=True
# ).head(10)

# print("10 Least Profitable Products:")
# print(bottom_10_products)

# # Calculate sales and profit by sub-category

# subcategory_analysis = df.groupby("Sub-Category").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# # Calculate profit margin

# subcategory_analysis["Profit Margin"] = (
#     subcategory_analysis["Profit"] /
#     subcategory_analysis["Sales"]
# ) * 100

# # Sort by profit margin

# subcategory_analysis = subcategory_analysis.sort_values(
#     by="Profit Margin",
#     ascending=False
# )

# print("Profit Margin by Sub-Category:")
# print(subcategory_analysis)

# # Group data by discount and calculate sales and profit

# discount_analysis = df.groupby("Discount").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# # Calculate profit margin for each discount level

# discount_analysis["Profit Margin"] = (
#     discount_analysis["Profit"] /
#     discount_analysis["Sales"]
# ) * 100

# print("Sales and Profit by Discount Level:")
# print(discount_analysis)

# # Calculate correlation between discount and profit

# correlation = df["Discount"].corr(df["Profit"])

# print("Correlation between Discount and Profit:", correlation)

# # Calculate shipping duration in days

# df["Shipping Duration"] = (
#     df["Ship Date"] - df["Order Date"]
# ).dt.days

# # Calculate average shipping duration

# average_shipping = df["Shipping Duration"].mean()

# print("Average Shipping Duration:", average_shipping, "days")

# # Calculate average shipping duration by ship mode

# shipping_analysis = df.groupby("Ship Mode")["Shipping Duration"].mean()

# # Sort from fastest to slowest

# shipping_analysis = shipping_analysis.sort_values()

# print("Average Shipping Duration by Ship Mode:")
# print(shipping_analysis)


# # Count orders by shipping mode

# shipping_count = df["Ship Mode"].value_counts()

# print("Number of Orders by Shipping Mode:")
# print(shipping_count)


# # Count unique orders by shipping mode

# unique_orders = df.groupby("Ship Mode")["Order ID"].nunique()

# print("Unique Orders by Shipping Mode:")
# print(unique_orders)


# # Calculate total sales per order

# order_sales = df.groupby("Order ID")["Sales"].sum()

# # Calculate average sales per order

# average_order_value = order_sales.mean()

# print("Average Sales per Order:", average_order_value)


# # Calculate total sales per order and customer segment

# order_segment = df.groupby(
#     ["Order ID", "Segment"]
# )["Sales"].sum().reset_index()

# # Calculate average order value by segment

# segment_aov = order_segment.groupby("Segment")["Sales"].mean()

# # Sort from highest to lowest

# segment_aov = segment_aov.sort_values(ascending=False)

# print("Average Order Value by Customer Segment:")
# print(segment_aov)

# # Count unique customers by segment

# customer_count = df.groupby("Segment")["Customer ID"].nunique()

# # Sort from highest to lowest

# customer_count = customer_count.sort_values(ascending=False)

# print("Unique Customers by Segment:")
# print(customer_count)


# # Calculate total profit per order and customer segment

# order_profit = df.groupby(
#     ["Order ID", "Segment"]
# )["Profit"].sum().reset_index()

# # Calculate average profit per order by segment

# segment_profit = order_profit.groupby("Segment")["Profit"].mean()

# # Sort from highest to lowest

# segment_profit = segment_profit.sort_values(ascending=False)

# print("Average Profit per Order by Segment:")
# print(segment_profit)

# # Count unique orders by shipping mode

# order_distribution = df.groupby("Ship Mode")["Order ID"].nunique()

# # Calculate percentage distribution

# order_percentage = (
#     order_distribution / order_distribution.sum()
# ) * 100

# # Combine counts and percentages

# shipping_summary = pd.DataFrame({
#     "Unique Orders": order_distribution,
#     "Percentage": order_percentage
# })

# print("Shipping Mode Distribution:")
# print(shipping_summary)


# # Calculate total profit by year

# yearly_profit = df.groupby("Year")["Profit"].sum()

# print("Yearly Profit:")
# print(yearly_profit)

# # Calculate yearly sales and profit

# yearly_analysis = df.groupby("Year").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# # Calculate yearly profit margin

# yearly_analysis["Profit Margin"] = (
#     yearly_analysis["Profit"] / yearly_analysis["Sales"]
# ) * 100

# print("Yearly Sales, Profit and Profit Margin:")
# print(yearly_analysis)# Calculate yearly sales

# yearly_sales = df.groupby("Year")["Sales"].sum()

# # Calculate year-over-year sales growth

# sales_growth = yearly_sales.pct_change() * 100

# print("Yearly Sales Growth (%):")
# print(sales_growth)# Calculate yearly profit

# yearly_profit = df.groupby("Year")["Profit"].sum()

# # Calculate year-over-year profit growth

# profit_growth = yearly_profit.pct_change() * 100

# print("Yearly Profit Growth (%):")
# print(profit_growth)
# # Combine sales growth and profit growth

# growth_comparison = pd.DataFrame({
#     "Sales Growth (%)": sales_growth,
#     "Profit Growth (%)": profit_growth
# })

# print("Sales Growth vs Profit Growth:")
# print(growth_comparison)



# plt.title("Yearly Sales Growth vs Profit Growth")
# plt.xlabel("Year")
# plt.ylabel("Growth (%)")
# plt.xticks(rotation=0)
# plt.axhline(y=0)
# plt.legend()
# plt.tight_layout()

# plt.show()
# Recreate the growth comparison DataFrame


# ASSIGNMENT 033 - Yearly Sales Growth

yearly_sales = df.groupby("Year")["Sales"].sum()

sales_growth = yearly_sales.pct_change() * 100

print("Yearly Sales Growth (%):")
print(sales_growth)


# ASSIGNMENT 034 - Yearly Profit Growth

yearly_profit = df.groupby("Year")["Profit"].sum()

profit_growth = yearly_profit.pct_change() * 100

print("Yearly Profit Growth (%):")
print(profit_growth)


# ASSIGNMENT 035 - Compare Sales and Profit Growth

growth_comparison = pd.DataFrame({
    "Sales Growth (%)": sales_growth,
    "Profit Growth (%)": profit_growth
})

print("Sales Growth vs Profit Growth:")
print(growth_comparison)


# ASSIGNMENT 036 - Visualize Growth

import matplotlib.pyplot as plt

growth_comparison.plot(kind="bar", figsize=(10, 6))

plt.title("Yearly Sales Growth vs Profit Growth")
plt.xlabel("Year")
plt.ylabel("Growth (%)")
plt.xticks(rotation=0)
plt.axhline(y=0)
plt.legend()
plt.tight_layout()

plt.show()


# Calculate yearly profit margin

yearly_data = df.groupby("Year").agg({
    "Sales": "sum",
    "Profit": "sum"
})

yearly_data["Profit Margin (%)"] = (
    yearly_data["Profit"] / yearly_data["Sales"]
) * 100

# Create chart

import matplotlib.pyplot as plt

yearly_data["Profit Margin (%)"].plot(
    kind="line",
    marker="o",
    figsize=(10, 6)
)

plt.title("Yearly Profit Margin Trend")
plt.xlabel("Year")
plt.ylabel("Profit Margin (%)")
plt.grid(True)
plt.tight_layout()

plt.show()



# Calculate yearly profit margin

yearly_data = df.groupby("Year").agg({
    "Sales": "sum",
    "Profit": "sum"
})

yearly_data["Profit Margin (%)"] = (
    yearly_data["Profit"] / yearly_data["Sales"]
) * 100

# Create chart

import matplotlib.pyplot as plt

# yearly_data["Profit Margin (%)"].plot(
#     kind="line",
#     marker="o",
#     figsize=(10, 6)
# )

# plt.title("Yearly Profit Margin Trend")
# plt.xlabel("Year")
# plt.ylabel("Profit Margin (%)")
# plt.grid(True)
# plt.tight_layout()

# plt.show()

# # ASSIGNMENT 038 - Yearly Profit Margin

# yearly_data = df.groupby("Year").agg({
#     "Sales": "sum",
#     "Profit": "sum"
# })

# yearly_data["Profit Margin (%)"] = (
# #     yearly_data["Profit"] / yearly_data["Sales"]
# # ) * 100

# # # print("Yearly Profit Margin:")
# # # print(yearly_data["Profit Margin (%)"])


# # # # Visualize Profit Margin

# # # yearly_data["Profit Margin (%)"].plot(
# # #     kind="line",
# # #     marker="o",
# # #     figsize=(10, 6)
# # # )

# # # plt.title("Yearly Profit Margin Trend")
# # # plt.xlabel("Year")
# # # plt.ylabel("Profit Margin (%)")
# # # plt.grid(True)
# # # plt.tight_layout()

# # # plt.show()
# # # print("TEST 123 - SCRIPT REACHED THE END")


# # # Assignment 039 - Monthly Sales Trend

# # monthly_sales = df.groupby(
# #     df["Order Date"].dt.to_period("M")
# # )["Sales"].sum()

# # monthly_sales.index = monthly_sales.index.astype(str)

# # monthly_sales.plot(
# #     kind="line",
# #     figsize=(14, 6),
# #     marker="o"
# # )

# # plt.title("Monthly Sales Trend (2014–2017)")
# # plt.xlabel("Month")
# # plt.ylabel("Sales")
# # plt.xticks(rotation=45)
# # plt.grid(True)
# # plt.tight_layout()
# # plt.show()


# # # ASSIGNMENT 040 - Monthly Profit Trend Analysis

# # monthly_profit = df.groupby(
# #     df["Order Date"].dt.to_period("M")
# # )["Profit"].sum()

# # # Convert monthly index into strings

# # monthly_profit.index = monthly_profit.index.astype(str)

# # # Display monthly profit

# # print("Monthly Profit:")
# # print(monthly_profit)

# # # Visualize monthly profit

# # monthly_profit.plot(
# #     kind="line",
# #     figsize=(14, 6),
# #     marker="o"
# # )

# # plt.title("Monthly Profit Trend (2014–2017)")
# # plt.xlabel("Month")
# # plt.ylabel("Profit")
# # plt.xticks(rotation=45)
# # plt.grid(True)
# # plt.tight_layout()

# # plt.show()


# # ASSIGNMENT 040 - Monthly Profit Trend Analysis

# monthly_profit = df.groupby(
#     df["Order Date"].dt.to_period("M")
# )["Profit"].sum()

# # Convert monthly index into strings

# monthly_profit.index = monthly_profit.index.astype(str)

# # Display monthly profit

# print("Monthly Profit:")
# print(monthly_profit)

# # Visualize monthly profit

# monthly_profit.plot(
#     kind="line",
#     figsize=(14, 6),
#     marker="o"
# )

# plt.title("Monthly Profit Trend (2014–2017)")
# plt.xlabel("Month")
# plt.ylabel("Profit")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()

# plt.show()



# ASSIGNMENT 042 - Final Python Visualizations Review

import matplotlib.pyplot as plt

# 1. Yearly Sales
yearly_sales = df.groupby("Year")["Sales"].sum()

# 2. Yearly Profit
yearly_profit = df.groupby("Year")["Profit"].sum()

# 3. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum()

# 4. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()


# Create a 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Yearly Sales
yearly_sales.plot(kind="bar", ax=axes[0, 0])
axes[0, 0].set_title("Yearly Sales")
axes[0, 0].set_xlabel("Year")
axes[0, 0].set_ylabel("Sales")

# Chart 2: Yearly Profit
yearly_profit.plot(kind="line", marker="o", ax=axes[0, 1])
axes[0, 1].set_title("Yearly Profit")
axes[0, 1].set_xlabel("Year")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].grid(True)

# Chart 3: Profit by Region
region_profit.sort_values().plot(kind="bar", ax=axes[1, 0])
axes[1, 0].set_title("Profit by Region")
axes[1, 0].set_xlabel("Region")
axes[1, 0].set_ylabel("Profit")

# Chart 4: Profit by Category
category_profit.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Profit by Category")
axes[1, 1].set_xlabel("Category")
axes[1, 1].set_ylabel("Profit")

plt.suptitle("Retail Sales Performance Dashboard", fontsize=16)
plt.tight_layout()
plt.show()
    