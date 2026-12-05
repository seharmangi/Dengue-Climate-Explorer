"""Step 18: fit the paper's main model (Eq. 3), mirroring the `main` model in
the authors' scripts/10_fit_main.R:

  dengue incidence ~ cubic in temperature at lags 1-3 + rainfall at lags 1-3
                     | region + country-year + country-month fixed effects
  Poisson regression, weighted by population, standard errors clustered by country

Saves the coefficients and their covariance (for confidence bands) to
results/main_model.json, a small file that goes into the repository.
"""
import json
import time
from pathlib import Path

import pandas as pd
import pyfixest as pf

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT.parent / "data" / "prepared" / "model_data.parquet"
OUT_FILE = ROOT / "results" / "main_model.json"
OUT_FILE.parent.mkdir(exist_ok=True)

# The 9 temperature terms (T, T^2, T^3 at lags 1, 2, 3) and 3 rainfall terms
temp_terms = [f"mean_2m_air_temp_degree{d}_lag{l}" for l in (1, 2, 3) for d in (1, 2, 3)]
rain_terms = [f"total_precipitation_lag{l}" for l in (1, 2, 3)]

# Load only the columns the model uses (saves memory)
cols = ["countryFE", "id", "year", "month", "pop", "dengue_inc"] + temp_terms + rain_terms
df = pd.read_parquet(DATA_FILE, columns=cols)
df["year"] = df["year"].astype(int)
df["month"] = df["month"].astype(int)
df = df.dropna()            # first 3 months of each region have no lag yet
print(f"Rows used: {len(df):,}")

formula = (f"dengue_inc ~ {' + '.join(temp_terms + rain_terms)}"
           " | countryFE:id + countryFE:year + countryFE:month")

start = time.time()
fit = pf.fepois(formula, data=df, weights="pop", vcov={"CRV1": "countryFE"},
                copy_data=False, store_data=False)
print(f"Fitted in {time.time() - start:.0f} seconds\n")
fit.summary()

coef = fit.coef()
names = list(coef.index)
vcov = pd.DataFrame(fit._vcov, index=names, columns=names)

OUT_FILE.write_text(json.dumps({
    "formula": formula,
    "n_obs": int(fit._N),
    "coef": coef.to_dict(),
    "vcov": vcov.to_dict(),
}, indent=2))
print(f"\nSaved {OUT_FILE}")