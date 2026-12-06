# NYPD Stop, Question and Frisk EDA (2003-2006)

## 1. Dataset and methodology

The four local NYPD annual files contain **1,379,056 recorded stops**. One row is one documented stop. The EDA reads only arrest, frisk, race, sex, reported age, stop precinct, and serial number. Annual specifications contain 111 fields in 2003-2005 and 112 in 2006; 2006 adds `wepfound` and renames address/detail fields (for example, `addrpct` to `adrpct`, `addrnum` to `adrnum`, and `dettypcm` to `dettyp_c`). The selected core fields keep their names and meanings. Annual codebooks were checked before combining them. Source: [NYPD Stop, Question and Frisk reports and codebooks](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page). Outcome rates use only valid `Y`/`N` outcomes. Age analyses use reported ages 1-98; this is an explicit analysis rule, not a codebook-defined sentinel rule. All other rows remain in non-age analyses.

| Year | Stops | Arrests / valid outcome n | Arrest rate | Frisked / valid outcome n | Frisk rate |
|---|---:|---:|---:|---:|---:|
| 2003 | 160,851 | 12,485 / 160,851 | 7.76% | 74,045 / 160,851 | 46.03% |
| 2004 | 313,523 | 16,354 / 313,522 | 5.22% | 130,039 / 313,523 | 41.48% |
| 2005 | 398,191 | 19,063 / 398,191 | 4.79% | 167,893 / 398,191 | 42.16% |
| 2006 | 506,491 | 20,947 / 506,491 | 4.14% | 217,179 / 506,491 | 42.88% |

## 2. Data quality

The codebooks consistently define arrest/frisk `Y` as yes and `N` as no. There is one blank arrest value (2004) and no invalid frisk outcomes. The race codes include `Z` = Other, `X` = Unknown, and blank = Not listed; sex `Z` = Unknown and blank = Not listed. These meanings are field-specific and verified in all four annual codebooks. There are 91 unrecognized race `U` codes. The files contain **53,646** ages outside 1-98, **1,391** precincts missing or outside the documented 1-123 range, and two 2006 records with incomplete precinct/serial identifiers. No duplicate complete year+precinct+serial identifiers were found. No records were silently removed or reclassified.

The unusually large **race Other x sex Unknown** cell totals 58,101 records (4.21% of all stops). Its share of annual stops is 5.24% (2003), 6.08% (2004), 4.91% (2005), and 2.18% (2006). The codebooks confirm the distinct field-specific meanings; they do not establish that the combination is erroneous. It is retained as coded. Within this cell, the arrest rate is 3.26% among 58,100 valid arrest outcomes and the frisk rate is 40.49% among 58,101 valid outcomes. The change in its recorded prevalence warrants checking data collection and coding provenance.

## 3. Main statistical findings

Across all years, 68,849 of 1,379,055 valid arrest outcomes are positive (4.99%); 589,156 of 1,379,056 valid frisk outcomes are positive (42.72%). The joint table has 56,803 stops with both arrest and frisk recorded as positive. These are police actions, not independent ground-truth measures of criminality.

Recorded stops increased from 160,851 in 2003 to 506,491 in 2006. The arrest rate fell 3.62 percentage points, from 7.76% to 4.14%, even as annual arrest counts rose. The frisk rate declined overall by 3.15 points, from 46.03% to 42.88%, after reaching 41.48% in 2004. Stop selection, deployment, encounter mix, and reporting may contribute; the records cannot identify causes.

## 4. Demographic and intersectional findings

Black-coded stops account for 696,775 records (50.53%); White Hispanic stops 322,588 (23.39%); White stops 140,749 (10.21%); and Black Hispanic stops 74,880 (5.43%). The largest race x sex cell is Black x Male (639,471; 46.37%). The Other x Unknown-sex cell is unusually large and varies substantially by year, as detailed above.

Overall frisk rates were 45.84% among Black-coded stops (n=696,775), 29.63% among White-coded stops (n=140,749), 48.84% among Black Hispanic stops (n=74,880), and 27.03% among Asian/Pacific Islander stops (n=38,000). Black male records had a 47.72% frisk rate (n=639,471), compared with 21.80% among Black female records (n=48,382). These unadjusted differences combine age, precinct, encounter circumstances, and selection into documented stops. They do not establish discrimination.

Among records with age 1-98, frisk rates were 48.11% at ages 1-17 (n=208,983), 48.05% at ages 18-24 (n=474,606), and 21.74% at ages 65-98 (n=6,283). The broad age contrast is descriptive; age reporting outside the chosen range and age composition limit interpretation.

## 5. Historical changes

Black-coded stops increased from 48.31% (77,704 stops) in 2003 to 52.81% (267,468) in 2006. Unknown/blank sex coding also changed: sex `Z` accounted for 7.37% of 2003 stops, 6.68% in 2005, and 2.94% in 2006. Changing recording, stop selection, or field practices could contribute; these patterns should be considered when comparing group rates over time. They do not measure population stop risk or show a policy effect.

## 6. Important limitations

These records cover documented police stops, not the NYC population or every possible encounter. Demographic shares among stops are not resident stop-risk estimates. Arrest and frisk are recorded police actions. Group-specific rates are conditional on stops with valid outcomes and are not predictive-model fairness metrics. Rates are unadjusted; the data do not provide resident exposure, deployment, independent stop-justification measures, or enough information to resolve changing encounter composition. Precinct is stop location, not residence. No causal inference, hypothesis testing, or model training was performed.

## 7. Evidence-backed research observations

1. **Stop volume grew as arrest rate declined.** Stops more than tripled from 2003 to 2006; arrest rate fell from 7.76% to 4.14%, while frisk rate ended 3.15 points below 2003. Changes in selection, deployment, encounter mix, or reporting are possible explanations. Without comparison populations or adjustment, these changes cannot be labeled as improvement or deterioration in fairness. This motivates within-year and within-precinct follow-up.
2. **Recorded composition and coding shifted.** Black-coded share rose 4.50 points between 2003 and 2006. The Other x Unknown-sex cell moved from 6.08% of 2004 stops to 2.18% in 2006. Selection and local conditions may affect composition; coding practice may affect the anomalous intersection. The files alone cannot distinguish these explanations. Both shifts matter for measuring group outcomes consistently.
3. **Unadjusted frisk rates differed across groups.** Black-coded stops had a 45.84% rate versus 29.63% for White-coded stops; ages 1-17 had 48.11% versus 21.74% for ages 65-98. Age, sex, location, circumstances, and selection may explain or contribute. These records cannot establish discrimination, but identify comparisons for carefully stratified measurement.
4. **Precinct rates varied widely.** Among 77 precincts with at least 500 valid outcomes, arrest rates ranged 1.39%-11.82% and frisk rates 18.96%-70.58%. Local stop mix, deployment, or recording are possible explanations. Without exposure and case-mix data, precinct rates are not performance or fairness scores.

## 8. Potential follow-up research questions

- Do group outcome-rate differences persist within comparable year, reported-age band, sex, and stop precinct?
- What collection or coding process produced the large Other-race x Unknown-sex intersection, and why did its share change across years?
- How do stop representation and outcome rates compare with appropriate population exposure and police deployment data?
- Are stop-ground and encounter fields defined and recorded comparably enough to support a later contextual analysis?

The all-source calculations and figures are in Part I of the [unified NYPD EDA notebook](../../../notebooks/nypd/04_eda.ipynb).
