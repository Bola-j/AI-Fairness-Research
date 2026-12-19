# AI Fairness Research

This repository contains data preparation, exploratory notebooks, and descriptive reports for four research datasets. The NYPD notebooks cover recorded stops from 2003–2006; a stop record is not necessarily a unique person, and the data do not include people who were not stopped.

## Repository layout

- `notebooks/nypd/` — metadata inspection, raw combination, cleaning, and EDA in numbered order.
- `notebooks/hmda/`, `notebooks/civil_comments/`, and `notebooks/acs_employment/` — dataset-specific exploratory work.
- `notebooks/cross_domain/` — cross-domain comparison notebook.
- `reports/` — dataset-specific reports; the NYPD pre-baseline report is the primary record through EDA.
- `docs/datasets.md` — data sources, download links, and local file locations.
- `data/raw/` and `data/processed/` — locally stored inputs and outputs; excluded from Git.

## NYPD workflow

1. `notebooks/nypd/01_metadata_inspection.ipynb` — inspect annual files and codebooks.
2. `notebooks/nypd/02_combine_raw_data.ipynb` — combine the four annual files into a raw union.
3. `notebooks/nypd/03_cleaning.ipynb` — inspect, normalize, and prepare the broad dataset and research cohorts.
4. `notebooks/nypd/04_eda.ipynb` — unified EDA of all annual source records and standardized research cohorts, organized to prepare baseline and fairness measurement decisions.
5. `notebooks/nypd/05_splits.ipynb` — assign full and pilot roles using the complete core; save assignments under `data/splits/`. See [split decisions](docs/datasets.md#nypd-split-assignments).

The unified EDA keeps all-source and selected-cohort results in separate parts so their populations and denominators remain clear. The single [NYPD pre-baseline report](reports/nypd/pre_baseline_report.md) consolidates all four stages; earlier detailed reports are archived under `reports/nypd/archive/`.

For the baseline split, the selected NYPD population is the 1,208,204-row complete core. The broader 1,245,007-row cohort retains records with blanks in core fields and remains available for other analyses. The first baseline is exploratory and retrospective; timing of some `cs_*` and `ac_*` fields remains to be audited before making pre-decision claims.

The cleaning notebook writes new runs under `data/processed/nypd/cleaning/`. A completed run has a `manifest.json` and a dataset inventory; incomplete runs should not be treated as completed datasets. Each run provides a broad all-stop audit, a 138-column standardized research file, a 38-column blank-free core selected from it, arrest and precinct cohorts, and a separate coordinate-complete location file. The inventory maps cohort names to physical files when their rows are identical. Only the location file contains coordinates. The raw union and annual inputs retain their original columns.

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

## Native Windows GPU environment

The NYPD pilot's M5 and M6 neural networks use PyTorch CUDA. For an NVIDIA GPU,
create a Python 3.11 environment and install the CUDA wheel from PyTorch:

```powershell
py -3.11 -m venv .venv-gpu
.\.venv-gpu\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cu128
.\.venv-gpu\Scripts\python.exe -m pip install numpy pandas scipy "scikit-learn>=1.6" joblib threadpoolctl ipykernel
.\.venv-gpu\Scripts\python.exe -m ipykernel install --user --name fairness-cuda --display-name "PyTorch CUDA"
```

Select **PyTorch CUDA** as the notebook kernel. Verify with
`python -c "import torch; print(torch.cuda.is_available())"` using the
environment's Python. Training requires CUDA and raises an error if unavailable.
Logistic regression and the linear SVM remain scikit-learn models.
M5 and M6 use a 128-64-32 ReLU network with 10% dropout, weight decay
and early stopping on an internal training holdout. See the [pilot model
report](reports/nypd/baseline_report.md) for split, model and result details.
The [direct fairness report](reports/nypd/direct_fairness_report.md) describes
the current saved development predictions across the 13 definitions that can
be calculated from them.
