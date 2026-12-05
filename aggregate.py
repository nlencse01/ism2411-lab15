import matplotlib.pyplot as plt 
import pandas as pd
import seaborn as sns
from matplotlib.ticker import StrMethodFormatter

df = pd.read_csv("data/clean_sales.csv")

# Question 1- Which region generated the most revenue?

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)

fig, ax = plt.subplots()
ax.bar(revenue_by_region["region"], revenue_by_region["revenue"], color="steelblue")
ax.set(title="Total Revenue by Region", xlabel="Region", ylabel="Total Revenue ($)")
ax.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
fig.tight_layout()
fig.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close(fig)

top_region = revenue_by_region.iloc[0]
print(f"{top_region['region']} led all regions with ${top_region['revenue']:,.2f} in revenue.")

# Question 2 - Which month had the highest revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

months = range(1,13)
monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(months, fill_value=0)

month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

fig, ax = plt.subplots(figsize=(9,4))
ax.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color = "steelblue")
ax.set(title="Total Revenue by Month", xlabel="Month", ylabel="Total Revenue ($)")
ax.set_xticks(months, month_labels)
ax.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
fig.tight_layout()
fig.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close(fig)

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
monthly_average = monthly_revenue.mean()
percent_above_average = (peak_revenue / monthly_average -1) * 100

print(
    f"{month_labels[peak_month -1]} had the highest revenue at "
    f"${peak_revenue:,.2f}, {percent_above_average:.1f}% above the monthly average."
)

# Question 3 - What does a typical order look like?

order_revenue = df["revenue"]

fig, ax = plt.subplots(figsize = (8,4))
ax.hist(order_revenue, bins = 20, color = "steelblue", edgecolor = "white")
ax.set(title="Order Size Distribution", xlabel="Order Revenue ($)", ylabel="Number of Orders")
ax.xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
fig.tight_layout()
fig.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close(fig)

print(f"Median order size: ${order_revenue.median():,.2f}")
print(f"Average order size: ${order_revenue.mean():,.2f}")

# Seaborn lets me pass the DataFrame and name the revenue column directly.
sns.histplot(data=df, x="revenue", bins=20, color="steelblue", edgecolor="white", ax=ax)

# Q4 — Which product category sold the most units?
# A horizontal bar chart makes it easy to compare categories and read their names.
units_by_category = df.groupby("product_category")["quantity_sold"].sum()
units_by_category = units_by_category.sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(units_by_category.index, units_by_category.values, color="teal")
ax.invert_yaxis()
ax.set(title="Units Sold by Product Category", xlabel="Total Units Sold",
       ylabel="Product Category")
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
fig.tight_layout()
fig.savefig("charts/q4_custom.png", dpi=150)
plt.close(fig)

top_category = units_by_category.idxmax()
print(f"{top_category} sold the most units, with {units_by_category.max():,} units sold.")

# Exercise 6 — Which region had the most orders and the highest average order value?
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "nunique"),
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRegional order summary")
print(region_summary.round(2).to_string())

most_orders = region_summary["order_count"].idxmax()
highest_average = region_summary["average_order_value"].idxmax()

print(f"{most_orders} had the most orders.")
print(f"{highest_average} had the highest average order value.")

# Exercise 6 Findings & Reflection

# South had the most ordwers, with 1,465
# North had the highest average order value, at $454

# Reflection 1
# The region and category bar charts make it easy to spot the leaders. The monthly line chart show when revenue peaked. Adding vertical lines for the modian and mean would make the histogram's takeaway quicker to see. 

# Reflection 2
# South generated $605,454.95 in revenue, 28.6% above the regional average. 
# December generated $199,684.11 in revenue, 26.5% above the monthly average. 
# The median order was $144.99, which was $264.33, below the mean of $409.32

# Reflection 3
# One challenge was converting the date column to months and calculating how far the peak month was above average. For the capstone, I would check the monthly totals before plotting them. 




