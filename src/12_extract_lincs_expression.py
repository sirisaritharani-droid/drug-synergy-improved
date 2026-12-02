
import pandas as pd
import re
from cmapPy.pandasGEXpress.parse import parse

# File paths
gctx_path = (
    "data/raw/lincs/"
    "GSE92742_Broad_LINCS_Level2_GEX_delta_n49216x978.gctx"
)

matched_path = "data/processed/matched_lincs_signatures.csv"

output_path = "data/processed/lincs_expression_profiles.csv"

print("Loading matched LINCS signatures...")

signatures = pd.read_csv(matched_path, low_memory=False)

print("Matched signatures:", len(signatures))

print("\nLoading GCTX expression matrix...")

gctx = parse(gctx_path)
matrix = gctx.data_df

matrix.columns = matrix.columns.astype(str)

print("Matrix shape:", matrix.shape)

# Extract expression profiles
records = []
matched_count = 0
unmatched_count = 0

print("\nExtracting gene expression...")

for _, row in signatures.iterrows():

    raw_ids = str(row["distil_id"])

    # Separate replicate IDs
    ids = [
        item.strip()
        for item in re.split(r"[;,|]", raw_ids)
        if item.strip()
    ]

    # Keep only IDs present in GCTX
    valid_ids = [
        item for item in ids
        if item in matrix.columns
    ]

    if not valid_ids:
        unmatched_count += 1
        continue

    # Average replicate expression values
    expression = matrix[valid_ids].mean(axis=1)

    record = {
        "sig_id": row["sig_id"],
        "drug": row["pert_iname"],
        "cell_id": row["cell_id"],
        "pert_time": row["pert_time"],
        "pert_dose": row["pert_dose"],
    }

    # Add gene expression features
    for gene_id, value in expression.items():
        record[f"gene_{gene_id}"] = value

    records.append(record)
    matched_count += 1

# Create output dataframe
result = pd.DataFrame(records)

# Save
result.to_csv(output_path, index=False)

print("\n========== EXTRACTION RESULTS ==========")
print("Matched signatures:", matched_count)
print("Unmatched signatures:", unmatched_count)
print("Output shape:", result.shape)

print("\nSample output:")
print(result.iloc[:3, :10].to_string(index=False))

print("\nSUCCESS!")
print("Saved:", output_path)
