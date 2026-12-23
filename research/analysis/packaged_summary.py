"""Summary of packaged_coverage.csv, and whether store and Open Food Facts sizes agree.  Run: python3 research/analysis/packaged_summary.py"""
import csv, pathlib, re
R = list(csv.DictReader(open(pathlib.Path(__file__).with_name("packaged_coverage.csv")))); T = lambda r, k: r[k] == "true"
def g(s):
    m = re.search(r"(?:(\d+)\s*x\s*)?([\d.]+)\s*(kg|g|ml|l)\b", (s or "").lower())
    return float(m[1] or 1) * float(m[2]) * (1000 if m[3] in ("kg", "l") else 1) if m else None
for k in ("common", "any"):
    S = [r for r in R if r["kind"] == k]; F = [r for r in S if T(r, "found")]
    both = [(g(r["store_size"]), g(r["off_size"])) for r in F if g(r["store_size"]) and g(r["off_size"])]
    print(k, "products", len(S), "| errors", sum(T(r, "error") for r in S), "| found", len(F), *[f"| {c} {sum(T(r, c) for r in S)}" for c in ("nutrition", "fibre", "ingredients", "nova")],
          "| size", sum(bool(r["off_size"]) for r in S), "| nutrition + store size", sum(T(r, "nutrition") for r in S), "| sizes within 3%:", sum(abs(a / b - 1) < .03 for a, b in both), "of", len(both))
for r in R:
    a, b = g(r["store_size"]), g(r["off_size"])
    if a and b and abs(a / b - 1) >= .03: print("  size differs:", r["ean"], r["store_name"][:45], "| store", r["store_size"], "| OFF", r["off_size"])
