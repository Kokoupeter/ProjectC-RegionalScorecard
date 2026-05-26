# Project C: Regional Performance Scorecard & KPI Dashboard

## Overview
Analysis of monthly KPI data across 17 districts in 3 regions for a national home security company (ADT-style). Compares actual performance against corporate targets, identifies underperformers, and reveals seasonal patterns and technician productivity gaps.

## Key Findings
- **Seasonal pattern:** Summer months (May-Jul) peak at 108-112% of target; Q1 dips to 85-88%. Flat annual targets don't reflect reality — seasonal adjustment recommended.
- **Underperformers:** A handful of districts miss revenue targets 75%+ of months, dragging down their regions.
- **Technician productivity varies widely:** Top districts achieve 11+ installs per tech; bottom districts fall below 8. Rebalancing headcount could improve margins.

## Tools & Techniques
- **Python** (pandas, matplotlib, seaborn) for data cleaning and visualization
- **SQL** (SQLite) for all analytical queries
- **CTEs, window functions** (NTILE, RANK, PERCENT_RANK, LAG, AVG OVER) throughout

## Project Structure
## Queries

| # | Query | Technique | Business Question |
|---|-------|-----------|-------------------|
| 01 | District Scorecard | NTILE + RANK | How do districts rank across KPIs? |
| 02 | Region Comparison | RANK per metric | Which region leads on which KPI? |
| 03 | Seasonal Pattern | LAG + AVG OVER | When do targets need seasonal adjustment? |
| 04 | Underperformers | CTE + HAVING | Which districts consistently miss targets? |
| 05 | Tech Productivity | PERCENT_RANK + NTILE | Where is headcount misaligned with output? |

## Visualizations

### District Revenue Ranking
![District Scorecard](visuals/01_district_scorecard.png)

### Regional KPI Comparison
![Region Comparison](visuals/02_region_comparison.png)

### Seasonal Revenue Pattern
![Seasonal Pattern](visuals/03_seasonal_pattern.png)

### District Attainment vs Target
![Underperformers](visuals/04_underperformers.png)

### Technician Productivity
![Tech Productivity](visuals/05_tech_productivity.png)

## Author
**Kokou Peter** — Data Analyst | [GitHub](https://github.com/kokoupeter)
