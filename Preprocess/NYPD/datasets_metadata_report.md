# NYPD 2003?2006 Metadata and Merge-Readiness Report

**Prepared:** 2026-11-27  
**Purpose:** Summarize the year-level metadata inspection and the decisions needed before bringing the four annual files into one dataset for cleaning.  
**Evidence:** Complete CSV row counts and headers; the saved full-file notebook profiles; annual NYPD file specifications and `Value Labels` sheets; local archive checks. Treat this as a snapshot if any source files are replaced.

## Decision at a glance

- A raw row-wise union is structurally feasible: it would contain **1,379,056 records** and **122 distinct source field names** before any separate provenance field.
- The 2003?2005 files have the same 111 field names. The 2006 file overlaps on 101 names, has 11 names not in the earlier CSVs, and lacks 10 earlier names.
- Keep raw column names and values unchanged in the initial combined layer. Do not automatically rename 2006 candidates or decode a letter globally.
- Keep `source_year` or equivalent provenance and compare it with the existing `year` field. Reconcile the combined row count to 1,379,056.
- The quarantine folder contains incomplete copies of the 2005 and 2006 archives, not additional records. Exclude those ZIPs from preprocessing.

## 1. Dataset scale and schema

| Year | Records | CSV fields | Fields matching local year codebook by name, ignoring case | Source `year` values |
|---:|---:|---:|---:|---|
| 2003 | 160,851 | 111 | 111 / 111 | 2003 |
| 2004 | 313,523 | 111 | 111 / 111 | 2004 |
| 2005 | 398,191 | 111 | 111 / 111 | 2005 |
| 2006 | 506,491 | 112 | 101 / 111 | 2006 |
| **Total** | **1,379,056** | ? | ? | ? |

The 2003?2005 CSVs have identical field-name sets, although their field order is not identical. The 2006 overlap is 101 fields. Keeping all original names gives 122 fields: 101 common names, ten earlier names absent in 2006, and eleven 2006 names not present in 2003?2005.

### 2006 fields needing source-specific review

**In the 2006 CSV but not named in its local workbook:** `adrnum`, `adrpct`, `detail1_`, `details_`, `dettyp_c`, `premtyp`, `prenam`, `rescod`, `strintr`, `strname`, `wepfound`.

**In the 2006 workbook but not named in its CSV:** `addrnum`, `addrpct`, `detailCM`, `dettypCM`, `lineCM`, `premname`, `premtype`, `rescode`, `stinter`, `stname`.

Some pairs look like spelling changes, such as `rescod` / `rescode` and `premtyp` / `premtype`; the detail fields have a less direct relationship, and `wepfound` has no matching entry in the workbook. Treat every proposed mapping as unconfirmed until the documentation for the exact release supports it. NYPD notes that its 2006 file differs in format and content from the NACJD release, so the release matters when selecting a codebook: [NYPD Stop, Question and Frisk Data page](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page).

## 2. Field types and missingness

Pandas inferred different types across years for 12 fields. This is a parsing difference to resolve during cleaning, not evidence that the fields have different meanings.

| Field | 2003 | 2004 | 2005 | 2006 |
|---|---|---|---|---|
| `age` | object | int64 | object | int64 |
| `comppct` | int64 | int64 | int64 | object |
| `compyear` | int64 | int64 | int64 | object |
| `datestop` | int64 | int64 | int64 | object |
| `dob` | object | int64 | object | object |
| `ht_feet` | object | int64 | object | int64 |
| `ht_inch` | object | int64 | object | int64 |
| `pct` | int64 | int64 | int64 | object |
| `perobs` | int64 | float64 | float64 | object |
| `perstop` | int64 | int64 | int64 | object |
| `ser_num` | int64 | int64 | int64 | object |
| `weight` | object | int64 | object | int64 |

The `datestop`, `dob`, precinct, serial-number, and duration fields should not be treated as ordinary continuous measurements simply because one year's parser inferred an integer or float. For the initial merge, preserve their source representations; standardize dates, identifiers, and numeric measurements in a documented cleaning step.

| Year | Fields with at least one blank or null | Fields entirely blank in that year |
|---:|---:|---:|
| 2003 | 44 | 16 |
| 2004 | 36 | 5 |
| 2005 | 45 | 12 |
| 2006 | 36 | 6 |

### Fields entirely blank in at least one year

The table gives each raw CSV field beside its documented meaning. The `rescod` and `premtyp` descriptions are only possible counterparts from the 2006 workbook, not confirmed mappings.

