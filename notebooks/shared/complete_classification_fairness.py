"""Run and save statistical, individual and causal assessments together."""

import hashlib
import json
from pathlib import Path

import pandas as pd

from classification_fairness import DEFINITIONS, evaluate, save_evaluation
from individual_causal_fairness import assess_similarity, assess_causal_paths


def evaluate_complete(frame, *, similarity=None, causal=None, evidence_notes=None, **settings):
    """Return unified values, gaps, and manifest. Evidence is specific to this model.

    similarity and causal accept the keyword arguments of the corresponding
    assessment functions. evidence_notes should document pair selection, distance
    definitions, interventions, graph justification and path classifications.
    """
    values, gaps, manifest = evaluate(frame, **settings)
    similarity = dict(similarity or {})
    causal = dict(causal or {})
    individual = assess_similarity(**similarity)
    paths = assess_causal_paths(**causal)
    evidence_rows = []
    for row in individual.to_dict("records"):
        evidence_rows.append(dict(definition=row["definition"], value=row["rate"],
                                  count=row["total"], denominator=row["total"],
                                  component="violation_rate", status=row["status"], reason=row["reason"]))
    for row in paths.to_dict("records"):
        evidence_rows.append(dict(definition=row["definition"], value=row["value"],
                                  count=0, denominator=0, component="causal_assessment",
                                  status=row["status"], reason=row["reason"]))
    extra = pd.DataFrame(evidence_rows)
    extra["paper_section"] = extra.definition.map(DEFINITIONS)
    extra["model_id"] = settings.get("model_id", "model")
    extra["split"] = settings.get("split", "dev")
    extra["group_axis"] = "model_assessment"
    extra["group"] = "all"
    extra["condition"] = ""
    extra["class_label"] = "all"
    values = pd.concat([values[~values.definition.isin(extra.definition)], extra], ignore_index=True)
    if "definition" in gaps.columns:
        gaps = gaps[~gaps.definition.isin(extra.definition)].reset_index(drop=True)

    def serialize(value):
        if isinstance(value, pd.DataFrame):
            return {"columns": list(value.columns), "row_count": len(value)}
        if isinstance(value, dict):
            return {key: serialize(item) for key, item in value.items()}
        if isinstance(value, (set, frozenset)):
            return [serialize(item) for item in sorted(value)]
        if isinstance(value, (list, tuple)):
            return [serialize(item) for item in value]
        return value

    evidence = serialize(dict(similarity=similarity, causal=causal, notes=evidence_notes or {}))
    # Hash full pandas representations as well, preserving precision of pair inputs.
    frame_hashes = {}
    for section, inputs in (("similarity", similarity), ("causal", causal)):
        for name, value in inputs.items():
            if isinstance(value, pd.DataFrame):
                digest = hashlib.sha256(pd.util.hash_pandas_object(value, index=True).values.tobytes())
                digest.update(repr(list(value.columns)).encode())
                frame_hashes[f"{section}.{name}"] = digest.hexdigest()
    payload = json.dumps(dict(evidence=evidence, frame_hashes=frame_hashes), sort_keys=True, allow_nan=False)
    manifest["statistical_signature"] = manifest["signature"]
    manifest["assessment_version"] = "1.0"
    manifest["assessment_evidence"] = json.loads(payload)
    manifest["signature"] = hashlib.sha256((manifest["signature"] + payload + "assessment-1.0").encode()).hexdigest()
    return values, gaps, manifest


def comparison_matrix(values):
    """Create a 20-row display per model from tidy results.

    Statistical cells show observed ranges across components and groups. Full
    group values and denominators remain in the saved values table.
    """
    def summarize(rows):
        valid = rows[rows.status.eq("calculated") & rows.value.notna()]
        if valid.empty:
            return "; ".join(sorted(set(rows.status)))
        parts = []
        for component, subset in valid.groupby("component", sort=True):
            parts.append(f"{component}: {subset.value.min():.4g}–{subset.value.max():.4g}")
        return "; ".join(parts)

    cells = values.groupby(["definition", "model_id"], sort=True).apply(summarize, include_groups=False)
    return cells.unstack("model_id").reindex(DEFINITIONS.keys())


def save_complete(directory, values, gaps, manifest):
    """Save the evaluation and a reproducible 20-row summary alongside it."""
    destination = save_evaluation(directory, values, gaps, manifest)
    matrix = comparison_matrix(values).to_csv()
    matrix_path = Path(destination) / "matrix.csv"
    if matrix_path.exists() and matrix_path.read_bytes() != matrix.encode("utf-8"):
        raise ValueError("Saved matrix differs from the current results")
    if not matrix_path.exists():
        matrix_path.write_bytes(matrix.encode("utf-8"))
    return destination


__all__ = ["evaluate_complete", "comparison_matrix", "save_complete"]
