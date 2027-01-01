from pathlib import Path
import duckdb

sql_path = Path("sql/01_extract_dpwh_flood.sql")
out_path = "data/processed/dpwh_flood_control.parquet"

con = duckdb.connect()
print("Running extraction query...")
con.execute(sql_path.read_text(encoding="utf-8"))

print("\n=== EXTRACTION SUMMARY ===")
summary = con.execute(f"""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(DISTINCT bid_reference_no) AS unique_bids,
        COUNT(DISTINCT award_reference_no) AS unique_awards,
        MIN(reference_year) AS min_year,
        MAX(reference_year) AS max_year,
        ROUND(SUM(contract_amount) / 1e9, 2) AS total_awarded_billions_php
    FROM '{out_path}'
""").df()
print(summary.to_string(index=False))

print("\n=== TOP 5 REGIONS BY ROW COUNT ===")
print(con.execute(f"""
    SELECT procuring_entity_region, COUNT(*) AS rows
    FROM '{out_path}'
    GROUP BY 1
    ORDER BY 2 DESC
    LIMIT 5
""").df().to_string(index=False))

print("\n=== NULL CHECK ON KEY COLUMNS ===")
print(con.execute(f"""
    SELECT
        SUM(CASE WHEN awardee_organization_name_key IS NULL THEN 1 ELSE 0 END) AS null_awardee,
        SUM(CASE WHEN contract_amount IS NULL THEN 1 ELSE 0 END) AS null_contract_amt,
        SUM(CASE WHEN approved_budget IS NULL THEN 1 ELSE 0 END) AS null_abc,
        SUM(CASE WHEN closing_date IS NULL THEN 1 ELSE 0 END) AS null_closing_date
    FROM '{out_path}'
""").df().to_string(index=False))