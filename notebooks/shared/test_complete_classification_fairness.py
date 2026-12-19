import tempfile
import unittest

import pandas as pd

from complete_classification_fairness import evaluate_complete, comparison_matrix, save_complete
from classification_fairness import DEFINITIONS


class CompleteTests(unittest.TestCase):
    def evaluate(self, changed=0):
        frame = pd.DataFrame({"id": [1, 2, 3, 4], "y": [0, 1, 0, 1],
                              "p": [0, 1, 1, 1], "g": ["A", "A", "B", "B"]})
        return evaluate_complete(frame, id_column="id", target_column="y", prediction_column="p",
                                 group_columns=["g"], classes=[0, 1],
                                 similarity={"feature_columns": ["x"], "sensitive_columns": ["g"],
                                             "paired_predictions": pd.DataFrame({"original_prediction": [0], "changed_prediction": [changed]})},
                                 causal={"edges": [("g", "x"), ("x", "d")], "sensitive": "g", "outcome": "d",
                                         "resolving": [], "proxies": ["x"], "illegitimate_edges": [("g", "x")]})

    def test_complete_and_saved(self):
        values, gaps, manifest = self.evaluate()
        self.assertEqual(set(values.definition), set(DEFINITIONS))
        self.assertEqual(len(comparison_matrix(values)), 20)
        self.assertNotEqual(manifest["signature"], self.evaluate(1)[2]["signature"])
        with tempfile.TemporaryDirectory() as directory:
            path = save_complete(directory, values, gaps, manifest)
            self.assertTrue((path / "matrix.csv").exists())
            self.assertEqual(path, save_complete(directory, values, gaps, manifest))


if __name__ == "__main__":
    unittest.main()
