# Dengue & a warming climate

An interactive reproduction of **Childs et al. (2025)**, *Climate warming is expanding dengue burden in the Americas and Asia* (PNAS), built from the authors' public data.

**Live site:** *https://seharmangi.github.io/Dengue-Climate-Explorer/*

## Result

Using the public data from 17 of the paper's 21 countries (1,210,374 region-months), the paper's main model gives a peak temperature for dengue of **27.4 °C (95% range 26.4–28.8 °C)**, compared with **27.8 °C (26.9–29.4 °C)** in the paper. Warming has the largest effect in cooler places: at 18 °C, one extra degree is associated with more than twice as much dengue.

## What's on the site

- **Where dengue is common:** a map of reported dengue incidence, with each country's monthly history
- **How warm is too warm?:** the reproduced temperature–dengue curve with an interactive slider, compared with the paper
- **Does rain matter too?:** the rainfall response, with a slider
- **Methods & limitations:** the model, how this reproduction differs from the paper, and what it cannot claim

## How it's built

```
analysis/            Python: data preparation and model (runs once, on a laptop)
  00_inspect.py                 look at the data
  01_country_summary.py         incidence per country (map)
  02_prepare_model_data.py      lags, incidence, fixed-effect groups
  03_fit_main_model.py          the paper's Poisson fixed-effects model
  04_temperature_curve.py       curve, slope, peak temperature
  05_rainfall_response.py       rainfall effects
results/             model coefficients (small JSON)
src/                 the website (Observable Framework)
  data/                         small result files the site reads
```

The model mirrors the authors' R code (`10_fit_main.R`) using [pyfixest](https://github.com/py-econometrics/pyfixest): Poisson regression of dengue incidence on a cubic in temperature and linear rainfall at lags of 1–3 months, with region, country × year and country × month fixed effects, weighted by population, with standard errors clustered by country.

## Run it yourself

1. Download the authors' data from [Zenodo](https://doi.org/10.5281/zenodo.16883975) and unzip it into a folder `data/data/` **next to** this project (not inside it).
2. Python 3.11+:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   python analysis/01_country_summary.py
   python analysis/02_prepare_model_data.py
   python analysis/03_fit_main_model.py
   python analysis/04_temperature_curve.py
   python analysis/05_rainfall_response.py
   ```
3. Node.js 18+:
   ```bash
   npm install
   npm run dev          # preview at http://127.0.0.1:3000
   ```

## Credits

- Paper: Childs, M. L., Lyberger, K., Harris, M. J., Burke, M., & Mordecai, E. A. (2025). *PNAS* 122(37). [doi.org/10.1073/pnas.2512350122](https://doi.org/10.1073/pnas.2512350122)
- Data and original code: [Zenodo](https://doi.org/10.5281/zenodo.16883975), [github.com/marissachilds/global-dengue-temperature](https://github.com/marissachilds/global-dengue-temperature)
- Analysis, site and text: Sehar Irfan Mangi, MSc Data Science, TU Wien

Figures and text are my own; no figures or text from the paper are reproduced. Please cite the original paper.
