"""Assess similarity and causal fairness using caller-supplied evidence.

These checks depend on the supplied interventions, distances and causal graph.
They do not establish that those assumptions are valid.
"""

import math

import pandas as pd


def assess_similarity(*, paired_predictions=None, feature_columns=None,
                      sensitive_columns=(), similarity_pairs=None):
    """Evaluate supplied pairs. Predictions must come from the same fitted model.

    paired_predictions columns: original_prediction, changed_prediction.
    similarity_pairs columns: output_distance, allowed_distance.
    Feature columns must include raw inputs used by the entire pipeline.
    """
    rows = []

    def record(definition, violations=None, total=0, reason=""):
        rows.append(dict(definition=definition, violations=violations, total=total,
                         rate=violations / total if total else math.nan,
                         status="calculated" if total else "requires_input", reason=reason))

    if paired_predictions is None or paired_predictions.empty:
        record("causal_discrimination", reason="Paired predictions required")
    else:
        pair = paired_predictions[["original_prediction", "changed_prediction"]]
        if pair.isna().any().any():
            raise ValueError("Paired predictions cannot be missing")
        record("causal_discrimination", int(pair.iloc[:, 0].ne(pair.iloc[:, 1]).sum()), len(pair))

    if feature_columns is None or not sensitive_columns:
        record("fairness_through_unawareness", reason="Feature and sensitive column lists required")
    else:
        used = set(feature_columns).intersection(sensitive_columns)
        record("fairness_through_unawareness", int(bool(used)), 1,
               "Explicit sensitive inputs: " + ", ".join(sorted(used)))

    if similarity_pairs is None or similarity_pairs.empty:
        record("fairness_through_awareness", reason="Comparable pairs and distances required")
    else:
        distances = similarity_pairs[["output_distance", "allowed_distance"]].astype(float)
        if not distances.apply(lambda col: col.map(lambda x: math.isfinite(x) and x >= 0)).all().all():
            raise ValueError("Distances must be finite and nonnegative")
        record("fairness_through_awareness",
               int((distances.output_distance > distances.allowed_distance).sum()), len(distances))
    return pd.DataFrame(rows)


def assess_causal_paths(*, edges=None, sensitive=None, outcome=None,
                        resolving=None, proxies=None, illegitimate_edges=None,
                        counterfactual_pairs=None):
    """Audit directed paths in a supplied DAG and paired causal interventions.

    edges and illegitimate_edges contain (source, destination) pairs. Resolving
    and proxy variables are sets of node names. Counterfactual pairs contain
    original_prediction and counterfactual_prediction from a justified causal
    intervention. Results are conditional on the supplied causal assumptions.
    """
    rows = []
    if counterfactual_pairs is None or counterfactual_pairs.empty:
        rows.append(dict(definition="counterfactual_fairness", status="requires_input",
                         value=None, reason="Structural causal interventions required"))
    else:
        pairs = counterfactual_pairs[["original_prediction", "counterfactual_prediction"]]
        if pairs.isna().any().any():
            raise ValueError("Counterfactual predictions cannot be missing")
        rows.append(dict(definition="counterfactual_fairness", status="calculated",
                         value=float(pairs.iloc[:, 0].ne(pairs.iloc[:, 1]).mean()),
                         reason="Observed disagreement under supplied interventions"))

    names = ["no_unresolved_discrimination", "no_proxy_discrimination", "fair_inference"]
    if edges is None or sensitive is None or outcome is None:
        return pd.DataFrame(rows + [dict(definition=name, status="requires_input", value=None,
                                         reason="Causal graph required") for name in names])
    edges = set(map(tuple, edges))
    nodes = {node for edge in edges for node in edge}
    if sensitive == outcome or sensitive not in nodes or outcome not in nodes:
        raise ValueError("Distinct sensitive and outcome nodes must occur in the graph")
    for label, variables in (("resolving", resolving), ("proxies", proxies)):
        if variables is not None and not set(variables).issubset(nodes - {sensitive, outcome}):
            raise ValueError(f"{label} must contain intermediate graph nodes")
    adjacency = {}
    for source, destination in edges:
        adjacency.setdefault(source, set()).add(destination)

    def visit(node, path):
        if node in path:
            raise ValueError("Causal graph must be acyclic")
        for child in adjacency.get(node, ()):
            visit(child, path + (node,))

    for node in adjacency:
        visit(node, ())

    def paths(node, path):
        if node == outcome:
            yield path + (node,)
        else:
            for child in sorted(adjacency.get(node, ())):
                yield from paths(child, path + (node,))

    all_paths = list(paths(sensitive, ()))
    illegal = None if illegitimate_edges is None else set(map(tuple, illegitimate_edges))
    if illegal is not None and not illegal.issubset(edges):
        raise ValueError("Illegitimate edges must belong to the graph")
    checks = {
        names[0]: None if resolving is None else [p for p in all_paths if not set(p[1:-1]).intersection(resolving)],
        names[1]: None if proxies is None else [p for p in all_paths if set(p[1:-1]).intersection(proxies)],
        names[2]: None if illegal is None else [p for p in all_paths if set(zip(p, p[1:])).intersection(illegal)],
    }
    for name, violations in checks.items():
        rows.append(dict(definition=name, status="requires_input" if violations is None else "calculated",
                         value=None if violations is None else len(violations),
                         reason="Path classification required" if violations is None else repr(sorted(violations))))
    return pd.DataFrame(rows)
