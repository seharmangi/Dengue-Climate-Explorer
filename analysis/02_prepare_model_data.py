"""Step 17: prepare the data for the model (mirrors prep_dengue_data() in the
authors' scripts/00_utilities/functions.R).

1. Sort each region's months in order
2. Add lags: temperature and rainfall 1-4 months earlier, within each region
3. Compute incidence = cases / population (what the model explains)
4. Build countryFE = country + data source (the authors' "country" for fixed effects)
5. Drop months without case data, keep only the columns the model needs
6. Save as a fast Parquet file, OUTSIDE the website project (it is large)
"""
from pathlib import Path

import pandas as pd
import pyreadr

ROOT = Path(__file__).resolve().parents[1]           # dengue-climate-explorer/
DATA_DIR = ROOT.parent / "data" / "data"             # the Zenodo download
OUT_FILE = ROOT.parent / "data" / "prepared" / "model_data.parquet"
OUT_FILE.parent.mkdir(exist_ok=True)

df = next(iter(pyreadr.read_r(str(DATA_DIR / "dengue_temp_limited.rds")).values()))
print(f"Loaded {len(df):,} rows")

# 1) Order: country -> data source -> region -> month
df = df.sort_values(["country", "mid_year", "id", "date"]).reset_index(drop=True)

# Check: are each region's months consecutive? (A lag counts rows, so a gap
# would make "1 month earlier" point at the wrong month. The authors lag by rows too.)
month_index = pd.to_datetime(df["date"]).dt.year * 12 + pd.to_datetime(df["date"]).dt.month
step = month_index.groupby([df["country"], df["mid_year"], df["id"]]).diff()
print(f"Gaps between consecutive rows of a region: {(step > 1).sum():,}")

# 2) Lags: the same column, shifted down 1-4 rows within each region
climate = [f"mean_2m_air_temp_degree{d}" for d in (1, 2, 3)] + ["total_precipitation"]
regions = df.groupby(["country", "mid_year", "id"], sort=False)
for col in climate:
    for k in (1, 2, 3, 4):
        df[f"{col}_lag{k}"] = regions[col].shift(k)

# 3) Incidence: the outcome the model explains
df["dengue_inc"] = df["dengue_cases"] / df["pop"]

# 4) Fixed-effect groups: each country + data source counts as one "country"
df["countryFE"] = df["country"] + "_" + df["mid_year"]

# Show one region so we can see the lags work: lag1 = the row above's temperature
example = df[df["country"] == "BOL"].head(4)
print("\nLag check (Bolivia, first 4 months):")
print(example[["id", "date", "mean_2m_air_temp_degree1",
               "mean_2m_air_temp_degree1_lag1", "mean_2m_air_temp_degree1_lag2"]].to_string(index=False))

# 5) Keep months with case data, and only the columns we need
before = len(df)
df = df[df["dengue_inc"].notna()]
keep = (["country", "countryFE", "id", "date", "year", "month", "pop", "dengue_cases",
         "dengue_inc", "nonzero_dengue", "mean_2m_air_temp_degree1"]
        + [c for c in df.columns if "_lag" in c])
df = df[keep]
print(f"\nDropped {before - len(df):,} months without case data; {len(df):,} rows remain")
print(f"Data sources (countryFE): {df['countryFE'].nunique()}   Regions: {df.groupby(['countryFE', 'id']).ngroups:,}")

# 6) Save
df.to_parquet(OUT_FILE, index=False)
print(f"Saved {OUT_FILE}  ({OUT_FILE.stat().st_size / 1e6:.0f} MB)")