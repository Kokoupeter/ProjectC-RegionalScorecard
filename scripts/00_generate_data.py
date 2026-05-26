"""
00_generate_data.py — Project C: Regional Performance Scorecard
Generates monthly KPI data by district (216 rows) with targets.
Simulates ADT-style regional performance reporting for 2023.
"""

import pandas as pd
import numpy as np

np.random.seed(77)

# --------------------------------------------------
# Geography: 3 regions, 6 areas, 18 districts
# --------------------------------------------------
geo = {
    "East": {
        "Northeast": [("NY Metro","NY"), ("NJ","NJ"), ("PA","PA")],
        "Mid-Atlantic": [("VA","VA"), ("MD","MD"), ("DC","DC")],
    },
    "Southeast": {
        "Florida": [("South FL","FL"), ("North FL","FL")],
        "Carolinas": [("NC","NC"), ("SC","SC"), ("GA","GA")],
    },
    "West": {
        "Pacific": [("CA South","CA"), ("CA North","CA"), ("WA","WA")],
        "Mountain": [("CO","CO"), ("AZ","AZ"), ("NV","NV")],
    },
}

# Flatten
districts = []
for region, areas in geo.items():
    for area, dists in areas.items():
        for dist_name, state in dists:
            districts.append({"region": region, "area": area,
                              "district": dist_name, "state": state})

months = [f"2023-{m:02d}" for m in range(1, 13)]

# --------------------------------------------------
# Base performance profiles per district (some strong, some weak)
# --------------------------------------------------
np.random.shuffle(districts)
base_strength = {}
for i, d in enumerate(districts):
    # Assign a base multiplier: some districts are just better
    base_strength[d["district"]] = np.random.uniform(0.75, 1.25)

# --------------------------------------------------
# Seasonal pattern: summer is stronger, winter dips
# --------------------------------------------------
seasonal = {
    "2023-01": 0.85, "2023-02": 0.88, "2023-03": 0.95,
    "2023-04": 1.02, "2023-05": 1.08, "2023-06": 1.12,
    "2023-07": 1.10, "2023-08": 1.05, "2023-09": 1.00,
    "2023-10": 0.95, "2023-11": 0.90, "2023-12": 0.87,
}

# --------------------------------------------------
# Build monthly KPI records
# --------------------------------------------------
print("Generating 216 district-month KPI records...")
records = []

for d in districts:
    strength = base_strength[d["district"]]
    for month in months:
        s = seasonal[month]

        # Targets (same for all districts, set by corporate)
        install_target = 120
        revenue_target = 480000
        nps_target = 75.0
        cancel_target_pct = 12.0
        fcr_target_pct = 85.0

        # Actuals (vary by district strength + seasonal + noise)
        noise = np.random.normal(1.0, 0.08)
        mult = strength * s * noise

        installs = int(install_target * mult)
        revenue = round(revenue_target * mult * np.random.uniform(0.95, 1.05), 2)
        new_accounts = int(installs * np.random.uniform(0.60, 0.80))
        leads = int(installs * np.random.uniform(1.8, 2.5))
        leads_converted = int(leads * np.random.uniform(0.35, 0.55))

        # Cancel rate: weaker districts cancel more
        base_cancel = 12.0 / strength
        cancel_rate = round(base_cancel * np.random.uniform(0.85, 1.15), 1)
        cancel_rate = min(cancel_rate, 30.0)
        cancellations = int(installs * cancel_rate / 100)

        # NPS: stronger districts = happier customers
        nps = round(min(100, max(20, 75 * strength * np.random.uniform(0.9, 1.1))), 1)

        # Operational KPIs
        avg_install_days = round(max(1, np.random.normal(5.0 / strength, 1.2)), 1)
        tech_count = int(np.random.uniform(8, 20) * strength)
        complaints = int(max(0, np.random.normal(15 / strength, 5)))
        fcr_pct = round(min(100, max(50, 85 * strength * np.random.uniform(0.9, 1.1))), 1)
        avg_rev_per_install = round(revenue / max(installs, 1), 2)
        labor_cost = round(installs * np.random.uniform(180, 320), 2)

        records.append({
            "month": month,
            "region": d["region"],
            "area": d["area"],
            "district": d["district"],
            "state": d["state"],
            "installs_actual": installs,
            "installs_target": install_target,
            "revenue_actual": revenue,
            "revenue_target": revenue_target,
            "new_accounts": new_accounts,
            "leads_generated": leads,
            "leads_converted": leads_converted,
            "cancellations": cancellations,
            "cancel_rate_pct": cancel_rate,
            "cancel_target_pct": cancel_target_pct,
            "avg_nps_score": nps,
            "nps_target": nps_target,
            "avg_install_days": avg_install_days,
            "technician_count": tech_count,
            "customer_complaints": complaints,
            "first_call_resolution_pct": fcr_pct,
            "fcr_target_pct": fcr_target_pct,
            "avg_revenue_per_install": avg_rev_per_install,
            "labor_cost": labor_cost,
        })

df = pd.DataFrame(records)
print(f"\nShape: {df.shape}")
print(f"\nRegion distribution:")
print(df.groupby("region")["district"].nunique())
print(f"\nInstalls actual: min={df['installs_actual'].min()}, max={df['installs_actual'].max()}")
print(f"Revenue actual: min=${df['revenue_actual'].min():,.0f}, max=${df['revenue_actual'].max():,.0f}")
print(f"NPS range: {df['avg_nps_score'].min()} - {df['avg_nps_score'].max()}")

df.to_csv("data/regional_kpis_raw.csv", index=False)
print(f"\nSaved {len(df)} records to data/regional_kpis_raw.csv")
