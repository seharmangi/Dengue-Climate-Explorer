"""Step 19: turn the model's coefficients into the temperature-response curve,
find the peak temperature, and save small files for the website.

Mirrors response_est_se() / marginal_est_se() in the authors' functions.R and
their Fig. 2 script (16_figure2_S5_main_response.R).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_FILE = ROOT / "results" / "main_model.json"
DATA_FILE = ROOT.parent / "data" / "prepared" / "model_data.parquet"
OUT_DIR = ROOT / "src" / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PAPER_PEAK, PAPER_PEAK_CI = 27.8, (26.9, 29.4)

# 1) The temperature coefficients and their uncertainty (9 of them: T, T^2, T^3 x 3 lags)
model = json.loads(MODEL_FILE.read_text())
names = [n for n in model["coef"] if "temp" in n]
b = np.array([model["coef"][n] for n in names])
V = pd.DataFrame(model["vcov"]).loc[names, names].to_numpy()
power = np.array([int(n.split("degree")[1][0]) for n in names])   # 1, 2 or 3

# 2) Which temperatures to draw, and the anchor (where the curve is set to 0)
data = pd.read_parquet(DATA_FILE, columns=["mean_2m_air_temp_degree1", "pop", "nonzero_dengue"])
t = data["mean_2m_air_temp_degree1"]
lo, hi = np.percentile(t, [1, 99])                      # skip the rare extremes, like the paper
temps = np.round(np.arange(np.ceil(lo * 10) / 10, hi, 0.1), 1)
has_dengue = data["nonzero_dengue"].astype(bool)
anchor = round(float(np.average(t[has_dengue], weights=data["pop"][has_dengue])), 1)

# 3) Curve f(T): every coefficient times T to its power, summed over all lags
X = temps[:, None] ** power                             # one row per temperature
X_anchor = np.array([anchor])[:, None] ** power
X_curve = X - X_anchor                                  # so that f(anchor) = 0
f = X_curve @ b
f_se = np.sqrt(np.einsum("ij,jk,ik->i", X_curve, V, X_curve))

# 4) Slope f'(T): what 1 degree more does at each temperature (derivative of T^p is p*T^(p-1))
X_slope = power * temps[:, None] ** (power - 1)
slope = X_slope @ b
slope_se = np.sqrt(np.einsum("ij,jk,ik->i", X_slope, V, X_slope))

# 5) Peak: where the slope crosses from + to -
def peak_of(coefs):
    s = X_slope @ coefs
    i = np.where((s[:-1] > 0) & (s[1:] <= 0))[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return temps[i] - s[i] * (temps[i + 1] - temps[i]) / (s[i + 1] - s[i])

peak = peak_of(b)

# Uncertainty of the peak: redraw the coefficients 2,000 times from their uncertainty,
# find the peak each time, and keep the middle 95%
rng = np.random.default_rng(42)
draws = rng.multivariate_normal(b, V, size=2000)
peaks = np.array([peak_of(d) for d in draws])
share_with_peak = np.mean(~np.isnan(peaks))
peak_ci = np.nanpercentile(peaks, [2.5, 97.5])

# 6) Save for the website
curve = pd.DataFrame({
    "temp": temps,
    "f": f, "f_lo": f - 1.96 * f_se, "f_hi": f + 1.96 * f_se,
    "slope": slope, "slope_lo": slope - 1.96 * slope_se, "slope_hi": slope + 1.96 * slope_se,
    "plus_one_degree": np.exp(slope) - 1,           # e.g. 0.25 = +25% dengue for +1 degree
})
curve.round(5).to_csv(OUT_DIR / "temperature_curve.csv", index=False)

summary = {
    "peak": round(float(peak), 2),
    "peak_ci": [round(float(x), 2) for x in peak_ci],
    "share_of_draws_with_peak": round(float(share_with_peak), 3),
    "anchor": anchor,
    "temp_range": [float(temps[0]), float(temps[-1])],
    "n_obs": model["n_obs"],
    "paper": {"peak": PAPER_PEAK, "peak_ci": list(PAPER_PEAK_CI), "anchor": 24.5},
}
(OUT_DIR / "temperature_summary.json").write_text(json.dumps(summary, indent=2))

print(f"Temperatures drawn: {temps[0]} to {temps[-1]} degC (1st-99th percentile)")
print(f"Anchor (typical temperature where dengue occurs): {anchor} degC   [paper: 24.5]")
print(f"PEAK: {peak:.1f} degC  (95% range {peak_ci[0]:.1f}-{peak_ci[1]:.1f})   [paper: 27.8, 26.9-29.4]")
print(f"Share of redraws that have a peak inside the range: {share_with_peak:.0%}")
print("\nEffect of +1 degC at a few temperatures:")
for T in (18, 20, 22, 24, 26, 28, 30):
    row = curve.iloc[(curve["temp"] - T).abs().argmin()]
    print(f"  at {row.temp:4.1f} degC: {row.plus_one_degree:+.0%}")
print(f"\nSaved temperature_curve.csv and temperature_summary.json to {OUT_DIR}")