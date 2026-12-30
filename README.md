# BantayBaha
**DPWH Flood Control Procurement Audit & Anomaly Screening Tool**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](#tech-stack)
[![DuckDB](https://img.shields.io/badge/DuckDB-SQL%20Engine-yellow.svg)](#tech-stack)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red.svg)](#dashboard-preview)

> Screening **18.5M+ Open PhilGEPS records (2000–2025)** to surface measurable procurement red flags in DPWH flood control contracts and prioritize them for human audit.

<!-- ---

## Dashboard Preview

*(Add a screenshot of your finished Streamlit app to `assets/dashboard_preview.png` and link your live app below.)*

![BantayBaha Dashboard Preview](assets/dashboard_preview.png)

🔗 **Live Demo:** `[Insert Streamlit Community Cloud URL here]`

--- -->

## The Problem

Public infrastructure spending on flood control involves billions of pesos across thousands of contracts every year. Because procurement disclosures are buried inside millions of rows of unstandardized public data, auditors, journalists, and citizens cannot manually screen every contract to spot high-risk patterns—such as repeat-winner concentration, awards priced right at the maximum ceiling budget, or suspiciously compressed bidding timelines.

**BantayBaha** acts as an automated **risk-screening funnel**: instead of trying to prove fraud from a spreadsheet, it narrows millions of raw records down to a prioritized shortlist of the **Top 50 contracts** that warrant closer, on-the-ground review.

---

## Key Findings *(To Be Updated After Analysis)*

* **[Finding 1 — Contractor Concentration]:** *e.g., Top X contractors accounted for Y% (₱Z billion) of total awarded flood control spending between 20XX and 2025.*
* **[Finding 2 — Pricing & ABC Ratios]:** *e.g., X% of analyzed contracts were awarded within 99%–100% of the Approved Budget for the Contract (ABC).*
* **[Finding 3 — Budget & Timeline Anomalies]:** *e.g., Identified X clusters of identical rounded-off budgets and Y contracts with bidding windows shorter than Z days.*

---

## Methodology & Red-Flag Rules

All data transformations and anomaly checks are implemented as standalone SQL queries inside [`sql/`](sql/):

| Risk Indicator | What It Measures | SQL Technique |
| :--- | :--- | :--- |
| **Contractor Concentration** | A firm's `% share` of total awarded pesos per region/DEO and year | Window functions (`SUM() OVER`) |
| **Award-to-Budget (ABC) Ratio** | `award_amount / approved_budget` clustered at `0.99 – 1.00` | Conditional aggregation & bucketing |
| **Identical / Rounded Budgets** | Repeated identical rounded contract amounts (e.g., ₱50M, ₱100M) | `GROUP BY` frequency thresholds |
| **Compressed Bidding Window** | Days between `publish_date` and `closing_date` | Date difference & outlier filtering |
| **Composite Risk Score** | Sum of triggered flags (`0–4`) to rank the Top 50 Audit Shortlist | CTE pipeline + scoring |

---

## Data Source & Limitations

* **Source:** [Open PhilGEPS Data](https://data.bettergov.ph/datasets/5) via BetterGov.ph (2000–2025, 18.5M+ raw rows, ~2.24 GB).
* **Scope:** Filtered to Department of Public Works and Highways (DPWH) contracts matching flood control keywords (`flood`, `drainage`, `riverbank`, `revetment`, `dike`, `slope protection`, `seawall`).

> **Important Limitation:** Procurement metadata *cannot* verify physical construction quality, engineering cost estimates, or non-existent ("ghost") projects. Flags surfaced by this tool indicate **statistical anomalies worth inspecting**, not confirmed legal violations.

---
