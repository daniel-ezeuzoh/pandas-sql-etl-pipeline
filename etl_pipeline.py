import pandas as pd
import sqlite3

df = pd.read_csv("sales_data.csv")
df.index += 1

df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

df = df.dropna(subset=["quantity"])

df["revenue"] = df["price"] * df["quantity"]

conn = sqlite3.connect("sales.db")

df.to_sql("clean_sales", conn, if_exists="replace", index=False)

conn.close()
print("Data loaded into SQLite database successfully!")

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT product, SUM(revenue) as total_revenue
    FROM clean_sales
    GROUP BY product
    ORDER BY total_revenue DESC
""")

print("\n--- Final Sales Report ---")
for row in cursor.fetchall():
    print(f"{row[0]}: ${row[1]:.2f}")

conn.close()