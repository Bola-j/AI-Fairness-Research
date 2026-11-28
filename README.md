# AI Fairness Research

This repository contains data preparation, exploratory notebooks, and descriptive reports for four research datasets. The NYPD notebooks cover recorded stops from 2003–2006; a stop record is not necessarily a unique person, and the data do not include people who were not stopped.

## Repository layout

- `notebooks/nypd/` — metadata inspection, raw combination, cleaning, and EDA in numbered order.
- `notebooks/hmda/`, `notebooks/civil_comments/`, and `notebooks/acs_employment/` — dataset-specific exploratory work.
- `notebooks/cross_domain/` — cross-domain comparison notebook.
- `reports/` — dataset-specific observations and reports, including the NYPD metadata report.
- `docs/datasets.md` — data sources, download links, and local file locations.
- `data/raw/` and `data/processed/` — locally stored inputs and outputs; excluded from Git.

## NYPD workflow

1. `notebooks/nypd/01_metadata_inspection.ipynb` — inspect annual files and codebooks.
2. `notebooks/nypd/02_combine_raw_data.ipynb` — combine the four annual files into a raw union.
3. `notebooks/nypd/03_cleaning.ipynb` — inspect, normalize, and prepare the broad dataset and research cohorts.
4. `notebooks/nypd/04_eda.ipynb` — existing descriptive EDA based on the annual source files.

The cleaning notebook writes new runs under `data/processed/nypd/cleaning/`. A completed run has a `manifest.json` and a dataset inventory; incomplete runs should not be treated as completed datasets. The existing EDA notebook uses the annual source files, not necessarily the latest cleaning run.

## Open the notebooks

From the repository folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install jupyter pandas numpy matplotlib openpyxl
jupyter lab
```

Download and extract the inputs described in `docs/datasets.md` before running a notebook. Run Jupyter from the repository folder so its relative data paths resolve. Install any additional notebook-specific packages as needed. The notebooks and local datasets are research work in progress; the layout alone does not certify a clean end-to-end run.

The complete NYPD 2005 and 2006 archives are used. Earlier truncated copies remain separately under `data/raw/nypd/quarantine/` and are not inputs.
