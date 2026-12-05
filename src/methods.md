# Methods & limitations

This site is a **partial reproduction** of Childs et al. (2025): the authors' method, applied to the part of their data that is publicly available, re-implemented in Python. This page explains what was done, how it differs from the paper, and what the results can and cannot tell you.

## What was reproduced

| | Paper | This reproduction |
|---|---|---|
| Countries | 21 | 17 (the other 4 cannot be shared by their data providers) |
| Regions | 6,639 | 5,445 (82%) |
| Region-months | about 1.4 million | 1,210,374 |
| Model | Poisson, fixed effects, cubic in temperature, lags 1–3 | same |
| Software | R (`fixest`) | Python (`pyfixest`) |
| Peak temperature | 27.8 °C (26.9–29.4) | 27.4 °C (26.4–28.8) |

## The model

For region *i* in month *t*, expected dengue incidence depends on temperature and rainfall in the three months before:

```tex
\log \mathbb{E}[\text{incidence}_{i,t}] = \sum_{l=1}^{3} \sum_{d=1}^{3} \beta_{l,d}\, T_{i,t-l}^{\,d} + \sum_{l=1}^{3} \gamma_l\, P_{i,t-l} + \mu_i + \delta_{c,\text{year}} + \lambda_{c,\text{month}}
```

- **T, T², T³** (temperature, averaged from daily values) let the effect rise, peak and fall; **P** is rainfall, which enters as a straight line.
- **μ** gives every region its own baseline, so each region is only compared with itself.
- **δ** (country × year) removes shocks that hit a whole country in one year, such as epidemic years.
- **λ** (country × month) removes normal seasonal patterns.
- The model is estimated by Poisson regression, weighted by population, with standard errors clustered by country (as in the paper, "country" means country × data source).

The temperature curve adds up all nine temperature terms, and the peak is where its slope turns from positive to negative.

## How this differs from the paper

- **Fewer countries.** Mexico, Peru and Colombia, cooler countries the paper discusses, are not in the public data. There is therefore less information about cool places, and Brazil makes up 94% of the region-months.
- **Peak uncertainty.** The paper refits the model on countries drawn at random (a block bootstrap). Here, the range comes from 2,000 draws of the coefficients from their estimated uncertainty, which is quicker. A bootstrap is planned.
- **Typical temperature.** The curve is anchored at 25.1 °C (paper: 24.5 °C), the population-weighted average where dengue occurs. It is warmer because the cooler countries are missing.
- **The overview map** shows country averages calculated for this site; the paper's map shows individual regions.

## Not (yet) reproduced

How much of today's dengue is due to warming, future projections under climate scenarios, differences between groups of places, immunity effects, and the paper's simulation check.

## Limitations

- **Not a forecast.** The curves isolate temperature and rain while everything else stays the same; immunity, mosquito control and urban growth also matter.
- **Only places where dengue is common.** India, Africa, and places where dengue is just arriving are not in the data.
- **Average temperature only.** Heat extremes and day–night differences are not modelled.
- **Reported cases.** Reporting differs between countries and over time; the fixed effects remove some, not all, of this.
- **Rain as a straight line.** Very heavy rain may wash breeding sites away, which a straight line cannot show.

## Sources

- Paper: Childs, M. L., Lyberger, K., Harris, M. J., Burke, M., & Mordecai, E. A. (2025). Climate warming is expanding dengue burden in the Americas and Asia. *PNAS* 122(37). [doi.org/10.1073/pnas.2512350122](https://doi.org/10.1073/pnas.2512350122)
- Data: the authors' cleaned public data, [doi.org/10.5281/zenodo.16883975](https://doi.org/10.5281/zenodo.16883975)
- Authors' code: [github.com/marissachilds/global-dengue-temperature](https://github.com/marissachilds/global-dengue-temperature)
- This site's code: [github.com/seharmangi/dengue-climate-explorer](https://github.com/seharmangi/dengue-climate-explorer)

*Built by Sehar Irfan Mangi, MSc Data Science, TU Wien. Figures and text on this site are my own; please cite the original paper.*