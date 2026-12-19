"""First retrospective baseline and its predictive evaluation."""

import copy

import numpy as np
import torch
from scipy import sparse
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.utils.validation import check_is_fitted
from torch import nn


class TorchMLPClassifier(ClassifierMixin, BaseEstimator):
    def __init__(self, hidden_layer_sizes=(128, 64, 32), weight_decay=0.0001,
                 batch_size=256, learning_rate=0.001, max_epochs=100,
                 validation_fraction=0.1, patience=10, random_state=42,
                 dropout=0.1):
        self.hidden_layer_sizes = hidden_layer_sizes
        self.weight_decay = weight_decay
        self.batch_size = batch_size
        self.learning_rate = learning_rate
        self.max_epochs = max_epochs
        self.validation_fraction = validation_fraction
        self.patience = patience
        self.random_state = random_state
        self.dropout = dropout

    def _network(self, n_features, n_classes):
        layers = []
        width = n_features
        for hidden in self.hidden_layer_sizes:
            layers.extend([nn.Linear(width, hidden), nn.ReLU()])
            if self.dropout:
                layers.append(nn.Dropout(self.dropout))
            width = hidden
        layers.append(nn.Linear(width, n_classes))
        return nn.Sequential(*layers)

    @staticmethod
    def _batch(X, indices, device):
        values = X[indices]
        if sparse.issparse(values):
            values = values.toarray()
        return torch.as_tensor(np.asarray(values, dtype=np.float32), device=device)

    def fit(self, X, y):
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA is unavailable. Select the CUDA PyTorch environment.")
        X = sparse.csr_matrix(X) if sparse.issparse(X) else np.asarray(X)
        self.classes_, encoded = np.unique(np.asarray(y), return_inverse=True)
        self.n_features_in_ = X.shape[1]
        if len(self.classes_) < 2:
            raise ValueError("At least two classes are required.")
        train, valid = train_test_split(
            np.arange(len(encoded)), test_size=self.validation_fraction,
            stratify=encoded, random_state=self.random_state)
        torch.manual_seed(self.random_state)
        device = torch.device("cuda")
        network = self._network(self.n_features_in_, len(self.classes_)).to(device)
        optimizer = torch.optim.Adam(network.parameters(), lr=self.learning_rate,
                                     weight_decay=self.weight_decay)
        loss_fn = nn.CrossEntropyLoss()
        rng = np.random.default_rng(self.random_state)
        best_score, stale = -1.0, 0
        best_state = None
        for epoch in range(self.max_epochs):
            network.train()
            shuffled = rng.permutation(train)
            for start in range(0, len(shuffled), self.batch_size):
                ids = shuffled[start:start + self.batch_size]
                inputs = self._batch(X, ids, device)
                labels = torch.as_tensor(encoded[ids], dtype=torch.long, device=device)
                optimizer.zero_grad()
                loss = loss_fn(network(inputs), labels)
                loss.backward()
                optimizer.step()
            network.eval()
            correct = torch.zeros((), dtype=torch.long, device=device)
            with torch.no_grad():
                for start in range(0, len(valid), self.batch_size):
                    ids = valid[start:start + self.batch_size]
                    guesses = network(self._batch(X, ids, device)).argmax(dim=1)
                    labels = torch.as_tensor(encoded[ids], dtype=torch.long, device=device)
                    correct += (guesses == labels).sum()
            score = correct.item() / len(valid)
            if score > best_score:
                best_score, stale = score, 0
                best_state = {key: value.detach().cpu().clone()
                              for key, value in network.state_dict().items()}
                self.best_epoch_ = epoch + 1
            else:
                stale += 1
                if stale >= self.patience:
                    break
        self.network_ = self._network(self.n_features_in_, len(self.classes_))
        self.network_.load_state_dict(best_state)
        self.network_.eval()
        self.validation_accuracy_ = best_score
        return self

    def predict_proba(self, X):
        check_is_fitted(self, "network_")
        X = sparse.csr_matrix(X) if sparse.issparse(X) else np.asarray(X)
        if X.shape[1] != self.n_features_in_:
            raise ValueError("Unexpected number of features.")
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        network = copy.deepcopy(self.network_).to(device).eval()
        batches = []
        with torch.no_grad():
            for start in range(0, X.shape[0], self.batch_size):
                ids = slice(start, start + self.batch_size)
                probabilities = network(self._batch(X, ids, device)).softmax(dim=1)
                batches.append(probabilities.cpu().numpy())
        return np.concatenate(batches) if batches else np.empty((0, len(self.classes_)))

    def predict(self, X):
        return self.classes_[self.predict_proba(X).argmax(axis=1)]


def make_classifier(algorithm):
    if algorithm == "logistic":
        return LogisticRegression(C=1.0, solver="lbfgs", max_iter=1000, class_weight=None)
    if algorithm == "svm":
        return SGDClassifier(loss="hinge", penalty="l2", alpha=0.0001,
                             max_iter=1000, tol=0.001, random_state=42)
    if algorithm == "mlp":
        return TorchMLPClassifier(hidden_layer_sizes=(128, 64, 32), weight_decay=0.0001,
                                  batch_size=256, learning_rate=0.001,
                                  max_epochs=100, validation_fraction=0.1,
                                  patience=10, random_state=42)
    raise ValueError(algorithm)


class ProbabilityEnsemble:
    """Average aligned probabilities from already fitted component pipelines."""
    def __init__(self, models):
        self.models = models
        self.classes_ = np.asarray(models[0].classes_)
        if any(not np.array_equal(m.classes_, self.classes_) for m in models):
            raise ValueError("Component class orders must match")

    def predict_proba(self, X):
        return np.mean([m.predict_proba(X) for m in self.models], axis=0)


def fit_baseline(algorithm, preprocessor, X, y):
    """Fit a model using the preprocessing supplied by the notebook."""
    from sklearn.base import clone
    from sklearn.calibration import CalibratedClassifierCV
    from sklearn.frozen import FrozenEstimator
    from sklearn.model_selection import train_test_split

    pipeline = Pipeline([("preprocessing", clone(preprocessor)), ("model", make_classifier(algorithm))])
    if algorithm == "svm":
        fit_x, cal_x, fit_y, cal_y = train_test_split(X, y, test_size=0.1, stratify=y, random_state=42)
        pipeline.fit(fit_x, fit_y)
        return CalibratedClassifierCV(FrozenEstimator(pipeline), method="sigmoid").fit(cal_x, cal_y)
    return pipeline.fit(X, y)

