"""Do national seasonal patterns hold in each province?  Uses the season() method of backend/scripts/build_staples.py.
Run: python3 research/analysis/seasonality_by_province.py    (needs data/raw/18100245-eng.zip)"""
import csv, io, pathlib, sys, zipfile, collections as C
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts"))
from build_staples import season, AVG
d = C.defaultdict(lambda: C.defaultdict(dict)); z = zipfile.ZipFile(AVG)
for r in csv.DictReader(io.TextIOWrapper(z.open(next(n for n in z.namelist() if "Meta" not in n)), "utf-8-sig")):
    if r["VALUE"]: d[r["Products"].strip()][r["GEO"]][r["REF_DATE"]] = float(r["VALUE"])
near = lambda a, b: min((a - b) % 12, (b - a) % 12) <= 1; tot = ok = 0; weak = []
for p, g in d.items():
    n = season(g.get("Canada", {}))
    if not n or n["swing"] < .15: continue
    P = {k: s for k, s in ((k, season(v)) for k, v in g.items() if k != "Canada") if s}
    a = sum(near(s["low"], n["low"]) for s in P.values()); tot += len(P); ok += a
    if a < .8 * len(P): weak.append(f"{p}: {a}/{len(P)}")
print(f"cheapest month within 1 month of the national one: {ok}/{tot} food-province pairs ({ok/tot:.0%})"); print("weaker:", weak)
