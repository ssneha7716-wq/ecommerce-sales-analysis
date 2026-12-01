"""Creates a synthetic e-commerce sales dataset (with some dirty rows to practise cleaning).
Tip: you can replace sales_data.csv with any real Kaggle sales dataset and adjust column names."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 3000

products = {
    "Electronics": {"Headphones": 1999, "Smartwatch": 4999, "Power Bank": 1299, "Bluetooth Speaker": 2499},
    "Fashion": {"T-Shirt": 599, "Jeans": 1499, "Sneakers": 2799, "Jacket": 3299},
    "Home": {"Mixer Grinder": 3499, "Bedsheet": 899, "Lamp": 799, "Water Bottle": 399},
    "Books": {"Python Book": 699, "Data Science Book": 899, "Novel": 349, "Notebook": 149},
}
rows = []
for _ in range(n):
    cat = rng.choice(list(products), p=[0.3, 0.3, 0.25, 0.15])
    prod = rng.choice(list(products[cat]))
    rows.append({
        "order_id": 10000 + len(rows),
        "order_date": pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365))),
        "customer_id": f"C{rng.integers(1, 700):04d}",
        "region": rng.choice(["North", "South", "East", "West"], p=[0.3, 0.25, 0.2, 0.25]),
        "category": cat,
        "product": prod,
        "quantity": int(rng.integers(1, 5)),
        "unit_price": products[cat][prod],
        "discount_pct": int(rng.choice([0, 5, 10, 15, 20], p=[0.4, 0.2, 0.2, 0.1, 0.1])),
        "payment_method": rng.choice(["UPI", "Card", "COD", "NetBanking"], p=[0.45, 0.3, 0.15, 0.1]),
    })
df = pd.DataFrame(rows)

# make data "dirty" on purpose
df.loc[rng.choice(n, 40, replace=False), "region"] = np.nan
df.loc[rng.choice(n, 30, replace=False), "payment_method"] = np.nan
df = pd.concat([df, df.sample(25, random_state=1)], ignore_index=True)  # duplicates
df.to_csv("sales_data.csv", index=False)
print("Saved sales_data.csv", df.shape)
