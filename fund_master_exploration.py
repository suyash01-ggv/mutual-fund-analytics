
import pandas as pd

df = pd.read_csv("data/raw/1788499983024-b042c300-01_fund_master.csv")

print("Total Schemes:", len(df))

print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Subcategories:")
print(df["sub_category"].unique())

print("\nUnique Risk Categories:")
print(df["risk_category"].unique())
