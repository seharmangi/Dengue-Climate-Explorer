# Dengue &amp; a warming climate

How much warmer is too warm for dengue? 
An interactive reproduction of Childs et al. (2025).

## Where dengue is most common


```js
// Tools: topojson turns the compact world map file into country shapes
import * as topojson from "npm:topojson-client";
```

```js
// Data: our two Python files, plus a world map from the "world-atlas" package
const summary = FileAttachment("data/country_summary.csv").csv({typed: true});
const monthly = FileAttachment("data/country_monthly.csv").csv({typed: true});
const world = fetch(import.meta.resolve("npm:world-atlas/countries-50m.json")).then((r) => r.json());
```

```js
// Link data to shapes: every country shape has a number id (Brazil = 76)
const countries = topojson.feature(world, world.objects.countries);
const byId = new Map(summary.map((d) => [d.map_id, d]));
const dengue = countries.features.filter((f) => byId.has(+f.id));
```

```js
// The map: grey world, our 17 countries coloured by incidence (darker = more dengue)
const hovered = view(Plot.plot({
  width,
  height: width * 0.42,
  projection: {type: "equal-earth", domain: {type: "MultiPoint", coordinates: [[-100, -35], [135, 27]]}, inset: 10},
  color: {type: "log", scheme: "reds", legend: true, label: "Average dengue cases per 100,000 people per year"},
  marks: [
    Plot.geo(countries, {fill: "#e8e6e1", stroke: "white", strokeWidth: 0.5}),
    Plot.geo(dengue, {fill: (f) => byId.get(+f.id).annual_incidence, stroke: "#999", strokeWidth: 0.5}),
    Plot.geo(dengue, Plot.pointer(Plot.geoCentroid({stroke: "black", strokeWidth: 1.5}))),
    Plot.tip(dengue, Plot.pointer(Plot.geoCentroid({
      title: (f) => {
        const d = byId.get(+f.id);
        return `${d.name}\n${d.annual_incidence} cases per 100,000 per year\n${d.first_year}–${d.last_year}`;
      }
    })))
  ]
}));
```

```js
// Which country to show: the one under the mouse, otherwise Brazil (76)
const country = hovered ? byId.get(+hovered.id) : byId.get(76);
const series = monthly.filter((d) => d.country === country.country);
```

### ${country.name}: monthly dengue incidence, ${country.first_year}–${country.last_year}

```js
Plot.plot({
  width,
  height: 260,
  marginLeft: 50,
  x: {label: null},
  y: {label: "Cases per 100,000 people per month", grid: true},
  marks: [
    Plot.areaY(series, {x: "date", y: "incidence", fill: "#c0392b", fillOpacity: 0.15}),
    Plot.lineY(series, {x: "date", y: "incidence", stroke: "#c0392b", strokeWidth: 1.5}),
    Plot.ruleY([0]),
    Plot.tip(series, Plot.pointerX({
      x: "date", y: "incidence",
      title: (d) => `${d3.utcFormat("%b %Y")(d.date)}\n${d.incidence.toFixed(1)} per 100,000\n${d3.format(",")(Math.round(d.cases))} cases`
    }))
  ]
})
```
