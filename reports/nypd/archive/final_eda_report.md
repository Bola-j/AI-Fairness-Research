# NYPD standardized-cohort EDA (2003–2006)

This report summarizes the standardized-cohort part of the unified [EDA notebook](../../../notebooks/nypd/04_eda.ipynb) and its [cleaning run](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/manifest.json). The [annual-source report](final_eda_annual_source_reference.md) covers a different population; keep its rates separate from the core results below. The annual source files and field specifications are available from the [NYPD](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page).

## Population and coverage

The four annual files contain **1,379,056 recorded stops**. The standardized full research cohort has **1,245,007 stops × 138 columns** after requiring documented race, F/M recorded sex, usable age, documented build, and five documented binary outcomes. The main **38-column core has 1,208,204 stops** after removing rows with any blank core value. Thus 36,803 full-cohort rows do not enter the core; the core is 87.61% of all source rows. One row is a recorded stop, not a unique person.

| Source year | All stops | Full research | Complete core | Core share of all |
|---|---:|---:|---:|---:|
| 2003 | 160,851 | 138,886 | 138,014 | 85.80% |
| 2004 | 313,523 | 270,981 | 258,688 | 82.51% |
| 2005 | 398,191 | 350,712 | 338,363 | 84.98% |
| 2006 | 506,491 | 484,428 | 473,139 | 93.42% |

The core is complete only in its selected 38 fields. The [full-column audit](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/full_column_coverage_by_year.csv) preserves sparse-field coverage for every full research field and source year. A separate [location file](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/nypd_location_complete.csv) has **498,912 stops × 3 fields** with finite numeric coordinate pairs, drawn from the full cohort. It has no 2003 or 2005 rows; its pairs have not been geographically validated. No other generated output contains coordinates.

## Recorded outcomes in the complete core

Each rate uses all core stops for its year as the denominator. All core records have documented arrest and frisk labels.

| Source year | Core stops | Arrest recorded Yes | Arrest % | Frisk recorded Yes | Frisk % |
|---|---:|---:|---:|---:|---:|
| 2003 | 138,014 | 11,267 | 8.16% | 63,989 | 46.36% |
| 2004 | 258,688 | 14,032 | 5.42% | 107,718 | 41.64% |
| 2005 | 338,363 | 17,024 | 5.03% | 143,626 | 42.45% |
| 2006 | 473,139 | 19,695 | 4.16% | 202,718 | 42.85% |
| **Total** | **1,208,204** | **62,018** | **5.13%** | **518,051** | **42.88%** |

The notebook also gives group sizes and unadjusted rates by recorded race, recorded sex, age band, stop hour, and precinct. These are descriptive comparisons within the selected core; the annual differences may reflect changes in selection, encounters, reporting, or policing practice. They do not establish causal effects or fairness outcomes. The dataset lacks people who were not stopped and cannot estimate population stop risk.

## Next analysis decisions

Use the full cohort and its coverage table to inspect sparse fields before a question-specific analysis. Keep conditional arrest and summons offense fields missing where recorded missing, and review conflicts with their outcome flags. Use the location file only for location questions after checking coordinate reference system and geographic validity. Before any predictive analysis, define the prediction point and audit whether officer-recorded reasons (`cs_*`, `ac_*`) and post-stop fields were available then; arrest and frisk are outcomes, not pre-stop features. Report selection counts and denominators for every comparison.
