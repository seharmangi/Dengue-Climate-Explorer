# Where dengue is common

Average reported dengue incidence per country, calculated from the authors' public data. **Click a country** on the map, or pick one from the list, to see its monthly incidence.

```js
import * as topojson from "npm:topojson-client";
```

```js
const summary = FileAttachment("data/country_summary.csv").csv({typed: true});
const monthly = FileAttachment("data/country_monthly.csv").csv({typed: true});
const world = fetch(import.meta.resolve("npm:world-atlas/countries-50m.json")).then((r) => r.json());
```

```js
// Link data to shapes; two lookup books: by map number and by name
const countries = topojson.feature(world, world.objects.countries);
const byId = new Map(summary.map((d) => [d.map_id, d]));
const byName = new Map(summary.map((d) => [d.name, d]));
const dengue = countries.features.filter((f) => byId.has(+f.id));
```

```js
// The country picker: a dropdown that starts on Brazil
const countryInput = Inputs.select(summary.map((d) => d.name).sort(), {value: "Brazil", label: "Country"});
const selectedName = Generators.input(countryInput);
```

```js
// Everything about the selected country
const country = byName.get(selectedName);
const series = monthly.filter((d) => d.country === country.country);
const selectedShape = dengue.filter((f) => +f.id === country.map_id);
```

```js
// The map, drawn at whatever width its box has
function countryMap(width) {
  const plot = Plot.plot({
    width,
    height: width * 0.45,
    projection: {type: "equal-earth", domain: {type: "MultiPoint", coordinates: [[-100, -35], [135, 27]]}, inset: 10},
    color: {type: "log", scheme: "reds", legend: true, label: "Average dengue cases per 100,000 people per year"},
    marks: [
      Plot.geo(countries, {fill: "var(--theme-foreground-faintest)", stroke: "var(--theme-background)", strokeWidth: 0.5}),
      Plot.geo(dengue, {fill: (f) => byId.get(+f.id).annual_incidence, stroke: "#999", strokeWidth: 0.5}),
      Plot.geo(selectedShape, {stroke: "currentColor", strokeWidth: 2}),
      Plot.tip(dengue, Plot.pointer(Plot.geoCentroid({
        title: (f) => {
          const d = byId.get(+f.id);
          return `${d.name}\n${d.annual_incidence} cases per 100,000 per year\n${d.first_year}–${d.last_year}\nClick to select`;
        }
      })))
    ]
  });
  // A click on a country sets the dropdown to that country
  plot.addEventListener("click", () => {
    if (!plot.value) return;
    countryInput.value = byId.get(+plot.value.id).name;
    countryInput.dispatchEvent(new Event("input", {bubbles: true}));
  });
  return plot;
}
```

```js
// The time series of the selected country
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

<p class="note">Some data sources report case counts with decimals, probably adjusted by the original providers; totals are shown as provided.</p>

<div>${countryInput}</div>

<div class="grid grid-cols-3">
  <div class="card grid-colspan-2">${resize((width) => countryMap(width))}</div>
  <div class="card">
    <h2>${country.name}: monthly dengue incidence</h2>
    <h3>${country.first_year}–${country.last_year} · on average ${country.annual_incidence} per 100,000 per year</h3>
    ${resize((width) => countrySeries(width))}
  </div>
</div>