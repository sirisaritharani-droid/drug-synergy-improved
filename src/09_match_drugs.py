
import pandas as pd
from pathlib import Path

# Load GDSC
gdsc = pd.read_excel(
    "data/raw/gdsc/GDSC2_fitted_dose_response_27Oct23.xlsx"
)

# Load LINCS signature metadata
lincs = pd.read_csv(
    "data/raw/lincs/GSE92742_Broad_LINCS_sig_info.txt",
    sep="\t",
    low_memory=False
)

# Keep actual compound-treatment signatures
lincs = lincs[
    lincs["pert_type"].astype(str).str.lower().eq("trt_cp")
].copy()

# Normalize drug names for initial matching
def normalize(name):
    return (
        str(name)
        .strip()
        .upper()
        .replace("-", "")
        .replace("_", "")
        .replace(" ", "")
    )

gdsc["drug_normalized"] = gdsc["DRUG_NAME"].map(normalize)
lincs["drug_normalized"] = lincs["pert_iname"].map(normalize)

# Find exact normalized name overlap
gdsc_drugs = set(gdsc["drug_normalized"].dropna())
lincs_drugs = set(lincs["drug_normalized"].dropna())

common = sorted(gdsc_drugs.intersection(lincs_drugs))

print("UNIQUE GDSC DRUGS:", len(gdsc_drugs))
print("UNIQUE LINCS COMPOUNDS:", len(lincs_drugs))
print("COMMON DRUGS:", len(common))

# Display original names
print("\nMATCHED DRUG NAMES:")

for drug in common:
    gdsc_name = gdsc.loc[
        gdsc["drug_normalized"] == drug, "DRUG_NAME"
    ].iloc[0]

    lincs_name = lincs.loc[
        lincs["drug_normalized"] == drug, "pert_iname"
    ].iloc[0]

    print(f"GDSC: {gdsc_name} | LINCS: {lincs_name}")

# Save matching drug list
Path("data/processed").mkdir(parents=True, exist_ok=True)

pd.DataFrame({"normalized_drug": common}).to_csv(
    "data/processed/common_drugs.csv",
    index=False
)

print("\nSaved: data/processed/common_drugs.csv")
