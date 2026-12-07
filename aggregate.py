# Reflection
# 1. Looking at my four charts someone could definately understand the main point in 10 seconds because my titles all are defined with what is being measured and the axis are labeled with dollars so people aren't wondering. I could even make it faster to understand by adding labels on top of the bars.
# 2. Chart 1: South drove $605,454.95 in revenue, which is 28.6% above the regional average ($470,758.83).
# Chart 2: Month 12 drove $198,503.31 in revenue, which is 26.5% above the monthly average ($156,919.61).
# Chart 3: The median order size is $144.99, whereas the mean order size is $409.32 due to high value outliers.

# 3. I messed up remembering to parse the dates with pd.to_datetime() before extracting the month. I also had a little trouble checking the exact column names in the csv files as I had it in exercise 4 labeled as category instead of product_category. I will focus on remembering these steps when I do my capstone project.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")


#Exercise 1
print("--- Exercise 1 ---")

rev_by_region = df.groupby("region")["revenue"].sum().reset_index()
rev_by_region = rev_by_region.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(8,5))
plt.bar(rev_by_region["region"], rev_by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()
top_region = rev_by_region.iloc[0]["region"]
top_rev = rev_by_region.iloc[0]["revenue"]
print("Exercise 1 Top Region:", top_region, "with $", round(top_rev, 2))

#The top performing region is the South with $605454.95 in total revenue.

#Exercise 2
print("--- Exercise 2 ---")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

avg_monthly_rev = monthly_rev["revenue"].mean()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
pct_above_avg = ((peak_rev - avg_monthly_rev) / avg_monthly_rev) * 100
print(f"Exercise 2 Peak Month: Month {peak_month} is {pct_above_avg:.1f}% above average.")

# Exercise 2 Peak Month: Month 12 is 26.5% above average.

#Exercise 3
print("--- Exercise 3 ---")
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="coral", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print("Exercise 3 Mean Order Size:", round(mean_order, 2))
print("Exercise 3 Median Order Size:", round(median_order, 2))

# The distribution is right-skewed which means only a few large orders pull the average up. A business analyst should use the median to represent typical order size.

#Exercise 4
print("--- Exercise 4 ---")


cat_rev = df.groupby("product_category")["revenue"].sum().reset_index()
cat_rev = cat_rev.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(cat_rev["product_category"], cat_rev["revenue"], color="purple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product category")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()
# A bar chart would be the best option here because we are comparing dollar amounts across different categories.


#Exercise 5
print("--- Exercise 5 ---")

plt.figure(figsize=(8, 5))
sns.barplot(data=rev_by_region, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()


# I noticed Seaborn automatically gives all bars a different color without me having to specify.

# Exercise 6
print("--- Exercise 6 ---")

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()


region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print("\nExercise 6 Summary Table:")
print(region_summary)

# The South region has the most orders with 1,465 orders. The North region has the highest average order value at $453.99 per order.