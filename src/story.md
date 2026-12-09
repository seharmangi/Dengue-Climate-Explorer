---
title: Dengue & a warming climate
toc: false
---

<style>
  /* The sticky section bar: stays at the top while you scroll */
  .story-nav {
    position: sticky; top: 0; z-index: 10;
    display: flex; flex-wrap: wrap; gap: 0.25rem 1.25rem;
    padding: 0.6rem 0; margin-bottom: 1.5rem;
    background: var(--theme-background);
    border-bottom: 1px solid var(--theme-foreground-faint);
    font-size: 0.95rem;
  }
  .story-nav a { color: var(--theme-foreground-muted); text-decoration: none; }
  .story-nav a:hover { color: var(--theme-foreground-focus); }

  /* Each section: room to breathe, and a small "Finding" label */
  .story-section { scroll-margin-top: 4rem; padding-top: 2.5rem; }
  .kicker { text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.8rem; font-weight: 600; color: var(--theme-foreground-focus); margin: 0; }
  .summary { font-size: 1.15rem; max-width: 62ch; }
  .todo { color: var(--theme-foreground-faint); font-style: italic; }
</style>

<nav class="story-nav">
  <a href="#where">Where dengue is</a>
  <a href="#peak">Peak temperature</a>
  <a href="#cool">Cool places</a>
  <a href="#rain">Rain</a>
  <a href="#paper">What else the paper found</a>
  <a href="#methods">Methods</a>
</nav>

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
// Colours and number formats used everywhere on the page
const ours = "#257de0";    // our reproduction
const paper = "#f47230";   // the paper
const water = "#0a8f94";   // rain
const pct0 = d3.format("+.0%");
const pct1 = d3.format("+.1%");
```

```js
// The effect of +1 °C in a cool place (18 °C), for the header
const cool18 = curve.reduce((a, b) => (Math.abs(b.temp - 18) < Math.abs(a.temp - 18) ? b : a));
```

# How much warmer is too warm for dengue?

<p class="summary">Dengue spreads most around <b>${tsum.peak.toFixed(1)} °C</b>. Below that, every extra degree brings more dengue, and the cooler a place is, the bigger the jump. This page reproduces the central findings of <a href="https://doi.org/10.1073/pnas.2512350122">Childs et al. (2025, <i>PNAS</i>)</a> from the authors' public data, one finding at a time.</p>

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

<p class="todo">Map, country picker and time series: Step 24.</p>
</section>

<section id="peak" class="story-section">
<p class="kicker">Finding 1</p>

## Dengue peaks around 27 °C

<p class="todo">Temperature curve with slider: Step 25.</p>
</section>

<section id="cool" class="story-section">
<p class="kicker">Finding 2</p>

## Warming hurts cool places most

<p class="todo">Warming slider and country chart: Step 26.</p>
</section>

<section id="rain" class="story-section">
<p class="kicker">Finding 3</p>

## Rain matters, but less

<p class="todo">Rain charts with slider: Step 27.</p>
</section>

<section id="paper" class="story-section">
<p class="kicker">Beyond this reproduction</p>

## What else the paper found

<p class="todo">The paper's attribution and projection results: Step 28.</p>
</section>

<section id="methods" class="story-section">
<p class="kicker">How this was done</p>

## Methods & limitations

<p class="todo">Folded-away methods and limitations: Step 29.</p>
</section>