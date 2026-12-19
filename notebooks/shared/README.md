# Classification fairness helper

`classification_fairness.py` evaluates the 20 definitions listed in Verma and
Rubin (2018). It calculates the 13 statistical definitions when their inputs
are available. The seven similarity and causal definitions receive explicit
requirements or a limited feature-list check. The helper makes no fairness
pass/fail verdict.

Pass one row per record with a stable ID, actual and predicted class labels,
group columns, and calibrated class probabilities if available. Call
`evaluate` once for each model, target, and evaluation split. It returns
group values, between-group gaps, and an input manifest. Call
`save_evaluation` to write these under a directory named for the input
signature. Repeated calls verify saved output hashes before reusing a result.

```python
from classification_fairness import evaluate, save_evaluation

values, gaps, manifest = evaluate(
    predictions,
    id_column="stop_record_id",
    target_column="frisked_actual",
    prediction_column="frisked_predicted",
    group_columns=["race_label", "recorded_sex_label"],
    classes=[0, 1],
    score_columns={0: "probability_no_frisk", 1: "probability_frisk"},
    model_id="logistic_demographics_included",
    split="dev",
    threshold=0.5,
    calibration="uncalibrated logistic probabilities",
    feature_columns=training_feature_columns,
)
path = save_evaluation("../../data/fairness", values, gaps, manifest)
```

For joint outcomes pass `classes=["00", "01", "10", "11"]` and one score
column per class. The helper reports each class as one-versus-rest. Set
`conditioning_columns` to an agreed list to calculate conditional statistical
parity. Undefined denominators stay visible as `undefined`. Missing required
inputs are recorded as `requires_input`.

The result signature records the sorted input rows and evaluation settings.
Model training provenance, dataset version, and calibration method should be
recorded by the caller in its own experiment manifest. The `split` argument
labels the result and does not restrict access to a sealed test file.

## Individual and causal assessments

`individual_causal_fairness.py` provides two additional functions. Call
`assess_similarity` with paired predictions from sensitive input changes, the
raw training feature list, sensitive column names, and comparable pairs with
`output_distance` and `allowed_distance`. The latter must be derived from an
agreed similarity metric. The result reports violation counts and rates.

Call `assess_causal_paths` with directed graph edges, the sensitive and outcome
nodes, resolving variables, proxy variables, and illegitimate edges. It lists
the violating paths for each supplied classification. Counterfactual pairs
must come from a justified structural causal intervention. The function reports
their prediction disagreement rate. Save the supplied graph, assumptions,
intervention protocol, pair selection and results with the experiment manifest.
These checks are conditional on that evidence and do not identify causal effects
from observational data. Missing inputs receive `requires_input`.

The path checks use a simplified rule in which a resolving or proxy variable
on a path determines its classification. Researchers must review whether that
rule fits the causal question.

## Unified evaluation

Use `evaluate_complete` from `complete_classification_fairness.py` with the same arguments as
`evaluate`. Pass `similarity` and `causal` dictionaries containing the keyword
arguments described above. Supply `evidence_notes` with the research rationale,
pair selection and intervention protocol. The returned manifest includes the
assessment evidence and its input signature.

```python
from complete_classification_fairness import evaluate_complete, save_complete, comparison_matrix

values, gaps, manifest = evaluate_complete(
    predictions, **evaluation_settings,
    similarity=similarity_inputs, causal=causal_inputs,
    evidence_notes=research_notes,
)
save_complete("../../data/fairness", values, gaps, manifest)
matrix = comparison_matrix(values)
```

Concatenate values from models for a comparison matrix. Its cells summarize
the range of calculated values across groups and components. Use the detailed
values table to inspect classes, score bins and missing assessments. Graph
checks and counterfactual rates remain conditional on supplied assumptions.
Missing evidence is shown as `requires_input`.

## NYPD evidence

The pilot notebook generates paired predictions and exact-match comparisons.
Causal assessments require justified research inputs.
