# Does rain matter too?

Rain is in the model so that rainy months are not mistaken for warm months. It enters as a straight line, one effect for each of the three months before, as in the paper.

```js
const byLag = FileAttachment("data/rainfall_by_lag.csv").csv({typed: true});
const rainCurve = FileAttachment("data/rainfall_curve.csv").csv({typed: true});
const rsum = FileAttachment("data/rainfall_summary.json").json();
```

```js
const water = "#0a8f94";   // the rain colour: a deep teal
const pct = d3.format("+.1%");
```

If a month stays **1 mm/day wetter** for three months in a row, dengue changes by about **${pct(rsum.combined_effect_per_mm)}** (95% range ${pct(rsum.combined_effect_ci[0])} to ${pct(rsum.combined_effect_ci[1])}). For comparison: one extra degree at 22 °C raises dengue by about 85%. Rain is a much smaller lever than temperature.

## When does rain matter?

```js
Plot.plot({
  width,
  height: 260,
  marginLeft: 60,
  x: {type: "point", label: null, domain: [1, 2, 3], tickFormat: (d) => `${d} month${d > 1 ? "s" : ""} earlier`},
  y: {label: "↑ Change in dengue from +1 mm/day of rain", grid: true, tickFormat: "+.1%"},
  marks: [
    Plot.ruleY([0]),
    Plot.ruleX(byLag, {x: "lag", y1: "effect_lo", y2: "effect_hi", stroke: water, strokeWidth: 2}),
    Plot.dot(byLag, {x: "lag", y: "effect", r: 6, fill: water}),
    Plot.tip(byLag, Plot.pointerX({x: "lag", y: "effect",
      title: (d) => `${d.lag} month(s) earlier\n${pct(d.effect)}\n95% range: ${pct(d.effect_lo)} to ${pct(d.effect_hi)}`}))
  ]
})
```

Each dot is the best estimate; the line through it is the 95% range. Rain **one month earlier** clearly raises dengue: rain fills containers where mosquitoes breed, and about a month later there are more of them. At two and three months the ranges cross zero, so those effects may be nothing.

## Dry months and wet months

Move the slider to choose how rainy the months before are.

```js
// The slider: starts at the typical rainfall where dengue occurs
const r = view(Inputs.range(rsum.rain_range, {step: 0.1, value: rsum.typical_rain, label: "Rainfall (mm per day)"}));
```

```js
// The point on the curve closest to the slider
const rp = rainCurve.reduce((a, b) => (Math.abs(b.rain - r) < Math.abs(a.rain - r) ? b : a));
```

When the three months before have **${r.toFixed(1)} mm of rain per day** (typical: ${rsum.typical_rain}), dengue is about **${d3.format("+.0%")(rp.relative - 1)}** compared with a typical month (95% range ${d3.format("+.0%")(rp.relative_lo - 1)} to ${d3.format("+.0%")(rp.relative_hi - 1)}).

```js
Plot.plot({
  width,
  height: 300,
  marginLeft: 60,
  x: {label: "Rainfall (mm per day, monthly average) →"},
  y: {label: `↑ Dengue compared with a typical ${rsum.typical_rain} mm/day month (×)`, grid: true, tickFormat: (d) => `${d}×`},
  marks: [
    Plot.areaY(rainCurve, {x: "rain", y1: "relative_lo", y2: "relative_hi", fill: water, fillOpacity: 0.18}),
    Plot.ruleY([1], {strokeOpacity: 0.4}),
    Plot.line(rainCurve, {x: "rain", y: "relative", stroke: water, strokeWidth: 2.5}),
    Plot.ruleX([rsum.typical_rain], {strokeOpacity: 0.5, strokeDasharray: "3 3"}),
    Plot.ruleX([r], {strokeOpacity: 0.5}),
    Plot.dot([rp], {x: "rain", y: "relative", r: 6, fill: water, stroke: "white", strokeWidth: 2}),
    Plot.tip(rainCurve, Plot.pointerX({x: "rain", y: "relative",
      title: (d) => `${d.rain.toFixed(1)} mm/day\n${d.relative.toFixed(2)}× a typical month`}))
  ]
})
```

<p class="note">Because rainfall is modelled as a straight line, this curve cannot show effects such as very heavy rain washing breeding sites away. The paper does not project future rainfall, because rainfall projections are much more uncertain than temperature projections.</p>
