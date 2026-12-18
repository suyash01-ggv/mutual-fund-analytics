
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

file = open("sql/queries.sql", "r")
queries = file.read().split(";")

for i, query in enumerate(queries):
    if query.strip():
        print("\nQUERY", i + 1)
        result = conn.execute(query).fetchall()

        for row in result[:10]:
            print(row)

file.close()
conn.close()
