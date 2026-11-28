# NYPD 2003–2006 cleaning: rules and decisions

This report describes the current [cleaning notebook](../../notebooks/nypd/03_cleaning.ipynb) and the saved run `run_20261128_051850_853234`. It records the rules implemented, the decisions behind them, and important unresolved questions. The saved [manifest](../../data/processed/nypd/cleaning/run_20261128_051850_853234/manifest.json), [dataset inventory](../../data/processed/nypd/cleaning/run_20261128_051850_853234/dataset_inventory.csv), [data dictionary](../../data/processed/nypd/cleaning/run_20261128_051850_853234/data_dictionary.csv), [status counts](../../data/processed/nypd/cleaning/run_20261128_051850_853234/normalization_status_by_year.csv), and [annual schema availability](../../data/processed/nypd/cleaning/run_20261128_051850_853234/schema_availability.csv) provide the detailed run records. The notebook consults the annual NYPD workbooks under `data/raw/nypd/documentation/extracted` and a [third-party cleanup script](https://gist.github.com/dannguyen/67ece10c6132282b1da2) for certain format and name decisions.

**Scope of evidence.** Rules below are from the current notebook; counts are from the saved run's inventory and status files. This report does not rerun the notebook or independently recalculate its CSV counts. The manifest does not establish a notebook-content hash, so the snapshot cannot prove that every current notebook cell was identical when the run was made. Earlier exploratory cells include trial rules and summaries; the export section determines the final dataset rules.

## Update awaiting your rerun: shared completeness rule

The current notebook now applies one shared restriction to **every compact research cohort**, in addition to that cohort’s existing selection. A record must have documented race (including Other), recorded sex F or M, usable analysis age from 1 through 120, documented build, and documented `Y` or `N` for each of `frisked`, `searched`, `arstmade`, `sumissue`, and `contrabn`. Unknown, blank, unlisted, undocumented or unusable values in those selected fields make a record ineligible for compact cohorts. Build is an additional research field, not a protected attribute in this rule. Religion is not available in this workflow, so it cannot be filtered or evaluated here.

The broad `nypd_cleaned_all` export still keeps every record and is the source for question-specific work. The shared rule does not require every column to be nonblank: some columns are structurally absent, conditionally applicable, or have unavailable labels. The notebook writes the shared rule into the new run’s inventory and manifest. The existing saved run and table below predate this update and have not been regenerated.

A read-only calculation against the previous broad output found **1,245,007** records satisfying the shared rule (134,049 fewer than the broad population). Under the additional existing selections, the documented-precinct cohorts would have 1,243,858, the numeric-coordinate cohort 498,912, and the arrest-only race–sex cohort 64,475; other compact cohorts would have 1,245,007. These are projections, not newly generated exports; verify the new inventory after rerunning. Restricting all compact datasets in this way changes their populations and can introduce selection bias, and does not establish fairness.

## 1. Population, source, and traceability

- Input: the combined raw union of 2003–2006 annual stop records, read in chunks as strings with blank values retained. Annual files are read as `cp1252`; the union and exports use UTF-8. Chunking addresses memory limits.
- The broad export retains **all 1,379,056 records**: 160,851 from 2003, 313,523 from 2004, 398,191 from 2005, and 506,491 from 2006. It preserves all original source columns and adds normalized or review columns.
- During export, the notebook compares annual source rows with union rows by value and order. `source_year` and a one-based `source_row_number` including the CSV header provide traceability. Three source `year` strings had surrounding whitespace trimmed in the union; after verifying trimmed equality, the export restores their exact source strings. The manifest records two in 2003 and one in 2004.
- Columns absent in a particular year's source are recorded in the schema table. A blank in a union column is not automatically evidence that a field existed in the original year. Interpret codebook blanks field by field: for example, the workbook may list a space as a meaningful code.
- No general imputation or blanket conversion of unknown, blank, invalid, or undocumented values to `No` is applied. Date-derived age for selected records is the explicit exception described below. Original records are retained in the broad output.
- The run is written to a new timestamped folder; it does not overwrite an earlier run. The notebook writes the manifest after comparing exported row counts by year. It warns that an interrupted run can leave partial files without a completed manifest.

## 2. Race, recorded sex, and build

| Field | Implemented rules | Cohort consequence |
|---|---|---|
| `race` | Trim and uppercase in a new code; apply that year's workbook label. `A`, `B`, `I`, `P`, `Q`, `W`, and `Z` are documented categories; `Z` is Other. `X` is Unknown. A raw single space is Not Listed, an empty or whitespace-only normalized value is blank, and other codes such as `U` are undocumented. Preserve the raw value and status. | The known-race cohort includes documented categories including Other, but excludes unknown, not-listed, blank and undocumented race. |
| `sex` | Trim and uppercase in a new recorded-sex code; `F` = Female, `M` = Male, `Z` = Unknown. A raw single space is Not Listed; other blank or undocumented values remain separately identified. | Known sex requires `F` or `M`; `Z` does not mean Other. The field represents recorded sex and is not a complete measure of gender identity. |
| `build` | Apply the annual labels: `H` Heavy, `M` Medium, `T` Thin, `U` Muscular, `Z` Unknown and documented space Not Listed. Preserve raw value and status; undocumented codes remain unresolved. | The known-build cohort requires Heavy, Medium, Muscular, or Thin. Unknown and not-listed records remain in the broad dataset. |

The earlier exploratory race–sex exclusion count of 1,300,774 used a different race rule that retained `X`; it is not the final known-race-and-sex cohort. The exported `nypd_race_sex` has **1,299,666** rows because its final rule also excludes unknown race. The cohorts overlap and are not additive.

## 3. Age and date of birth

**Date parsing.** For 2003–2005, the notebook interprets DOB and stop date as month-day-year (`MMDDYYYY`) and pads a seven-digit stop date with a leading zero. For 2006 it uses `YYYY-MM-DD`. These are observed data interpretations; a parseable date alone does not prove it is correct. Earlier comparisons found that month-first generally matched recorded age more often, but some dates are ambiguous and substantial age disagreements remain.

**Analysis age.** A finite recorded age other than zero is used as `analysis_age`. If recorded age is zero or blank, the notebook calculates completed years between DOB and the **stop date**, provided both parse, DOB is not after the stop, and its birth year is not 1900 or 1901. Those early years are treated as suspected placeholders for this calculation, not established official missing codes. An unparseable nonblank recorded age is left unresolved rather than replaced. The rule does not substitute a date-derived value for an unusual nonzero recorded age. A date-year mismatch is flagged but does not itself prevent age calculation.

`analysis_age_source` records whether the value is recorded, calculated, or unresolved. Values from 1 through 120 are marked `eligible`; zero, over 120, negative or otherwise invalid, and unresolved values get separate statuses. Values below 10 or above 100 additionally receive a review flag. These thresholds are research decisions, not proof that every age within the range is correct. The source age remains available. `dob_review_status` identifies blanks, unparseable dates, early years and DOB after stop; `age_date_comparison` records agreement or difference when the dates are comparable.

The saved run has 1,357,372 eligible ages; 21,279 unresolved; 398 above 120; and seven zero-review values. The separate parseable-age dataset tests only whether the **recorded** age is finite, so it includes zero and implausible numbers and differs from the usable-age dataset. The age comparison can reflect recording errors, DOB errors, format ambiguity, or other causes; it does not identify which field is correct.

## 4. Stop date, time, and timestamp

- Preserve raw `datestop` and `timestop`; derive a normalized date and status (`valid`, `blank`, `unparseable`, or `year_mismatch`), and flag successful seven-digit date padding. A parsed stop year differing from `source_year` is retained and flagged, not corrected. The saved run records 39 mismatches: five in 2004, two in 2005 and 32 in 2006.
- A valid `HH:MM` or four-digit `HHMM` is normalized to `HH:MM`, with hour 00–23 and minute 00–59. A three-digit time receives a leading zero, following the third-party script, and is labeled `inferred_leading_zero`. A value of the form `HH:0` is interpreted as `HH:00` and marked `inferred_zero_minute`. Both are assumptions and remain identifiable.
- Blank, invalid-clock, malformed and ambiguous values have no normalized time. This includes `24:00`; the notebook does not roll it into another date, nor automatically repair times such as `24:30` or minutes of `60`.
- Combine valid normalized date and time into a timezone-naive `normalized_timestamp`; derive stop year, month, weekday, and hour. Missing date or time leaves the timestamp unavailable. No timezone is asserted.
- The run reports 1,304 inferred three-digit times, 39 inferred zero-minute times, 506 invalid clock values, 60 malformed or ambiguous values, and 1,579 blanks. These time statuses partition the records; an inferred value is not independently verified.

## 5. Location and precinct

The stop precinct `pct` is compared with the appropriate annual workbook's listed precinct values, not merely with a numerical range. Documented codes receive a normalized number; `999` is marked undocumented and left unresolved; blanks and values not in the year's list have separate statuses. The run has 1,389 `999` records and two blanks. A listed precinct does not verify the location of an individual event.

`xcoord` and `ycoord` are separately parsed as finite numbers. A coordinate-pair cohort requires both to be numeric, not geographic validation. Coverage is 27,589 records in 2004 and 496,206 in 2006; none in 2003 or 2005, totaling 523,795. Unusual coordinate ranges were observed; geographic bounds, the 2004 coordinate reference system, and mapping to neighborhoods or suburbs were not established. No suburb-based dataset is created by this rule.

## 6. Outcomes, weapons, officer actions, and circumstances

- **Outcomes:** `frisked`, `searched`, `arstmade`, `sumissue`, and `contrabn` map exact `Y`/`N` to Yes/No in new label columns. Blanks and undocumented values receive statuses and are not converted to No. Inspection found one blank `arstmade` and 334 blank `contrabn` values in 2004. The one blank arrest is excluded from an arrest-outcome calculation or arrest-`Y` cohort, but the broad export does not delete it.
- **Weapons:** `pistol`, `riflshot`, `asltweap`, `knifcuti`, `machgun`, and `othrweap` receive Yes/No labels for exact `Y`/`N`; unmatched values do not receive a label. In the 2006 inspection, `wepfound` matched the logical presence of any of these six `Y` fields for all 506,491 records. This observed agreement does not establish a codebook definition for `wepfound`.
- **Officer actions:** `explnstp`, `pf_hands`, `pf_wall`, `pf_grnd`, `pf_drwep`, `pf_ptwep`, `pf_baton`, `pf_hcuff`, `pf_pepsp`, and `pf_other` are retained and exact `Y`/`N` codes receive Yes/No labels. These describe recorded actions; their presence alone does not prove unjustified force or discrimination.
- **Reasons and circumstances:** 33 `ac_*`, `rf_*`, `cs_*`, and `sb_*` fields inspected in the notebook receive exact `Y`/`N` labels. The notebook's full list is the authoritative list of columns. Matching labels across years do not by themselves guarantee that events were recorded consistently or that the officer's stated reason is objective.
- **Other coded details:** `recstat`, `inout`, `trhsloc`, `typeofid`, `othpers`, `adtlrept`, and `radio` are looked up using the source year's workbook and raw field value, with statuses for documented, blank-not-listed, and undocumented. `recstat` is marked `no_value_labels_in_workbook`; its codes are not assigned a meaning. A documented blank is treated according to its specific field's workbook label, not a universal missing-value rule.
- **Duration:** `perobs` and `perstop` are parsed to finite numeric values, while retaining raw strings. Separate potentially overlapping flags mark blank, unparseable, negative, zero, fractional, exactly 999, and above 120. The notebook does not infer the meaning of 999, round fractions, delete long durations, or treat review thresholds as proven errors.

Frisk, search, arrest, summons, contraband, weapon finding, and use-of-force fields describe different events. Their relationship is descriptive; an arrest is not a conviction or proof of criminal behavior. Their availability at a future prediction point must be evaluated separately to avoid target leakage.

## 7. Source-year harmonization and 2006 detail fields

The notebook retains the original fields and adds the following nine harmonized fields. The 2006 name mapping follows the cited third-party script; it is not established here as an official NYPD mapping. For 2003–2005 the harmonized field draws from the reference name; for 2006 it draws from the alternate name.

| 2006 field | 2003–2005 reference field |
|---|---|
| `rescod` | `rescode` |
| `premtyp` | `premtype` |
| `prenam` | `premname` |
| `adrnum` | `addrnum` |
| `strname` | `stname` |
| `strintr` | `stinter` |
| `adrpct` | `addrpct` |
| `dettyp_c` | `dettypcm` |
| `details_` | `detailcm` |

The notebook observed that `details_` and `detail1_` matched in all 506,491 2006 rows and that all 104 observed normalized detail codes had a documented label in the inspected code list. That supports the comparison made; it does not prove all semantic mappings across years. `linecm` is absent from the 2006 source schema and is not automatically invented or mapped.

## 8. Free text, identifiers, and omitted fields

The notebook flags reviewed fields with **more than 20** distinct nonblank values for further inspection. This is a screening threshold, not an automatic decision to drop a field, use an embedding, or label every high-cardinality code as free text. The saved offense inventory records 44,176 distinct trimmed values for `crimsusp`, 11,551 for `arstoffn`, and 18,189 for `sumoffen`. Their raw values remain available for the researcher's later decision. `ser_num` is a UF-250 serial number, not automatically free text; it remains available for traceability, and uniqueness should not be assumed. `repcmd` and `revcmd` remain available, including nonnumeric values, for later inspection without assigning a meaning.

The compact cohorts omit these fields; **the broad export retains them**:

| Category | Fields omitted from compact exports |
|---|---|
| Officer uniform and identification | `offunif`, `officrid`, `offverb`, `offshld` |
| Complaint reference | `compyear`, `comppct` |
| Detailed stop address | `addrnum`, `adrnum`, `stname`, `strname`, `stinter`, `strintr`, `crossst`, `aptnum`, `premname`, `prenam` |
| Physical description, except build | `haircolr`, `eyecolor`, `ht_feet`, `ht_inch`, `weight`, `othfeatr` |
| Birth date | `dob` |
| Associated derived fields, if present | `addrnum_harmonized`, `stname_harmonized`, `stinter_harmonized`, `premname_harmonized`, `height_inches`, `height_status`, `weight_numeric`, `weight_status` |

Complaint-reference values were all zero-like or blank in the inspected years, but zero was not established as meaning no complaint. Height and weight were inspected and trial-normalized, including zero or extreme values; they are not included in the compact exports. Build remains. Omission from compact exports is a column-selection decision, not a claim that a field has no research value. Broad data and retained detailed data may be sensitive; the export itself does not establish suitability for public release.

## 9. Datasets created by the saved run

In the saved run listed below, each compact dataset applied its own selection to the broad records and omitted the fields listed above. After the current notebook is rerun, each compact dataset will additionally use the shared completeness rule described at the beginning of this report. The same record can occur in multiple datasets. `nypd_arrests_race_sex` contains arrest-`Y` records only and cannot alone compare arrested with non-arrested outcomes.

| Dataset | Rule | Total | 2003 | 2004 | 2005 | 2006 |
|---|---|---:|---:|---:|---:|---:|
| `nypd_cleaned_all` | All source records and all original source columns | 1,379,056 | 160,851 | 313,523 | 398,191 | 506,491 |
| `nypd_known_race` | Documented race including Other; excludes Unknown, not listed and undocumented codes | 1,376,665 | 158,551 | 313,513 | 398,110 | 506,491 |
| `nypd_known_sex` | Recorded sex F or M | 1,300,815 | 148,841 | 288,785 | 371,574 | 491,615 |
| `nypd_known_build` | Documented build: Heavy, Medium, Muscular or Thin | 1,337,391 | 153,876 | 301,519 | 383,437 | 498,559 |
| `nypd_parseable_age` | Recorded age parses as a finite number; no plausibility range | 1,378,893 | 160,689 | 313,523 | 398,190 | 506,491 |
| `nypd_usable_age` | Analysis age 1–120; derived from dates only for blank or zero recorded age | 1,357,372 | 156,880 | 305,071 | 388,931 | 506,490 |
| `nypd_precinct_candidate` | Precinct listed in the applicable annual workbook; geographic location not independently validated | 1,377,665 | 160,736 | 313,047 | 397,393 | 506,489 |
| `nypd_coordinate_pair` | Both coordinates parse as finite numbers; geographic location not validated | 523,795 | 0 | 27,589 | 0 | 496,206 |
| `nypd_race_sex` | Known race and recorded sex F or M | 1,299,666 | 147,732 | 288,778 | 371,541 | 491,615 |
| `nypd_race_age` | Known race and usable analysis age 1–120 | 1,355,232 | 154,824 | 305,062 | 388,856 | 506,490 |
| `nypd_sex_age` | Recorded sex F or M and usable analysis age 1–120 | 1,281,298 | 145,387 | 281,131 | 363,166 | 491,614 |
| `nypd_race_precinct` | Known race and precinct documented in the year workbook | 1,375,274 | 158,436 | 313,037 | 397,312 | 506,489 |
| `nypd_arrests_race_sex` | Recorded arrest Y, known race and recorded sex F or M | 66,238 | 11,760 | 15,617 | 18,256 | 20,605 |
| `nypd_complete_demographics` | Known race, recorded sex F or M and usable analysis age 1–120 | 1,280,183 | 144,309 | 281,125 | 363,135 | 491,614 |

## 10. Limitations and checks before research use

1. **Selection:** the source consists of recorded stops. It does not supply the population of people who were not stopped, so these files alone cannot estimate a general probability of being stopped or measure stop rates for the whole population.
2. **Recorded decisions:** arrest, frisk, force, suspected offense, and stated reasons are recorded police actions or observations, not unbiased ground truth about guilt or criminality. A disparity or predictive association alone is not proof of discrimination or causation.
3. **Cohort coverage:** unknown demographic categories remain in broad data but are excluded where a known attribute is required. Compare eligibility and missingness across years and groups before drawing conclusions; the cohorts describe different populations.
4. **Age and time assumptions:** review date ambiguity, suspected placeholder DOBs, date-derived ages, extreme values, inferred times and date-year mismatches. Plausible ranges do not validate individual records. `dob_review_status` flags only the programmed conditions, not every date defect.
5. **Spatial validity:** numeric coordinates are not verified locations, and valid precinct codes are not proof of accurate geocoding. Coordinate availability is strongly year-dependent.
6. **Coverage and timing of features:** the annual schema and data dictionary should guide each model's features. Some outcomes or information gathered after a stop, frisk or arrest may not be available at the decision point.
7. **Other checks:** the export did not perform a full exact-duplicate comparison; high-cardinality review covers selected fields, not every column. These datasets contain only attributes present in the sources; they cannot directly evaluate protected characteristics that were not recorded.
8. **Release:** the broad output retains DOB, detailed address and other original fields. Compact output omits selected fields but still contains information requiring a separate release and disclosure review; this notebook does not establish that it is anonymized.

The notebook uses [annual schema availability](../../data/processed/nypd/cleaning/run_20261128_051850_853234/schema_availability.csv), the [source-field inventory](../../data/processed/nypd/cleaning/run_20261128_051850_853234/source_field_inventory.csv), and status fields to preserve context for these checks. Cohort choice, fairness definitions, thresholds, modeling, and any public release remain separate research decisions.
