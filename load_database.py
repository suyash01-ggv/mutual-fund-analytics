
import pandas as pd
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

conn.execute("PRAGMA foreign_keys = OFF")

# Recreate tables using schema
conn.executescript("""
DROP TABLE IF EXISTS fact_transactions;
DROP TABLE IF EXISTS fact_nav;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_fund;
""")

with open("sql/schema.sql", "r") as file:
    conn.executescript(file.read())

# Load datasets
fund = pd.read_csv("data/raw/1788499983024-b042c300-01_fund_master.csv")
nav = pd.read_csv("data/processed/cleaned_nav_history.csv")
transactions = pd.read_csv("data/processed/cleaned_investor_transactions.csv")

# Load fund dimension
fund.to_sql("dim_fund", conn, if_exists="append", index=False)

# Create date dimension
dates = pd.concat([
    nav["date"],
    transactions["transaction_date"]
]).drop_duplicates()

dates = pd.to_datetime(dates)

date_table = pd.DataFrame({
    "date": dates.dt.strftime("%Y-%m-%d"),
    "year": dates.dt.year,
    "month": dates.dt.month,
    "day": dates.dt.day
})

date_table.to_sql("dim_date", conn, if_exists="append", index=False)

# Load fact tables
nav.to_sql("fact_nav", conn, if_exists="append", index=False)

transactions.to_sql(
    "fact_transactions", conn, if_exists="append", index=False
)

conn.execute("PRAGMA foreign_keys = ON")

print("Database created and data loaded successfully!")

conn.close()
