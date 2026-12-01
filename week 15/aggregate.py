from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

lab_folder = Path(__file__).resolve().parent
charts_folder = lab_folder / "charts"
charts_folder.mkdir(exist_ok=True)
df = pd.read_csv(lab_folder / "data" / "clean_sales.csv")

# Self-Assessment
# 1. The first three charts make it easy to see South had the highest revenue among them, we saw that December was the peak month, and that most of the orders were small.
# For the fourth chart, I would label each bar with its exact percentage to give me a quick comparison. 
#
# 2. South generated a total of $605,454.95 in revenue, this is 28.5% above the average across the regions. 
# December had the highest Revenue with a 26.5% above the monthly average. 
# If we look at the median order which was $144.99, compared with the mean of $409.32 since large orders pulled the mean up.
#
# 3. I think figuring out the peak month was the hardest part as I mistyped idxmax(). 
# For the capstone, I'll run each section as I finish it so I can figure out my errors earlier. 

# Exercise 1: Revenue by Region
# Which region generated the most total revenue?
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)

fig, ax = plt.subplots()
ax.bar(revenue_by_region["region"], revenue_by_region["revenue"], color="steelblue")
ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")
fig.tight_layout()
fig.savefig(charts_folder / "q1_revenue_by_region.png")
plt.close(fig)
top_region = revenue_by_region.iloc[0]
print(f"{top_region['region']} had the highest total revenue at ${top_region['revenue']:,.2f}")
# South had the highest total revenue at $605,454.95.

# Exercise 2: Monthly Revenue Trend
# Which month had the highest revenue, and how far above average was it?
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

fig, ax = plt.subplots()
ax.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Total Revenue ($)")
ax.set_xticks(range(1,13))
fig.tight_layout()
fig.savefig(charts_folder / "q2_monthly_trend.png")
plt.close(fig)
peak_month = monthly_revenue.idxmax()
average_revenue = monthly_revenue.mean()
percent_above = (monthly_revenue.max() / average_revenue -1) *100
print(f"Month {peak_month} had the highest revenue, {percent_above:.1f}% above the monthly average.")
# Deecember had the highest revenue, 26.5% above the monthly average. 

# Exercise 3: Order Size Distribution
# How are order values distribuited, and which measure best represents a typical order?
fig, ax = plt.subplots()
# Exercise 5: Seaborn lets me pass the DataFrame and name the revenue column directly. 
sns.histplot(data=df, x="revenue", bins=20, color="steelblue", edgecolor="black", ax=ax)
ax.set_title("Order Size Distribution")
ax.set_xlabel("Order Revenue ($)")
ax.set_ylabel("Number of Orders")
fig.tight_layout()
fig.savefig(charts_folder / "q3_order_distribution.png")
plt.close(fig)
median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")
# Order sizes are right-skewed, so the median ($144.99) better represents a typical order because large orders pull the mean up to $489.32.

# Exercise 4: Share of Orders Over $500 by Region
# What percentage of orders exceed $500 in each region ?
# A bar chart makes it easy to compare percentages across regions. 
large_orders = df["revenue"] > 500
large_orders_share = large_orders.groupby(df["region"]).mean() * 100
large_orders_share = large_orders_share.sort_values(ascending=False)
fig, ax = plt.subplots()
ax.bar(large_orders_share.index, large_orders_share.values, color="teal")
ax.set_title("Share of Orders Over $500 by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Orders Over $500 (%)")
fig.tight_layout()
fig.savefig(charts_folder / "q4_custom.png")
plt.close(fig)

# Exercise 6: Multiple Aggregations
# Which region has the most orders and which has the highest average order value?
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print(region_summary.round(2))
print("Most orders:", region_summary["order_count"].idxmax())
print("Highest average order value:", region_summary["average_order_value"].idxmax())
# South had the most orders (1,465), while North had the highest average order value ($454.00)
