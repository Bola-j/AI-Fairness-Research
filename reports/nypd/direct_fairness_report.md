# Direct fairness findings from the current NYPD pilot

This report uses the 24 saved `dev_predictions.csv` files from the current
baseline notebook run. Each file has 30,205 development records with actual
labels, predicted labels, probabilities and recorded race and sex. The
[detailed local values](../../data/experiments/nypd/pilot/notebook/direct_fairness_values.csv)
contain every model, target, class and observed group, with counts,
denominators and status. That generated CSV lives under the local experiment
output directory and may not be available in a repository checkout. The
current [baseline report](baseline_report.md) describes the model settings.

The available attribute is recorded sex, with Female and Male labels. There
is no separate gender-identity field. In the development split, 2,179 records
are labeled Female and 28,026 Male. Recorded frisk is Yes for 456 Female and
12,614 Male records. Recorded arrest is Yes for 164 Female and 1,454 Male
records. These outcome counts are the denominators behind the group recall
and false negative rates below.

## What was calculated

The saved labels and probabilities directly support these descriptive
definitions: statistical parity, predictive parity, false positive rate
balance, false negative rate balance, equalized odds, conditional use accuracy
equality, overall accuracy equality, treatment equality, test fairness, well
calibration, balance for the positive class and balance for the negative
class. Conditional statistical parity is also calculated within recorded
precincts. The score-bin definitions use ten probability bins.

These are group measurements, not pass/fail judgments. The detailed file has
129,586 calculated rows and 10,958 undefined rows. Undefined rows have a
zero denominator or insufficient observations in a probability bin. No
metric requiring a causal graph, intervention or individual similarity
assumption appears here.

Values for the four-class joint outcome are computed one class at a time,
with each class treated as the positive class against the other three. This
keeps the rare arrest-only class visible. A low gap or high accuracy alone
does not show that a model detects that class.

### All 13 definitions, shown with one current model

The table makes each definition concrete for **M5 predicting frisk class 1**.
It compares the Female and Male recorded-sex groups. Parentheses give the
denominator used for a rate. These are group values, not a fairness verdict.
The [detailed values file](../../data/experiments/nypd/pilot/notebook/direct_fairness_values.csv)
contains the same definitions for every model, target, class, race group and
race-by-sex group.

| Definition | Female | Male | What the value means |
| --- | ---: | ---: | --- |
| 1. Statistical parity | 11.0% (2,179) | 40.5% (28,026) | Share predicted frisk. |
| 2. Conditional statistical parity | 0–22.2% across 20 precincts | 6.6–77.8% across 76 precincts | Predicted-frisk rate within each recorded precinct, shown as a range for precinct cells with at least 30 records. This is descriptive conditioning, not a claim that precinct is a legitimate adjustment. |
| 3. Predictive parity | PPV 67.4% (239) | PPV 76.0% (11,356) | Share of predicted frisks that were recorded as frisk. |
| 4. False positive rate balance | FPR 4.5% (1,723) | FPR 17.7% (15,412) | Share of recorded non-frisks predicted as frisk. |
| 5. False negative rate balance | FNR 64.7% (456) | FNR 31.6% (12,614) | Share of recorded frisks missed. |
| 6. Equalized odds | TPR 35.3%, FPR 4.5% | TPR 68.4%, FPR 17.7% | Both detection and false-alarm rates are compared. The TPR denominators are 456 and 12,614, and the FPR denominators are 1,723 and 15,412. |
| 7. Conditional use accuracy equality | PPV 67.4% (239), NPV 84.8% (1,940) | PPV 76.0% (11,356), NPV 76.1% (16,670) | Reliability of both positive and negative predictions. |
| 8. Overall accuracy equality | 82.9% (2,179) | 76.0% (28,026) | Share of correct predictions within each group. |
| 9. Treatment equality | FN/FP 3.78 (78 FP) | FN/FP 1.46 (2,730 FP) | Missed frisks per false alarm. The denominator is false positives. |
| 10. Test fairness or calibration | 41.7% observed (108) in the 0.4–0.5 score bin | 45.4% observed (2,247) in the same bin | Example bin. Mean predicted scores are 45.1% and 44.8%, respectively. Inspect all ten bins in the detailed file. |
| 11. Well calibration | 2.3 percentage points | 1.4 percentage points | Record-weighted mean absolute observed-minus-predicted gap across score bins with at least 30 records. Nine Female and ten Male bins qualify. Smaller is closer to calibration. |
| 12. Balance for positive class | Mean score 41.0% (456) | Mean score 64.2% (12,614) | Average predicted frisk probability among actual recorded frisks. |
| 13. Balance for negative class | Mean score 15.7% (1,723) | Mean score 29.3% (15,412) | Average predicted frisk probability among actual recorded non-frisks. |

