import pandas as pd
import numpy as np
import sqlite3
import os

raw_path = "data/regional_kpis_raw.csv"
print(f"Loading {raw_path}...")
df = pd.read_csv(raw_path)
print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")

# Clean strings
for col in ["month","region","area","district","state"]:
    df[col] = df[col].astype(str).str.strip()

# Clean numerics
num_cols = [c for c in df.columns if c not in ["month","region","area","district","state"]]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Feature: install attainment % (actual vs target)
df["install_attainment_pct"] = round(100.0 * df["installs_actual"] / df["installs_target"], 1)

# Feature: revenue attainment %
df["revenue_attainment_pct"] = round(100.0 * df["revenue_actual"] / df["revenue_target"], 1)

# Feature: NPS vs target gap
df["nps_gap"] = round(df["avg_nps_score"] - df["nps_target"], 1)

# Feature: cancel vs target gap
df["cancel_gap"] = round(df["cancel_rate_pct"] - df["cancel_target_pct"], 1)

# Feature: FCR vs target gap
df["fcr_gap"] = round(df["first_call_resolution_pct"] - df["fcr_target_pct"], 1)

# Feature: lead conversion rate
df["lead_conversion_pct"] = round(100.0 * df["leads_converted"] / df["leads_generated"].replace(0, np.nan), 1)

# Feature: quarter
df["quarter"] = df["month"].str[:4] + "-Q" + ((pd.to_datetime(df["month"] + "-01").dt.month - 1) // 3 + 1).astype(str)

# Feature: installs per technician (productivity)
df["installs_per_tech"] = round(df["installs_actual"] / df["technician_count"].replace(0, np.nan), 1)

print(f"\n  Attainment stats:")
print(f"    Install attainment: min={df['install_attainment_pct'].min()}%, max={df['install_attainment_pct'].max()}%")
print(f"    Revenue attainment: min={df['revenue_attainment_pct'].min()}%, max={df['revenue_attainment_pct'].max()}%")
print(f"    Installs per tech:  min={df['installs_per_tech'].min()}, max={df['installs_per_tech'].max()}")

# Save to SQLite
db_path = "data/regional_kpis.db"
if os.path.exists(db_path):
    os.remove(db_path)
conn = sqlite3.connect(db_path)
df.to_sql("kpis", conn, index=False, if_exists="replace")
row_count = pd.read_sql("SELECT COUNT(*) as cnt FROM kpis", conn).iloc[0, 0]
print(f"\n  Saved to {db_path}: {row_count} rows, {len(df.columns)} columns")
for i, col in enumerate(df.columns, 1):
    print(f"    {i:2d}. {col}")
conn.close()
print("\nDone.")
