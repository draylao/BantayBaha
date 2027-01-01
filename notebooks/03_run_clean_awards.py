from pathlib import Path
import duckdb

con = duckdb.connect()
con.execute(Path("sql/02_clean_awards.sql").read_text(encoding="utf-8"))

out = "data/processed/dpwh_flood_awards.parquet"

print("=== CLEAN AWARD TABLE SUMMARY ===")
print(con.execute(f"""
    SELECT
        COUNT(*) AS total_awards,
        ROUND(SUM(contract_amount) / 1e9, 2) AS total_awarded_billions,
        SUM(CASE WHEN awardee_name_key IS NULL THEN 1 ELSE 0 END) AS missing_awardee,
        SUM(CASE WHEN location_label = 'Unknown' THEN 1 ELSE 0 END) AS unknown_location,
        MIN(bidding_window_days) AS min_bid_days,
        MAX(bidding_window_days) AS max_bid_days
    FROM '{out}'
""").df().to_string(index=False))

print("\n=== TOP 5 LOCATIONS BY AWARD COUNT ===")
print(con.execute(f"""
    SELECT location_label, COUNT(*) AS awards, ROUND(SUM(contract_amount) / 1e9, 2) AS billions_php
    FROM '{out}'
    GROUP BY 1
    ORDER BY 3 DESC
    LIMIT 5
""").df().to_string(index=False))