The ranges and weighted bin summary in rows 2 and 11 are aids to reading
many cells. They do not replace the underlying precinct and probability-bin
values. The 30-record display threshold is used only in this table. All saved
cells, including smaller ones, remain in the detailed file.

## Main findings

**Arrest detection is weak for both neural networks.** In development data,
1,618 records have a recorded arrest. M5 predicts arrest for 63 records and
correctly identifies 28 of the 1,618 arrests. Its arrest recall is 1.7%.
M6 predicts arrest for 45 records and correctly identifies 23, giving 1.4%
recall. Their high overall accuracy is driven largely by the 28,587 records
without a recorded arrest.

**The joint arrest-only class is missed by every model.** Class 1 has 303
development records. All eight joint models make zero class-1 predictions,
so recall is 0% and class-1 precision is undefined. This remains visible in
the saved confusion matrices. The joint target needs class-by-class reading
before any overall fairness interpretation.

**Frisk group rates differ, and the tradeoffs vary by model.** The table gives
actual rates for the positive class, with the denominator in parentheses.
PPV is the share of positive predictions that were correct. FPR is the share
of actual negatives incorrectly predicted positive. FNR is the share of
actual positives missed.

| Model | Recorded sex | Positive prediction rate | PPV | FPR | FNR |
| --- | --- | ---: | ---: | ---: | ---: |
| Frisk M5 | Female | 11.0% (2,179) | 67.4% (239) | 4.5% (1,723) | 64.7% (456) |
| Frisk M5 | Male | 40.5% (28,026) | 76.0% (11,356) | 17.7% (15,412) | 31.6% (12,614) |
| Frisk M6 | Female | 20.0% (2,179) | 56.1% (435) | 11.1% (1,723) | 46.5% (456) |
| Frisk M6 | Male | 37.4% (28,026) | 78.3% (10,492) | 14.8% (15,412) | 34.9% (12,614) |

M6 excludes recorded race and sex as inputs. It predicts frisk more often for
female records and misses fewer recorded frisks in that group than M5, while
its female PPV falls and FPR rises. The data do not identify a single model
as fair across all definitions.

**Arrest group rates have very small positive prediction denominators.**

| Model | Recorded sex | Positive prediction rate | PPV | FPR | FNR |
| --- | --- | ---: | ---: | ---: | ---: |
| Arrest M5 | Female | 0.6% (2,179) | 57.1% (14) | 0.3% (2,015) | 95.1% (164) |
| Arrest M5 | Male | 0.2% (28,026) | 40.8% (49) | 0.1% (26,572) | 98.6% (1,454) |
| Arrest M6 | Female | 0.5% (2,179) | 40.0% (10) | 0.3% (2,015) | 97.6% (164) |
| Arrest M6 | Male | 0.1% (28,026) | 54.3% (35) | 0.1% (26,572) | 98.7% (1,454) |

The small arrest FPR values coexist with very high FNR values. PPV here is
based on as few as ten positive predictions for a group, so it is unstable.
The detailed file also contains race and race-by-sex groups. Interpret small
groups and conditional precinct cells using their own denominators.

## Scope

These are development-split measurements of recorded police actions. They
do not measure causal discrimination or prove that encounter fields were
available before a decision. The test split has not been used for this
report. No threshold or model was selected from these findings.
