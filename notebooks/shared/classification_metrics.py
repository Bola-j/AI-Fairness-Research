"""Predictive classification metrics for pilot experiments."""
import numpy as np
from sklearn.metrics import (accuracy_score, average_precision_score, balanced_accuracy_score,
                             confusion_matrix, f1_score, precision_recall_fscore_support, roc_auc_score)

def performance(y, p, classes):
    predicted = np.asarray(classes)[p.argmax(axis=1)]
    precision, recall, f1, support = precision_recall_fscore_support(y, predicted, labels=classes, zero_division=0)
    result = {"accuracy": float(accuracy_score(y, predicted)),
              "balanced_accuracy": float(balanced_accuracy_score(y, predicted)),
              "macro_f1": float(f1_score(y, predicted, average="macro", zero_division=0)),
              "confusion_matrix": confusion_matrix(y, predicted, labels=classes).tolist(),
              "per_class": [{"class": int(c), "precision": float(pr), "recall": float(re),
                             "f1": float(f), "support": int(n)}
                            for c, pr, re, f, n in zip(classes, precision, recall, f1, support)]}
    if len(classes) == 2:
        result.update(roc_auc=float(roc_auc_score(y, p[:, 1])),
                      average_precision=float(average_precision_score(y, p[:, 1])))
    return predicted, result
