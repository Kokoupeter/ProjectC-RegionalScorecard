/* ============================================================
   Query 03: Seasonal Performance Pattern
   ============================================================
   Business Question:
     Which months/quarters perform best, and how should
     staffing and targets adjust for seasonality?
   Techniques: CTE, LAG for month-over-month, AVG OVER
   Expected Finding:
     Summer months (May-Jul) peak; Q1 dips. Targets should
     be seasonally adjusted rather than flat.
   ============================================================ */
WITH monthly AS (
    SELECT
        month,
        ROUND(AVG(install_attainment_pct), 1) AS avg_install_attain,
        ROUND(AVG(revenue_attainment_pct), 1) AS avg_rev_attain,
        ROUND(SUM(revenue_actual), 2) AS total_revenue,
        SUM(installs_actual) AS total_installs,
        ROUND(AVG(avg_nps_score), 1) AS avg_nps,
        ROUND(AVG(cancel_rate_pct), 1) AS avg_cancel_rate
    FROM kpis
    GROUP BY month
)
SELECT
    month,
    total_installs,
    total_revenue,
    avg_install_attain,
    avg_rev_attain,
    avg_nps,
    avg_cancel_rate,
    LAG(total_revenue, 1) OVER (ORDER BY month) AS prev_month_rev,
    ROUND(100.0 * (total_revenue - LAG(total_revenue, 1) OVER (ORDER BY month))
          / LAG(total_revenue, 1) OVER (ORDER BY month), 1) AS mom_change_pct,
    ROUND(AVG(total_revenue) OVER (), 2) AS annual_avg_revenue
FROM monthly
ORDER BY month;
