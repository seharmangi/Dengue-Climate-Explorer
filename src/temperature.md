## How much warmer is too warm?

```js
// Data from analysis/04_temperature_curve.py
const curve = FileAttachment("data/temperature_curve.csv").csv({typed: true});
const tsum = FileAttachment("data/temperature_summary.json").json();
```

```js
// Two colours used in every chart: blue = our reproduction, orange = the paper
const ours = "#257de0";
const paper = "#f47230";
```

<div class="grid grid-cols-3">
  <div class="card">
    <h2>Peak temperature: this reproduction</h2>
    <span class="big" style="color: #257de0">${tsum.peak.toFixed(1)} °C</span>
    <p>95% range ${tsum.peak_ci[0].toFixed(1)}–${tsum.peak_ci[1].toFixed(1)} °C</p>
  </div>
  <div class="card">
    <h2>Peak temperature: paper</h2>
    <span class="big" style="color: #f47230">${tsum.paper.peak} °C</span>
    <p>95% range ${tsum.paper.peak_ci[0]}–${tsum.paper.peak_ci[1]} °C</p>
  </div>
  <div class="card">
    <h2>Region-months analysed</h2>
    <span class="big">${d3.format(",")(tsum.n_obs)}</span>
    <p>17 of the paper's 21 countries</p>
  </div>
</div>

Dengue rises with temperature up to a peak, then falls. Move the slider to see what one extra degree does at different temperatures.

```js
// The slider: starts at the typical temperature where dengue occurs
const t = view(Inputs.range(tsum.temp_range, {step: 0.1, value: tsum.anchor, label: "Average monthly temperature (°C)"}));
```

```js
// The point on the curve closest to the slider
const pt = curve.reduce((a, b) => (Math.abs(b.temp - t) < Math.abs(a.temp - t) ? b : a));
```

In a place where the average month is **${t.toFixed(1)} °C**, one degree of warming changes dengue by about **${d3.format("+.0%")(pt.plus_one_degree)}**.

```js
// Chart 1: the curve, shown as "times as much dengue as in a typical month"
Plot.plot({
  width,
  height: 360,
  marginLeft: 55,
  x: {label: "Average monthly temperature (°C) →"},
  y: {type: "log", label: `↑ Dengue compared with a typical ${tsum.anchor} °C month (×)`, grid: true, tickFormat: (d) => `${d}×`},
  marks: [
    Plot.areaY(curve, {x: "temp", y1: (d) => Math.exp(d.f_lo), y2: (d) => Math.exp(d.f_hi), fill: ours, fillOpacity: 0.15}),
    Plot.ruleY([1], {strokeOpacity: 0.4}),
    Plot.line(curve, {x: "temp", y: (d) => Math.exp(d.f), stroke: ours, strokeWidth: 2.5}),
    Plot.ruleX([tsum.paper.peak], {stroke: paper, strokeWidth: 2, strokeDasharray: "5 4"}),
    Plot.text([tsum.paper.peak], {x: (d) => d, frameAnchor: "bottom", dy: -6, dx: 6, textAnchor: "start", fill: paper, text: () => `Paper's peak ${tsum.paper.peak} °C`}),
    Plot.ruleX([tsum.peak], {stroke: ours, strokeWidth: 1.5, strokeDasharray: "2 3"}),
    Plot.text([tsum.peak], {x: (d) => d, frameAnchor: "top", dy: 6, dx: -6, textAnchor: "end", fill: ours, text: () => `Our peak ${tsum.peak.toFixed(1)} °C`}),
    Plot.ruleX([t], {strokeOpacity: 0.5}),
    Plot.dot([pt], {x: "temp", y: (d) => Math.exp(d.f), r: 6, fill: ours, stroke: "white", strokeWidth: 2}),
    Plot.tip(curve, Plot.pointerX({x: "temp", y: (d) => Math.exp(d.f),
      title: (d) => `${d.temp.toFixed(1)} °C\n${Math.exp(d.f).toFixed(2)}× a typical month\n+1 °C here: ${d3.format("+.0%")(d.plus_one_degree)}`}))
  ]
})
```

```js
// Chart 2: the slope, i.e. what +1 °C does at each temperature
Plot.plot({
  width,
  height: 260,
  marginLeft: 55,
  x: {label: "Average monthly temperature (°C) →"},
  y: {label: "↑ Change in dengue from +1 °C", grid: true, tickFormat: "+.0%"},
  marks: [
    Plot.areaY(curve, {x: "temp", y1: (d) => Math.exp(d.slope_lo) - 1, y2: (d) => Math.exp(d.slope_hi) - 1, fill: ours, fillOpacity: 0.15}),
    Plot.ruleY([0]),
    Plot.line(curve, {x: "temp", y: "plus_one_degree", stroke: ours, strokeWidth: 2.5}),
    Plot.ruleX([tsum.paper.peak], {stroke: paper, strokeWidth: 2, strokeDasharray: "5 4"}),
    Plot.ruleX([t], {strokeOpacity: 0.5}),
    Plot.dot([pt], {x: "temp", y: "plus_one_degree", r: 6, fill: ours, stroke: "white", strokeWidth: 2})
  ]
})
```

Blue: this reproduction on the public data, with its 95% band. Orange dashed line: the peak reported in the paper. Above the zero line, warming adds dengue; below it, warming slightly reduces it.