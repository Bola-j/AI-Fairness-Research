# AI Fairness Research

This repository contains exploratory notebooks and reports for four datasets. Dataset files are downloaded locally and are not stored in this repository. The notebooks are in progress and have not been run end to end from a clean setup.

## Contents

- `data/raw/` — local dataset archives and extracted files, organized by domain and year; this directory is excluded from Git.
- `notebooks/` — one notebook for each dataset and one cross-domain comparison scaffold.
- `docs/datasets.md` — dataset origins, official source links, and local file locations.
- `reports/` — descriptive EDA reports.

## Open the notebooks

From this folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install jupyter pandas numpy matplotlib
jupyter lab
```

Download and extract the relevant source data into the paths listed in `docs/datasets.md`. Run Jupyter from the repository folder so the notebooks' relative data paths resolve. Install any notebook-specific packages separately if needed.

The NYPD 2005 and 2006 folders contain complete official archives. Copies of the earlier truncated downloads are retained separately under `data/raw/nypd/quarantine/` and are not used.
