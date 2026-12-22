import unittest

import numpy as np
from streamlit.testing.v1 import AppTest

from pgv.prediction import compare, empirical, load_model


class PredictionTest(unittest.TestCase):
    def test_model_reference(self):
        result = compare(load_model(), 6, [50, 100], 10)
        self.assertAlmostEqual(result.XGBoost.iloc[0], 3.6305, places=3)
        self.assertLess(result.Equation.iloc[1], result.Equation.iloc[0])

    def test_station_term(self):
        self.assertAlmostEqual(empirical(6, 50, 10, 0.3) - empirical(6, 50, 10), 0.3)

    def test_reject_distances(self):
        for distances in ([], [0], [-1], [np.nan]):
            with self.assertRaises(ValueError):
                compare(None, 6, distances, 10)

    def test_interaction(self):
        app = AppTest.from_file("../main.py").run(timeout=30)
        self.assertFalse(app.exception)
        self.assertAlmostEqual(float(app.metric[0].value), 3.6305, delta=0.001)
        original = app.metric[1].value
        app.number_input[0].set_value(120)
        app.button[0].click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertNotEqual(app.metric[1].value, original)
