
import pandas as pd
from pathlib import Path

# Load GDSC data
gdsc = pd.read_excel(
    "data/raw/gdsc/GDSC2_fitted_dose_response_27Oct23.xlsx"
)

# Load LINCS metadata
folder = Path("data/raw/lincs")

cells = pd.read_csv(
    folder / "GSE92742_Broad_LINCS_cell_info.txt",
    sep="\t",
    low_memory=False
)

signatures = pd.read_csv(
    folder / "GSE92742_Broad_LINCS_sig_info.txt",
    sep="\t",
    low_memory=False
)

print("\nGDSC CELL LINE COLUMN:")
print(gdsc["CELL_LINE_NAME"].nunique())

print("\nGDSC SAMPLE CELL LINES:")
print(gdsc["CELL_LINE_NAME"].dropna().unique()[:15])

print("\nLINCS CELL INFO COLUMNS:")
print(cells.columns.tolist())

print("\nLINCS SIGNATURE INFO COLUMNS:")
print(signatures.columns.tolist())

print("\nLINCS CELL INFO SAMPLE:")
print(cells.head(3).to_string(index=False))

print("\nLINCS SIGNATURE SAMPLE:")
print(signatures[
    ["sig_id", "pert_iname", "cell_id", "pert_time"]
].head(5).to_string(index=False))

print("\nGDSC-LINCS CELL LINE MATCH CHECK:")

gdsc_names = set(
    gdsc["CELL_LINE_NAME"].dropna().astype(str).str.upper().str.strip()
)

for col in cells.select_dtypes(include="object").columns:
    values = set(cells[col].dropna().astype(str).str.upper().str.strip())
    overlap = gdsc_names.intersection(values)

    if overlap:
        print(f"\nColumn: {col}")
        print("Matches:", len(overlap))
        print(list(overlap)[:20])

print("\nINSPECTION COMPLETE")
