
import pandas as pd
from pathlib import Path

folder = Path("data/raw/lincs")

files = {
    "CELL INFO": "GSE92742_Broad_LINCS_cell_info.txt",
    "GENE INFO": "GSE92742_Broad_LINCS_gene_info.txt",
    "PERTURBATION INFO": "GSE92742_Broad_LINCS_pert_info.txt",
    "SIGNATURE INFO": "GSE92742_Broad_LINCS_sig_info.txt"
}

for name, filename in files.items():
    path = folder / filename

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    df = pd.read_csv(path, sep="\t", nrows=5, low_memory=False)

    print("Columns:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.to_string(index=False))

print("\nLINCS METADATA INSPECTION COMPLETE!")
