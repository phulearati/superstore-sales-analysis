import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

import matplotlib
matplotlib.use("Agg")          # saves charts as files, no pop-up windows
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from config import get_engine

os.makedirs("outputs/charts", exist_ok=True)
sns.set_theme(style="whitegrid")
df = pd.read_sql("SELECT * FROM sales", get_engine())
df["order_date"] = pd.to_datetime(df["order_date"])

def save(name):
    plt.tight_layout()
    plt.savefig(f"outputs/charts/{name}.png", dpi=150)
    plt.close()

def hbar(series, title, name):
    ax = series.sort_values().plot(kind="barh", figsize=(9, 5), color="#2E86AB")
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel("Total Sales ($)"); ax.set_ylabel("")
    save(name)

print(df["sales"].describe())
print(df.groupby("category")["sales"].agg(["sum", "mean", "count"]).round(2))

hbar(df.groupby("category")["sales"].sum(), "Sales by Category", "01_category")
hbar(df.groupby("segment")["sales"].sum(), "Sales by Segment", "02_segment")
hbar(df.groupby("region")["sales"].sum(), "Sales by Region", "03_region")
hbar(df.groupby("ship_mode")["sales"].sum(), "Sales by Ship Mode", "04_ship_mode")
hbar(df.groupby("sub_category")["sales"].sum().nlargest(10), "Top 10 Sub-Categories", "05_top_subcat")
hbar(df.groupby("state")["sales"].sum().nlargest(10), "Top 10 States", "06_top_states")
hbar(df.groupby("customer_name")["sales"].sum().nlargest(10), "Top 10 Customers", "07_top_customers")

df.groupby("order_year")["sales"].sum().plot(kind="bar", color="#F18F01", figsize=(7, 5))
plt.title("Yearly Sales", fontweight="bold"); plt.xlabel(""); plt.ylabel("Sales ($)")
plt.xticks(rotation=0); save("08_yearly")

monthly = df.groupby(df["order_date"].dt.to_period("M"))["sales"].sum()
monthly.plot(figsize=(12, 4), marker="o", color="#C73E1D")
plt.title("Monthly Sales Trend", fontweight="bold"); plt.ylabel("Sales ($)")
save("09_monthly_trend")

df.groupby("region")["sales"].sum().plot(kind="pie", autopct="%1.1f%%", figsize=(6, 6))
plt.title("Region-wise Sales Share", fontweight="bold"); plt.ylabel("")
save("10_region_pie")

plt.figure(figsize=(9, 5))
sns.histplot(df["sales"], bins=60, log_scale=True, kde=True, color="#2E86AB")
plt.title("Distribution of Sales (log scale)", fontweight="bold")
save("11_sales_distribution")

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="category", y="sales")
plt.yscale("log"); plt.title("Sales Spread by Category", fontweight="bold")
save("12_boxplot_category")

pivot = df.pivot_table(values="sales", index="order_year", columns="order_month", aggfunc="sum")
plt.figure(figsize=(12, 4))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Sales Heatmap (Year vs Month)", fontweight="bold")
save("13_heatmap")

df.pivot_table(values="sales", index="order_year", columns="category", aggfunc="sum") \
  .plot(kind="bar", figsize=(9, 5))
plt.title("Category Sales by Year", fontweight="bold"); plt.xticks(rotation=0)
save("14_category_year")

print("Charts saved in outputs/charts")