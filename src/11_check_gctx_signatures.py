

import pandas as pd
from cmapPy.pandasGEXpress.parse import parse

gctx_path = "data/raw/lincs/GSE92742_Broad_LINCS_Level2_GEX_delta_n49216x978.gctx"
sig_path = "data/raw/lincs/GSE92742_Broad_LINCS_sig_info.txt"

print("Loading signature metadata...")
signatures = pd.read_csv(sig_path, sep="\t", low_memory=False)

distil_ids = set()

for value in signatures["distil_id"].dropna():
    for item in str(value).replace(";", "|").split("|"):
        item = item.strip()
        if item:
            distil_ids.add(item)

print("Unique LINCS distil IDs:", len(distil_ids))

print("\nLoading GCTX...")
gctx = parse(gctx_path)
matrix = gctx.data_df

row_ids = set(matrix.index.astype(str))
column_ids = set(matrix.columns.astype(str))

print("\nGCTX MATRIX SHAPE:", matrix.shape)
print("Row IDs:", len(row_ids))
print("Column IDs:", len(column_ids))

row_matches = row_ids.intersection(distil_ids)
column_matches = column_ids.intersection(distil_ids)

print("\n========== MATCH RESULTS ==========")
print("Row matches:", len(row_matches))
print("Column matches:", len(column_matches))

print("\nSample GCTX row IDs:")
print(list(row_ids)[:5])

print("\nSample GCTX column IDs:")
print(list(column_ids)[:5])

print("\nSample LINCS distil IDs:")
print(list(distil_ids)[:5])

print("\nDIAGNOSTIC COMPLETE")
