/* ============================================================
   Query 05: Technician Productivity & Efficiency Ranking
   ============================================================
   Business Question:
     Which districts get the most output per technician,
     and is headcount aligned with demand?
   Techniques: CTE, PERCENT_RANK, correlation indicators
   Expected Finding:
     Some districts are overstaffed with low productivity;
     others are lean and efficient. Rebalancing opportunity.
   ============================================================ */
WITH productivity AS (
    SELECT
        district,
        region,
        ROUND(AVG(installs_per_tech), 1) AS avg_installs_per_tech,
        ROUND(AVG(technician_count), 0) AS avg_tech_count,
        SUM(installs_actual) AS total_installs,
        ROUND(SUM(revenue_actual), 2) AS total_revenue,
        ROUND(SUM(revenue_actual) / SUM(technician_count), 2) AS revenue_per_tech,
        ROUND(AVG(avg_install_days), 1) AS avg_days_to_install,
        ROUND(SUM(labor_cost), 2) AS total_labor_cost,
        ROUND(SUM(labor_cost) / SUM(installs_actual), 2) AS cost_per_install
    FROM kpis
    GROUP BY district, region
)
SELECT
    district,
    region,
    avg_tech_count,
    total_installs,
    avg_installs_per_tech,
    total_revenue,
    revenue_per_tech,
    avg_days_to_install,
    cost_per_install,
    ROUND(PERCENT_RANK() OVER (ORDER BY avg_installs_per_tech) * 100, 0) AS productivity_percentile,
    NTILE(4) OVER (ORDER BY revenue_per_tech DESC) AS efficiency_quartile
FROM productivity
ORDER BY revenue_per_tech DESC;
