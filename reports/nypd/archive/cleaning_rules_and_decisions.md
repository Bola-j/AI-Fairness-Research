# NYPD cleaning decisions and outputs (2003–2006)

The [cleaning notebook](../../../notebooks/nypd/03_cleaning.ipynb) was executed against the four annual NYPD stop files. Its completed, timestamped [run](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/manifest.json) contains 1,379,056 verified source rows. The notebook compares the raw union with annual rows by value and order, then writes an inventory, manifest, and column audits. The [NYPD annual specifications](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page) define the year-specific source fields and code labels.

## Saved datasets

| Physical CSV | Rows × columns | Role |
|---|---:|---|
| `nypd_cleaned_all.csv` | 1,379,056 × 244 | All-stop audit, with original non-coordinate fields and derived review fields |
| `nypd_complete_demographics_full.csv` | 1,245,007 × 138 | Standardized research cohort; preserves sparse fields for conditional or year-specific work |
| `nypd_complete_demographics_core.csv` | 1,208,204 × 38 | Main descriptive EDA cohort with no blank cells in its 38 fields |
| `nypd_precinct_candidate_full.csv` | 1,243,858 × 138 | Full cohort with documented precinct |
| `nypd_arrests_race_sex_full.csv` | 64,475 × 138 | Arrest-recorded full cohort |
| `nypd_arrests_race_sex_core.csv` | 62,018 × 38 | Arrest-recorded core cohort |
| `nypd_location_complete.csv` | 498,912 × 3 | `stop_record_id`, numeric `xcoord`, numeric `ycoord` only |

The [dataset inventory](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/dataset_inventory.csv) retains all 14 logical cohort names. Identical row sets point to the same physical file; the inventory also identifies each available core file. The broad audit and all research files omit `year`, `source_year`, and `source_row_number` in favor of `stop_record_id` (`source-year` + `-` + annual CSV row number, counting the header). The ID identifies a recorded stop, not a person. The original annual files and raw union preserve the original provenance fields and coordinates. All generated CSVs other than `nypd_location_complete.csv` omit coordinate fields and coordinate status. Location pairs are finite numeric parses, without verified geographic position or coordinate reference system.

## Selection and normalization

The full research cohort requires documented race (including Other), recorded sex F/M, an analysis age of 1–120, documented build, and `Y`/`N` in each of frisk, search, arrest, summons, and contraband. The core then requires a populated value in every one of its 38 planned fields. These selections reduce the observed population, so EDA denominators must state the cohort. The location file selects numeric coordinate pairs **within the full cohort**. No blanket imputation is used.

The 138-column full schema keeps one canonical field for each relevant 2006 spelling pair, using the value from the same row. Source codes remain in the annual files and broad audit; the compact full/core files keep generated labels for coded research variables. Age may be derived from same-record DOB and stop date only where recorded age was blank or zero and the notebook's date checks passed. Date, time, precinct, duration, outcome, reason, action, and demographic status fields retain review evidence. The source years have different shapes; a field absent in a year is not filled from another year's records.

The [data dictionary](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/data_dictionary.csv) gives source or derivation descriptions and output roles. [Full-column coverage by year](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/full_column_coverage_by_year.csv) reports blank and nonblank counts for **all 138 full research columns** in each year. [Source field availability](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/source_field_inventory.csv) distinguishes annual absence from present-but-blank values. The [normalization status table](../../../data/processed/nypd/cleaning/run_20261129_124656_720987/normalization_status_by_year.csv) shows parsing and codebook statuses.

## Interpretation limits

Sparse fields such as `rescode`, `linecm`, `post`, `beat`, and `wepfound` remain in the full schema for traceable, question-specific analysis. Their blanks are not automatically `No` or zero. Arrest/summons offense text can disagree with their outcome flags and is not silently repaired. The 2006 spelling mapping is a reviewed third-party interpretation recorded in the manifest; the annual NYPD workbooks should be consulted before treating a field as semantically identical across years. `wepfound` still needs a confirmed codebook definition. A documented precinct or numeric coordinate pair is not independent location validation.

Officer-recorded `cs_*` and `ac_*` fields may describe reasons or circumstances available only during or after a stop. Their timing must be checked against any proposed risk or arrest prediction point. These records have no sample of people who were not stopped, so they cannot measure population stop risk. Recorded labels and outcomes are not independent ground truth, and descriptive differences do not establish causation or fairness.
