# SELF-ASSESSMENT

# 1. Looking at the four charts, each chart has a clear title and labeled
# axes to help someone understand the main finding. The revenue by region
# chart shows that South has the highest revenue. The monthly trend shows
# that December is the peak month. The histogram shows that order revenue
# is right-skewed. The custom chart shows that Electronics generates
# the most revenue.

# 2. Region: The South region generated $605,454.95 in revenue,
# which is 28.61% above the average regional revenue.
#
# Monthly revenue: December generated $199,684.11,
# which is 26.48% above the average monthly revenue.
#
# Order size: The mean order revenue was $409.32,
# while the median was $144.99. This indicates a right-skewed distribution.

# 3. The most challenging part was understanding how to group the data,
# calculate totals and averages, and choose the correct chart type.
# Creating the charts helped me understand how to use pandas and
# Matplotlib to answer business questions. I will use the same process
# when completing the capstone project.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")


# EXERCISE 1: 

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)

print("\nQ1: REVENUE BY REGION")
print(revenue_by_region)

plt.figure(figsize=(8, 5))
sns.barplot(data=revenue_by_region, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top_region = revenue_by_region.iloc[0]
average_region_revenue = revenue_by_region["revenue"].mean()
above_average = ((top_region["revenue"] - average_region_revenue) / average_region_revenue) * 100

print(f"The {top_region['region']} region generated ${top_region['revenue']:,.2f}, which is {above_average:.2f}% above the average region revenue.")


# EXERCISE 2:

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

average_monthly_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = ((peak_revenue - average_monthly_revenue) / average_monthly_revenue) * 100

print("\nQ2: MONTHLY REVENUE")
print(monthly_revenue)

plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print(f"December had the highest revenue at ${peak_revenue:,.2f}, which was {percentage_above_average:.2f}% above the monthly average.")

# EXERCISE 3: ORDER SIZE DISTRIBUTION

mean_revenue = df["revenue"].mean()
median_revenue = df["revenue"].median()
skewness = df["revenue"].skew()

print("\nQ3: ORDER SIZE DISTRIBUTION")
print(f"Mean order size: ${mean_revenue:,.2f}")
print(f"Median order size: ${median_revenue:,.2f}")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="cornflowerblue", edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("The distribution is right-skewed because a small number of unusually high-value orders pull the mean upward. The median is more representative of a typical order.")


# EXERCISE 4: 

# Business question: Which product category generates the most revenue?
# A bar chart is appropriate because it compares revenue across categories.

revenue_by_category = df.groupby("product_category")["revenue"].sum().reset_index()
revenue_by_category = revenue_by_category.sort_values("revenue", ascending=False)

print("\nQ4: REVENUE BY PRODUCT CATEGORY")
print(revenue_by_category)

plt.figure(figsize=(9, 5))
plt.bar(revenue_by_category["product_category"], revenue_by_category["revenue"], color="teal")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

top_category = revenue_by_category.iloc[0]

print(f"{top_category['product_category']} generated the most revenue at ${top_category['revenue']:,.2f}.")


# EXERCISE 5: 

# Q1 uses Seaborn instead of Matplotlib.
# Seaborn creates a clean-looking bar chart with less formatting code.

# EXERCISE 6: MULTIPLE AGGREGATIONS

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nQ6: MULTIPLE AGGREGATIONS")
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax()]
highest_average = region_summary.loc[region_summary["average_order_value"].idxmax()]

# South has the most orders (1,465).
# North has the highest average order value ($454.00).


# EXERCISE 7:

# Q1: Revenue by Region
# Q2: Monthly Revenue Trend
# Q3: Order Size Distribution
# Q4: Revenue by Product Category

