import pandas as pd
import numpy as np
import sqlite3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

db_path = "data/regional_kpis.db"
vis_path = "visuals"
conn = sqlite3.connect(db_path)
sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 150

def run_query(f):
    with open(f, "r") as fh:
        return pd.read_sql_query(fh.read(), conn)

# ---- Q01: District Scorecard ----
print("Q01: District Scorecard")
df1 = run_query("queries/01_district_scorecard.sql")
print(df1.to_string(index=False))

fig, ax = plt.subplots(figsize=(12, 7))
df1s = df1.sort_values("total_revenue", ascending=True)
qcolors = {1: "#2ecc71", 2: "#3498db", 3: "#f39c12", 4: "#e74c3c"}
colors = [qcolors[q] for q in df1s["performance_quartile"]]
ax.barh(df1s["district"], df1s["total_revenue"] / 1e6, color=colors, edgecolor="white")
ax.set_xlabel("Total Revenue ($M)", fontsize=12)
ax.set_title("District Revenue Ranking by Performance Quartile", fontsize=13, fontweight="bold")
ax.axvline(x=df1s["total_revenue"].mean() / 1e6, color="gray", linestyle="--", alpha=0.5)
from matplotlib.patches import Patch
legend_items = [Patch(facecolor=qcolors[q], label=f"Q{q}") for q in [1, 2, 3, 4]]
ax.legend(handles=legend_items, title="Quartile", loc="lower right")
plt.tight_layout()
plt.savefig(f"{vis_path}/01_district_scorecard.png")
plt.close()
print("  -> Saved 01\n")

# ---- Q02: Region Comparison ----
print("Q02: Region Comparison")
df2 = run_query("queries/02_region_comparison.sql")
print(df2.to_string(index=False))

fig, axes = plt.subplots(1, 3, figsize=(14, 5))
metrics = [("install_attain", "Install Attainment %"), ("nps", "Avg NPS Score"), ("cancel_rate", "Cancel Rate %")]
region_colors = {"East": "#3498db", "Southeast": "#2ecc71", "West": "#e74c3c"}
for ax_i, (col, title) in enumerate(metrics):
    ax = axes[ax_i]
    bars = ax.bar(df2["region"], df2[col], color=[region_colors[r] for r in df2["region"]], edgecolor="white")
    ax.set_title(title, fontsize=11, fontweight="bold")
    for bar, val in zip(bars, df2[col]):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f"{val}", ha="center", fontsize=10)
fig.suptitle("Regional KPI Comparison", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{vis_path}/02_region_comparison.png")
plt.close()
print("  -> Saved 02\n")

# ---- Q03: Seasonal Pattern ----
print("Q03: Seasonal Pattern")
df3 = run_query("queries/03_seasonal_pattern.sql")
print(df3.to_string(index=False))

fig, ax1 = plt.subplots(figsize=(12, 6))
x = np.arange(len(df3))
ax1.bar(x, df3["total_revenue"] / 1e6, 0.6, color="#3498db", alpha=0.7, label="Monthly Revenue ($M)")
ax1.axhline(y=df3["annual_avg_revenue"].iloc[0] / 1e6, color="red", linestyle="--", linewidth=1.5, label="Annual Avg")
ax1.set_xticks(x)
ax1.set_xticklabels([m[-2:] for m in df3["month"]], fontsize=10)
ax1.set_xlabel("Month (2023)", fontsize=12)
ax1.set_ylabel("Revenue ($M)", fontsize=12)
ax1.set_title("Seasonal Revenue Pattern — Summer Peak, Winter Dip", fontsize=13, fontweight="bold")
ax2 = ax1.twinx()
ax2.plot(x, df3["avg_install_attain"], "o-", color="#2ecc71", linewidth=2, label="Install Attainment %")
ax2.set_ylabel("Install Attainment (%)", fontsize=12)
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
plt.tight_layout()
plt.savefig(f"{vis_path}/03_seasonal_pattern.png")
plt.close()
print("  -> Saved 03\n")

# ---- Q04: Underperformers ----
print("Q04: Underperformers")
df4 = run_query("queries/04_underperformers.sql")
print(df4.to_string(index=False))

fig, ax = plt.subplots(figsize=(12, 7))
df4s = df4.head(17).sort_values("rev_attain", ascending=False)
colors = ["#e74c3c" if v < 90 else "#f39c12" if v < 100 else "#2ecc71" for v in df4s["rev_attain"]]
ax.barh(df4s["district"] + " (" + df4s["region"] + ")", df4s["rev_attain"], color=colors, edgecolor="white")
ax.axvline(x=100, color="black", linestyle="--", linewidth=1.5, label="Target (100%)")
ax.set_xlabel("Revenue Attainment (%)", fontsize=12)
ax.set_title("District Revenue Attainment vs Target", fontsize=13, fontweight="bold")
ax.legend()
for i, (val, missed) in enumerate(zip(df4s["rev_attain"], df4s["pct_months_missed"])):
    ax.text(val + 0.5, i, f"{val}% | {missed:.0f}% months missed", va="center", fontsize=8)
plt.tight_layout()
plt.savefig(f"{vis_path}/04_underperformers.png")
plt.close()
print("  -> Saved 04\n")

# ---- Q05: Tech Productivity ----
print("Q05: Tech Productivity")
df5 = run_query("queries/05_tech_productivity.sql")
print(df5.to_string(index=False))

fig, ax = plt.subplots(figsize=(10, 7))
qcolors = {1: "#2ecc71", 2: "#3498db", 3: "#f39c12", 4: "#e74c3c"}
c = [qcolors[q] for q in df5["efficiency_quartile"]]
ax.scatter(df5["avg_installs_per_tech"], df5["revenue_per_tech"] / 1000,
           s=df5["avg_tech_count"] * 12, c=c, alpha=0.75, edgecolors="white", linewidth=1.5)
for _, row in df5.iterrows():
    ax.annotate(row["district"], (row["avg_installs_per_tech"], row["revenue_per_tech"] / 1000),
                fontsize=8, ha="center", va="bottom")
ax.set_xlabel("Avg Installs per Technician", fontsize=12)
ax.set_ylabel("Revenue per Technician ($K)", fontsize=12)
ax.set_title("Technician Productivity: Installs vs Revenue per Tech", fontsize=13, fontweight="bold")
legend_items = [Patch(facecolor=qcolors[q], label=f"Q{q}") for q in [1, 2, 3, 4]]
ax.legend(handles=legend_items, title="Efficiency Quartile", loc="lower right")
plt.tight_layout()
plt.savefig(f"{vis_path}/05_tech_productivity.png")
plt.close()
print("  -> Saved 05\n")

conn.close()
print("ALL 5 QUERIES + CHARTS COMPLETE")
for f in sorted(os.listdir(vis_path)):
    print(f"  [OK] {vis_path}/{f}")
