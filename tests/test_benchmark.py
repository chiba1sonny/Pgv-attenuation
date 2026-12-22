import unittest
import pandas as pd
from benchmark import evaluate


class EventTest(unittest.TestCase):
    def test_folds(self):
        data = pd.read_csv("examples/synthetic.csv")
        rows = list(evaluate(data))
        self.assertEqual(len(rows), 6)
        self.assertEqual({r[0] for r in rows}, {"A", "B", "C"})
        self.assertTrue(all(n == 2 and error >= 0 for _, _, n, error in rows))
        with self.assertRaises(ValueError):
            list(evaluate(data.iloc[:2]))
