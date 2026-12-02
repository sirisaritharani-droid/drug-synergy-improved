
from cmapPy.pandasGEXpress.parse import parse

path = "data/raw/lincs/GSE92742_Broad_LINCS_Level2_GEX_delta_n49216x978.gctx"

print("READING COLUMN METADATA...")

col_meta = parse(path, col_meta_only=True)

print("\nCOLUMN METADATA COLUMNS:")
print(col_meta.columns.tolist())

print("\nCOLUMN METADATA SAMPLE:")
print(col_meta.head(5).to_string())

print("\nREADING ROW METADATA...")

row_meta = parse(path, row_meta_only=True)

print("\nROW METADATA COLUMNS:")
print(row_meta.columns.tolist())

print("\nROW METADATA SAMPLE:")
print(row_meta.head(5).to_string())

print("\nSUCCESS: LINCS METADATA INSPECTED!")
