"""Step 14: summarise dengue by country for the overview map.

Reads the main dataset, adds up cases and population per country and month,
and writes two small files the website reads:
  src/data/country_monthly.csv  one row per country per month (the time series)
  src/data/country_summary.csv  one row per country (the map colours)
"""
from pathlib import Path

import pandas as pd
import pyreadr

ROOT = Path(__file__).resolve().parents[1]      # dengue-climate-explorer/
DATA_DIR = ROOT.parent / "data" / "data"        # the Zenodo download
OUT_DIR = ROOT / "src" / "data"                 # where the website reads from
OUT_DIR.mkdir(exist_ok=True)

# Country codes, names, and the numeric code the world map uses for each country
COUNTRIES = {
    "BOL": ("Bolivia", "068"), "BRA": ("Brazil", "076"), "KHM": ("Cambodia", "116"),
    "CRI": ("Costa Rica", "188"), "SLV": ("El Salvador", "222"), "HND": ("Honduras", "340"),
    "IDN": ("Indonesia", "360"), "LAO": ("Laos", "418"), "MYS": ("Malaysia", "458"),
    "NIC": ("Nicaragua", "558"), "PAN": ("Panama", "591"), "PHL": ("Philippines", "608"),
    "LKA": ("Sri Lanka", "144"), "TWN": ("Taiwan", "158"), "THA": ("Thailand", "764"),
    "VEN": ("Venezuela", "862"), "VNM": ("Vietnam", "704"),
}

df = next(iter(pyreadr.read_r(str(DATA_DIR / "dengue_temp_limited.rds")).values()))

# Keep only months where a region actually reported (cases not missing)
df = df[df["dengue_cases"].notna()].copy()
df["country"] = df["country"].str[:3]           # "LKA1" -> "LKA"
df["date"] = pd.to_datetime(df["date"])

# 1) Time series: total cases and population per country per month
monthly = (df.groupby(["country", "date"], as_index=False)
             .agg(cases=("dengue_cases", "sum"), pop=("pop", "sum")))
monthly["incidence"] = monthly["cases"] / monthly["pop"] * 100_000   # per 100,000 people
monthly["date"] = monthly["date"].dt.strftime("%Y-%m-%d")
monthly[["country", "date", "cases", "incidence"]].round(3).to_csv(
    OUT_DIR / "country_monthly.csv", index=False)

# 2) Map: one row per country, average yearly incidence over all reported months
summary = (monthly.groupby("country")
             .agg(cases=("cases", "sum"), person_months=("pop", "sum"),
                  first=("date", "min"), last=("date", "max"))
             .reset_index())
summary["annual_incidence"] = summary["cases"] / summary["person_months"] * 12 * 100_000
summary["name"] = summary["country"].map(lambda c: COUNTRIES[c][0])
summary["map_id"] = summary["country"].map(lambda c: COUNTRIES[c][1])
summary["first_year"] = summary["first"].str[:4]
summary["last_year"] = summary["last"].str[:4]
summary = summary[["country", "name", "map_id", "annual_incidence", "cases", "first_year", "last_year"]]
summary = summary.sort_values("annual_incidence", ascending=False).round(1)
summary.to_csv(OUT_DIR / "country_summary.csv", index=False)

print(summary.to_string(index=False))
print(f"\nWrote {len(monthly):,} monthly rows and {len(summary)} countries to {OUT_DIR}")