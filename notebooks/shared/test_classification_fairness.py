import unittest

import pandas as pd

from classification_fairness import DEFINITIONS, evaluate


class FairnessTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame({
            "id": [1, 2, 3, 4], "actual": [1, 0, 1, 0],
            "predicted": [1, 1, 0, 0], "group": ["A", "A", "B", "B"],
            "score_0": [0.2, 0.4, 0.6, 0.8],
            "score_1": [0.8, 0.6, 0.4, 0.2],
        })

    def run_evaluation(self, frame=None, **kwargs):
        return evaluate(self.frame if frame is None else frame,
                        id_column="id", target_column="actual",
                        prediction_column="predicted", group_columns=["group"],
                        classes=[0, 1], score_columns={0: "score_0", 1: "score_1"},
                        **kwargs)

    def test_all_definitions_and_rates(self):
        values, gaps, _ = self.run_evaluation()
        self.assertEqual(set(values.definition), set(DEFINITIONS))
        def value(definition, group, component="value"):
            row = values[(values.definition == definition) &
                         (values.group == group) & (values.class_label == "1") &
                         (values.component == component)].iloc[0]
            return row.value
        self.assertEqual(value("statistical_parity", "A", "positive_prediction_rate"), 1)
        self.assertEqual(value("statistical_parity", "B", "positive_prediction_rate"), 0)
        self.assertEqual(value("equalized_odds", "A", "tpr"), 1)
        self.assertEqual(value("equalized_odds", "B", "fpr"), 0)
        self.assertTrue(pd.isna(value("treatment_equality", "B", "fn_over_fp")))
        self.assertFalse(gaps.empty)

    def test_signature_changes_with_inputs_and_settings(self):
        _, _, first = self.run_evaluation()
        _, _, same = self.run_evaluation(self.frame.sample(frac=1, random_state=7))
        self.assertEqual(first["signature"], same["signature"])
        changed = self.frame.copy()
        changed.loc[0, "predicted"] = 0
        _, _, second = self.run_evaluation(changed)
        self.assertNotEqual(first["signature"], second["signature"])
        _, _, third = self.run_evaluation(threshold=0.6)
        self.assertNotEqual(first["signature"], third["signature"])

    def test_missing_scores_and_zero_denominators(self):
        frame = self.frame.drop(columns=["score_0", "score_1"])
        values, _, _ = evaluate(frame, id_column="id", target_column="actual",
                                prediction_column="predicted", group_columns=["group"],
                                classes=[0, 1])
        self.assertTrue((values[values.definition == "well_calibration"].status == "requires_input").all())
        row = values[(values.definition == "predictive_parity") &
                     (values.group == "B") & (values.class_label == "1")].iloc[0]
        self.assertEqual(row.status, "undefined")


if __name__ == "__main__":
    unittest.main()
