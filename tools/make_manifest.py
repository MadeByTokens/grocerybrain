"""List every stored raw file with size, date and SHA-256 in data/MANIFEST.csv (kept in git; the files are not).
Run: python3 -I tools/make_manifest.py           Check for changes: python3 -I tools/make_manifest.py --check"""
import csv, datetime, hashlib, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; RAW = ROOT / "data/raw"; M = ROOT / "data/MANIFEST.csv"
def sha(p):
    with open(p, "rb") as f: return hashlib.file_digest(f, "sha256").hexdigest()
rows = {str(p.relative_to(ROOT)): (p.stat().st_size, datetime.date.fromtimestamp(p.stat().st_mtime).isoformat(), sha(p)) for p in sorted(RAW.rglob("*")) if p.is_file()}
if "--check" in sys.argv:
    old = {r["file"]: r["sha256"] for r in csv.DictReader(open(M))}
    bad = [f for f in old if f not in rows or rows[f][2] != old[f]]; print("missing or changed:", bad or "none", "| not listed:", [f for f in rows if f not in old] or "none"); sys.exit(bool(bad))
with open(M, "w", newline="") as f: w = csv.writer(f); w.writerow(["file", "bytes", "stored_on", "sha256"]); w.writerows([k, *v] for k, v in rows.items())
print(len(rows), "files,", round(sum(v[0] for v in rows.values()) / 1e6), "MB")
