import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

desc_path = Path('data/sample_molecules_desc.csv')
df = pd.read_csv(desc_path)

numeric_cols = ['MolWt','MolLogP','TPSA','NumHBA','NumHBD','NumRotatableBonds','NumAromaticRings','RingCount']

for col in numeric_cols:
    if col in df.columns:
        plt.figure()
        df[col].hist(bins=20)
        plt.xlabel(col)
        plt.ylabel('Count')
        plt.title(f'Distribution of {col}')
        plt.tight_layout()
        plt.savefig(f'data/{col}_hist.png')
        plt.close()

print('Saved histograms to data/*.png')
