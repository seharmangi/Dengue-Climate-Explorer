"""
For each country: its typical (population-weighted) temperature and rainfall,
and the model's predicted change in dengue if that typical temperature rose by
0.0 to 3.0 degC (paper Eq. 6: exp(f(T + warming) - f(T)) - 1), with a 95% range.
This is a simple illustration at each country's typical temperature, not the
paper's full region-by-region projection.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_FILE = ROOT / "results" / "main_model.json"
DATA_FILE = ROOT.parent / "data" / "prepared" / "model_data.parquet"
OUT_DIR = ROOT / "src" / "data"

NAMES = {"BOL": "Bolivia", "BRA": "Brazil", "KHM": "Cambodia", "CRI": "Costa Rica",
         "SLV": "El Salvador", "HND": "Honduras", "IDN": "Indonesia", "LAO": "Laos",
         "MYS": "Malaysia", "NIC": "Nicaragua", "PAN": "Panama", "PHL": "Philippines",
         "LKA": "Sri Lanka", "TWN": "Taiwan", "THA": "Thailand", "VEN": "Venezuela", "VNM": "Vietnam"}

# 1) Temperature coefficients (9) and their uncertainty
model = json.loads(MODEL_FILE.read_text())
names = [n for n in model["coef"] if "temp" in n]
b = np.array([model["coef"][n] for n in names])
V = pd.DataFrame(model["vcov"]).loc[names, names].to_numpy()
power = np.array([int(n.split("degree")[1][0]) for n in names])

# 2) Each country's typical temperature and rainfall (weighted by population)
data = pd.read_parquet(DATA_FILE, columns=["country", "pop", "mean_2m_air_temp_degree1",
                                           "total_precipitation_lag1"])
data["country"] = data["country"].str[:3]
data = data.dropna()
countries = (data.groupby("country")
             .apply(lambda g: pd.Series({
                 "mean_temp": np.average(g["mean_2m_air_temp_degree1"], weights=g["pop"]),
                 "mean_rain": np.average(g["total_precipitation_lag1"], weights=g["pop"]) * 1000,
             }), include_groups=False)
             .reset_index())
countries["name"] = countries["country"].map(NAMES)
countries = countries.sort_values("mean_temp").round(2)

# 3) Change in dengue for 0.0-3.0 degC of warming at each country's typical temperature
temp_max = float(np.percentile(data["mean_2m_air_temp_degree1"], 99))   # edge of the data
rows = []
for c in countries.itertuples():
    for warming in np.round(np.arange(0, 3.01, 0.1), 1):
        X = (c.mean_temp + warming) ** power - c.mean_temp ** power   # f(T + w) - f(T), per coefficient
        est = X @ b
        se = np.sqrt(X @ V @ X)
        rows.append({"country": c.country, "warming": warming,
                     "effect": np.exp(est) - 1,
                     "effect_lo": np.exp(est - 1.96 * se) - 1,
                     "effect_hi": np.exp(est + 1.96 * se) - 1,
                     "beyond_data": bool(c.mean_temp + warming > temp_max)})
warming = pd.DataFrame(rows).round(4)

# 4) Save
countries[["country", "name", "mean_temp", "mean_rain"]].to_csv(OUT_DIR / "country_climate.csv", index=False)
warming.to_csv(OUT_DIR / "warming_by_country.csv", index=False)

print("Typical temperature and rainfall per country (coolest first):")
print(countries[["name", "mean_temp", "mean_rain"]].to_string(index=False))
print("\nChange in dengue for +1 degC at each country's typical temperature:")
one = warming[warming["warming"] == 1.0].merge(countries[["country", "name"]], on="country")
for r in one.sort_values("effect", ascending=False).itertuples():
    print(f"  {r.name:12s} {r.effect:+.0%}  ({r.effect_lo:+.0%} to {r.effect_hi:+.0%})")
print(f"\nSaved country_climate.csv and warming_by_country.csv to {OUT_DIR}")