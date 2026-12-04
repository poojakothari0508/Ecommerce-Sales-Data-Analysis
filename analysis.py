"""
E-commerce Sales Data Analysis
Run: python analysis.py
Dataset: synthetic sample data generated for portfolio practice.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(ROOT / "data.csv")

# 1. Data cleaning and validation
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
numeric_cols = ["quantity", "unit_price", "discount_pct", "revenue", "cost", "profit"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates(subset=["order_id"])
df = df.dropna(subset=["order_id", "order_date", "customer_id", "product"])
df["city"] = df["city"].fillna("Unknown")
df["payment_method"] = df["payment_method"].fillna("Unknown")
df = df[(df["quantity"] > 0) & (df["revenue"] >= 0)]
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# Save cleaned dataset
df.to_csv(OUTPUT / "cleaned_sales_data.csv", index=False)

# 2. KPI summary
kpis = {
    "total_orders": df["order_id"].nunique(),
    "total_customers": df["customer_id"].nunique(),
    "total_units_sold": int(df["quantity"].sum()),
    "total_revenue": round(df["revenue"].sum(), 2),
    "total_cost": round(df["cost"].sum(), 2),
    "total_profit": round(df["profit"].sum(), 2),
    "average_order_value": round(df["revenue"].sum() / df["order_id"].nunique(), 2),
}
pd.Series(kpis, name="value").to_csv(OUTPUT / "kpi_summary.csv", header=True)

print("\\n=== KPI SUMMARY (synthetic sample data) ===")
for key, value in kpis.items():
    print(f"{key}: {value:,.2f}" if isinstance(value, float) else f"{key}: {value:,}")

# 3. Aggregations
monthly = df.groupby("month", as_index=False).agg(
    revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique")
)
category = df.groupby("category", as_index=False).agg(
    revenue=("revenue", "sum"), profit=("profit", "sum"), units=("quantity", "sum")
).sort_values("revenue", ascending=False)
region = df.groupby("region", as_index=False).agg(
    revenue=("revenue", "sum"), profit=("profit", "sum")
).sort_values("revenue", ascending=False)
top_products = df.groupby("product", as_index=False).agg(
    units=("quantity", "sum"), revenue=("revenue", "sum")
).sort_values("units", ascending=False).head(10)
top_customers = df.groupby("customer_id", as_index=False).agg(
    revenue=("revenue", "sum"), orders=("order_id", "nunique")
).sort_values("revenue", ascending=False).head(10)

monthly.to_csv(OUTPUT / "monthly_performance.csv", index=False)
category.to_csv(OUTPUT / "category_performance.csv", index=False)
region.to_csv(OUTPUT / "region_performance.csv", index=False)
top_products.to_csv(OUTPUT / "top_products.csv", index=False)
top_customers.to_csv(OUTPUT / "top_customers.csv", index=False)

# 4. Visualisations
sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly, x="month", y="revenue", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT / "monthly_revenue.png", dpi=160)
plt.close()

plt.figure(figsize=(9, 5))
plt.barh(category["category"], category["revenue"])
plt.gca().invert_yaxis()
plt.title("Revenue by Product Category")
plt.xlabel("Revenue")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(OUTPUT / "category_revenue.png", dpi=160)
plt.close()

plt.figure(figsize=(9, 5))
plt.bar(region["region"], region["revenue"])
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(OUTPUT / "region_revenue.png", dpi=160)
plt.close()

plt.figure(figsize=(10, 5))
plt.barh(top_products["product"], top_products["units"])
plt.gca().invert_yaxis()
plt.title("Top Products by Units Sold")
plt.xlabel("Units sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT / "top_products.png", dpi=160)
plt.close()

print(f"\\nAnalysis complete. Outputs saved to: {OUTPUT}")
