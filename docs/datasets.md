# Dataset sources

The archives and extracted files are local inputs under `data/raw/` and are excluded from Git because of their size. Download from the official sources below and extract files into the listed paths before running the notebooks.

| Dataset | Origin and selected data | Official source |
|---|---|---|
| HMDA mortgage lending | FFIEC / CFPB; 2024 nationwide one-year loan/application records. Target: `action_taken`. | [2024 HMDA data](https://ffiec.cfpb.gov/data-publication/2024) |
| Civil Comments | Jigsaw / Google 2019 Unintended Bias in Toxicity Classification competition, hosted on Kaggle. Use the competition `train.csv`; target: `target`. | [Kaggle competition files](https://www.kaggle.com/competitions/jigsaw-unintended-bias-in-toxicity-classification/data) |
| NYPD Stop, Question and Frisk | New York City Police Department; annual records for 2003–2006. Outcomes: `arstmade` and `frisked`. | [NYPD archive page](https://www.nyc.gov/site/nypd/stats/reports-analysis/stopfrisk.page); [2003 ZIP](https://www.nyc.gov/assets/nypd/downloads/zip/analysis_and_planning/stop-question-frisk/sqf-2003-csv.zip), [2004 ZIP](https://www.nyc.gov/assets/nypd/downloads/zip/analysis_and_planning/stop-question-frisk/sqf-2004-csv.zip), [2005 ZIP](https://www.nyc.gov/assets/nypd/downloads/zip/analysis_and_planning/stop-question-frisk/sqf-2005-csv.zip), [2006 ZIP](https://www.nyc.gov/assets/nypd/downloads/zip/analysis_and_planning/stop-question-frisk/sqf-2006-csv.zip), [codebooks](https://www.nyc.gov/assets/nypd/downloads/zip/analysis_and_planning/stop-question-frisk/SQF-File-Documentation.zip) |
| ACS employment | U.S. Census Bureau ACS 1-Year PUMS person records; nationwide, 2018 and 2024. Employment target construction follows [Folktables](https://github.com/socialfoundations/folktables). | [2018 PUMS ZIP](https://www2.census.gov/programs-surveys/acs/data/pums/2018/1-Year/csv_pus.zip), [2024 PUMS ZIP](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip), [Census PUMS information](https://www.census.gov/programs-surveys/acs/microdata.html) |

## Local files

- HMDA: `data/raw/hmda/2024/`
- Civil Comments: `data/raw/civil_comments/2019/`; `all_data.csv.zip` is also retained as a related release under `data/raw/civil_comments/related_release/` and is not a substitute for the competition `train.csv`.
- ACS: `data/raw/acs_employment/2018/` and `data/raw/acs_employment/2024/`. The local 2024 archive is named `csv_pus2024.zip` to distinguish it from the 2018 archive.
- NYPD: `data/raw/nypd/2003/` through `data/raw/nypd/2006/`; annual codebooks are under `data/raw/nypd/documentation/`.

The official 2018 ACS PUMS data dictionary used by the employment notebook is retained at `docs/reference/acs_employment/PUMS_Data_Dictionary_2018.csv`.

The original NYPD 2005 and 2006 downloads were truncated. Their damaged copies remain in `data/raw/nypd/quarantine/`; complete copies from the official links above are used. NYPD 2006 has changed field names, so review its codebook before combining years. The supplemental 2019 specification workbook is documentation, not an additional dataset.
