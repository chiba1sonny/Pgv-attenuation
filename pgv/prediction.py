"""Compare the historical attenuation equation with the bundled XGBoost model."""
from pathlib import Path

import numpy as np
import pandas as pd
from xgboost import XGBRegressor

MODEL = Path(__file__).resolve().parents[1] / "models" / "pgv.json"


def load_model(path=MODEL):
    model = XGBRegressor(n_jobs=1)
    model.load_model(str(path))
    return model


def empirical(mw, distance, depth, correction=0.0):
    """Return log10 PGV using the equation reported in the research README."""
    return (
        -1.541 + 0.648 * mw - 0.00153 * distance
        - np.log10(distance + 0.0033 * 10 ** (0.5 * mw))
        + 0.00299 * depth + correction
    )


def compare(model, mw, distances, depth, correction=0.0):
    """Return both estimates in original units, preserving input row order."""
    r = np.atleast_1d(np.asarray(distances, dtype=float))
    if not np.isfinite([mw, depth, correction]).all() or depth < 0:
        raise ValueError("Invalid source parameters")
    if r.ndim != 1 or not r.size or not np.isfinite(r).all() or (r <= 0).any():
        raise ValueError("Distances must be positive finite numbers")
    frame = pd.DataFrame({"Mw": mw, "Distance": r, "Depth": depth})
    frame["Ci"] = correction
    frame["XGBoost"] = 10.0 ** model.predict(frame[["Mw", "Distance", "Depth"]]).astype(float)
    frame["Equation"] = 10.0 ** empirical(mw, r, depth, correction)
    return frame
