"""Report leave-one-event-out errors for two PGV baselines."""
import argparse

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def evaluate(records):
    groups = records["event_id"]
    if groups.isna().any() or groups.nunique() < 2:
        raise ValueError("Provide at least two events and no missing event IDs")
    x = records[["Mw", "Distance", "Depth"]]
    y = records["logpgv"]
    for train, test in LeaveOneGroupOut().split(x, y, groups):
        models = {
            "RF": RandomForestRegressor(random_state=4),
            "MLP": make_pipeline(StandardScaler(), MLPRegressor(
                hidden_layer_sizes=(16,), solver="lbfgs", max_iter=1000, random_state=4
            )),
        }
        for name, model in models.items():
            model.fit(x.iloc[train], y.iloc[train])
            error = mean_absolute_error(y.iloc[test], model.predict(x.iloc[test]))
            yield groups.iloc[test[0]], name, len(test), error


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    results = evaluate(pd.read_csv(parser.parse_args().csv))
    print(pd.DataFrame(results, columns=["event", "model", "records", "MAE"]).to_string(index=False))