| CSV field | Meaning from year-specific codebook | Entirely blank in |
|---|---|---|
| `othfeatr` | Suspect's other features (scars, tattoos, etc.) | 2003, 2004, 2005, 2006 |
| `rescode` | Location of stop resident code | 2003, 2005 |
| `premtype` | Location of stop premise type | 2003, 2004, 2005 |
| `aptnum` | Location of stop apartment number | 2003, 2004, 2005, 2006 |
| `city` | Location of stop city | 2003 |
| `state` | Location of stop state | 2003, 2004, 2005, 2006 |
| `zip` | Location of stop ZIP code | 2003, 2004, 2005, 2006 |
| `addrpct` | Location of stop address precinct | 2003 |
| `sector` | Location of stop sector | 2003, 2005 |
| `beat` | Location of stop beat | 2003, 2005 |
| `post` | Location of stop post | 2003, 2005 |
| `xcoord` | Location of stop X coordinate | 2003, 2005 |
| `ycoord` | Location of stop Y coordinate | 2003, 2005 |
| `dettypcm` | Details type code | 2003 |
| `linecm` | Count of additional details when count >1 | 2003 |
| `detailcm` | Crime code description | 2003 |
| `crossst` | Location of stop cross street | 2005 |
| `rescod` | No exact 2006 codebook match. Possible meaning: location of stop resident code (`rescode`); mapping is unconfirmed. | 2006 |
| `premtyp` | No exact 2006 codebook match. Possible meaning: location of stop premise type (`premtype`); mapping is unconfirmed. | 2006 |

