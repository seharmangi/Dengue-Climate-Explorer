---
title: Does rain matter too?
---

<style>
  /* The rainy header banner */
  .rain-hero {
    position: relative;
    overflow: hidden;
    border-radius: 12px;
    padding: 2.5rem 2rem;
    margin: 0 0 2rem;
    background: linear-gradient(180deg, #23313f 0%, #34607a 60%, #4f8aa3 100%);
  }
  .rain-hero h1 { color: white; margin: 0 0 0.5rem; position: relative; z-index: 1; max-width: none; }
  .rain-hero p { color: #e3f0f6; position: relative; z-index: 1; max-width: 60ch; margin: 0; }

  /* One raindrop: a thin line that fades in at the bottom */
  .rain-hero .drop {
    position: absolute;
    top: -30px;
    width: 1.5px;
    height: 18px;
    background: linear-gradient(to bottom, rgba(255,255,255,0), rgba(255,255,255,0.75));
    animation: fall linear infinite;
  }
  @keyframes fall { to { transform: translateY(320px); } }

  /* Readers who asked their computer for less motion get still drops */
  @media (prefers-reduced-motion: reduce) {
    .rain-hero .drop { animation: none; opacity: 0.35; }
  }
</style>

```js
// 70 raindrops, spread across the banner, each falling at its own speed
const drops = Array.from({length: 70}, (_, i) => html`<span class="drop" style=${
  `left:${(i * 37) % 100}%; animation-delay:${((i * 0.13) % 2).toFixed(2)}s; animation-duration:${(0.7 + (i % 5) * 0.15).toFixed(2)}s`
}></span>`);
```

<div class="rain-hero">
  ${drops}
  <h1>Does rain matter too?</h1>
  <p>The model also includes rainfall, so that rainy months are not mistaken for warm months. Rain enters as a straight line, one effect for each of the three months before, as in the paper.</p>
</div>

```js
const byLag = FileAttachment("data/rainfall_by_lag.csv").csv({typed: true});
const rainCurve = FileAttachment("data/rainfall_curve.csv").csv({typed: true});
const rsum = FileAttachment("data/rainfall_summary.json").json();
```

```js
// The rain page's colour: a deep teal, like water
const water = "#0a8f94";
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
    Plot.tip(rainCurve, Plot.pointerX({x: "rain", y: "relative",
      title: (d) => `${d.rain.toFixed(1)} mm/day\n${d.relative.toFixed(2)}× a typical month`}))
  ]
})
```

<p class="note">Because rainfall is modelled as a straight line, this curve cannot show effects such as very heavy rain washing breeding sites away. The paper does not project future rainfall, because rainfall projections are much more uncertain than temperature projections.</p>