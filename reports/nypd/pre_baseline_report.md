# NYPD pre-baseline research report (2003–2006)

**Status:** Consolidated technical record of completed metadata inspection, raw combination, cleaning, and descriptive EDA. **Audience:** research team and course assessors. **Unit:** one recorded stop, not one unique person. **Evidence date:** completed cleaning run of 2026-11-29; report assembled 2026-12-06. Baseline modeling, fairness experiments, and mitigations follow this work.

## Contents

1. [Decision summary](#decision-summary)
2. [Metadata inspection](#1-metadata-inspection-and-source-readiness)
3. [Raw combination](#2-raw-annual-combination)
4. [Cleaning and cohorts](#3-cleaning-normalization-and-cohorts)
5. [Descriptive EDA](#4-descriptive-eda)
6. [Research-context observations](#research-context-observations-and-follow-up)
7. [Handoff and evidence status](#5-handoff-to-the-next-research-stages)

## Decision summary

The four annual NYPD files contain **1,379,056 recorded stops**. Their schemas can be combined without replacing source values. The latest completed cleaning [manifest](../../data/processed/nypd/cleaning/run_20261129_132430_510450/manifest.json) verifies those source rows, produces a **1,245,007-row full research cohort**, and selects a **1,208,204-row, 38-field complete core** for the principal cohort EDA. The unified [EDA notebook](../../notebooks/nypd/04_eda.ipynb) also analyzes all source records. Keep the two populations and their outcome denominators separate. The data contain documented stops only, so they cannot estimate population stop risk or establish causal discrimination.

**Run reconciliation:** the completed 2026-11-29 runs `run_20261129_124656_720987` and `run_20261129_132430_510450` agree on physical row counts, cohort-to-file mappings, full/core columns, core selection, and 2006 mappings. Some prose values in the later manifest’s `rules` contain replacement characters; the earlier [readable manifest](../../data/processed/nypd/cleaning/run_20261129_124656_720987/manifest.json) supports the rule wording here, while the later manifest supports current saved counts. This is a documentation encoding issue, not evidence of a changed cohort.

**Source of truth:** the four numbered [NYPD notebooks](../../notebooks/nypd/), the current completed cleaning run above, its [dataset inventory](../../data/processed/nypd/cleaning/run_20261129_132430_510450/dataset_inventory.csv), and the official [NYPD data and specifications](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page). Earlier detailed reports are retained in [archive](archive/) as research history. This report uses saved manifests and the unified EDA notebook executed end to end on 2026-12-06: all 53 code cells completed without errors, including the intersection heatmap output.

### Stage evidence status

| Stage | Saved proof | Status for this report | Limit |
|---|---|---|---|
| Metadata inspection | Four annual profiles, codebook comparisons and archive audit in the notebook | Prior saved outputs inspected | Source semantics that the local 2006 workbook does not define remain unresolved. |
| Raw combination | Written-row reconciliation by year and raw-union manifest | Prior saved output and artifact inspected | Row equality and order were subsequently checked during cleaning; the union itself preserves source values. |
| Cleaning | Completed run manifest, inventory, dictionary, status and coverage tables | Latest saved counts reconciled; attrition recalculated from the broad audit for this report | The cleaning notebook was not rerun for this report; damaged prose in the later manifest is noted above. |
| EDA | Unified notebook outputs, assertions and intersection PNG | Rerun 2026-12-06: 53/53 code cells completed, zero cell errors | Descriptive execution is not model validation or causal evidence. |

## 1. Metadata inspection and source readiness

**Method and evidence.** The [metadata notebook](../../notebooks/nypd/01_metadata_inspection.ipynb) profiles each complete annual CSV and local file specification, checks archive integrity, compares headers and code labels, and records year-specific blank coverage. Its historical [detailed report](archive/metadata_report.md) gives the full field audit.

| Source year | Recorded stops | Source fields | Key observation |
|---:|---:|---:|---|
| 2003 | 160,851 | 111 | Same field-name set as 2004–2005 |
| 2004 | 313,523 | 111 | Same field-name set; field order may differ |
| 2005 | 398,191 | 111 | Complete official archive used |
| 2006 | 506,491 | 112 | 101 names overlap with earlier files; 11 new names and 10 earlier names absent |
| **Total** | **1,379,056** | **122 distinct source names** | 123 columns after adding `source_year` |

**Findings and decisions.** The 2005/2006 Downloads-root archives were truncated and quarantined; only the complete official copies entered this workflow. The 2006 spellings (`adrpct`/`addrpct`, `dettyp_c`/`dettypcm`, and related pairs) needed field-specific review. `wepfound` appears in the 2006 CSV without a matching local workbook entry, so its exact meaning remains unresolved. Some fields are absent in whole years; absence is distinct from an observed blank. Parsing types differ across years for several fields, including age and dates, so raw string-preserving combination was appropriate. Race, sex, and outcome letters require field-specific codebooks rather than one global mapping. **Handoff:** retain source fields and add provenance before normalization. [Method: full-file CSV/codebook inspection; sample: all four annual files; confidence: high for observed row/header counts, limited for unresolved 2006 semantics; tags: `metadata`, `schema`, `provenance`.]

**Schema detail.** The 2006 CSV adds `adrnum`, `adrpct`, `detail1_`, `details_`, `dettyp_c`, `premtyp`, `prenam`, `rescod`, `strintr`, `strname`, and `wepfound`; it lacks earlier `addrnum`, `addrpct`, `detailCM`, `dettypCM`, `lineCM`, `premname`, `premtype`, `rescode`, `stinter`, and `stname`. The raw union retains both spellings. Candidate 2006 mappings are reviewed during cleaning and remain source-specific interpretations where the local workbook has no exact field match.

**Coverage and integrity detail.** `othfeatr`, `aptnum`, `state`, and `zip` are entirely blank in all four inspected files. Coordinates are entirely blank in 2003 and 2005, mostly blank in 2004, and substantially populated in 2006; location questions therefore require their own year-specific coverage. The annual inspection found no exact duplicate rows, which does not establish unique people. The archived [metadata audit](archive/metadata_report.md) lists every field blank in a whole year and the observed codebook values.

## 2. Raw annual combination

**Method and evidence.** The [combination notebook](../../notebooks/nypd/02_combine_raw_data.ipynb) reads annual files as strings in 50,000-row chunks, builds the ordered union of 122 source names, adds `source_year`, and writes the [raw union](../../data/processed/nypd/nypd_2003_2006_raw_union.csv) and [manifest](../../data/processed/nypd/nypd_2003_2006_raw_union_manifest.json). It checks for duplicate headers, unexpected year values, source-field differences, and written row counts.

| Year | Expected rows | Written rows | Reconciled |
|---:|---:|---:|:---:|
| 2003 | 160,851 | 160,851 | Yes |
| 2004 | 313,523 | 313,523 | Yes |
| 2005 | 398,191 | 398,191 | Yes |
| 2006 | 506,491 | 506,491 | Yes |

The result is **1,379,056 rows × 123 columns**: 122 original names plus provenance. Missing year-specific columns remain blank in rows from years where they were absent; the union does not assert shared meaning for similarly named fields. The cleaning run subsequently compared the raw union with annual rows by value and order. **Handoff:** normalize and select research fields only after preserving this source layer. [Method: chunked row-wise union and count/value checks; sample: all source records; confidence: high for counts and provenance; tags: `combination`, `provenance`.]

## 3. Cleaning, normalization, and cohorts

**Method and evidence.** The [cleaning notebook](../../notebooks/nypd/03_cleaning.ipynb) reviews age, time, dates, precinct, coordinates, outcomes, demographics, reasons, actions, build, and 2006 field mappings before writing exports. The latest completed [manifest](../../data/processed/nypd/cleaning/run_20261129_132430_510450/manifest.json), [data dictionary](../../data/processed/nypd/cleaning/run_20261129_132430_510450/data_dictionary.csv), [source-field inventory](../../data/processed/nypd/cleaning/run_20261129_132430_510450/source_field_inventory.csv), [normalization status](../../data/processed/nypd/cleaning/run_20261129_132430_510450/normalization_status_by_year.csv), and [full-column coverage](../../data/processed/nypd/cleaning/run_20261129_132430_510450/full_column_coverage_by_year.csv) are the saved evidence. The archived [cleaning report](archive/cleaning_rules_and_decisions.md) documents the original decisions.

| Saved physical dataset | Rows | Columns | Use and selection |
|---|---:|---:|---|
| Broad cleaned audit | 1,379,056 | 244 | All stops; preserves source-derived review evidence |
| Full research cohort | 1,245,007 | 138 | Documented race, F/M sex, usable age 1–120, build, and five valid binary outcomes |
| Complete core | 1,208,204 | 38 | Full cohort with every planned core field populated |
| Precinct candidate full | 1,243,858 | 138 | Full cohort with documented precinct |
| Arrest-recorded full / core | 64,475 / 62,018 | 138 / 38 | Outcome-specific selected rows |
| Numeric location pairs | 498,912 | 3 | Full-cohort records with finite numeric X/Y pairs |

The full cohort excludes **134,049** source records; the complete core excludes another **36,803**. The core represents **87.61%** of source rows. The logical cohort inventory lists 14 names; some share a physical CSV when their row sets are identical. The broad audit and research files use `stop_record_id` for record provenance. The ID identifies a stop rather than a person. Original source files and the raw union retain original values; compact outputs use reviewed mappings and labels.

**Decisions.** No blanket imputation was applied. Age may be derived from same-record DOB and stop date only under the notebook's checks for blank/zero recorded age. Outcome `Y`/`N`, race, sex, precinct, time, duration, and reason/action labels are normalized per field and source year. The 138-column full cohort retains sparse fields for later question-specific use; the core removes rows missing any of its 38 selected fields. A documented precinct is not independent geographic validation. The 498,912 numeric coordinate pairs occur only in 2004 (**24,336**) and 2006 (**474,576**) and need coordinate-system and plausibility review before spatial claims. `wepfound` and some 2006 field equivalences still require source confirmation. Officer-recorded `cs_*` and `ac_*` fields need a prediction-time audit before modeling. [Method: codebook-guided cleaning plus saved export reconciliation; sample: all source records, then selected cohorts; confidence: high for saved shapes and selection, provisional for unresolved field semantics; tags: `cleaning`, `cohorts`, `feature-timing`.]

### Cleaning decision record

| Investigation | Evidence observed | Rule applied and reason | Remaining limit |
|---|---|---|---|
| 2006 schema | Eleven names occur only in 2006 and ten earlier names are absent. | Preserve original names in the raw union; use reviewed row-wise mappings only in research outputs. | A spelling match does not prove identical meaning; `wepfound` lacks a matching local workbook entry. |
| Race and sex | Annual workbooks give field-specific labels; `race=Z` means Other while `sex=Z` means Unknown. | Retain raw codes, derive separate labels/statuses, and require documented race plus F/M recorded sex for the full cohort. | Unknown and unlisted categories remain in the broad audit but are absent from full/core comparisons. |
| Age | Numeric age, DOB and stop dates require year-specific parsing; zero/blank age may be recoverable from same-record dates. | Use recorded nonzero age or a checked date-derived candidate for blank/zero values; require eligible analysis age 1–120 for the full cohort. | The range is an analytical rule, not proof that every age is accurate. `analysis_age_source` records the derivation. |
| Dates and time | 2006 uses a different date format; some earlier dates need leading-zero restoration and some stop times need normalization. | Parse by source year; keep status fields for blanks, failures and year mismatches. | A parseable timestamp does not independently validate when an event occurred. |
| Outcomes and coded fields | Arrest, frisk, search, summons, contraband, stop reasons and additional circumstances have field-specific code labels. | Preserve source values and derive labels/statuses; require documented Y/N values for the five full-cohort outcomes. | Blanks are not silently changed to No; reasons and circumstances need an availability review before modeling. |
| Precinct and coordinates | Precinct codes are compared with annual workbooks; coordinates are absent or sparse in earlier years. | Keep a documented-precinct subset and a separate finite numeric-coordinate file. | Neither test establishes geographic accuracy or a coordinate reference system. |
| Core completeness | The 138-field full cohort contains sparse fields; 38 fields were chosen for the core. | Retain the full schema for question-specific analysis; require all 38 core values populated for the core output. | Complete core rows are selected rows, not imputed versions of the full cohort. |

The [cleaning notebook](../../notebooks/nypd/03_cleaning.ipynb) records the underlying inspections, trial chunks, codebook comparisons and final export assertions. Saved validation covers source-row equality and order, output row counts, inventory/manifest generation, and year-level field coverage. The completed run is evidence for these exported artifacts; it does not validate every source label's real-world accuracy.

### Sequential cohort attrition

The following is a **first-exclusion** count computed from the saved broad audit, using the cleaning notebook's order: documented race → recorded F/M sex → eligible age → documented build → Y/N for frisk, search, arrest, summons and contraband. A row is assigned only its first failed condition. This avoids adding overlapping failures as if they were separate records.

| Year | Source | Race | Sex | Age | Build | Binary outcomes | Full cohort | Full → core loss |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2003 | 160,851 | 2,300 | 10,819 | 3,423 | 5,423 | 0 | 138,886 | 872 |
| 2004 | 313,523 | 10 | 24,735 | 7,653 | 9,861 | 283 | 270,981 | 12,293 |
| 2005 | 398,191 | 81 | 26,569 | 8,406 | 12,423 | 0 | 350,712 | 12,349 |
| 2006 | 506,491 | 0 | 14,876 | 1 | 7,186 | 0 | 484,428 | 11,289 |
| **Total** | **1,379,056** | **2,391** | **76,999** | **19,483** | **34,893** | **283** | **1,245,007** | **36,803** |

The outcome-stage failures were all at `contrabn` in 2004 after the preceding rules; the other four outcome checks contributed zero first failures. Race's 2,391 first failures include unknown, not listed, blank and undocumented values; the 91 undocumented `U` records are only one component. Each row satisfies `source = first failures + full cohort`; `full cohort − core = full → core loss`. The last loss comes from requiring every core field nonblank, so it has no single field attribution in the current saved audit.

### Cohort coverage by source year

| Year | All source stops | Full research | Complete core | Core / source |
|---:|---:|---:|---:|---:|
| 2003 | 160,851 | 138,886 | 138,014 | 85.80% |
| 2004 | 313,523 | 270,981 | 258,688 | 82.51% |
| 2005 | 398,191 | 350,712 | 338,363 | 84.98% |
| 2006 | 506,491 | 484,428 | 473,139 | 93.42% |
| **Total** | **1,379,056** | **1,245,007** | **1,208,204** | **87.61%** |

Coverage changes by year, so core-only trends describe a changing selected population. Neither the full and location cohorts nor their counts are additive; the location rows are selected from the full cohort.

## 4. Descriptive EDA

**Method and evidence.** Part I of the [EDA notebook](../../notebooks/nypd/04_eda.ipynb) reads the four source files and reports all-source quality, targets, demographic representation, intersections, time, and precinct. Part II reads the latest standardized cleaning run and reports coverage, core outcomes, race × recorded-sex heatmaps, age/time/precinct patterns, field coverage, and location availability. Historical source-wide and core analyses are retained in the archived [source report](archive/final_eda_annual_source_reference.md), [core report](archive/final_eda_report.md), [source observations](archive/observations_annual_source_reference.md), and [core observations](archive/observations.md).

### All-source outcomes and quality

Rates use only valid `Y`/`N` outcomes. There is one blank arrest value in 2004 and no invalid frisk values. Across all years, **68,849 / 1,379,055** valid records show arrest (`4.99%`) and **589,156 / 1,379,056** show frisk (`42.72%`); **56,803** show both. Arrest and frisk are police-recorded actions, not independent ground truth.

| Year | Source stops | Arrest Yes / valid n | Arrest rate | Frisk Yes / valid n | Frisk rate |
|---:|---:|---:|---:|---:|---:|
| 2003 | 160,851 | 12,485 / 160,851 | 7.76% | 74,045 / 160,851 | 46.03% |
| 2004 | 313,523 | 16,354 / 313,522 | 5.22% | 130,039 / 313,523 | 41.48% |
| 2005 | 398,191 | 19,063 / 398,191 | 4.79% | 167,893 / 398,191 | 42.16% |
| 2006 | 506,491 | 20,947 / 506,491 | 4.14% | 217,179 / 506,491 | 42.88% |

The all-source analysis retains one blank 2004 arrest label, **91** unrecognized race `U` codes, **53,646** ages outside the explicit 1–98 age analysis range, and **1,391** missing/out-of-range precincts. Race `Z` means Other, race `X` Unknown, and sex `Z` Unknown; blanks remain distinct. The Other-race × Unknown-sex cell contains **58,101 stops (4.21%)** and varied from **6.08%** of 2004 stops to **2.18%** in 2006. The codebooks define the codes but do not explain that cell's prevalence.

### Demographic and contextual patterns in all source records

Black-coded stops were **696,775 (50.53%)** and White-coded stops **140,749 (10.21%)**. The source-wide frisk rate was **45.84%** for Black-coded stops and **29.63%** for White-coded stops; Black Hispanic stops had **48.84%**. Among reported ages 1–98, the frisk rate was **48.11%** at ages 1–17 and **21.74%** at ages 65–98. Across 77 precincts with at least 500 valid outcomes, reported arrest rates ranged **1.39%–11.82%** and frisk rates **18.96%–70.58%**. These are unadjusted comparisons among recorded stops. Age, precinct, circumstances, selection, deployment, and recording may contribute. Precinct indicates stop location, not residence.

Recorded stop volume rose from **160,851** in 2003 to **506,491** in 2006 while the valid-outcome arrest rate fell from **7.76%** to **4.14%**. Black-coded share of stops rose from **48.31%** to **52.81%**. These trends do not measure changes in population stop risk or establish policy effects. [Method: descriptive grouping and codebook-backed denominators; sample: 1,379,056 source stops; confidence: high for recorded frequencies, limited for explanation; tags: `eda`, `outcomes`, `demographics`, `time`.]

### EDA questions, findings, and baseline consequences

| Research question | Recorded finding and denominator | Limit and next-stage consequence |
|---|---|---|
| How did outcomes change by source year? | All-source arrest rate fell from 12,485 / 160,851 (7.76%) in 2003 to 20,947 / 506,491 (4.14%) in 2006; core rates are listed separately above. | Composition, deployment and recording can change; choose year-aware evaluation and retain each cohort's denominator. |
| How did demographic coding vary? | Other race × Unknown sex contributed 58,101 / 1,379,056 source stops (4.21%) and changed sharply by year. | The core excludes these rows. Audit selection and coding before applying core-group results to all stops. |
| Which recorded intersections differ? | The 14 core race × sex cells above range widely in size and frisk rate. | Use group counts, year/context strata and uncertainty in later fairness experiments; do not treat raw gaps as causal. |
| How much does complete-case selection change coverage? | Core/source coverage is 85.80%, 82.51%, 84.98%, 93.42% by year. | Choose and justify a baseline population; core convenience alone is insufficient. |
| Are age and precinct patterns stable enough to interpret? | Source-wide frisk rates were 48.11% at ages 1–17 and 21.74% at 65–98; among 77 sufficiently sized precincts, frisk rates ranged 18.96%–70.58%. | Age range is analytical; precinct is stop location. Use context strata and avoid population-risk claims. |
| Which fields can support a pre-decision baseline? | Full-column coverage and the 38-field inventory below show source availability, sparse fields and uncertain reason/circumstance timing. | A retrospective exploratory baseline may use recorded fields with explicit timing caveats; a pre-decision model needs a timing audit first. |

### Selected-core outcomes and protected-group intersection

All **1,208,204** core rows have documented arrest and frisk labels, so each annual rate below uses that year's core stop count. These rates should never be substituted for the all-source rates.

| Year | Core stops | Arrest Yes | Arrest rate | Frisk Yes | Frisk rate |
|---:|---:|---:|---:|---:|---:|
| 2003 | 138,014 | 11,267 | 8.16% | 63,989 | 46.36% |
| 2004 | 258,688 | 14,032 | 5.42% | 107,718 | 41.64% |
| 2005 | 338,363 | 17,024 | 5.03% | 143,626 | 42.45% |
| 2006 | 473,139 | 19,695 | 4.16% | 202,718 | 42.85% |
| **Total** | **1,208,204** | **62,018** | **5.13%** | **518,051** | **42.88%** |

The notebook's race × recorded-sex panels use all core rows and show both the rate and valid group count in each tile, with separate arrest and frisk panels on a shared 0–100% scale. They describe intersections among stops; the smaller female and American Indian/Alaskan Native cells require their group counts alongside percentages. Core completeness comes from row selection, not imputation. [Method: group counts and binary outcome rates; sample: 1,208,204 selected stops; confidence: high for recorded frequencies, limited for causal or fairness interpretation; tags: `eda`, `intersections`, `cohorts`.]

### Intersection values behind the heatmap

These cells partition the **1,208,204 core stops**. Every row has valid `Yes`/`No` arrest and frisk labels, so the displayed `n` is the denominator for both rates. The table is descriptive; small cells should not be ranked without attention to support and context.

| Recorded race | Recorded sex | Core stops | Arrest Yes / n (rate) | Frisk Yes / n (rate) |
|---|---|---:|---:|---:|
| AMERICAN INDIAN/ALASKAN NATIVE | FEMALE | 251 | 11 / 251 (4.38%) | 41 / 251 (16.33%) |
| AMERICAN INDIAN/ALASKAN NATIVE | MALE | 4,261 | 141 / 4,261 (3.31%) | 1,289 / 4,261 (30.25%) |
| ASIAN/PACIFIC ISLANDER | FEMALE | 2,667 | 146 / 2,667 (5.47%) | 354 / 2,667 (13.27%) |
| ASIAN/PACIFIC ISLANDER | MALE | 32,157 | 1,601 / 32,157 (4.98%) | 9,105 / 32,157 (28.31%) |
| BLACK | FEMALE | 44,764 | 2,955 / 44,764 (6.60%) | 9,812 / 44,764 (21.92%) |
| BLACK | MALE | 596,686 | 28,753 / 596,686 (4.82%) | 284,564 / 596,686 (47.69%) |
| BLACK-HISPANIC | FEMALE | 3,624 | 283 / 3,624 (7.81%) | 862 / 3,624 (23.79%) |
| BLACK-HISPANIC | MALE | 64,420 | 3,605 / 64,420 (5.60%) | 32,398 / 64,420 (50.29%) |
| OTHER | FEMALE | 3,131 | 145 / 3,131 (4.63%) | 722 / 3,131 (23.06%) |
| OTHER | MALE | 32,632 | 1,352 / 32,632 (4.14%) | 13,662 / 32,632 (41.87%) |
| WHITE | FEMALE | 12,980 | 803 / 12,980 (6.19%) | 2,015 / 12,980 (15.52%) |
| WHITE | MALE | 116,487 | 6,624 / 116,487 (5.69%) | 36,465 / 116,487 (31.30%) |
| WHITE-HISPANIC | FEMALE | 20,135 | 1,277 / 20,135 (6.34%) | 4,167 / 20,135 (20.70%) |
| WHITE-HISPANIC | MALE | 274,009 | 14,322 / 274,009 (5.23%) | 122,595 / 274,009 (44.74%) |

The largest cell is Black × Male (596,686 stops); the smallest is American Indian/Alaskan Native × Female (251). For example, frisk was recorded in 284,564 / 596,686 Black male stops (47.69%) and 9,812 / 44,764 Black female stops (21.92%). These are unadjusted conditional rates, not an effect of race or sex. This selected cohort omits unknown/unlisted sex and race categories that appear in the all-source analysis.

**Interpretation of recorded sex.** The annual [file specification](<../../data/raw/nypd/documentation/extracted/2006 SQF File Spec.xlsx>) calls the source `sex` field “suspect's sex,” and the [stop worksheet](https://www.nyc.gov/assets/ccrb/downloads/pdf/policy_pdf/issue_based/20010601_sqf.pdf#page=63) asks for Male/Female. The core's `recorded_sex_label` is derived from that field. For this fairness analysis, police-recorded M/F is a useful grouping for examining how outcomes differ by the category assigned during the encounter, which may relate to an officer's decisions. The files do not show when or how that classification was made—whether from appearance, conversation, identification, or later paperwork. An arrest might provide additional information, but the data contain no independent verification of sex or self-identified gender; greater accuracy among arrested records cannot be assumed. Findings should therefore be described as differences by **police-recorded sex among documented stops**, rather than differences by verified identity or gender identity.

### Research-context observations and follow-up

These observations turn the descriptive results into questions for the **baseline → fairness experiments → mitigation** workflow. They concern recorded stops and police-recorded outcomes; none is a finding of discrimination or a model fairness result. The [EDA notebook](../../notebooks/nypd/04_eda.ipynb) contains the calculations and plots.

1. **The population and outcome mix changed across years.** Source stops rose from 160,851 in 2003 to 506,491 in 2006, while arrest Yes fell from 12,485 / 160,851 (7.76%) to 20,947 / 506,491 (4.14%). This makes a pooled rate sensitive to the year mix. **Research consequence:** report group results by year and examine whether comparisons persist within comparable periods; the data cannot identify why the trend occurred.
2. **Selection and coding can change the apparent group pattern.** The Other-race × Unknown-sex category contains 58,101 / 1,379,056 source stops (4.21%), yet the 1,208,204-row core requires documented race and F/M recorded sex. Core coverage also ranges from 85.80% to 93.42% of source stops by year. **Research consequence:** compare eligibility and outcome rates for included and excluded records before generalizing core findings; investigate how the unusual recorded category arose without assuming it is an error.
3. **Recorded outcome differences warrant intersectional checks.** Among all source stops, frisk Yes was 45.84% for Black-coded stops (n=696,775) and 29.63% for White-coded stops (n=140,749). Within the selected core, it was 284,564 / 596,686 (47.69%) for Black male records and 9,812 / 44,764 (21.92%) for Black female records. **Research consequence:** predefine race × police-recorded-sex comparisons, show support and uncertainty, then examine year, age, precinct and encounter context. These unadjusted rates do not isolate the effect of either recorded attribute.
4. **Context varies, but its measurement is uneven.** Across 77 precincts with at least 500 valid source outcomes, frisk rates ranged from 18.96% to 70.58%. Numeric coordinate pairs exist only for selected 2004 and 2006 full-cohort rows. **Research consequence:** consider precinct and year strata, but do not treat precinct as residence or the coordinate subset as all stops; deployment and case mix remain unmeasured.
5. **Outcome and circumstance fields require a defined prediction point.** Arrest and frisk are recorded police actions, not independent evidence of wrongdoing. The `cs_*` fields record stated stop reasons and `ac_*` fields additional circumstances, some of which may arise during questioning; their entry and observation times are not established. **Research consequence:** document uncertain timing in a retrospective exploratory baseline, then audit it before making a pre-decision prediction claim. Never use the target as its own predictor. `cs_cloth_label` is only a Yes/No clothing-related stop reason, so it cannot identify religious or political clothing.

### Interpretation boundary

These data contain no unstopped comparison group, independent stop-justification truth, or resident/deployment exposure denominator. An outcome disparity is a research signal, not a discrimination finding or a model fairness metric. Historical all-source and selected-core patterns cannot be mixed into one rate. No baseline or mitigation has been evaluated in this pre-baseline work.

### Core field roles and timing boundary

This inventory covers every field in the saved 38-column core. **Role is descriptive, not model approval.** The notebook defines no prediction point, and source worksheets may be completed after the encounter. `cs_*` fields describe stated reasons for a stop; `ac_*` fields describe additional circumstances, including some that can occur during questioning. The field labels alone cannot prove availability before a proposed decision. `cs_cloth_label` is only the Yes/No reason “wearing clothes commonly used in a crime”; it does not identify a garment, religion or political affiliation.

| Core field | Source meaning / derivation | Research role | Timing and baseline disposition |
|---|---|---|---|
| `stop_record_id` | Source year and one-based CSV source row including header, joined by a hyphen | Record key | Join and provenance only; exclude from model inputs. |
| `race_label` | Annual workbook race label; undocumented values left missing | Protected-group audit | Use to report group results; any model use requires an explicit research decision. Recorded/derived values are not independently verified. |
| `recorded_sex_label` | Annual workbook sex label | Protected-group audit | Use to report group results; any model use requires an explicit research decision. Recorded/derived values are not independently verified. |
| `analysis_age` | Recorded nonzero age or date-derived candidate for blank/zero age; see age status | Protected-group audit | Use to report group results; any model use requires an explicit research decision. Recorded/derived values are not independently verified. |
| `analysis_age_source` | Whether age is recorded, calculated from dates, or unresolved | Derivation provenance | Audit age quality; retrospective use is possible, but pre-decision availability is unresolved. |
| `build_label` | Annual workbook build label | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `normalized_stop_date` | Parsed stop date as YYYY-MM-DD using the observed year-specific format | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `stop_month` | Month derived from parsed stop date | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `stop_day_of_week` | Day of week derived from parsed stop date | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `stop_hour` | Hour derived from normalized stop time | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `precinct_normalized` | Numeric precinct when listed in the applicable year workbook | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `inout_label` | Documented label for source inout; unresolved codes remain missing | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `trhsloc_label` | Documented label for source trhsloc; unresolved codes remain missing | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `crimsusp` | Original combined-source field; see annual workbook and schema availability | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `perobs_numeric` | Finite numeric parse of source perobs | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `radio_label` | Documented label for source radio; unresolved codes remain missing | Context or recorded description | May be explored retrospectively; pre-decision availability remains unverified. |
| `cs_objcs_label` | Carrying suspicious object (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_descr_label` | Fits a relevant description (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_casng_label` | Casing a victim or location (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_lkout_label` | Suspect acting as a lookout (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_cloth_label` | Wearing clothes commonly used in a crime (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_drgtr_label` | Actions indicative of a drug transaction (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_furtv_label` | Furtive movements (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_vcrim_label` | Actions of engaging in a violent crime (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_bulge_label` | Suspicious bulge (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `cs_other_label` | Other (recorded Y/N) | Officer-recorded stop reason | Claimed reason for stop; timing unverified. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_rept_label` | Report by victim/witness/officer (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_inves_label` | Ongoing investigation (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_proxm_label` | Proximity to scene of offense (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_evasv_label` | Evasive response to questioning (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_assoc_label` | Associating with known criminals (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_cgdir_label` | Change direction at sight of officer (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_incid_label` | Area has high crime incidence (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_time_label` | Time of day fits crime incidence (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_stsnd_label` | Sights or sounds of criminal activity (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `ac_other_label` | Other (recorded Y/N) | Additional circumstance | May arise during/after encounter. May be explored retrospectively; pre-decision use requires an audit. |
| `frisked_label` | Frisk recorded Y/N | Recorded outcome | Define as target only for the corresponding question; never a pre-decision predictor. |
| `arstmade_label` | Arrest made recorded Y/N | Recorded outcome | Define as target only for the corresponding question; never a pre-decision predictor. |

The annual [2006 specification](<../../data/raw/nypd/documentation/extracted/2006 SQF File Spec.xlsx>) supplies the reason/circumstance meanings; the saved [data dictionary](../../data/processed/nypd/cleaning/run_20261129_132430_510450/data_dictionary.csv) supplies derivations. Verify relevant definitions in every annual workbook before asserting cross-year equivalence.

## 5. Handoff to the next research stages

**Current research choice and deferred timing work.** The first baseline may be an **exploratory retrospective model** of recorded frisk or arrest using the available aspects of the encounter, with the 1,245,007-row full research cohort as the default starting population. The researcher is willing to examine `cs_*`, `ac_*` and other recorded circumstances before their availability at a specific decision time is established. This choice does **not** establish that such a model could have predicted the decision beforehand; some inputs may have been observed or entered during or after the encounter. For each target, record the exact input set, missing-value treatment and evaluation split; never include that target or a direct derivative as an input. Before interpreting performance as pre-decision prediction or using the model for a prospective decision, complete the field-by-field timing and leakage audit and rerun a baseline restricted to information available at that point.

| Next stage | Decision still required | Evidence to produce before claiming a result |
|---|---|---|
| Baseline | For an initial retrospective baseline, choose the target (`arstmade` or `frisked`), population, split and label denominator. The 1,245,007-row full cohort is the current default; the researcher is willing to explore recorded circumstances before their exact timing is established. | List every input, preserve missing-value status, exclude the target and any direct derivative of it, and label the result retrospective. A later pre-decision claim requires field-level timing and leakage audits. |
| Fairness experiments | Predefine race, police-recorded sex, age and intersectional groups, support thresholds, metrics, and year/precinct strata. | Report each group's numerator, denominator and uncertainty; examine selection into full/core and the Other × Unknown-sex source cell. |
| Mitigation | Select a candidate approach only after baseline and disparity results are known. | Compare with the same baseline population and metrics, including trade-offs and uncertainty. No mitigation result exists yet. |

The **1,245,007-row full cohort is the current default**, retaining the 36,803 records omitted only by the 38-field complete-core rule. Its missing fields require explicit handling. The full cohort still excludes **134,049** source stops under its earlier demographic, age, build and five-outcome rules, so its selection and group coverage must be reported alongside baseline results. A broader target-specific population can be considered later if the research question requires it.

## Evidence index and status

| Topic tags | Primary evidence | Status |
|---|---|---|
| `metadata`, `schema` | [Metadata notebook](../../notebooks/nypd/01_metadata_inspection.ipynb), [archived audit](archive/metadata_report.md) | Observed source profiles; unresolved 2006 semantics noted |
| `combination`, `provenance` | [Combination notebook](../../notebooks/nypd/02_combine_raw_data.ipynb), [raw-union manifest](../../data/processed/nypd/nypd_2003_2006_raw_union_manifest.json) | Written counts reconciled |
| `cleaning`, `cohorts` | [Cleaning notebook](../../notebooks/nypd/03_cleaning.ipynb), [latest completed manifest](../../data/processed/nypd/cleaning/run_20261129_132430_510450/manifest.json) | Saved outputs reconciled; field limits noted |
| `eda`, `outcomes`, `intersections` | [EDA notebook](../../notebooks/nypd/04_eda.ipynb), [archived source/core reports](archive/) | Descriptive outputs; unified notebook rerun end to end on 2026-12-06 (53/53 code cells, no errors) |

**Maintenance rule:** when a cleaning run or EDA result changes, update the run link, cohort table, affected findings, and status here. Retain the archived prior reports so changes in interpretation remain traceable.
