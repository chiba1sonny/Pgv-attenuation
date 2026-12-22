# Peak ground velocity attenuation

Explore how ground velocity changes with fault distance, compare two predictors and reproduce an event-level evaluation on sample data.

[Quick start](#quick-start) · [Model card](models/README.md) · [Prediction code](pgv/prediction.py) · [Tests](tests/)

![PGV Explorer with two attenuation curves for a magnitude 6 earthquake](docs/explorer.png)

## Quick start

Use Python 3.12. From a terminal in the cloned repository, create an isolated environment:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead of the source command. No training CSV or GPU is required. Run `python -m unittest discover -s tests -v` from the project root to check the interface and model.

## Read the curves

Choose a magnitude, shortest fault distance and source depth, then click **Update scenario**. The dots mark the selected distance. Switch the vertical axis to linear to inspect near-source differences. **Data & export** provides the full curve in CSV format.

| Mw | Distance | Depth | Station term | XGBoost | Equation |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6.0 | 50 km | 10 km | 0 | 3.631 cm/s | 3.747 cm/s |
| 6.0 | 100 km | 10 km | 0 | 1.353 cm/s | 1.621 cm/s |

The XGBoost curve can rise locally as distance increases. Tree ensembles do not enforce monotonic attenuation by default. Differences between models do not establish which estimate is more accurate. These are research examples, unsuitable for safety decisions.

## Two predictors

The empirical model uses the coefficients reported in the [original study notes](https://github.com/chiba1sonny/Pgv-attenuation/blob/848062b4f6ee2f6a5985a6bd55dffd61c20e53fb/README.md):

$$
\log_{10}(PGV) = -1.541 + 0.648M_w - 0.00153r - \log_{10}(r + 0.0033\cdot10^{0.5M_w}) + 0.00299H + C_i
$$

The station term applies to the equation alone. XGBoost consumes Mw, distance and depth in that order. The original notebooks use km and cm/s. The underlying training CSV is unavailable for independent unit checks.

```python
from pgv.prediction import compare, load_model

print(compare(load_model(), mw=6.0, distances=[50, 100], depth=10))
```

## Research workflow

[Station coefficient notebook](notebooks/station_correction.ipynb) · [Additional model experiments](view/pgv.ipynb)

The original study reports 6,944 recordings from 1,184 stations across 32 Japanese earthquakes from 1997–2011. Four additional earthquakes were used for comparison. [Study notes and figures](docs/study.md) preserve the original results.

| Task | Entry point |
| --- | --- |
| Fit the original models | [Random forest](notebooks/random_forest.ipynb) · [Neural network](notebooks/neural_network.ipynb) |
| Inspect alternative equations | [Attenuation plots](notebooks/attenuation.ipynb) |
| Browse historical comparisons | [Model gallery](view/README.md) |
| Check the evaluation pipeline | [Leave-one-event-out benchmark](benchmark.py) |

Run `python benchmark.py examples/synthetic.csv`. Each earthquake is held out in turn. Both models use identical splits and the MLP scaler is fitted on training rows only. Scores are log-scale MAE by event. The bundled data are **synthetic** and demonstrate the workflow only.

To use your own records, provide event_id, Mw, Distance, Depth and logpgv. For the historical notebooks, install `requirements-research.txt` and run `jupyter lab`. They require external CSVs in the notebook working directory, including 1.csv (three input columns followed by target), scenario tables and earthquake-specific files. Their original row-level splits differ from the new benchmark.

## Deployment

Use `main.py` as the Streamlit entry point with the repository root as the working directory. The checked-in model lives in `models/pgv.json`. The app uses no API keys.

[MIT license](LICENSE) · [Model provenance](models/README.md)
