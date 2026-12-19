"""Reusable, auditable classification fairness measurements.

One row represents one classified record. Results describe recorded labels;
they do not establish that those labels are independent ground truth.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

VERSION = "1.0"
DEFINITIONS = {
    "statistical_parity": "3.1.1", "conditional_statistical_parity": "3.1.2",
    "predictive_parity": "3.2.1", "false_positive_rate_balance": "3.2.2",
    "false_negative_rate_balance": "3.2.3", "equalized_odds": "3.2.4",
    "conditional_use_accuracy_equality": "3.2.5", "overall_accuracy_equality": "3.2.6",
    "treatment_equality": "3.2.7", "test_fairness": "3.3.1",
    "well_calibration": "3.3.2", "balance_positive_class": "3.3.3",
    "balance_negative_class": "3.3.4", "causal_discrimination": "4.1",
    "fairness_through_unawareness": "4.2", "fairness_through_awareness": "4.3",
    "counterfactual_fairness": "5.1", "no_unresolved_discrimination": "5.2",
    "no_proxy_discrimination": "5.3", "fair_inference": "5.4",
}
SCORE_DEFINITIONS = {"test_fairness", "well_calibration", "balance_positive_class", "balance_negative_class"}
OTHER_REQUIREMENTS = {
    "causal_discrimination": "paired counterfactual predictions and an intervention protocol",
    "fairness_through_unawareness": "an audited feature list",
    "fairness_through_awareness": "an agreed individual similarity metric",
    "counterfactual_fairness": "an identified structural causal model",
    "no_unresolved_discrimination": "a causal graph and resolving variables",
    "no_proxy_discrimination": "a causal graph and identified proxy variables",
    "fair_inference": "a causal graph and legitimate path decisions",
}


def _rate(numerator, denominator):
    return float(numerator / denominator) if denominator else np.nan


def _hash_frame(frame):
    digest = hashlib.sha256()
    digest.update(json.dumps(list(frame.columns)).encode())
    digest.update(pd.util.hash_pandas_object(frame, index=False).values.tobytes())
    return digest.hexdigest()


def evaluate(frame, *, id_column, target_column, prediction_column,
             group_columns, classes, score_columns=None, conditioning_columns=(),
             model_id="model", split="dev", threshold=None, calibration=None,
             feature_columns=None, bins=10):
    """Return group values and pairwise gaps for every Verma definition.

    score_columns maps each class label to a calibrated probability column.
    Undefined rates remain NaN with an explanatory status. No fairness verdict is made.
    """
    group_columns = tuple(group_columns)
    conditioning_columns = tuple(conditioning_columns)
    classes = tuple(classes)
    score_columns = dict(score_columns or {})
    if not group_columns or len(classes) < 2 or len(set(classes)) != len(classes):
        raise ValueError("Provide group columns and at least two distinct classes")
    if bins < 2:
        raise ValueError("bins must be at least 2")
    required = [id_column, target_column, prediction_column, *group_columns,
                *conditioning_columns, *score_columns.values()]
    if len(required) != len(set(required)) or not set(required).issubset(frame.columns):
        raise ValueError("Required columns are missing or overlap")
    if frame[required].isna().any().any() or not frame[id_column].is_unique:
        raise ValueError("IDs must be unique and evaluation inputs cannot be missing")
    if not frame[target_column].isin(classes).all() or not frame[prediction_column].isin(classes).all():
        raise ValueError("Actual and predicted labels must belong to classes")
    if score_columns and set(score_columns) != set(classes):
        raise ValueError("Supply a probability score for every class")
    if score_columns:
        scores = frame[list(score_columns.values())].astype(float)
        if not np.isfinite(scores.to_numpy()).all() or not ((scores >= 0) & (scores <= 1)).all().all():
            raise ValueError("Scores must be finite probabilities")
        if not np.allclose(scores.sum(axis=1), 1, atol=1e-6):
            raise ValueError("Class probabilities must sum to one")
    if split == "test":
        # Caller controls access to test. This metadata makes the role explicit.
        pass
    ordered = frame[required].sort_values(id_column, kind="stable").reset_index(drop=True)
    settings = dict(id_column=id_column, target_column=target_column,
                    prediction_column=prediction_column, group_columns=group_columns,
                    conditioning_columns=conditioning_columns, classes=classes,
                    score_columns=score_columns, model_id=model_id, split=split,
                    threshold=threshold, calibration=calibration,
                    feature_columns=list(feature_columns) if feature_columns is not None else None,
                    bins=bins, helper_version=VERSION)
    signature = hashlib.sha256(json.dumps(settings, sort_keys=True, default=str).encode()
                               + _hash_frame(ordered).encode()).hexdigest()
    values = []

    def add(definition, group_axis, group, class_label, value, count, denominator,
            component="value", status="calculated", reason="", condition=""):
        if status == "calculated" and pd.isna(value):
            status, reason = "undefined", "zero denominator or insufficient score-bin observations"
        values.append(dict(model_id=model_id, split=split, definition=definition,
                           paper_section=DEFINITIONS[definition], group_axis=group_axis,
                           group=str(group), condition=str(condition), class_label=str(class_label),
                           component=component, value=value, count=int(count),
                           denominator=int(denominator), status=status, reason=reason))

    axes = [(column, [column]) for column in group_columns]
    if len(group_columns) > 1:
        axes.append((" × ".join(group_columns), list(group_columns)))
    for axis_name, axis_columns in axes:
        for class_label in classes:
            for group_key, group in frame.groupby(axis_columns, dropna=False, sort=True):
                keys = group_key if isinstance(group_key, tuple) else (group_key,)
                group_name = " | ".join(map(str, keys))
                actual = group[target_column].eq(class_label)
                predicted = group[prediction_column].eq(class_label)
                tp = int((actual & predicted).sum())
                fp = int((~actual & predicted).sum())
                fn = int((actual & ~predicted).sum())
                tn = int((~actual & ~predicted).sum())
                n = len(group)
                metrics = {
                    "statistical_parity": [("positive_prediction_rate", _rate(tp+fp, n), n)],
                    "predictive_parity": [("ppv", _rate(tp, tp+fp), tp+fp)],
                    "false_positive_rate_balance": [("fpr", _rate(fp, fp+tn), fp+tn)],
                    "false_negative_rate_balance": [("fnr", _rate(fn, tp+fn), tp+fn)],
                    "equalized_odds": [("tpr", _rate(tp, tp+fn), tp+fn), ("fpr", _rate(fp, fp+tn), fp+tn)],
                    "conditional_use_accuracy_equality": [("ppv", _rate(tp, tp+fp), tp+fp), ("npv", _rate(tn, tn+fn), tn+fn)],
                    "overall_accuracy_equality": [("accuracy", _rate(tp+tn, n), n)],
                    "treatment_equality": [("fn_over_fp", _rate(fn, fp), fp)],
                }
                for definition, components in metrics.items():
                    for component, value, denominator in components:
                        add(definition, axis_name, group_name, class_label, value, n, denominator, component)
                if conditioning_columns:
                    for condition_key, subset in group.groupby(list(conditioning_columns), sort=True):
                        condition = condition_key if isinstance(condition_key, tuple) else (condition_key,)
                        add("conditional_statistical_parity", axis_name, group_name,
                            class_label, float(subset[prediction_column].eq(class_label).mean()),
                            len(subset), len(subset), "positive_prediction_rate", condition=" | ".join(map(str, condition)))
                else:
                    add("conditional_statistical_parity", axis_name, group_name,
                        class_label, np.nan, n, 0, status="requires_input",
                        reason="conditioning variables have not been specified")
                if score_columns:
                    score = group[score_columns[class_label]].astype(float)
                    if actual.any():
                        add("balance_positive_class", axis_name, group_name, class_label,
                            float(score[actual].mean()), n, int(actual.sum()), "mean_score")
                    else:
                        add("balance_positive_class", axis_name, group_name, class_label,
                            np.nan, n, 0, "mean_score")
                    if (~actual).any():
                        add("balance_negative_class", axis_name, group_name, class_label,
                            float(score[~actual].mean()), n, int((~actual).sum()), "mean_score")
                    else:
                        add("balance_negative_class", axis_name, group_name, class_label,
                            np.nan, n, 0, "mean_score")
                    bin_index = np.minimum((score.to_numpy() * bins).astype(int), bins-1)
                    for bin_number in range(bins):
                        selected = bin_index == bin_number
                        count = int(selected.sum())
                        condition = f"[{bin_number/bins:.3f},{(bin_number+1)/bins:.3f}{']' if bin_number == bins-1 else ')'}"
                        observed = _rate(int(actual.to_numpy()[selected].sum()), count)
                        mean_score = float(score.to_numpy()[selected].mean()) if count else np.nan
                        add("test_fairness", axis_name, group_name, class_label,
                            observed, n, count, "observed_positive_rate", condition=condition)
                        add("well_calibration", axis_name, group_name, class_label,
                            observed - mean_score if count else np.nan, n, count,
                            "observed_minus_mean_score", condition=condition)
                else:
                    for definition in SCORE_DEFINITIONS:
                        add(definition, axis_name, group_name, class_label, np.nan, n, 0,
                            status="requires_input", reason="calibrated class probabilities are required")
                for definition, reason in OTHER_REQUIREMENTS.items():
                    if definition == "fairness_through_unawareness" and feature_columns is not None:
                        used = set(feature_columns).intersection(group_columns)
                        add(definition, axis_name, group_name, class_label,
                            float(not used), n, n, "explicit_group_columns_excluded",
                            reason="proxy use is not assessed")
                    else:
                        add(definition, axis_name, group_name, class_label, np.nan, n, 0,
                            status="requires_input", reason=reason)
    result = pd.DataFrame(values)
    gaps = []
    keys = ["definition", "group_axis", "condition", "class_label", "component"]
    for key, subset in result.groupby(keys, dropna=False, sort=True):
        valid = subset[subset.status.eq("calculated") & subset.value.notna()]
        if len(valid) >= 2:
            gaps.append(dict(zip(keys, key), model_id=model_id, split=split,
                             min_group=valid.loc[valid.value.idxmin(), "group"],
                             max_group=valid.loc[valid.value.idxmax(), "group"],
                             absolute_gap=float(valid.value.max()-valid.value.min()),
                             compared_groups=len(valid)))
    manifest = dict(settings=settings, signature=signature, input_hash=_hash_frame(ordered),
                    rows=len(frame), definitions=DEFINITIONS)
    return result, pd.DataFrame(gaps), manifest


def save_evaluation(directory, values, gaps, manifest):
    """Save a new immutable evaluation; reuse a matching one after verification."""
    destination = Path(directory) / manifest["signature"]
    if destination.exists():
        existing = json.loads((destination / "manifest.json").read_text(encoding="utf-8"))
        if {key: value for key, value in existing.items() if key != "output_hashes"} != json.loads(json.dumps(manifest, default=str)):
            raise ValueError("Existing result signature has different metadata")
        for filename in ("values.csv", "gaps.csv"):
            if not (destination / filename).exists():
                raise ValueError("Existing result is incomplete")
            if hashlib.sha256((destination / filename).read_bytes()).hexdigest() != existing["output_hashes"][filename]:
                raise ValueError("Existing result has changed")
        return destination
    destination.mkdir(parents=True)
    values.to_csv(destination / "values.csv", index=False)
    gaps.to_csv(destination / "gaps.csv", index=False)
    manifest = dict(manifest)
    manifest["output_hashes"] = {
        filename: hashlib.sha256((destination / filename).read_bytes()).hexdigest()
        for filename in ("values.csv", "gaps.csv")
    }
    (destination / "manifest.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
    return destination
