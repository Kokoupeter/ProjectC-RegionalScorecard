/* ============================================================
   Query 01: District Performance Scorecard (Full Year)
   ============================================================
   Business Question:
     How does each district rank across all KPIs for the year?
   Techniques: CTE, NTILE quartile, multiple aggregations
   Expected Finding:
     Clear tier separation — top districts hit targets across
     the board, bottom districts miss on multiple KPIs.
   ============================================================ */
WITH annual AS (
    SELECT
        district,
        region,
        area,
        ROUND(AVG(install_attainment_pct), 1) AS avg_install_attain,
        ROUND(AVG(revenue_attainment_pct), 1) AS avg_rev_attain,
        ROUND(AVG(avg_nps_score), 1) AS avg_nps,
        ROUND(AVG(cancel_rate_pct), 1) AS avg_cancel_rate,
        ROUND(AVG(first_call_resolution_pct), 1) AS avg_fcr,
        ROUND(AVG(installs_per_tech), 1) AS avg_productivity,
        ROUND(SUM(revenue_actual), 2) AS total_revenue,
        SUM(installs_actual) AS total_installs
    FROM kpis
    GROUP BY district, region, area
)
SELECT
    district,
    region,
    area,
    total_installs,
    total_revenue,
    avg_install_attain,
    avg_rev_attain,
    avg_nps,
    avg_cancel_rate,
    avg_fcr,
    avg_productivity,
    NTILE(4) OVER (ORDER BY avg_rev_attain DESC) AS performance_quartile,
    RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank
FROM annual
ORDER BY total_revenue DESC;
