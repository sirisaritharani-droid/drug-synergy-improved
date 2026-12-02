"""Read-only audit of your drug-synergy project. Changes nothing.
Run from the project root:   python audit_project.py > audit_report.txt
Needs: pandas, h5py   (pip install h5py)"""
import os, sys, gzip, glob
import pandas as pd

ROOT = os.getcwd()
SKIP = {".venv", "node_modules", ".git", "__pycache__"}

def sec(t): print("\n" + "=" * 8, t, "=" * 8)

sec("1. FILE TREE (size)")
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP]
    depth = dp[len(ROOT):].count(os.sep)
    if depth > 3: continue
    for f in sorted(fn):
        p = os.path.join(dp, f)
        print(f"{os.path.relpath(p, ROOT):80s} {os.path.getsize(p)/1e6:10.2f} MB")

sec("2. CSV / TXT SCHEMAS (first columns + row counts)")
for p in sorted(glob.glob("data/**/*.csv", recursive=True) + glob.glob("data/**/*.txt", recursive=True)):
    if os.path.getsize(p) > 3e9: print(p, "SKIPPED (huge)"); continue
    try:
        sep = "\t" if p.endswith(".txt") else ","
        head = pd.read_csv(p, sep=sep, nrows=3, low_memory=False)
        n = sum(1 for _ in open(p, "rb")) - 1
        print(f"\n{p}\n  rows~{n}  cols={len(head.columns)}\n  {list(head.columns)[:25]}")
    except Exception as e:
        print(p, "ERR", e)

sec("3. LINCS GCTX CHECK (the Level 2 vs Level 5 question)")
try:
    import h5py
except ImportError:
    sys.exit("pip install h5py")
sig_path = next(iter(glob.glob("data/raw/lincs/*sig_info*")), None)
sig = pd.read_csv(sig_path, sep="\t", low_memory=False) if sig_path else None
if sig is not None:
    print("sig_info columns:", list(sig.columns))
    print("sig_id example   :", sig.sig_id.iloc[0] if "sig_id" in sig else "NO sig_id COLUMN")
    if "distil_id" in sig: print("distil_id example:", sig.distil_id.iloc[0])
for g in glob.glob("data/raw/lincs/*.gctx") + glob.glob("data/raw/lincs/*.gctx.gz"):
    print("\n", os.path.basename(g), f"{os.path.getsize(g)/1e9:.2f} GB")
    if g.endswith(".gz"): print("  still compressed -> must be gunzipped before reading"); continue
    with h5py.File(g, "r") as f:
        cid = [x.decode() if isinstance(x, bytes) else x for x in f["/0/META/COL/id"][:]]
        rid = [x.decode() if isinstance(x, bytes) else x for x in f["/0/META/ROW/id"][:]]
        print(f"  matrix: {len(rid)} genes x {len(cid)} columns; first col ids: {cid[:2]}")
        if sig is not None and "sig_id" in sig:
            print("  overlap with sig_info.sig_id   :", len(set(cid) & set(sig.sig_id)))
        if sig is not None and "distil_id" in sig:
            d = set(x for s in sig.distil_id.dropna() for x in str(s).split("|"))
            print("  overlap with sig_info.distil_id:", len(set(cid) & d))
sec("DONE")
