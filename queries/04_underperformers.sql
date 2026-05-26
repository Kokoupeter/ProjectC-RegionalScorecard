/* ============================================================
   Query 04: Underperforming Districts (Below Target)
   ============================================================
   Business Question:
     Which districts consistently miss targets, and on
     which specific KPIs do they fall short?
   Techniques: CTE, HAVING filter, multiple gap metrics
   Expected Finding:
     A handful of districts drag down their regions.
     Identifying them enables targeted intervention.
   ============================================================ */
WITH district_gaps AS (
    SELECT
        district,
        region,
        area,
        ROUND(AVG(install_attainment_pct), 1) AS install_attain,
        ROUND(AVG(revenue_attainment_pct), 1) AS rev_attain,
        ROUND(AVG(nps_gap), 1) AS avg_nps_gap,
        ROUND(AVG(cancel_gap), 1) AS avg_cancel_gap,
        ROUND(AVG(fcr_gap), 1) AS avg_fcr_gap,
        SUM(CASE WHEN install_attainment_pct < 100 THEN 1 ELSE 0 END) AS months_below_install_target,
        SUM(CASE WHEN revenue_attainment_pct < 100 THEN 1 ELSE 0 END) AS months_below_rev_target,
        COUNT(*) AS total_months
    FROM kpis
    GROUP BY district, region, area
)
SELECT
    district,
    region,
    area,
    install_attain,
    rev_attain,
    avg_nps_gap,
    avg_cancel_gap,
    avg_fcr_gap,
    months_below_install_target,
    months_below_rev_target,
    ROUND(100.0 * months_below_rev_target / total_months, 0) AS pct_months_missed,
    RANK() OVER (ORDER BY rev_attain ASC) AS weakness_rank
FROM district_gaps
ORDER BY rev_attain ASC;
