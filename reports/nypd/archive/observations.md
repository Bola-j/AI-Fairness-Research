# NYPD standardized-cohort observations

These observations use the 1,208,204-row complete core in Part II of the [unified EDA notebook](../../../notebooks/nypd/04_eda.ipynb). The [annual-source observations](observations_annual_source_reference.md) use all source records and different rules.

1. **Core coverage varies by year.** The core includes 85.80% of 2003 stops, 82.51% of 2004, 84.98% of 2005, and 93.42% of 2006. Any trend is therefore conditional on a changing selected population.
2. **Recorded outcomes differ across years within the core.** The arrest-Yes rate is 8.16% in 2003 and 4.16% in 2006. The frisk-Yes rate is 46.36% and 42.85%, respectively. These are descriptive rates among recorded stops, not population risks or causal estimates.
3. **Sparse fields remain question-specific.** The 138-column full cohort retains fields such as `rescode`, arrest/summons offense text, and year-specific location details. Their blank counts and source-year coverage are in the [all-column audit](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/full_column_coverage_by_year.csv). The core does not impute them.
4. **Coordinates require a separate denominator.** The location file contains 498,912 numeric pairs from the full cohort: 24,336 in 2004 and 474,576 in 2006. Geographic interpretation needs coordinate-system and validity checks.

Recorded demographics, reasons, actions, and outcomes reflect NYPD entries. The files do not include a non-stopped comparison group or independently verified ground truth. Group differences warrant careful, question-specific follow-up rather than an automatic fairness conclusion.
