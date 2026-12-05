# Dengue & a warming climate

How much warmer is too warm for dengue? An interactive reproduction of Childs et al. (2025), *Climate warming is expanding dengue burden in the Americas and Asia* (PNAS), using the authors' public data from 17 countries.

```js
const tsum = FileAttachment("data/temperature_summary.json").json();
const curve = FileAttachment("data/temperature_curve.csv").csv({typed: true});
```

```js
// The effect of +1 °C in a cool place (18 °C), read from our curve
const cool = curve.reduce((a, b) => (Math.abs(b.temp - 18) < Math.abs(a.temp - 18) ? b : a));
```

<div class="grid grid-cols-3">
  <div class="card">
    <h2>Dengue peaks at</h2>
    <span class="big" style="color: #257de0">${tsum.peak.toFixed(1)} °C</span>
    <p>average monthly temperature. The paper found ${tsum.paper.peak} °C.</p>
  </div>
  <div class="card">
    <h2>One degree warmer, in a cool place (18 °C)</h2>
    <span class="big">${d3.format("+.0%")(cool.plus_one_degree)}</span>
    <p>more dengue. Warming matters most where it is still cool.</p>
  </div>
  <div class="card">
    <h2>Data</h2>
    <span class="big">${d3.format(".2s")(tsum.n_obs).replace("M", " million")}</span>
    <p>region-months from 5,445 regions in 17 countries.</p>
  </div>
</div>

## Explore

- **[Where dengue is common](./map):** a map of reported dengue in 17 countries, with each country's monthly history
- **[How warm is too warm?](./temperature):** the temperature–dengue curve, reproduced and compared with the paper
- **[Does rain matter too?](./rainfall):** how rain in the months before affects dengue
- **[Methods & limitations](./methods):** what was reproduced, how, and what the results cannot tell you