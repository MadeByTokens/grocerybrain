"""Build one small file per staple food: price level, price movement, season and nutrition.

Inputs (data/raw/, not in git): 18100245-eng.zip and 18100004-eng.zip from Statistics Canada. Nutrition: Canadian Nutrient
File API. Output: data/staples/<id>.json and index.json.   Run: python3 -I backend/scripts/build_staples.py
"""
import collections as C, csv, hashlib, io, json, pathlib, statistics as st, sys, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parents[2]; RAW = ROOT / "data/raw"; OUT = ROOT / "data/staples"
AVG, CPI = RAW / "18100245-eng.zip", RAW / "18100004-eng.zip"
sys.path.insert(0, str(ROOT / "backend/scripts")); from catalog import load     # the food list: backend/foods.csv
FOODS = {i: (r["statcan_price"] or None, r["statcan_index"] or None, int(r["nutrient_code"] or 0)) for i, r in load()[0].items()}
NUT = {"Energy (kcal)": "energy_kcal", "Protein": "protein_g", "Fibre, total dietary": "fibre_g", "Sugars, total": "sugars_g",
       "Fatty acids, saturated, total": "saturated_fat_g", "Sodium, Na": "sodium_mg"}
API = "https://food-nutrition.canada.ca/api/canadian-nutrient-file/"
get = lambda u: json.load(urllib.request.urlopen(API + u, timeout=40))

def table(path, column, wanted):
    d = C.defaultdict(lambda: C.defaultdict(dict)); z = zipfile.ZipFile(path)
    with z.open(next(n for n in z.namelist() if "Meta" not in n)) as f:
        for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig")):
            if r["VALUE"] and r[column].strip() in wanted: d[r[column].strip()][r["GEO"]][r["REF_DATE"]] = float(r["VALUE"])
    return d

def season(s):
    """Median deviation of each calendar month from the 13 months around it; how many years agree in direction."""
    k = sorted(s); dev = C.defaultdict(list)
    if len(k) < 60: return None
    for i in range(6, len(k) - 6): dev[int(k[i][5:])].append(s[k[i]] / st.mean(s[x] for x in k[i-6:i+7]) - 1)
    m = {a: st.median(b) for a, b in dev.items()}; lo, hi = min(m, key=m.get), max(m, key=m.get)
    return {"by_month": {a: round(m[a], 3) for a in sorted(m)}, "low": lo, "high": hi, "swing": round(m[hi] - m[lo], 3),
            "low_agree": [sum(x < 0 for x in dev[lo]), len(dev[lo])], "high_agree": [sum(x > 0 for x in dev[hi]), len(dev[hi])]}

def main():
    with ThreadPoolExecutor(3) as ex:
        a = ex.submit(table, AVG, "Products", {f[0] for f in FOODS.values()})
        c = ex.submit(table, CPI, "Products and product groups", {f[1] for f in FOODS.values()})
        names = ex.submit(get, "food/?lang=en&type=json"); avg, cpi, foods = a.result(), c.result(), names.result()
    OUT.mkdir(parents=True, exist_ok=True); index = {}
    by_code = {x["food_code"]: x for x in foods}; wrong = [i for i, f in FOODS.items() if f[2] and f[2] not in by_code]
    if wrong: raise SystemExit(f"nutrient_code not in the Canadian Nutrient File, check backend/foods.csv: {wrong}")
    code = {fid: by_code[f[2]] if f[2] else None for fid, f in FOODS.items()}
    lost = [fid for fid, (p, c, _) in FOODS.items() if p and not avg.get(p) or c and not cpi.get(c)]
    if lost: raise SystemExit(f"names not found at Statistics Canada, check backend/foods.csv: {lost}")
    def nutrition(fid):
        if not code[fid]: return None
        v = {r["nutrient_web_name"]: r["nutrient_value"] for r in get(f"nutrientamount/?lang=en&type=json&id={code[fid]['food_code']}")}
        return {"code": code[fid]["food_code"], "name": code[fid]["food_description"], "per_100g": {o: v.get(n) for n, o in NUT.items()}}
    with ThreadPoolExecutor(4) as ex: nut = dict(zip(FOODS, ex.map(nutrition, FOODS)))
    src = {"average": {"table": "18-10-0245-01", "sha256": hashlib.sha256(AVG.read_bytes()).hexdigest()},
           "cpi": {"table": "18-10-0004", "sha256": hashlib.sha256(CPI.read_bytes()).hexdigest()}, "nutrition": "Canadian Nutrient File API",
           "note": "Source: Statistics Canada and Health Canada. They do not endorse this project."}
    for fid, (p, s, _) in FOODS.items():
        d = {"id": fid, "average_product": p, "cpi_series": s, "sources": src, "nutrition": nut[fid],
             "average_price": avg.get(p, {}), "cpi": {g: {k: v for k, v in x.items() if k >= "2017-01"} for g, x in cpi.get(s, {}).items()},
             "season": {g: season(x) for g, x in avg.get(p, {}).items()}}
        (OUT / f"{fid}.json").write_text(json.dumps(d, separators=(",", ":"), ensure_ascii=False))
        se = d["season"].get("Canada") or {}; prov = [x for g, x in d["season"].items() if x and g != "Canada"]
        near = lambda q, w: min((q - w) % 12, (w - q) % 12) <= 1
        index[fid] = {"regions": len(d["average_price"]), "months_canada": len(d["average_price"].get("Canada", {})), "cpi_regions": len(d["cpi"]),
            "cpi_from": min(d["cpi"].get("Canada", {"-": 0})), "nutrition": (nut[fid] or {}).get("name"),
            "missing_nutrients": [k for k, v in ((nut[fid] or {}).get("per_100g") or {}).items() if v is None], "swing": se.get("swing"), "low": se.get("low"), "high": se.get("high"),
            "provinces_same_low": f"{sum(near(x['low'], se['low']) for x in prov)}/{len(prov)}" if se else None, "kB": round((OUT / f"{fid}.json").stat().st_size / 1000, 1)}
    (OUT / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False)); return index
if __name__ == "__main__":
    for k, v in main().items(): print(k, v)
