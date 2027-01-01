COPY (
    SELECT
        -- Identifiers
        bid_reference_no,
        solicitation_no,
        award_reference_no,
        contract_no,
        line_item_no,

        -- Agency & Geography
        procuring_entity_name,
        procuring_entity_name_key,
        client_agency,
        client_agency_key,
        procuring_entity_region,
        procuring_entity_province,
        procuring_entity_city_municipality,
        area_of_delivery,

        -- Project & Procurement Details
        notice_title,
        award_title,
        item_name,
        item_description,
        classification,
        notice_type,
        business_category,
        procurement_mode,
        funding_source,
        bid_notice_status,
        award_notice_status,
        award_type,
        reason_for_award,

        -- Awardee / Contractor
        awardee_organization_name,
        awardee_organization_name_key,
        awardee_region,
        awardee_province,
        awardee_city_municipality,
        awardee_size,
        awardee_joint_venture,

        -- Financials
        approved_budget,
        item_budget,
        contract_amount,
        CASE
            WHEN approved_budget > 0 AND contract_amount IS NOT NULL
            THEN ROUND(contract_amount / approved_budget, 4)
        END AS abc_ratio,

        -- Dates & Timeline
        bid_published_date,
        prebid_date,
        closing_date,
        award_date,
        award_published_date,
        notice_to_proceed_date,
        contract_effectivity_date,
        contract_end_date,
        contract_duration,
        calendar_type,
        YEAR(COALESCE(award_date, bid_published_date)) AS reference_year,
        DATE_DIFF('day', bid_published_date, closing_date) AS bidding_window_days,

        -- Source Quality Metadata
        _cleaning_issues,
        _cleaning_issue_count

    FROM 'data/raw/philgeps-2000-2025-typed.parquet'

    WHERE (
        UPPER(COALESCE(procuring_entity_name, '')) LIKE '%PUBLIC WORKS AND HIGHWAYS%'
        OR UPPER(COALESCE(procuring_entity_name, '')) LIKE '%DPWH%'
        OR UPPER(COALESCE(client_agency, '')) LIKE '%PUBLIC WORKS AND HIGHWAYS%'
        OR UPPER(COALESCE(client_agency, '')) LIKE '%DPWH%'
    )
    AND REGEXP_MATCHES(
        CONCAT_WS(' ',
            COALESCE(notice_title, ''),
            COALESCE(award_title, ''),
            COALESCE(item_name, ''),
            COALESCE(item_description, '')
        ),
        '(?i)\b(flood|drainage|riverbank|revetment|dike|dyke|slope protection|seawall)\b'
    )
) TO 'data/processed/dpwh_flood_control.parquet' (FORMAT PARQUET);