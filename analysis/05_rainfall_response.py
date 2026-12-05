"""Step 18: the rainfall response (the paper's Supplementary Fig. S7).

In the model, rainfall enters as a straight line (no T^2, T^3), one coefficient
per lag. This script turns those 3 coefficients into readable effects:
  - per lag: what 1 mm/day more rain, 1, 2 or 3 months earlier, does to dengue
  - combined: dengue at different rainfall levels compared with a typical month
Rainfall in the data is in metres per day (ERA5), so 1 mm/day = 0.001.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_FILE = ROOT / "results" / "main_model.json"
DATA_FILE = ROOT.parent / "data" / "prepared" / "model_data.parquet"
OUT_DIR = ROOT / "src" / "data"
MM = 0.001                                   # 1 mm/day in the data's units (m/day)

# 1) The 3 rainfall coefficients and their uncertainty
model = json.loads(MODEL_FILE.read_text())
names = [f"total_precipitation_lag{l}" for l in (1, 2, 3)]
b = np.array([model["coef"][n] for n in names])
V = pd.DataFrame(model["vcov"]).loc[names, names].to_numpy()

# 2) Effect of +1 mm/day at each lag separately
se = np.sqrt(np.diag(V))
by_lag = pd.DataFrame({
    "lag": [1, 2, 3],
    "effect": np.exp(b * MM) - 1,
    "effect_lo": np.exp((b - 1.96 * se) * MM) - 1,
    "effect_hi": np.exp((b + 1.96 * se) * MM) - 1,
})

# 3) Combined effect: rain that stays higher for all 3 months (sum of the 3 coefficients)
ones = np.ones(3)
b_sum = ones @ b
se_sum = np.sqrt(ones @ V @ ones)

# 4) Dengue across the range of rainfall, compared with a typical month
data = pd.read_parquet(DATA_FILE, columns=["total_precipitation_lag1", "pop", "nonzero_dengue"])
data = data.dropna(subset=["total_precipitation_lag1"])
rain = data["total_precipitation_lag1"] / MM                   # in mm/day
w = data["pop"]
has_dengue = data["nonzero_dengue"].astype(bool)
typical = round(float(np.average(rain[has_dengue], weights=w[has_dengue])), 1)
lo, hi = np.percentile(rain, [1, 99])
grid = np.round(np.arange(max(0, np.floor(lo * 10) / 10), hi, 0.1), 1)
diff = grid - typical
curve = pd.DataFrame({
    "rain": grid,
    "relative": np.exp(b_sum * MM * diff),
    "relative_lo": np.exp((b_sum * MM * diff) - 1.96 * se_sum * MM * np.abs(diff)),
    "relative_hi": np.exp((b_sum * MM * diff) + 1.96 * se_sum * MM * np.abs(diff)),
})

# 5) Save for the website
OUT_DIR.mkdir(parents=True, exist_ok=True)
by_lag.round(5).to_csv(OUT_DIR / "rainfall_by_lag.csv", index=False)
curve.round(5).to_csv(OUT_DIR / "rainfall_curve.csv", index=False)
summary = {
    "typical_rain": typical,
    "rain_range": [float(grid[0]), float(grid[-1])],
    "combined_effect_per_mm": round(float(np.exp(b_sum * MM) - 1), 5),
    "combined_effect_ci": [round(float(np.exp((b_sum - 1.96 * se_sum) * MM) - 1), 5),
                           round(float(np.exp((b_sum + 1.96 * se_sum) * MM) - 1), 5)],
}
(OUT_DIR / "rainfall_summary.json").write_text(json.dumps(summary, indent=2))

print(f"Typical rainfall where dengue occurs: {typical} mm/day   (range drawn {grid[0]}-{grid[-1]})")
print("\nEffect of +1 mm/day of rain:")
for r in by_lag.itertuples():
    print(f"  {r.lag} month(s) earlier: {r.effect:+.1%}  (95% range {r.effect_lo:+.1%} to {r.effect_hi:+.1%})")
print(f"  all 3 months together: {summary['combined_effect_per_mm']:+.1%}  "
      f"(95% range {summary['combined_effect_ci'][0]:+.1%} to {summary['combined_effect_ci'][1]:+.1%})")
print(f"\nSaved rainfall_by_lag.csv, rainfall_curve.csv, rainfall_summary.json to {OUT_DIR}")