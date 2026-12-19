# NYPD pilot baseline report

The pilot notebook evaluates retrospective models of recorded frisk, arrest,
and their joint outcome. Inputs include recorded encounter circumstances whose
availability before a decision has not been established.

This is the current baseline report for
[`06_baseline_pilot.ipynb`](../../notebooks/nypd/06_baseline_pilot.ipynb).
It records the configuration and defines how to read this run's results.
The [previous pilot report](archive/pilot_baseline_previous_run.md) is
historical and its scores do not describe the current run.

## Data and evaluation

The complete core contains 1,208,204 records. The full split targets 80% train,
10% development and 10% test. The 302,051-record pilot is sampled within those
roles and retains each record's full-run assignment. The notebook uses 241,640
pilot training records and 30,205 development records. Stratification covers
recorded race, sex and joint outcome. Small groups can still yield uncertain
fairness estimates.

### Recorded sex in the pilot

The saved field is `recorded_sex_label`. The baseline dataset has no separate
gender field, so these figures do not measure gender identity. The labels in
this pilot are Female and Male.

| Recorded sex | Training records | Development records | Development frisk: No / Yes | Development arrest: No / Yes |
| --- | ---: | ---: | ---: | ---: |
| Female | 17,401 | 2,179 | 1,723 / 456 | 2,015 / 164 |
| Male | 224,239 | 28,026 | 15,412 / 12,614 | 26,572 / 1,454 |

Development joint classes 0 (neither), 1 (arrest only), 2 (frisk only) and
3 (both) contain 1,667 / 56 / 348 / 108 Female records and
15,165 / 247 / 11,407 / 1,207 Male records. These are recorded outcomes,
not model predictions.

## Shared inputs and model variants

All models use standardized numeric fields and one-hot encoded categorical
fields. M1, M3 and M5 include recorded race and sex as inputs. M2, M4 and M6
exclude those two fields. Each model is fitted separately for binary frisk,
binary arrest and the four-class joint outcome. Joint class 0 means neither
action, 1 arrest only, 2 frisk only and 3 both actions. The settings below are
baseline starting choices, not tuned optima.

## Logistic regression

M1 and M2 use scikit-learn logistic regression with `C=1.0`, the `lbfgs`
solver, a maximum of 1,000 iterations and no class weights. This gives a
regularized linear reference model. `C=1.0` is an initial regularization
choice. The iteration limit gives the solver room to converge, but convergence
should still be checked after fitting. The joint run fits directly to four
classes rather than combining two binary predictions.

## Linear SVM

M3 and M4 use `SGDClassifier` with hinge loss, an L2 penalty,
`alpha=0.0001`, a maximum of 1,000 iterations, tolerance `0.001` and seed
42. This provides a second linear baseline with a different loss. The model
fits on 90% of its assigned training records. The other 10% is a stratified
holdout used for sigmoid calibration, which supplies class probabilities for
the saved predictions and ensembles. These settings have not been tuned.

## Neural network

M5 and M6 use the same PyTorch network with hidden layers of 128, 64 and 32 units,
ReLU activations and 10% dropout after each hidden layer. These layers provide
nonlinear capacity. Dropout and weight decay limit overfitting. Training uses Adam,
cross-entropy loss, a batch size of 256, learning rate 0.001 and weight decay
0.0001. Early stopping uses accuracy on a 10% holdout drawn from the training
data, with patience 10 and a maximum of 100 epochs. CUDA is required for fitting.
Seed 42 controls the training holdout and model initialization.

This architecture is a starting choice for the pilot. Its benefit over the
previous 64–32 network has not been measured. Compare development accuracy,
balanced accuracy, macro F1 and subgroup results on the same split. Keep the
test set reserved for final evaluation.

## Ensembles and limitations

E1 averages the aligned class probabilities from M1, M3 and M5. E2 does the
same for M2, M4 and M6. Each component has equal weight. This checks whether
their different predictions help, but the weights have not been optimized.

Accuracy-based early stopping is a concern for the rare arrest outcome and
especially the arrest-only joint class. High overall accuracy can coexist with
poor recall for these classes. The logistic regression and neural network do
not use class weights, and the SVM uses its default unweighted classes.
Inspect confusion matrices and per-class precision, recall, F1 and support
before interpreting overall accuracy. Compare alternative settings on
development data before making an optimality claim.

## Training outputs

The baseline notebook saves one development prediction row per record with
the actual label, predicted label and probability for every class. It also
saves a confusion matrix and per-class precision, recall, F1 and support for
each model and target. Race, recorded sex and precinct remain in the
prediction file so later fairness analysis can use the same results without
retraining. The notebook does not calculate fairness metrics.

The class metrics file also gives the number of predictions for each class.
Precision is marked undefined when a class has no predictions, and recall is
marked undefined when a class has no actual development cases. Macro F1 uses
zero for an undefined class F1 in its aggregate. Re-evaluating the same
model and target replaces its performance summary row. Each run manifest
records the model hyperparameters, preprocessing, training and development
counts, and the retrospective scope.

## Current run results

The current saved development run has 24 prediction files, one for each
model and target. The [direct fairness findings](direct_fairness_report.md)
use these files. They report group rates and denominators from the current
run, including cases where a rate is undefined. The [previous pilot
report](archive/pilot_baseline_previous_run.md) remains historical.

The current results are development-split observations. Read each model's
`run.json` with its `class_metrics.csv` and `confusion_matrix.csv` to
confirm the fitted settings and the performance of every class. This report
does not contain a final test-split assessment.

## Issues to review after this round

Keep the current fitting settings for this baseline round. After reviewing
the new development confusion matrices and per-class metrics, investigate:

- The neural network selects its best epoch using internal validation
  accuracy. Compare macro F1 or balanced accuracy for early stopping,
  especially for arrest and the rare arrest-only joint class.
- The classifiers currently use unweighted classes. Compare class weighting
  only after recording its effects on rare-class recall, precision and
  probability calibration.
- Check and record convergence for logistic regression and the linear SVM
  during the next fitting review.

These are follow-up questions, not changes to the current model configuration
or claims that alternative settings will improve the results.
