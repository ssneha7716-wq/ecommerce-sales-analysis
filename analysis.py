"""E-commerce sales analysis: pandas cleaning -> SQL queries -> Excel report + CSVs for Tableau."""
import sqlite3
import pandas as pd

# ---------- 1. LOAD & INSPECT ----------
df = pd.read_csv("sales_data.csv", parse_dates=["order_date"])
print("Raw shape:", df.shape)
print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0], "\n")
print("Duplicate rows:", df.duplicated().sum())

# ---------- 2. CLEAN (pandas) ----------
df = df.drop_duplicates()
df["region"] = df["region"].fillna("Unknown")
df["payment_method"] = df["payment_method"].fillna("Unknown")

# ---------- 3. FEATURE ENGINEERING ----------
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["weekday"] = df["order_date"].dt.day_name()
print("Clean shape:", df.shape)

# ---------- 4. KPIs (pandas) ----------
print("\n===== KEY METRICS =====")
print(f"Total Revenue     : Rs {df['revenue'].sum():,.0f}")
print(f"Total Orders      : {df['order_id'].nunique():,}")
print(f"Avg Order Value   : Rs {df['revenue'].mean():,.0f}")
print(f"Unique Customers  : {df['customer_id'].nunique():,}")

# ---------- 5. SQL ANALYSIS (SQLite is built into Python) ----------
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

queries = {
    "revenue_by_category": """
        SELECT category, ROUND(SUM(revenue), 0) AS revenue, COUNT(*) AS orders,
               ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM sales), 1) AS pct_of_total
        FROM sales GROUP BY category ORDER BY revenue DESC;""",
    "monthly_revenue": """
        SELECT month, ROUND(SUM(revenue), 0) AS revenue, COUNT(*) AS orders
        FROM sales GROUP BY month ORDER BY month;""",
    "top_10_products": """
        SELECT product, category, SUM(quantity) AS units_sold, ROUND(SUM(revenue), 0) AS revenue
        FROM sales GROUP BY product, category ORDER BY revenue DESC LIMIT 10;""",
    "region_performance": """
        SELECT region, ROUND(SUM(revenue), 0) AS revenue, ROUND(AVG(revenue), 0) AS avg_order_value
        FROM sales GROUP BY region ORDER BY revenue DESC;""",
    "payment_methods": """
        SELECT payment_method, COUNT(*) AS orders,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM sales), 1) AS pct
        FROM sales GROUP BY payment_method ORDER BY orders DESC;""",
    "top_10_customers": """
        SELECT customer_id, COUNT(*) AS orders, ROUND(SUM(revenue), 0) AS total_spent
        FROM sales GROUP BY customer_id ORDER BY total_spent DESC LIMIT 10;""",
    "discount_impact": """
        SELECT discount_pct, COUNT(*) AS orders, ROUND(AVG(quantity), 2) AS avg_qty,
               ROUND(SUM(revenue), 0) AS revenue
        FROM sales GROUP BY discount_pct ORDER BY discount_pct;""",
}
results = {name: pd.read_sql(q, conn) for name, q in queries.items()}
conn.close()

for name in ["revenue_by_category", "top_10_products", "region_performance"]:
    print(f"\n===== {name.upper()} =====")
    print(results[name].to_string(index=False))

# ---------- 6. EXPORT ----------
df.to_csv("clean_sales_data.csv", index=False)  # use this file in Tableau
with pd.ExcelWriter("sales_report.xlsx") as writer:  # spreadsheet report
    df.to_excel(writer, sheet_name="Clean Data", index=False)
    for name, res in results.items():
        res.to_excel(writer, sheet_name=name[:31], index=False)
print("\nSaved: clean_sales_data.csv, sales_report.xlsx, sales.db")
