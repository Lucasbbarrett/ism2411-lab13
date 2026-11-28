# Self-assessment
# 1. A boolean filter checks each row against a rule and keeps the rows
#    where the rule is true, like keeping only orders from the South.
# 2. df["revenue"] gives a Series. df[["revenue"]] gives a one-column
#    DataFrame. This matters if the next step expects a table with column names.
# 3. I would use pandas because I can rerun the same analysis on next month's
#    sales file without repeating the filters and formulas by hand.

from pathlib import Path

import pandas as pd

# Exercise 1: Load and inspect the orders.
data_dir = Path(__file__).resolve().parent / "data"
df = pd.read_csv(data_dir / "retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Select South orders.
south = df[df["region"] == "South"]
print("South orders:", len(south))
print(south.head())

# Exercise 3: Keep the original indices of the five highest-revenue orders.
print(df.sort_values("revenue", ascending=False).head(5))

# Exercise 4: Find South orders with revenue above 1000.
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("South orders over 1000:", len(big_south))
print(big_south.head())

# Exercise 5: Calculate the per-unit price for each order.
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# Exercise 6: List the regions and count orders by region.
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7: Select three columns.
sales_summary = df[["region", "product", "revenue"]]
print(sales_summary.shape)

# Exercise 8: Save all orders with their per-unit prices.
output_path = data_dir / "explored.csv"
df.to_csv(output_path, index=False)
with output_path.open(encoding="utf-8") as saved_file:
    print("Saved CSV header:", saved_file.readline().strip())
