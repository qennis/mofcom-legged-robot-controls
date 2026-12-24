"""Recompute the headline numbers in the ChinaTalk MOFCOM robots article from the CSVs in data/."""
import pandas as pd
D = "data/"
m = pd.read_csv(D + "models.csv")
us = m[(m.us_available == "yes") & ~m.robot_type.isin(["biped", "humanoid", "humanoid_wheeled"]) & (m.legs > 2)]
print(f"Chinese 4-legged/wheel-legged variants sold in the US: {len(us)}; controlled (base reading): {(us.controlled_base_reading == 'controlled').sum()}")
s = pd.read_csv(D + "us_sales_2025_scenarios.csv").query("reference_case == True")
print(f"2025 US sales of controlled models, reference scenarios: {s.base_units.min():.0f}-{s.base_units.max():.0f} units, ${s.narrow_usd.min()/1e6:.1f}-{s.narrow_usd.max()/1e6:.1f}M")
r = pd.read_csv(D + "us_registry_by_segment.csv"); h = pd.read_csv(D + "us_holders_of_controlled_models.csv")
print(f"US organizations in registry (excl. resellers): {r.organizations.sum()}; holding a controlled model: {len(h)} ({(~h.depends_on_B1_55C).sum()} without the B1 55C reading)")
p = pd.read_csv(D + "papers_2026_us_linked.csv")
t = lambda c: (p[c].astype(str).str.lower() == "true").sum()
print(f"2026 US-linked legged-robot papers: {len(p)}; Chinese hardware: {t('chinese')} ({t('chinese')/len(p):.0%}); controlled model (base): {t('controlled_model_base_reading')}")
j = pd.read_csv(D + "joints_sold_to_us_builders.csv")
print(f"Chinese joints sold to US builders with public specs: {len(j)}; passing both numeric tests: {(j.trips_2B905b == 'yes').sum()} -> {', '.join(j[j.trips_2B905b == 'yes'].model)}")
l = pd.read_csv(D + "us_holders_legacy_unitree.csv")
print(f"US organizations holding Unitree Go1/A1/Aliengo/B1 (feature firmware ended ~2022): {l.org.nunique()}")