Four fields are entirely blank in every annual file inspected: `othfeatr` (suspect's other features), `aptnum` (stop address apartment number), `state` (stop address state), and `zip` (stop ZIP code). They add no observed values in these sources; keep them in a preserved raw union if desired, but they are candidates to omit from a later analysis table after confirming that the source versions are the intended ones. Other fields that are blank in one year may have values in another, so do not drop columns based on one annual file.

Some fields are very sparse rather than entirely blank: `arstoffn` (Offense suspect arrested for) is 93.00%?95.87% blank by year, and `sumoffen` (Offense suspect was summonsed for) is 93.33%?95.17% blank. These values may reflect conditional reporting; retain the records and investigate field meaning before treating such blanks as data loss. Location completeness also varies: the location X coordinate (`xcoord`) and Y coordinate (`ycoord`) are entirely blank in 2003 and 2005, 91.20% blank in 2004, and 2.03% blank in 2006. Location-based analyses therefore need their own coverage checks rather than a full-table complete-case filter.

The saved exact-duplicate check found **zero exact duplicate rows in each year**. That does not establish that a row is a unique person or that a particular identifier combination is a valid record key.

## 3. Codebook meanings and observed encodings

The annual `Value Labels` sheets document codes by field. Examples include:

| Field | Meaning | Documented codes |
|---|---|---|
| `arstmade` | Was an arrest made? | `N` = No; `Y` = Yes |
| `frisked` | Was the suspect frisked? | `N` = No; `Y` = Yes |
| `sex` | Suspect's sex | `F` = Female; `M` = Male; `Z` = Unknown |
| `race` | Suspect's race | `A` = Asian/Pacific Islander; `B` = Black; `I` = American Indian/Alaskan Native; `P` = Black-Hispanic; `Q` = White-Hispanic; `W` = White; `X` = Unknown; `Z` = Other |
| `inout` | Inside or outside location | `I` = Inside; `O` = Outside |
| `trhsloc` | Housing or transit authority location | `H` = Housing; `T` = Transit; single-space code = Neither |

A code has no universal meaning: for example, `Z` is Unknown for `sex` and Other for `race`. The profiles also distinguish a blank source value from a documented single-space category; do not globally recode blank cells as No, Unknown, or missing.

The recorded `Y` values in the two outcome fields are consistent with the annual labels. Their within-file counts and percentages are shown here as a merge check, not as population rates or causal findings.

| Year | `arstmade = Y` | Percent of file | `frisked = Y` | Percent of file |
|---:|---:|---:|---:|---:|
| 2003 | 12,485 | 7.76% | 74,045 | 46.03% |
| 2004 | 16,354 | 5.22% | 130,039 | 41.48% |
| 2005 | 19,063 | 4.79% | 167,893 | 42.16% |
| 2006 | 20,947 | 4.14% | 217,179 | 42.88% |

Rows represent recorded stop events; they are not a count of unique people or a population exposure denominator. Keep denominators explicit in later analysis.

### Observed values that need review

Some observed values in fields with codebook labels do not have a matching label in the local workbook. These should be retained and reviewed, not silently discarded or decoded from intuition.

| Field | Year(s) | Observed value and count | Why it is flagged |
|---|---|---|---|
| `pct` | 2003 / 2004 / 2005 | `999`: 115 / 476 / 798 | The field description gives a precinct range of 1?123; verify the meaning of `999` before cleaning. |
| `pct` | 2006 | blank: 2 | Missing/blank value; distinguish from the `999` code. |
| `race` | 2003 / 2004 / 2005 | `U`: 2 / 10 / 79 (91 total) | Not labeled in the inspected annual value-label sheets. Keep visible until the cleaning rule is confirmed. |
| `haircolr` | 2003 / 2004 / 2005 | `RA`: 22 / 459 / 521 | Observed but not labeled in the inspected value-label sheets. |
| `eyecolor` | 2003?2005 | `Z`, `P`, `MC`, `UN` observed | These observed values have no matching label in the local sheets; counts are available in the notebook's annual value profiles. |
| `officrid`, `offverb`, `offshld` | 2006 | `N`/`Y` values throughout these fields | The 2006 CSV values do not match the local workbook's documented code sets for these fields. Do not decode them as No/Yes without matching documentation. |

The 2006 officer-code discrepancy is substantial: `officrid` contains 495,383 `N` and 11,108 `Y`; `offverb` contains 416,188 `N` and 90,303 `Y`; `offshld` contains 382,197 `N` and 124,294 `Y`. The local workbook instead lists `officrid`: blank = Not Listed, `0` = No, `I` = ID; `offverb`: blank = Not Listed, `0` = No, `V` = Verbal; and `offshld`: blank = Not Listed, `0` = No, `S` = Shield. Resolve this release-specific discrepancy before producing decoded analysis columns.

Other observed values without a matching value label include the following. Counts are shown in year order (2003, 2004, 2005, 2006); a dash means the code was not observed in that year.

| Field / observed value | Counts by year | Review note |
|---|---|---|
| `inout` / blank | 802, 12,376, 14,270, 5 | The local codebooks list `I` and `O`, but no blank label. |
| `typeofid` / blank | 556, 9,195, 9,466, 2 | Blank is observed; no value label is listed. |
| `othpers` / blank | ?, 14,285, ?, ? | Blank is not labeled in the 2004 sheet. |
| `contrabn` / blank | ?, 334, ?, ? | Blank is not labeled in the 2004 sheet. |
| `arstmade` / blank | ?, 1, ?, ? | One 2004 arrest outcome is blank. |
| `offunif` / `M` or blank | ?; `M`=67 / blank=1; ?; ? | These observations are not labeled in the corresponding sheets. |
| `eyecolor` / `Z`, `P`, `MC`, `UN` | `Z`=500, `P`=1 / `Z`=9,728, `P`=5, `MC`=3, `UN`=1 / `Z`=10,951, `P`=9, `MC`=5 / ? | Retain the values for documentation review; do not assign guessed meanings. |

These are observed code/value-label mismatches, not automatic evidence of invalid records. Keep them available for the cleaning decision and its documentation.

## 4. Quarantine audit

| Quarantined file | Size | Integrity result | Disposition |
|---|---:|---|---|
| `quarantine/downloads-root-truncated/sqf-2005-csv.zip` | 6,138,120 bytes | Unreadable ZIP; exact byte-for-byte prefix of the complete local 2005 archive | Do not extract or use as data |
| `quarantine/downloads-root-truncated/sqf-2006-csv.zip` | 6,463,852 bytes | Unreadable ZIP; exact byte-for-byte prefix of the complete local 2006 archive | Do not extract or use as data |

The complete local 2005 and 2006 archives pass ZIP integrity checks. Each archive contains its year CSV, and the uncompressed member size matches the extracted CSV. The quarantine copies are incomplete downloads, not separate data releases or supplemental records. Adopt this evidence in preprocessing as a source exclusion and integrity check; keep the files quarantined for provenance.

## 5. Recommended merge handoff

1. Read only `data/raw/nypd/{year}/extracted/{year}.csv`; exclude `data/raw/nypd/quarantine/` from record inputs.
2. Concatenate by column name, not by column position. Expect a union of 122 original field names before adding any separate source-year provenance.
3. Preserve the original source columns and values. Check the existing `year` values against the source filename and retain source-year provenance for auditability.
4. Reconcile the row count by year and in total: 160,851; 313,523; 398,191; 506,491; total **1,379,056**.
5. Keep the 2006 unmatched names and values visible. Do not coalesce candidate aliases or assume the local codebook describes the CSV's changed codes.
6. Do not remove records or fields during this metadata/merge step. Decide later whether fields blank across all four inputs belong in the analysis-ready table, while preserving the raw union.
7. In cleaning, apply field- and year-specific value labels; preserve undocumented codes for review; standardize inferred types only after checking the codebook and value patterns.
8. Build analysis-specific cohorts for questions requiring complete demographics, outcomes, or locations. The missingness profile shows that one global complete-case filter would discard records for unrelated reasons.

**Readiness conclusion:** A raw union is feasible and count-reconcilable. Before semantic harmonization, the 2006 field/codebook mismatch and undocumented observed codes need explicit decisions. Keep that cleaning decision layer separate from the untouched merged source layer.
