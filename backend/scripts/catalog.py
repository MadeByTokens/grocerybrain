"""The food list: backend/foods.csv, sections.csv and basket.csv. The only place that reads them, so every mistake is caught here.

python3 backend/scripts/catalog.py                 check the lists, and show each section and the basket foods we lack
python3 backend/scripts/catalog.py find spinach    exact names and codes to copy into foods.csv (needs data/raw/)
"""
import csv, io, json, pathlib, re, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; HERE = ROOT / "backend"; RAW = ROOT / "data/raw"
AVG, CPI, CNF = RAW / "18100245-eng.zip", RAW / "18100004-eng.zip", RAW / "cnf/food-list.json"

def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f); out = []
        for x in r:
            if None in x or None in x.values(): raise SystemExit(f"backend/{name}, line {r.line_num}: wrong number of commas")
            out.append({k: v.strip() for k, v in x.items()})
    return out

def problems(foods, sections, basket, types, kinds):
    bad, ids, places = [], [f["id"] for f in foods], [s["id"] for s in sections]
    for what, l in (("food", ids), ("section", places)): bad += [f"{what} {i} is there twice" for i in sorted({i for i in l if l.count(i) > 1})]
    names = [f["name"].lower() for f in foods]; bad += [f"two foods are called {n}" for n in sorted({n for n in names if names.count(n) > 1})]
    bad += [f"section {s['id']}: name or picture missing" for s in sections if not s["name"] or not s["picture"]]
    bad += [f"section {i} has no foods" for i in places if i not in {f["section"] for f in foods}]
    for f in foods:
        i = f["id"]; say = lambda m: bad.append(f"{i}: {m}")
        if not re.fullmatch(r"[a-z]+(-[a-z]+)*", i): say("the id may only have small letters and -")
        if not f["name"] or not f["picture"]: say("name or picture missing")
        if f["section"] not in places: say(f"unknown section {f['section']!r}, see backend/sections.csv")
        if f["statcan_price"]:
            if not f["pack"] or not f["amount"].isdigit() or int(f["amount"]) < 1 or f["unit"] not in ("g", "ml", "each"): say("a food with a price needs pack, amount (whole number) and unit (g, ml or each)")
        elif i not in types: say("no statcan_price, so it needs rules in backend/types.json")
        elif f["pack"] or f["amount"]: say("pack and amount need a statcan_price")
        if f["unit"] == "each" and not (f["one"] and f["many"]): say("unit is each: fill in one and many, e.g. egg, eggs")
        if f["loose"] not in ("", "yes"): say("loose must be yes or empty")
        for k in ("grams", "nutrient_code"):
            if f[k] and not f[k].isdigit(): say(f"{k} must be a whole number or empty")
    used = [f["flyer"] for f in foods if f["flyer"]]; bad += [f"flyer {x} is used by two foods" for x in sorted({x for x in used if used.count(x) > 1})]
    for file, l in (("types.json", types), ("kinds.json", kinds)): bad += [f"backend/{file}: unknown food {i}" for i in l if i not in ids]
    for b in basket:
        if b["food"] and b["food"] not in ids: bad.append(f"basket.csv, {b['item']}: unknown food {b['food']}")
        if not b["food"] and not b["remark"]: bad.append(f"basket.csv, {b['item']}: no food, so say why in remark")
    return bad

def load():
    """Foods and sections, in the order to show. Stops with a clear message if anything is wrong."""
    foods, sections, basket = rows("foods.csv"), rows("sections.csv"), rows("basket.csv")
    types, kinds = (json.loads((HERE / n).read_text(encoding="utf-8")) for n in ("types.json", "kinds.json"))
    bad = problems(foods, sections, basket, types, kinds)
    if bad: raise SystemExit("Fix the food list first:\n- " + "\n- ".join(bad))
    order = [s["id"] for s in sections]; foods.sort(key=lambda f: order.index(f["section"]))     # inside a section: as in the file
    return {f["id"]: f for f in foods}, sections, basket

def find(word):
    def names(path, column):
        z, out = zipfile.ZipFile(path), {}
        with z.open(next(n for n in z.namelist() if "Meta" not in n)) as f:
            for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig")):
                if r["VALUE"] and word in r[column].lower(): out[r[column].strip()] = max(out.get(r[column].strip(), ""), r["REF_DATE"])
        return out
    word = word.lower(); used = {f[k] for f in rows("foods.csv") for k in ("statcan_price", "statcan_index")}
    for title, path, column in (("statcan_price", AVG, "Products"), ("statcan_index", CPI, "Products and product groups")):
        print(f"\n{title}:"); [print(f"  {n}   (newest: {m}{', already used' if n in used else ''})") for n, m in sorted(names(path, column).items())]
    print("\nnutrient_code:"); [print(f"  {x['food_code']}  {x['food_description']}") for x in json.loads(CNF.read_text(encoding="utf-8")) if word in x["food_description"].lower()]

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "find": find(sys.argv[2]); sys.exit()
    if len(sys.argv) > 1: raise SystemExit(__doc__)
    foods, sections, basket = load()
    for s in sections: print(f"{s['picture']} {s['name']}: " + ", ".join(f["name"] for f in foods.values() if f["section"] == s["id"]))
    lack = [b for b in basket if not b["food"]]
    print(f"\n{len(foods)} foods in {len(sections)} sections. National Nutritious Food Basket: {len(basket) - len(lack)} of {len(basket)} covered.")
    for b in lack: print(f"  missing: {b['item']} ({b['remark']})")
