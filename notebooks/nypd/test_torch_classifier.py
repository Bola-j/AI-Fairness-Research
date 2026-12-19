"""Small CUDA integration test for the NYPD pipeline."""

import tempfile
import unittest
from pathlib import Path

import joblib
import numpy as np
import torch
from scipy import sparse
from sklearn.preprocessing import StandardScaler

from baseline_models import fit_baseline, TorchMLPClassifier


@unittest.skipUnless(torch.cuda.is_available(), "CUDA GPU required")
class TorchClassifierTest(unittest.TestCase):
    def test_sparse_multiclass_and_round_trip(self):
        rng = np.random.default_rng(42)
        X = sparse.csr_matrix(rng.normal(size=(120, 8)).astype("float32"))
        y = np.arange(120) % 4
        model = TorchMLPClassifier(max_epochs=2, batch_size=32)
        model.fit(X, y)
        probabilities = model.predict_proba(X)
        self.assertEqual(probabilities.shape, (120, 4))
        np.testing.assert_allclose(probabilities.sum(axis=1), 1, atol=1e-6)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "model.joblib"
            joblib.dump(model, path)
            restored = joblib.load(path)
            np.testing.assert_allclose(restored.predict_proba(X), probabilities, atol=1e-6)

    def test_pipeline(self):
        rng = np.random.default_rng(42)
        X = rng.normal(size=(120, 8))
        y = np.arange(120) % 2
        pipeline = fit_baseline("mlp", StandardScaler(), X, y)
        self.assertEqual(pipeline.predict_proba(X[:5]).shape, (5, 2))


if __name__ == "__main__":
    unittest.main()
