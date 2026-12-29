import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Synthetic sales data
rng = np.random.default_rng(42)
df = pd.DataFrame({
    "date": rng.choice(pd.date_range("2025-01-01", "2025-12-31"), 1500),
    "region": rng.choice(["North", "South", "East", "West"], 1500),
    "product": rng.choice(["Laptop", "Phone", "Tablet", "Audio"], 1500),
    "revenue": rng.gamma(3, 2000, 1500)})

fig, ax = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
fig.suptitle(f"Sales dashboard (synthetic data): total revenue {df.revenue.sum():,.0f}")
df.groupby(df.date.dt.to_period("M")).revenue.sum().plot(ax=ax[0, 0], marker="o", title="Monthly revenue")
df.groupby("region").revenue.sum().sort_values().plot.barh(ax=ax[0, 1], title="By region")
df.groupby("product").revenue.sum().sort_values().plot.barh(ax=ax[1, 0], title="By product")
df.revenue.plot.hist(ax=ax[1, 1], bins=30, title="Order value spread")
fig.savefig("dashboard.png", dpi=130)
plt.show()
