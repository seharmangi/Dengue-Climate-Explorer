---
title: Dengue and a Warming Climate
toc: false
---

<style>
  /* The title uses the full width instead of wrapping early */
  h1 { max-width: none; }

  /* Site title at the very top, above the section bar */
  .site-title { font-size: 1.4rem; font-weight: 700; margin: 0 0 0.5rem; }

  /* Map colours: light blue sea and soft land, with darker versions in dark mode */
  :root { --ocean: #dcebf5; --land: #f1eee8; --land-border: #ffffff; }
  @media (prefers-color-scheme: dark) {
    :root { --ocean: #1b2a35; --land: #3a3d42; --land-border: #2a2d31; }
  }

  /* The sticky section bar: stays at the top while you scroll */
  .story-nav {
    position: sticky; top: 0; z-index: 10;
    display: flex; flex-wrap: wrap; align-items: center; gap: 0.25rem 1.25rem;
    padding: 0.6rem 0; margin-bottom: 1.5rem;
    background: var(--theme-background);
    border-bottom: 1px solid var(--theme-foreground-faint);
    font-size: 0.95rem;
  }
  .story-nav a { color: var(--theme-foreground-muted); text-decoration: none; }
  .story-nav a:hover { color: var(--theme-foreground-focus); }

  /* Each section: room to breathe, and a small "Finding" label */
  .story-section { scroll-margin-top: 4rem; padding-top: 2.5rem; }
  .kicker { text-transform: uppercase; letter-spacing: 0.08em; font-size: 1rem; font-weight: 700; color: var(--theme-foreground-focus); margin: 0 0 0.6rem; }
  .story-section h2 { margin-top: 0; margin-bottom: 1rem; }
  .summary { font-size: 1.15rem; max-width: none; margin-top: 0; }
  .live { font-size: 1.1rem; padding: 0.6rem 0.9rem; border-left: 4px solid var(--theme-foreground-focus); background: var(--theme-background-alt); }
  details.methods { margin-top: 1rem; }

  /* Text widths: paragraphs up to 90 characters; summaries fill their whole column */
  .live, .story-section p { max-width: 90ch; }
  .story-section .summary { max-width: none; }

  /* Tighter spacing between paragraphs and blocks inside a section */
  .story-section p { margin: 0.6rem 0; }
  .story-section .grid { margin: 0.75rem 0 1rem; }

  /* Summary + "Did you know?" rows: both start at the top */
  .story-section .grid > div:has(> .summary) { align-self: start; }

  /* Margin notes ("Did you know?") beside each section's summary */
  .fact {
    align-self: start;
    padding: 0.6rem 0.9rem;
    border-left: 3px solid var(--theme-foreground-focus);
    border-radius: 0 8px 8px 0;
    background: var(--theme-background-alt);
    font-size: 0.92rem;
  }
  .fact h4 { margin: 0 0 0.3rem; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--theme-foreground-muted); }
  .fact p { margin: 0 0 0.4rem; }
  .fact .source { font-size: 0.8rem; color: var(--theme-foreground-muted); margin: 0; }
  details.methods summary { cursor: pointer; font-weight: 600; font-size: 1.05rem; }
</style>

```js
// All data for the whole page, loaded once
const summary = FileAttachment("data/country_summary.csv").csv({typed: true});
const monthly = FileAttachment("data/country_monthly.csv").csv({typed: true});
const climate = FileAttachment("data/country_climate.csv").csv({typed: true});
const warmingData = FileAttachment("data/warming_by_country.csv").csv({typed: true});
const curve = FileAttachment("data/temperature_curve.csv").csv({typed: true});
const tsum = FileAttachment("data/temperature_summary.json").json();
const byLag = FileAttachment("data/rainfall_by_lag.csv").csv({typed: true});
const rainCurve = FileAttachment("data/rainfall_curve.csv").csv({typed: true});
const rsum = FileAttachment("data/rainfall_summary.json").json();
```

```js
// Colours, number formats and small helpers used everywhere on the page
const ours = "#257de0";    // our reproduction
const paper = "#f47230";   // the paper
const water = "#0a8f94";   // rain
const muted = "#9aa3ad";   // other countries
const pct0 = d3.format("+.0%");
const pct1 = d3.format("+.1%");
const nearest = (rows, key, value) => rows.reduce((a, b) => (Math.abs(b[key] - value) < Math.abs(a[key] - value) ? b : a));
const isBeyond = (d) => String(d.beyond_data).toLowerCase() === "true";
```

```js
// The effect of +1 °C in a cool place (18 °C), for the header
const cool18 = nearest(curve, "temp", 18);
```

<p class="site-title">Dengue and a Warming Climate</p>

<nav class="story-nav">
  <a href="#where">Where dengue is</a>
  <a href="#peak">Dengue peaks around 27 °C</a>
  <a href="#cool">Warming hurts cool places most</a>
  <a href="#rain">Rain matters, but less</a>
  <a href="#paper">What else the paper found</a>
  <a href="#methods">Methods &amp; limitations</a>
  <span style="margin-left: auto;">Following: <b>${selectedName}</b></span>
</nav>

# How much warmer is too warm for dengue?

<p class="summary" style="margin-top: 1.5rem;">Dengue spreads most around <b>${tsum.peak.toFixed(1)} °C</b>. Below that, every extra degree brings more dengue, and the cooler a place is, the bigger the jump. This page reproduces the central findings of <a href="https://doi.org/10.1073/pnas.2512350122">Childs et al. (2025, <i>PNAS</i>)</a> from the authors' public data, one finding at a time. That data covers <b>17 of the paper's 21 countries</b> (the other sources don't allow re-sharing), which is the main reason some numbers here differ slightly from the paper's.</p>

<div class="grid grid-cols-3">
  <div class="card">
    <h2>Dengue peaks at</h2>
    <span class="big" style="color: #257de0">${tsum.peak.toFixed(1)} °C</span>
    <p>average monthly temperature. The paper found ${tsum.paper.peak} °C.</p>
  </div>
  <div class="card">
    <h2>One degree warmer, at 18 °C</h2>
    <span class="big">${pct0(cool18.plus_one_degree)}</span>
    <p>more dengue. Warming matters most where it is still cool.</p>
  </div>
  <div class="card">
    <h2>Data</h2>
    <span class="big">${d3.format(".2s")(tsum.n_obs).replace("M", " million")}</span>
    <p>region-months from 5,445 regions in 17 countries.</p>
  </div>
</div>

<section id="where" class="story-section">
<p class="kicker">The data</p>

## Where dengue is

<div class="grid grid-cols-3">
  <div class="grid-colspan-2">
    <p class="summary">Reported dengue differs enormously between the 17 countries: from about <b>${Math.round(summary[0].annual_incidence)}</b> cases per 100,000 people per year in ${summary[0].name} to <b>${Math.round(summary.at(-1).annual_incidence)}</b> in ${summary.at(-1).name}. Within each country, dengue rises and falls with the seasons and swings between calm and epidemic years.</p>
    <p><b>Pick a country</b> on the map or from the list. It stays selected and is followed through every chart further down.</p>
  </div>
  <aside class="fact">
    <h4>Did you know?</h4>
    <p>Brazil dominates the data: in the paper it makes up 74% of all regions, and in the public data about 94% of the region-months. The paper checked that its main result also holds without Brazil.</p>
    <p class="source">Source: Childs et al. (2025)</p>
  </aside>
</div>

```js
import * as topojson from "npm:topojson-client";
```

```js
// World map shapes, linked to our data by the map number (Brazil = 76)
const world = await fetch(import.meta.resolve("npm:world-atlas/countries-50m.json")).then((r) => r.json());
const countries = topojson.feature(world, world.objects.countries);
const byId = new Map(summary.map((d) => [d.map_id, d]));
const byName = new Map(summary.map((d) => [d.name, d]));
const dengue = countries.features.filter((f) => byId.has(+f.id));
```

```js
// The page's country picker: starts on Brazil, used by every section below
const countryInput = Inputs.select(summary.map((d) => d.name).sort(), {value: "Brazil", label: "Country"});
const selectedName = Generators.input(countryInput);
```

```js
// Everything about the selected country
const country = byName.get(selectedName);
const series = monthly.filter((d) => d.country === country.country);
const selectedShape = dengue.filter((f) => +f.id === country.map_id);
const countryClimate = climate.find((d) => d.country === country.country);
```

```js
function countryMap(width) {
  const plot = Plot.plot({
    width,
    height: width * 0.45,
    projection: {type: "equal-earth", domain: {type: "MultiPoint", coordinates: [[-100, -35], [135, 27]]}, inset: 10},
    color: {type: "log", scheme: "reds", legend: true, label: "Average dengue cases per 100,000 people per year"},
    marks: [
      Plot.sphere({fill: "var(--ocean)", stroke: "none", clip: "frame"}),
      Plot.graticule({stroke: "var(--land-border)", strokeOpacity: 0.6, clip: "frame"}),
      Plot.geo(countries, {fill: "var(--land)", stroke: "var(--land-border)", strokeWidth: 0.5, clip: "frame"}),
      Plot.geo(dengue, {fill: (f) => byId.get(+f.id).annual_incidence, stroke: "#999", strokeWidth: 0.5, clip: "frame"}),
      Plot.geo(selectedShape, {stroke: "currentColor", strokeWidth: 2, clip: "frame"}),
      Plot.tip(dengue, Plot.pointer(Plot.geoCentroid({
        title: (f) => {
          const d = byId.get(+f.id);
          return `${d.name}\n${d.annual_incidence} cases per 100,000 per year\n${d.first_year}–${d.last_year}\nClick to select`;
        }
      })))
    ]
  });
  plot.addEventListener("click", () => {
    if (!plot.value) return;
    countryInput.value = byId.get(+plot.value.id).name;
    countryInput.dispatchEvent(new Event("input", {bubbles: true}));
  });
  return plot;
}
```

```js
function countrySeries(width) {
  return Plot.plot({
    width,
    height: 300,
    marginLeft: 45,
    x: {label: null},
    y: {label: "Cases per 100,000 per month", grid: true},
    marks: [
      Plot.areaY(series, {x: "date", y: "incidence", fill: "#c0392b", fillOpacity: 0.15}),
      Plot.lineY(series, {x: "date", y: "incidence", stroke: "#c0392b", strokeWidth: 1.5}),
      Plot.ruleY([0]),
      Plot.tip(series, Plot.pointerX({
        x: "date", y: "incidence",
        title: (d) => `${d3.utcFormat("%b %Y")(d.date)}\n${d.incidence.toFixed(1)} per 100,000\n${d3.format(",")(Math.round(d.cases))} cases`
      }))
    ]
  });
}
```

<div>${countryInput}</div>

<div class="grid grid-cols-3">
  <div class="card grid-colspan-2">${resize((width) => countryMap(width))}</div>
  <div class="card">
    <h2>${country.name}: monthly dengue incidence</h2>
    <h3>${country.first_year}–${country.last_year} · on average ${country.annual_incidence} per 100,000 per year · typical month ${countryClimate.mean_temp.toFixed(1)} °C</h3>
    ${resize((width) => countrySeries(width))}
  </div>
</div>

<p class="note">Average reported incidence, calculated from the authors' public data. Some sources report case counts with decimals; totals are shown as provided.</p>
</section>

<section id="peak" class="story-section">
<p class="kicker">Finding 1</p>

## Dengue peaks around 27 °C

<div class="grid grid-cols-3">
  <div class="grid-colspan-2">
    <p class="summary">Comparing each region only with itself, month by month, dengue rises with temperature up to a peak and then falls. This reproduction finds the peak at <b style="color: #257de0">${tsum.peak.toFixed(1)} °C</b> (95% range ${tsum.peak_ci[0].toFixed(1)}–${tsum.peak_ci[1].toFixed(1)} °C); the paper found <b style="color: #f47230">${tsum.paper.peak} °C</b> (${tsum.paper.peak_ci[0]}–${tsum.paper.peak_ci[1]} °C). The two ranges almost completely overlap.</p>
  </div>
  <aside class="fact">
    <h4>Did you know?</h4>
    <p>Lab studies of mosquito and virus biology predict an optimum of about 29 °C for <i>Aedes aegypti</i>, the main dengue mosquito, and about 26 °C for the tiger mosquito <i>Aedes albopictus</i>. Real case data lands in between.</p>
    <p class="source">Source: Childs et al. (2025)</p>
  </aside>
</div>

```js
// The slider starts at the selected country's typical temperature
const t = view(Inputs.range(tsum.temp_range, {
  step: 0.1,
  value: Math.min(Math.max(countryClimate.mean_temp, tsum.temp_range[0]), tsum.temp_range[1]),
  label: "Average monthly temperature (°C)"
}));
```

```js
const pt = nearest(curve, "temp", t);
const ptCountry = nearest(curve, "temp", countryClimate.mean_temp);
```

<p class="live">At <b>${t.toFixed(1)} °C</b>, a region has about <b>${Math.exp(pt.f).toFixed(2)}×</b> the dengue of a typical ${tsum.anchor} °C month, and one more degree changes it by <b>${pct0(pt.plus_one_degree)}</b>. ${country.name}'s typical month is ${countryClimate.mean_temp.toFixed(1)} °C (marked in grey).</p>

```js
Plot.plot({
  width,
  height: 380,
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
    Plot.ruleX([countryClimate.mean_temp], {stroke: muted, strokeWidth: 1.5}),
    Plot.text([countryClimate.mean_temp], {x: (d) => d, frameAnchor: "top", dy: 6, dx: 6, textAnchor: "start", fill: "currentColor", text: () => country.name}),
    Plot.ruleX([t], {strokeOpacity: 0.5}),
    Plot.dot([pt], {x: "temp", y: (d) => Math.exp(d.f), r: 6, fill: ours, stroke: "white", strokeWidth: 2}),
    Plot.tip(curve, Plot.pointerX({x: "temp", y: (d) => Math.exp(d.f),
      title: (d) => `${d.temp.toFixed(1)} °C\n${Math.exp(d.f).toFixed(2)}× a typical month\n+1 °C here: ${pct0(d.plus_one_degree)}`}))
  ]
})
```

<p class="note">Blue: this reproduction, with its 95% band. Orange: the paper's peak. The grey line marks the selected country's typical month. The curve is drawn only where there is plenty of data (the 1st to 99th percentile of temperatures). "One more degree" here is the slope of the curve; the note under "Warming hurts cool places most" explains how it compares with the paper's Eq. 6.</p>
</section>

<section id="cool" class="story-section">
<p class="kicker">Finding 2</p>

## Warming hurts cool places most

<div class="grid grid-cols-3">
  <div class="grid-colspan-2">
    <p class="summary">Because the curve rises steeply where it is cool and flattens near the peak, the same warming has very different effects. At its typical temperature, one extra degree means <b>${pct0(nearest(curve, "temp", climate[0].mean_temp).plus_one_degree)}</b> dengue in ${climate[0].name}, the coolest country in the data, but about <b>${pct0(nearest(curve, "temp", climate.at(-1).mean_temp).plus_one_degree)}</b> in ${climate.at(-1).name}, the warmest.</p>
  </div>
  <aside class="fact">
    <h4>Did you know?</h4>
    <p>Places where dengue appears only now and then, such as parts of the USA and Europe, were not in the study. Because those places are cool, the paper notes that the effect of warming there may be even larger than shown here.</p>
    <p class="source">Source: Childs et al. (2025)</p>
  </aside>
</div>

```js
// Each country placed on the "what does +1 °C do?" line at its typical temperature
const countryPoints = climate.map((c) => ({...c, effect: nearest(curve, "temp", c.mean_temp).plus_one_degree}));
```

```js
Plot.plot({
  width,
  height: 320,
  marginLeft: 55,
  marginRight: 20,
  x: {label: "Typical monthly temperature (°C) →"},
  y: {label: "↑ Change in dengue from +1 °C", grid: true, tickFormat: "+.0%"},
  marks: [
    Plot.areaY(curve.filter((d) => d.temp >= climate[0].mean_temp - 1), {x: "temp", y1: (d) => Math.exp(d.slope_lo) - 1, y2: (d) => Math.exp(d.slope_hi) - 1, fill: ours, fillOpacity: 0.12}),
    Plot.ruleY([0]),
    Plot.line(curve.filter((d) => d.temp >= climate[0].mean_temp - 1), {x: "temp", y: "plus_one_degree", stroke: ours, strokeWidth: 2}),
    Plot.dot(countryPoints, {x: "mean_temp", y: "effect", r: (d) => (d.country === country.country ? 8 : 5),
      fill: (d) => (d.country === country.country ? ours : muted), stroke: "white", strokeWidth: 1.5}),
    Plot.text(countryPoints.filter((d) => d.country === country.country), {x: "mean_temp", y: "effect", text: "name", dy: -14, fontWeight: "bold", fill: "currentColor"}),
    Plot.tip(countryPoints, Plot.pointer({x: "mean_temp", y: "effect",
      title: (d) => `${d.name}\nTypical month: ${d.mean_temp.toFixed(1)} °C\n+1 °C: ${pct0(d.effect)} dengue`}))
  ]
})
```

Each dot is one country at its typical temperature; hover over a dot to see which. Now choose **how much warming** to apply to every country at once:

```js
const warming = view(Inputs.range([0, 3], {step: 0.1, value: 1, label: "Warming (°C)"}));
```

```js
// The 17 countries at the chosen warming, coolest at the top
const atWarming = warmingData
  .filter((d) => Math.abs(d.warming - warming) < 0.01)
  .map((d) => ({...d, ...climate.find((c) => c.country === d.country)}))
  .sort((a, b) => d3.ascending(a.mean_temp, b.mean_temp));
const mine = atWarming.find((d) => d.country === country.country);

// The selected country's +1 °C, counted both ways (for the note under the bars)
const oneDegreeExact = warmingData.find((d) => d.country === country.country && Math.abs(d.warming - 1) < 0.01);
const oneDegreeSlope = nearest(curve, "temp", countryClimate.mean_temp).plus_one_degree;
```

<p class="live">With <b>${warming.toFixed(1)} °C</b> of warming, dengue in ${country.name} (typical month ${mine.mean_temp.toFixed(1)} °C) would change by about <b>${pct0(mine.effect)}</b> (95% range ${pct0(mine.effect_lo)} to ${pct0(mine.effect_hi)})${isBeyond(mine) ? ", but this pushes it beyond the temperatures in the data, so treat it with caution" : ""}.</p>

```js
Plot.plot({
  width,
  height: 34 * atWarming.length + 40,
  marginLeft: 150,
  marginRight: 60,
  x: {label: `Change in dengue with +${warming.toFixed(1)} °C →`, grid: true, tickFormat: "+.0%"},
  y: {label: null, domain: atWarming.map((d) => `${d.name} (${d.mean_temp.toFixed(1)} °C)`)},
  marks: [
    Plot.ruleX([0]),
    Plot.barX(atWarming, {
      y: (d) => `${d.name} (${d.mean_temp.toFixed(1)} °C)`, x: "effect",
      fill: (d) => (d.country === country.country ? ours : muted),
      fillOpacity: (d) => (isBeyond(d) ? 0.35 : 0.85)
    }),
    Plot.ruleY(atWarming, {y: (d) => `${d.name} (${d.mean_temp.toFixed(1)} °C)`, x1: "effect_lo", x2: "effect_hi", stroke: "currentColor", strokeOpacity: 0.5}),
    Plot.text(atWarming, {y: (d) => `${d.name} (${d.mean_temp.toFixed(1)} °C)`, x: "effect_hi", text: (d) => pct0(d.effect), dx: 6, textAnchor: "start", fontSize: 11}),
    Plot.tip(atWarming, Plot.pointerY({y: (d) => `${d.name} (${d.mean_temp.toFixed(1)} °C)`, x: "effect",
      title: (d) => `${d.name}\n+${warming.toFixed(1)} °C: ${pct0(d.effect)}\n95% range: ${pct0(d.effect_lo)} to ${pct0(d.effect_hi)}${isBeyond(d) ? "\nBeyond the data: use with caution" : ""}`}))
  ]
})
```

<p class="note">Countries are sorted from coolest (top) to warmest. Faded bars: the warming pushes that country beyond the temperatures in the data. A simple illustration at each country's typical temperature, using the paper's formula (Eq. 6); the paper itself works region by region and month by month.</p>

<p class="note"><b>Why "one more degree" can show two numbers.</b> The temperature curve and the dots above use the curve's slope at a country's typical temperature: how fast dengue is changing at exactly that point. The bars use the paper's Eq. 6: the change over a whole degree, from that temperature to one degree warmer. Because the curve flattens as it warms, the whole-degree change is a little smaller. For ${country.name}: <b>${pct0(oneDegreeSlope)}</b> by the slope, <b>${pct0(oneDegreeExact.effect)}</b> over a whole degree.</p>
</section>

<section id="rain" class="story-section">
<p class="kicker">Finding 3</p>

## Rain matters, but less

<div class="grid grid-cols-3">
  <div class="grid-colspan-2">
    <p class="summary">Rain in the month before raises dengue by about <b>${pct1(byLag[0].effect)}</b> for every extra millimetre per day (95% range ${pct1(byLag[0].effect_lo)} to ${pct1(byLag[0].effect_hi)}): rain fills the containers where mosquitoes breed. Two and three months later the effect is smaller and uncertain. Compared with temperature, rain is a small lever.</p>
  </div>
  <aside class="fact">
    <h4>Did you know?</h4>
    <p><i>Aedes</i> mosquitoes lay their eggs on the walls of containers that hold water: buckets, tyres, vases. The eggs survive drying out for up to 8 months and hatch when rain covers them; an egg becomes a biting adult in 7–10 days.</p>
    <p class="source">Source: <a href="https://www.cdc.gov/mosquitoes/about/life-cycles/aedes.html">US CDC</a></p>
  </aside>
</div>

```js
Plot.plot({
  width,
  height: 240,
  marginLeft: 60,
  x: {type: "point", label: null, domain: [1, 2, 3], tickFormat: (d) => `${d} month${d > 1 ? "s" : ""} earlier`},
  y: {label: "↑ Change in dengue from +1 mm/day of rain", grid: true, tickFormat: "+.1%"},
  marks: [
    Plot.ruleY([0]),
    Plot.ruleX(byLag, {x: "lag", y1: "effect_lo", y2: "effect_hi", stroke: water, strokeWidth: 2}),
    Plot.dot(byLag, {x: "lag", y: "effect", r: 6, fill: water}),
    Plot.tip(byLag, Plot.pointerX({x: "lag", y: "effect",
      title: (d) => `${d.lag} month(s) earlier\n${pct1(d.effect)}\n95% range: ${pct1(d.effect_lo)} to ${pct1(d.effect_hi)}`}))
  ]
})
```

```js
// The rain slider starts at the selected country's typical rainfall
const r = view(Inputs.range(rsum.rain_range, {
  step: 0.1,
  value: Math.min(Math.max(countryClimate.mean_rain, rsum.rain_range[0]), rsum.rain_range[1]),
  label: "Rainfall in the months before (mm per day)"
}));
```

```js
const rp = nearest(rainCurve, "rain", r);
```

<p class="live">With <b>${r.toFixed(1)} mm of rain per day</b> in the three months before, dengue is about <b>${pct0(rp.relative - 1)}</b> compared with a typical ${rsum.typical_rain} mm/day month (95% range ${pct0(rp.relative_lo - 1)} to ${pct0(rp.relative_hi - 1)}). ${country.name} typically gets ${countryClimate.mean_rain.toFixed(1)} mm/day (marked in grey).</p>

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
    Plot.ruleX([countryClimate.mean_rain], {stroke: muted, strokeWidth: 1.5}),
    Plot.text([countryClimate.mean_rain], {x: (d) => d, frameAnchor: "top", dy: 6, dx: 6, textAnchor: "start", fill: "currentColor", text: () => country.name}),
    Plot.ruleX([r], {strokeOpacity: 0.5}),
    Plot.dot([rp], {x: "rain", y: "relative", r: 6, fill: water, stroke: "white", strokeWidth: 2}),
    Plot.tip(rainCurve, Plot.pointerX({x: "rain", y: "relative",
      title: (d) => `${d.rain.toFixed(1)} mm/day\n${d.relative.toFixed(2)}× a typical month`}))
  ]
})
```

<p class="note">Rain is modelled as a straight line, as in the paper, so this cannot show effects such as very heavy rain washing breeding sites away. The paper does not project future rainfall, because rainfall projections are much more uncertain than temperature projections.</p>
</section>

<section id="paper" class="story-section">
<p class="kicker">Beyond this reproduction</p>

## What else the paper found

<div class="grid grid-cols-3">
  <div class="grid-colspan-2">
    <p class="summary">Using climate models, the paper also estimates how much of today's dengue is already due to warming, and how much more is coming. These numbers are <b>the paper's</b>, not yet reproduced here; the public data includes the climate-model files needed, so they are the next step of this project.</p>
  </div>
  <aside class="fact">
    <h4>Did you know?</h4>
    <p>Many dengue cases are never reported. The paper estimates that warming adds about 260,000 <i>reported</i> cases a year in the study countries, or about 4.6 million once unreported cases are counted.</p>
    <p class="source">Source: Childs et al. (2025)</p>
  </aside>
</div>

<div class="grid grid-cols-3">
  <div class="card">
    <h2>Already due to warming</h2>
    <span class="big" style="color: #f47230">18%</span>
    <p>of current dengue across the paper's 21 countries (95% range 11–27%), and 30–40% in cooler areas of Bolivia, Peru, Mexico, Brazil and Colombia.</p>
  </div>
  <div class="card">
    <h2>By 2040–2059</h2>
    <span class="big" style="color: #f47230">+49% to +76%</span>
    <p>more dengue across the 21 countries from temperature alone, under low- and high-emission scenarios.</p>
  </div>
  <div class="card">
    <h2>People at highest risk</h2>
    <span class="big" style="color: #f47230">262 million</span>
    <p>people in the 21 countries live where dengue is expected to more than double by mid-century under the high-emission scenario.</p>
  </div>
</div>
</section>

<section id="methods" class="story-section">
<p class="kicker">How this was done</p>

## Methods & limitations

This site is a **partial reproduction** of Childs et al. (2025): the authors' method, applied to the part of their data that is publicly available, re-implemented in Python.

<details class="methods">
<summary>What was reproduced, compared with the paper</summary>

| | Paper | This reproduction |
|---|---|---|
| Countries | 21 | 17 (the other 4 cannot be shared by their data providers) |
| Regions | 6,639 | 5,445 (82%) |
| Region-months | 1,407,366 | 1,210,374 |
| Model | Poisson, fixed effects, cubic in temperature, lags 1–3 | same |
| Software | R (`fixest`) | Python (`pyfixest`) |
| Peak temperature | 27.8 °C (26.9–29.4) | 27.4 °C (26.4–28.8) |

</details>

<details class="methods">
<summary>The model</summary>

For region *i* in month *t*, expected dengue incidence depends on temperature and rainfall in the three months before:

```tex
\log \mathbb{E}[\text{incidence}_{i,t}] = \sum_{l=1}^{3} \sum_{d=1}^{3} \beta_{l,d}\, T_{i,t-l}^{\,d} + \sum_{l=1}^{3} \gamma_l\, P_{i,t-l} + \mu_i + \delta_{c,\text{year}} + \lambda_{c,\text{month}}
```

- **T, T², T³** (temperature, averaged from daily values) let the effect rise, peak and fall; **P** is rainfall, which enters as a straight line.
- **μ** gives every region its own baseline, so each region is only compared with itself.
- **δ** (country × year) removes shocks that hit a whole country in one year, such as epidemic years.
- **λ** (country × month) removes normal seasonal patterns.
- Estimated by Poisson regression, weighted by population, with standard errors clustered by country (as in the paper, "country" means country × data source).

</details>

<details class="methods">
<summary>How this differs from the paper</summary>

- **Fewer countries.** The public data covers 17 of the paper's 21 countries, because some original sources restrict further sharing. The missing four are Colombia, the Dominican Republic, Mexico and Peru. Colombia, Mexico and Peru have the cooler regions the paper highlights, so there is less information about cool places here, and Brazil makes up most of the data.
- **Peak uncertainty.** The paper refits the model on countries drawn at random (a block bootstrap). Here, the range comes from 2,000 draws of the coefficients from their estimated uncertainty. A bootstrap is planned.
- **Typical temperature.** The curve is anchored at ${tsum.anchor} °C (paper: ${tsum.paper.anchor} °C), the population-weighted average where dengue occurs; it is warmer because the cooler countries are missing.
- **Country-level summaries.** The map and the warming chart use country averages calculated for this site; the paper works region by region.

</details>

<details class="methods">
<summary>Limitations</summary>

- **Not a forecast.** The curves isolate temperature and rain while everything else stays the same; immunity, mosquito control and urban growth also matter.
- **Only places where dengue is common.** India, Africa, and places where dengue is just arriving are not in the data.
- **Average temperature only.** Heat extremes and day–night differences are not modelled.
- **Reported cases.** Reporting differs between countries and over time; the fixed effects remove some, not all, of this.

</details>

<details class="methods">
<summary>Sources</summary>

- Paper: Childs, M. L., Lyberger, K., Harris, M. J., Burke, M., & Mordecai, E. A. (2025). Climate warming is expanding dengue burden in the Americas and Asia. *PNAS* 122(37). [doi.org/10.1073/pnas.2512350122](https://doi.org/10.1073/pnas.2512350122)
- Data: the authors' public data, [doi.org/10.5281/zenodo.16883976](https://doi.org/10.5281/zenodo.16883976)
- Authors' code: [github.com/marissachilds/global-dengue-temperature](https://github.com/marissachilds/global-dengue-temperature)
- This site's code: [github.com/seharmangi/Dengue-Climate-Explorer](https://github.com/seharmangi/Dengue-Climate-Explorer)

</details>

<p class="note">Built by Sehar Irfan Mangi, MSc Data Science, TU Wien. Figures and text on this site are my own; please cite the original paper.</p>
</section>