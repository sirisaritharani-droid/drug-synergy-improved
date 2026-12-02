
import pandas as pd
from pathlib import Path

# Load matched drugs
common = pd.read_csv("data/processed/common_drugs.csv")
common_drugs = set(common["normalized_drug"].astype(str))

# Load GDSC data
gdsc = pd.read_excel(
    "data/raw/gdsc/GDSC2_fitted_dose_response_27Oct23.xlsx"
)

# Load LINCS metadata
signatures = pd.read_csv(
    "data/raw/lincs/GSE92742_Broad_LINCS_sig_info.txt",
    sep="\t",
    low_memory=False
)

# Normalize names
def normalize(value):
    return (
        str(value).strip().upper()
        .replace("-", "").replace("_", "").replace(" ", "")
    )

gdsc["drug_normalized"] = gdsc["DRUG_NAME"].map(normalize)
signatures["drug_normalized"] = signatures["pert_iname"].map(normalize)

# Get common cell lines
gdsc_cells = set(gdsc["CELL_LINE_NAME"].dropna().astype(str).str.upper())
lincs_cells = set(signatures["cell_id"].dropna().astype(str).str.upper())

common_cells = gdsc_cells.intersection(lincs_cells)

# Filter LINCS signatures
matched = signatures[
    signatures["drug_normalized"].isin(common_drugs)
    & signatures["cell_id"].astype(str).str.upper().isin(common_cells)
    & signatures["pert_type"].astype(str).str.lower().eq("trt_cp")
].copy()

# Keep 24-hour signatures when available
if "pert_time" in matched.columns:
    matched["pert_time"] = pd.to_numeric(
        matched["pert_time"], errors="coerce"
    )
    matched_24h = matched[matched["pert_time"] == 24]

    if not matched_24h.empty:
        matched = matched_24h.copy()

# Save
Path("data/processed").mkdir(exist_ok=True)

matched.to_csv(
    "data/processed/matched_lincs_signatures.csv",
    index=False
)

print("COMMON DRUGS:", len(common_drugs))
print("COMMON CELL LINES:", len(common_cells))
print("MATCHED LINCS SIGNATURES:", len(matched))

print("\nSAMPLE MATCHES:")
print(
    matched[["pert_iname", "cell_id", "sig_id", "pert_time"]]
    .head(10).to_string(index=False)
)

print("\nSaved: data/processed/matched_lincs_signatures.csv")
