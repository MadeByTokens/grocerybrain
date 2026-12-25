"""Turn the collected data into a release the website can read (format: contract/README.md).

Run: python3 backend/scripts/build_release.py OUTPUT_FOLDER     (needs data/raw/ and data/staples/)
"""
import collections as C, csv, datetime as dt, hashlib, io, json, pathlib, re, statistics as st, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts"))
from build_staples import AVG
from catalog import load
from build_flyers import flyers

NOTES = ROOT / "backend/notes"
FOODS, SECTIONS, _ = load()                                # backend/foods.csv and sections.csv, already checked
TYPES = json.loads((ROOT / "backend/types.json").read_text())    # types and brands: see build_products.py
PRODUCTS = ROOT / "data/products"
KINDS = json.loads((ROOT / "backend/kinds.json").read_text())   # foods sold in many kinds, which the average price mixes
def pack(r):
    if not r["pack"]: return None
    d = {"label": {"en": r["pack"]}, "amount": int(r["amount"]), "unit": r["unit"]}
    if r["loose"]: d["loose"] = True                           # sold by weight: people buy any amount
    if r["one"]: d["one"], d["many"] = {"en": r["one"]}, {"en": r["many"]}
    return d
NOT_FOOD = {"Deodorant", "Laundry detergent", "Shampoo", "Toothpaste", "Infant formula", "Baby food"}
CLEAR_SWING, CHEAPER, AGREE = .15, .05, .75     # what counts as a clear season: see docs/ALTERNATIVES.md
SOURCES = {
 "prices": ("Statistics Canada, average retail prices, table 18-10-0245-01", "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810024501"),
 "movement": ("Statistics Canada, Consumer Price Index, table 18-10-0004", "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401"),
 "nutrition": ("Health Canada, Canadian Nutrient File", "https://food-nutrition.canada.ca/cnf-fce/"),
 "kinds": ("Project Hammer, online prices at some large stores, mostly around Toronto, December 2025 to December 2026", "https://www.projecthammer.org/"),
 "labels": ("Open Food Facts, labels typed in by volunteers", "https://world.openfoodfacts.org/"),
 "seen": ("Open Prices, by Open Food Facts: shelf prices added by volunteers", "https://prices.openfoodfacts.org/"),
 "shelf": ("Shelf prices from contributor store photos (date and store chain only)", "https://github.com/MadeByTokens/grocerybrain/blob/main/CONTRIBUTING.md"),
 "flyers": ("Lowtein, best prices in store flyers in Canadian cities", "https://lowtein.com/data")}
LICENCE = {"nutrition": "Open Government Licence - Canada", "kinds": "Free to use, credit asked", "labels": "Open Database License (ODbL) 1.0", "seen": "Open Database License (ODbL) 1.0", "shelf": "CC0 1.0 (facts)", "flyers": "CC BY 4.0"}
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
short = lambda r: r.split(", ")[-1] if ", " in r else r       # "Whitehorse, Yukon" -> "Yukon"

def deviations(s):
    k, d = sorted(s), C.defaultdict(list)
    for i in range(6, len(k) - 6): d[int(k[i][5:])].append(s[k[i]] / st.mean(s[x] for x in k[i-6:i+7]) - 1)
    return d if len(k) >= 60 else {}

def seasonal_foods(tables):
    """For each region and calendar month: foods usually well below their own yearly average."""
    out = C.defaultdict(lambda: {str(m): [] for m in range(1, 13)})
    for product, regions in tables.items():
        name = product.split(",")[0].strip()
        if name in NOT_FOOD: continue
        for region, s in regions.items():
            d = deviations(s); m = {a: st.median(b) for a, b in d.items()}
            if not m or max(m.values()) - min(m.values()) < CLEAR_SWING: continue
            for a, v in m.items():
                yes = sum(x < 0 for x in d[a]); row = {"name": {"en": name}, "below": round(-v, 3), "years_agree": yes, "years": len(d[a])}
                same = [x for x in out[region][str(a)] if x["name"]["en"] == name]       # e.g. two pack sizes of oranges
                if -v >= CHEAPER and yes >= AGREE * len(d[a]):
                    if not same: out[region][str(a)].append(row)
                    elif same[0]["below"] < row["below"]: same[0].update(row)
    for months in out.values():
        for l in months.values(): l.sort(key=lambda x: -x["below"])
    return out

def load_shelf():
    """Dated shelf prices from backend/shelf_prices.csv (date + store chain only, newest first per food)."""
    p = ROOT / "backend/shelf_prices.csv"
    if not p.exists(): return {}
    out = C.defaultdict(list)
    with p.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            fid = r["food"].strip()
            if fid not in FOODS: continue
            sz = f"{r['amount']} {r['unit']}".strip() if r.get("amount") and r.get("unit") else ""
            row = {"day": r["day"].strip(), "store": r["store"].strip() or "Store not shown", "product": r["product"].strip(), "price": round(float(r["price"]), 2)}
            if sz: row["size"] = sz
            if r.get("regular"): row["regular"] = round(float(r["regular"]), 2)
            if r.get("deal"): row["deal"] = r["deal"].strip()
            out[fid].append(row)
    for l in out.values(): l.sort(key=lambda x: (x["day"], x["store"], x["product"]), reverse=True)
    return out

