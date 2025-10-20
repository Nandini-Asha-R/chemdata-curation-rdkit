# Usage Guide

## 1. Create conda environment
```bash
conda env create -f environment.yml
conda activate chemdata-curation
```

## 2. Run the notebooks
Open Jupyter and execute the cells in order:

1. `chemdata_cleaning.ipynb`
   - Loads `data/sample_molecules.csv`
   - Canonicalizes SMILES
   - Removes invalid/duplicate entries
   - Saves `data/sample_molecules_clean.csv`

2. `descriptor_generation.ipynb`
   - Loads `data/sample_molecules_clean.csv`
   - Computes descriptors (MolWt, MolLogP, TPSA, HBA, HBD, RotatableBonds, AromaticRings, etc.)
   - Saves `data/sample_molecules_desc.csv`

## 3. Visualize
Run:
```bash
python visualization.py
```
This reads `data/sample_molecules_desc.csv` and produces histograms for key descriptors.
