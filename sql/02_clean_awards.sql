COPY (
    SELECT
        award_reference_no,

        -- Keep core identifiers (using MAX/ANY_VALUE since award attributes repeat)
        ANY_VALUE(bid_reference_no) AS bid_reference_no,
        ANY_VALUE(contract_no) AS contract_no,
        COUNT(*) AS line_item_count,

        -- Agency & rescued geography
        ANY_VALUE(procuring_entity_name) AS procuring_entity_name,
        ANY_VALUE(procuring_entity_name_key) AS procuring_entity_name_key,
        ANY_VALUE(procuring_entity_region) AS region_raw,
        COALESCE(
            NULLIF(TRIM(ANY_VALUE(procuring_entity_region)), ''),
            NULLIF(TRIM(ANY_VALUE(area_of_delivery)), ''),
            'Unknown'
        ) AS location_label,
        ANY_VALUE(area_of_delivery) AS area_of_delivery,

        -- Project details
        ANY_VALUE(COALESCE(award_title, notice_title)) AS project_title,
        ANY_VALUE(classification) AS classification,
        ANY_VALUE(procurement_mode) AS procurement_mode,
        ANY_VALUE(funding_source) AS funding_source,
        ANY_VALUE(bid_notice_status) AS bid_notice_status,
        ANY_VALUE(award_notice_status) AS award_notice_status,
        ANY_VALUE(reason_for_award) AS reason_for_award,

        -- Contractor / Awardee
        ANY_VALUE(awardee_organization_name) AS awardee_name,
        ANY_VALUE(awardee_organization_name_key) AS awardee_name_key,
        ANY_VALUE(awardee_size) AS awardee_size,
        ANY_VALUE(awardee_joint_venture) AS awardee_joint_venture,

        -- Financials (deduplicated at award level)
        MAX(approved_budget) AS approved_budget,
        MAX(contract_amount) AS contract_amount,
        CASE
            WHEN MAX(approved_budget) > 0 AND MAX(contract_amount) IS NOT NULL
            THEN ROUND(MAX(contract_amount) / MAX(approved_budget), 4)
        END AS abc_ratio,

        -- Timeline
        MIN(bid_published_date) AS bid_published_date,
        MAX(closing_date) AS closing_date,
        MAX(award_date) AS award_date,
        MAX(notice_to_proceed_date) AS notice_to_proceed_date,
        YEAR(COALESCE(MAX(award_date), MIN(bid_published_date))) AS reference_year,
        DATE_DIFF('day', MIN(bid_published_date), MAX(closing_date)) AS bidding_window_days,

        -- Track how many raw rows had source cleaning issues
        SUM(CASE WHEN _cleaning_issue_count > 0 THEN 1 ELSE 0 END) AS flagged_source_rows

    FROM 'data/processed/dpwh_flood_control.parquet'
    WHERE award_reference_no IS NOT NULL
    GROUP BY award_reference_no
) TO 'data/processed/dpwh_flood_awards.parquet' (FORMAT PARQUET);