def main(out):
    out = pathlib.Path(out); (out / "foods").mkdir(parents=True, exist_ok=True); (out / "regions").mkdir(exist_ok=True)
    tables = C.defaultdict(lambda: C.defaultdict(dict)); z = zipfile.ZipFile(AVG)
    with z.open(next(n for n in z.namelist() if "Meta" not in n)) as f:
        for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig")):
            if r["VALUE"]: tables[r["Products"].strip()][r["GEO"]][r["REF_DATE"]] = float(r["VALUE"])
    foods, names, until, shelf_by = {}, {}, {"prices": "", "movement": ""}, load_shelf()
    for fid, r in FOODS.items():
        name, grams = r["name"], int(r["grams"] or 0)
        s = json.loads((ROOT / f"data/staples/{fid}.json").read_text()); n100 = (s["nutrition"] or {}).get("per_100g")
        d = {"id": fid, "name": {"en": name}, "pack": pack(r), "price": {}, "movement": {}, "season": {},
             "nutrition": n100 and {"source": "nutrition", "described_as": s["nutrition"]["name"], "per_100g": n100}, "notes": []}
        for region, months in s["average_price"].items():
            m = max(months); p = months[m]; names[slug(short(region))] = short(region); until["prices"] = max(until["prices"], m)
            per = lambda k: None if n100[k] is None else round(n100[k] * grams / 100 / p, 1)
            d["price"][slug(short(region))] = {"month": m, "average": p, "source": "prices", "past": {k: months[k] for k in sorted(months) if k > f"{int(m[:4]) - 1}{m[4:]}"}, "per_dollar": {k: per(k) for k in ("protein_g", "fibre_g", "energy_kcal")} if n100 and grams else None}
        for region, months in s["cpi"].items():
            k = sorted(months); m = k[-1]; ago = f"{int(m[:4]) - 1}{m[4:]}"; names.setdefault(slug(short(region)), short(region)); until["movement"] = max(until["movement"], m)
            d["movement"][slug(short(region))] = {"source": "movement", "month": m, "since": k[0], "index": [round(100 * months[x] / months[k[0]], 1) for x in k],
                "year_change": round(months[m] / months[ago] - 1, 3) if ago in months else None}
            if len(k) != (int(m[:4]) - int(k[0][:4])) * 12 + int(m[5:]) - int(k[0][5:]) + 1: raise SystemExit(f"gap in the months: {fid}, {region}")
        for region, x in s["season"].items():
            if x and x["swing"] >= CLEAR_SWING and x["low_agree"][0] >= AGREE * x["low_agree"][1]:
                d["season"][slug(short(region))] = {"cheapest_month": x["low"], "dearest_month": x["high"], "swing": x["swing"]}
        if fid in KINDS: d["kinds"] = KINDS[fid]
        if fid in shelf_by: d["shelf"] = {"source": "shelf", "prices": shelf_by[fid]}
        note = NOTES / f"{fid}.json"
        if note.exists(): d["notes"] = json.loads(note.read_text())
        foods[fid] = d
    season = seasonal_foods(tables); by_id = {slug(short(r)): v for r, v in season.items()}; files = {}
    def write(path, d):
        b = json.dumps(d, separators=(",", ":"), ensure_ascii=False).encode(); (out / path).write_bytes(b); files[path] = {"sha256": hashlib.sha256(b).hexdigest()}
    for fid, rule in TYPES.items():
        parts = {k: json.loads(p.read_text()) for k in ("offers", "labels", "seen") if (p := PRODUCTS / k / f"{fid}.json").exists()}
        if not any(parts.get("offers", {}).get(k) for k in ("products", "by_weight")):
            if FOODS[fid]["statcan_price"]: continue
            raise SystemExit(f"{fid}: no official price and no store prices. Run backend/scripts/build_products.py, or fix its rules in backend/types.json")
        used = {x["type"] for part in parts.values() for x in part["products"] + part.get("by_weight", [])}
        foods[fid]["types"] = [{"id": x["id"], "name": x["name"]} for x in rule["types"] if x["id"] in used]; foods[fid]["product_files"] = list(parts)
        for k, part in parts.items(): (out / k).mkdir(exist_ok=True); write(f"{k}/{fid}.json", part)
    for fid, d in foods.items(): write(f"foods/{fid}.json", d)
    for rid in names: write(f"regions/{rid}.json", {"id": rid, "source": "prices", "usually_cheaper": by_id.get(rid, {str(m): [] for m in range(1, 13)})})
    if week := flyers(FOODS):                              # optional: the site works without it
        for x in week.pop("left_out"): print("no flyer price for", x)
        write("flyers.json", week)
    release = {"contract": 1, "release": dt.date.today().isoformat(), "languages": ["en"], "regions": [{"id": i, "name": {"en": n}} for i, n in names.items()],
        "groups": [{"id": s["id"], "name": {"en": s["name"]}, "picture": s["picture"]} for s in SECTIONS],
        "foods": [{"id": f, "name": d["name"], "picture": FOODS[f]["picture"], "group": FOODS[f]["section"], "has_price": bool(d["price"]), **({"also": {"en": FOODS[f]["also"]}} if FOODS[f]["also"] else {})} for f, d in foods.items()],
        "sources": {k: {"name": n, "url": u, "licence": LICENCE.get(k, "Statistics Canada Open Licence"),
                        "credit": "They do not endorse this project.", "data_until": until.get(k)} for k, (n, u) in SOURCES.items()}, "files": files}
    (out / "release.json").write_text(json.dumps(release, indent=1, ensure_ascii=False) + "\n")
    print(f"built {len(foods)} foods, {len(names)} regions, prices to {until['prices']}, index to {until['movement']}")
if __name__ == "__main__": main(sys.argv[1])
