# Self- assesment
# 1. I think the fill was the most ambiguous. Before I made a decision I would check why I was missing quantities and if the original records had the actual values.
#
# 2. I believe yes as my comments explain I dropped orders missing an ID or date since those track each sale. I then filled missing quantities with the mean so I could keep the orders.
# 
# 3. I wasn't expecting the maximum quantity to be 9,999 as the median was only 3. I think the placeholder could have inflated the reported sales totals. 
from pathlib import Path

import pandas as pd 

# Exercise 1 -Inspect
csv_path = Path(__file__).parent / "data" / "messy_sales.csv"
df = pd.read_csv(csv_path)

df.info()
print(df.isnull().sum())
# Order Id is missing in 31 rows (0.65%)
# Order Date is missing in 25 rows (0.52%)
# Quantity Sold is missing in 94 rows (1.96%)

# Exercise 2 -Standardize column names 
df.columns = df.columns.str.lower().str.replace(" ", "_", regex=False)
print(df.columns.tolist())

# Exercise 3- Handle missing values
print("Shape before dropping rows:", df.shape)
# Drop rows without an Order ID or Date because they are needed together to track a sale.
df =df.dropna(subset=["order_id", "order_date"]).copy()
print("Shape after dropping rows:", df.shape)
# Use the average quantity for missing values o we can keep those orders. 
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

# Exercise 4- Fix types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates converted to NaT:", df["order_date"].isna().sum())
df["unit_price"] =(
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# Exercise 5 -Check duplicates
print("Duplicate rows:", df.duplicated().sum())
# Remove repeated rows so the same sale is counted once. 
df =df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6- Describe
print(df.describe())

# The maximum quantity which is 9,999 is a data-entry placeholder. 
# Remove those sales as they would lead to inflated sales totals. 
# Since there is a negative minimum revenue it reflects customer refunds, so keep those rows. 
df =df[df["quantity_sold"] != 9999]

# Exercise 7 -Save and verify the cleaned CSV
output_path = csv_path.parent /"clean_sales.csv"
df.to_csv(output_path, index=False)
print("/nReloaded CSV:")
pd.read_csv(output_path).info()
print("/nReloaded CSV with order_date parsed:")
pd.read_csv(output_path, parse_dates=["order_date"]).info()
