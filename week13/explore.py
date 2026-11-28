# Self assesment
# 1. If we use a boolean filter it will check each row and keep it if the condition is true. 
#
# 2. df["revenue"] gives me a series. df[["revenue"]] will give me a one column DataFrame. This is important when a particular function expects a DataFrame. 
#
# 3. I would use pandas as it runs the same script on next months sales file and doesn't repeat every filter or calculation by hand. 


# Exercise 1
import pandas as pd
df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2 
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3
top_sales = df.sort_values("revenue", ascending=False).head(5)
print(top_sales)

# Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5 
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7
selected_columns =df[["region", "product", "revenue"]]
print(selected_columns.shape)

# Exercise 8 
df.to_csv("data/explored.csv", index=False)
