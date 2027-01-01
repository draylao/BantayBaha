import duckdb

con = duckdb.connect()
path = "data/processed/dpwh_flood_control.parquet"

print("=== 1. CHECK IF contract_amount REPEATS PER AWARD ===")
print(con.execute(f"""
    SELECT
        award_reference_no,
        COUNT(*) AS line_items,
        COUNT(DISTINCT contract_amount) AS distinct_amounts,
        MIN(contract_amount) AS sample_amt
    FROM '{path}'
    WHERE award_reference_no IS NOT NULL
    GROUP BY 1
    HAVING COUNT(*) > 1
    ORDER BY line_items DESC
    LIMIT 5
""").df().to_string(index=False))

print("\n=== 2. COMPARE NAIVE SUM VS. DEDUPLICATED AWARD SUM ===")
print(con.execute(f"""
    SELECT
        ROUND(SUM(contract_amount) / 1e9, 2) AS naive_sum_billions,
        ROUND((
            SELECT SUM(max_amt) / 1e9
            FROM (
                SELECT award_reference_no, MAX(contract_amount) AS max_amt
                FROM '{path}'
                WHERE award_reference_no IS NOT NULL
                GROUP BY 1
            )
        ), 2) AS deduped_award_sum_billions
    FROM '{path}'
""").df().to_string(index=False))

print("\n=== 3. WHY ARE AWARDEES NULL? (CHECK STATUS) ===")
print(con.execute(f"""
    SELECT bid_notice_status, COUNT(*) AS rows
    FROM '{path}'
    WHERE awardee_organization_name_key IS NULL
    GROUP BY 1
    ORDER BY 2 DESC
    LIMIT 5
""").df().to_string(index=False))

print("\n=== 4. SAMPLE ROWS WITH NULL REGION ===")
print(con.execute(f"""
    SELECT procuring_entity_name, area_of_delivery, COUNT(*) AS rows
    FROM '{path}'
    WHERE procuring_entity_region IS NULL
    GROUP BY 1, 2
    ORDER BY 3 DESC
    LIMIT 5
""").df().to_string(index=False))