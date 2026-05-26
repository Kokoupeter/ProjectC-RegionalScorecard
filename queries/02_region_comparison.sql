/* ============================================================
   Query 02: Region-Level KPI Comparison
   ============================================================
   Business Question:
     Which region leads on which KPIs? Where are the gaps?
   Techniques: CTE, RANK per metric, window functions
   Expected Finding:
     No single region dominates all KPIs — each has strengths
     and weaknesses, informing targeted improvement plans.
   ============================================================ */
WITH region_stats AS (
    SELECT
        region,
        ROUND(AVG(install_attainment_pct), 1) AS install_attain,
        ROUND(AVG(revenue_attainment_pct), 1) AS rev_attain,
        ROUND(AVG(avg_nps_score), 1) AS nps,
        ROUND(AVG(cancel_rate_pct), 1) AS cancel_rate,
        ROUND(AVG(first_call_resolution_pct), 1) AS fcr,
        ROUND(AVG(installs_per_tech), 1) AS productivity,
        ROUND(SUM(revenue_actual), 2) AS total_revenue,
        ROUND(AVG(lead_conversion_pct), 1) AS lead_conv
    FROM kpis
    GROUP BY region
)
SELECT
    region,
    total_revenue,
    install_attain,
    RANK() OVER (ORDER BY install_attain DESC) AS install_rank,
    rev_attain,
    RANK() OVER (ORDER BY rev_attain DESC) AS rev_rank,
    nps,
    RANK() OVER (ORDER BY nps DESC) AS nps_rank,
    cancel_rate,
    RANK() OVER (ORDER BY cancel_rate ASC) AS cancel_rank,
    fcr,
    RANK() OVER (ORDER BY fcr DESC) AS fcr_rank,
    productivity,
    lead_conv
FROM region_stats
ORDER BY total_revenue DESC;
