# chemdata-curation-rdkit

This repository demonstrates **chemical data curation and descriptor extraction** using **RDKit** and **pandas**.
It includes examples for canonicalizing SMILES, removing duplicates/invalid structures, computing key molecular
descriptors, and visualizing descriptor distributions.

## Why this repo?
This aligns with AI–chemistry evaluation workflows: clean chemical data → compute descriptors → analyze patterns →
feed into model evaluation or downstream ML tasks.

## Contents
- `chemdata_cleaning.ipynb` — Load raw data, validate & canonicalize SMILES, remove duplicates, export cleaned data.
- `descriptor_generation.ipynb` — Compute descriptors (MolWt, LogP, TPSA, HBA/HBD, rotatable bonds, rings, etc.).
- `visualization.py` — Quick plots for descriptor distributions using matplotlib.
- `data/` — Sample CSV file with 20 molecules.
- `environment.yml` — Conda environment for easy setup.
- `docs/USAGE.md` — Step-by-step instructions (install, run, expected outputs).

## Quick Start

### 1) Install (recommended: conda)
```bash
conda env create -f environment.yml
conda activate chemdata-curation
```

### 2) Launch notebooks
```bash
jupyter notebook
```
Open `chemdata_cleaning.ipynb` first, then `descriptor_generation.ipynb`.

### 3) Generate plots
```bash
python visualization.py
```

## Notes
- RDKit is easiest to install via **conda-forge** (already specified in `environment.yml`).
- The sample data is intentionally small to keep the notebooks fast and easy to review.
- Output CSVs are saved in the `data/` directory with suffixes `_clean.csv` and `_desc.csv`.

## License
MIT
