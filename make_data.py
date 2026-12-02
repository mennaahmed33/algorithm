"""Generates a sample price file (random walk) since no real CSV is bundled."""
import random
import pandas as pd

random.seed(42)
price, rows = 100.0, []
dates = pd.bdate_range("2024-01-01", periods=250)
for d in dates:
    price = max(1, price + random.gauss(0.1, 2))
    rows.append((d.strftime("%Y-%m-%d"), round(price, 2)))
pd.DataFrame(rows, columns=["date", "close"]).to_csv("prices.csv", index=False)
