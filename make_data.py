"""Creates sample (synthetic) weekly sales data. Fixed seed = repeatable."""
import numpy as np, pandas as pd
rng = np.random.default_rng(21)

weeks = pd.date_range("2026-01-05", periods=48, freq="W-MON")
stores = {"Chennai": 1.0, "Bengaluru": 1.25, "Mumbai": 0.9}
products = {  # name: (category, unit_price, popularity)
    "Laptop": ("Electronics", 55000, 0.8), "Headphones": ("Electronics", 3200, 4.0),
    "T-Shirt": ("Clothing", 700, 8.0), "Jeans": ("Clothing", 1800, 4.5),
    "Lamp": ("Home", 1500, 3.0), "Cushion": ("Home", 450, 6.0)}

rows = []
for i, wk in enumerate(weeks):
    growth = 1 + 0.008 * i
    festive = 1.35 if wk.month in (10, 11) else 1.0
    for store, s_mult in stores.items():
        for prod, (cat, price, pop) in products.items():
            units = rng.poisson(pop * 6 * s_mult * growth * festive)
            rows.append((wk.date(), store, prod, cat, units, price))
df = pd.DataFrame(rows, columns=["week_start", "store", "product", "category", "units", "unit_price"])

# a little real-world mess
df = pd.concat([df, df.sample(6, random_state=1)], ignore_index=True)           # duplicates
df.loc[df.sample(8, random_state=2).index, "units"] = np.nan                    # missing
idx = df.sample(30, random_state=3).index
df.loc[idx, "store"] = df.loc[idx, "store"].str.upper()                         # inconsistent text
df.to_csv("sales.csv", index=False)
print(f"{len(df)} rows written to sales.csv")
