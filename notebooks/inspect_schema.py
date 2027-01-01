import duckdb

con = duckdb.connect()
path = "data/raw/philgeps-2000-2025-typed.parquet"

print("=== COLUMNS ===")
print(con.execute(f"DESCRIBE SELECT * FROM '{path}'").df()[["column_name", "column_type"]].to_string())

print("\n=== ROW COUNT ===")
print(con.execute(f"SELECT COUNT(*) FROM '{path}'").fetchone()[0])

print("\n=== SAMPLE ROWS ===")
print(con.execute(f"SELECT * FROM '{path}' LIMIT 3").df())