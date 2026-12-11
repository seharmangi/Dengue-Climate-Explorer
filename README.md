# Dengue and a Warming Climate

**Live site: https://seharmangi.github.io/Dengue-Climate-Explorer/**

An interactive, partial reproduction of **Childs et al. (2025)**, [*Climate warming is expanding dengue burden in the Americas and Asia*](https://doi.org/10.1073/pnas.2512350122) (PNAS), built from the authors' publicly available data, which covers 17 of the paper's 21 countries. This project is a work in progress.

## Result

Using the public data from 17 of the paper's 21 countries (1,210,374 region-months), the paper's main model gives a peak temperature for dengue of **27.4 °C** (95% range 26.4–28.8 °C), compared with **27.8 °C** (26.9–29.4 °C) in the paper. Warming has the largest effect in cooler places: at 18 °C, one extra degree is associated with more than twice as much dengue.

## What's on the site

One scrollable page, one finding at a time:

- **Where dengue is**: a map of reported dengue incidence; click a country to follow it through every chart
- **Dengue peaks around 27 °C**: the reproduced temperature–dengue curve with a slider, compared with the paper
- **Warming hurts cool places most**: what 0–3 °C of warming does in each of the 17 countries
- **Rain matters, but less**: the rainfall response, with a slider
- **What else the paper found**: the paper's climate attribution and projections (not yet reproduced)
- **Methods & limitations**: the model, how this reproduction differs from the paper, and what it cannot claim

## How it's built

```
analysis/            Python: data preparation and model (runs once, on a laptop)
  00_inspect.py                 look at the data
  01_country_summary.py         incidence per country (map)
  02_prepare_model_data.py      lags, incidence, fixed-effect groups
  03_fit_main_model.py          the paper's Poisson fixed-effects model
  04_temperature_curve.py       curve, slope, peak temperature
  05_rainfall_response.py       rainfall effects
  06_country_warming.py         effect of 0–3 °C warming per country
results/             model coefficients (small JSON)
src/                 the website (Observable Framework)
  data/                         small result files the site reads
```

The model mirrors the authors' R code (`10_fit_main.R`) using [pyfixest](https://github.com/py-econometrics/pyfixest): Poisson regression of dengue incidence on a cubic in temperature and linear rainfall at lags of 1–3 months, with region, country × year and country × month fixed effects, weighted by population, with standard errors clustered by country.

## Run it yourself

Step-by-step instructions are coming soon. The analysis scripts are in `analysis/` and the website is in `src/`.

## Credits

- Paper: Childs, M. L., Lyberger, K., Harris, M. J., Burke, M., & Mordecai, E. A. (2025). *PNAS* 122(37). [doi.org/10.1073/pnas.2512350122](https://doi.org/10.1073/pnas.2512350122)
- Data and original code: [Zenodo](https://doi.org/10.5281/zenodo.16883976), [github.com/marissachilds/global-dengue-temperature](https://github.com/marissachilds/global-dengue-temperature)
- Analysis, site and text: Sehar Irfan Mangi, MSc Data Science, TU Wien

Figures and text are my own; no figures or text from the paper are reproduced. Please cite the original paper.
