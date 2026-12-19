import unittest

import pandas as pd

from individual_causal_fairness import assess_similarity, assess_causal_paths


class IndividualCausalTests(unittest.TestCase):
    def test_similarity(self):
        result = assess_similarity(
            paired_predictions=pd.DataFrame({"original_prediction": [0, 1], "changed_prediction": [1, 1]}),
            feature_columns=["age"], sensitive_columns=["race"],
            similarity_pairs=pd.DataFrame({"output_distance": [0.2, 0.8], "allowed_distance": [0.3, 0.4]}),
        ).set_index("definition")
        self.assertEqual(result.loc["causal_discrimination", "rate"], 0.5)
        self.assertEqual(result.loc["fairness_through_unawareness", "rate"], 0)
        self.assertEqual(result.loc["fairness_through_awareness", "rate"], 0.5)

    def test_paths(self):
        result = assess_causal_paths(edges=[("G", "proxy"), ("proxy", "d"), ("G", "legal"), ("legal", "d")],
                                     sensitive="G", outcome="d", resolving=["legal"], proxies=["proxy"],
                                     illegitimate_edges=[("G", "proxy")]).set_index("definition")
        for name in ["no_unresolved_discrimination", "no_proxy_discrimination", "fair_inference"]:
            self.assertEqual(result.loc[name, "value"], 1)
        self.assertEqual(result.loc["counterfactual_fairness", "status"], "requires_input")

    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):
            assess_causal_paths(edges=[("a", "b"), ("b", "a")], sensitive="a", outcome="b")


if __name__ == "__main__":
    unittest.main()
