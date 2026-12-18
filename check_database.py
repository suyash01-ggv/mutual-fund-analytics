import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

tables = ["dim_fund", "dim_date", "fact_nav", "fact_transactions"]

for table in tables:
    count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(table, ":", count, "records")

print("\nForeign Key Issues:")
print(conn.execute("PRAGMA foreign_key_check").fetchall())

conn.close()
