"""Types and brands: one small file per food and per source, joined later by barcode. Writes data/products/. Needs polars and data/raw/.

offers/  online store prices (Project Hammer)     labels/  what the label says (Open Food Facts)     seen/  shelf prices (Open Prices)
Kept apart because each source has its own licence. Run: python3 backend/scripts/build_products.py
"""
import collections as C, datetime as dt, json, re, statistics as st
from products import ROOT, RAW, RULES, code, hammer, type_of
OUT = ROOT / "data/products"; SEEN_DAYS, APART, FEW = 730, 3, 3     # apart: this many times the usual price for 100 g means a typing error
STORES = {"SaveOnFoods": "Save-On-Foods", "NoFrills": "No Frills", "TandT": "T&T", "Voila": "Voilà", "Galleria": "Galleria"}
BEST = ["Loblaws", "NoFrills", "Metro", "Voila", "SaveOnFoods", "Sobeys", "Walmart", "Galleria", "TandT"]      # clearest product names first
MASS = {"g": 1, "gram": 1, "grams": 1, "kg": 1000, "kilogram": 1000, "lb": 453.59237, "lbs": 453.59237}

SIZES = [170, 200, 225, 227, 250, 283, 300, 340, 375, 400, 410, 425, 450, 454, 480, 500, 550, 567, 570, 600, 615, 650, 675, 680, 700, 750, 800, 850, 900, 907, 1000, 1200, 1360, 1500, 1750, 1800, 2000]
def size_of(x):
    """Grams in the pack: as written, or worked out from the price for 100 g. None when we cannot be sure."""
    unit, said = per_100(x["price_per_unit"]), grams(x["units"]) or grams(x["product_name"])
    if not unit:                                            # nothing to check against: be strict with small sizes and multipacks
        return said if said and said > 130 and not re.search(r"\d\s*(x|pack|pk)\b|variety", x["product_name"].lower()) else None
    found = x["last"] / unit * 100
    if said: return said if .55 < found / said < 1.8 else None
    near = min(SIZES, key=lambda s: abs(s / found - 1)); return near if abs(near / found - 1) < .02 else round(found / 5) * 5

def grams(text):
    """"600g", "12x100g", "1.36 kilogram", "8 buns, 600 g" -> grams; None if it does not say."""
    m = re.search(r"(?:(\d+)\s*[x×]\s*)?(\d+(?:[.,]\d+)?)\s*(kilogram|grams?|kg|g|lbs?)\b", str(text or "").lower())
    return round(int(m[1] or 1) * float(m[2].replace(",", ".")) * MASS[m[3]], 1) if m else None

def per_100(text):
    """"$0.78/100g", "60.0 ¢/100g", "$6.61/1kg" -> dollars for 100 g."""
    m = re.search(r"(\$)?\s*([\d.]+)\s*(¢)?\s*(?:/|per)\s*(\d*)\s*(kilogram|kg|g|lb)\b", str(text or "").lower())
    if not m or not (m[1] or m[3]): return None
    try: return float(m[2]) / (100 if m[3] else 1) / (int(m[4] or 1) * MASS[m[5]]) * 100
    except (ValueError, ZeroDivisionError): return None

def tidy(name, brand=None):
    """A short name without the size and without the brand said twice."""
    name = re.sub(r"[®™]|(?<=[a-z])TM\b", "", re.sub(r"\s+", " ", name or "").replace("’", "'")).strip(); brand = re.sub(r"[®™]", "", brand or "").replace("’", "'").strip()
    if brand.lower() in ("none", "null", "store supported article"): brand = ""
    if not brand and " - " in name: brand, name = name.split(" - ", 1)
    name = re.sub(r"[,\s(]*\b\d+(?:[.,]\d+)?\s*(?:kilogram|grams?|kg|g|ml|l|each|un)\b\)?.*$", "", name, flags=re.I).strip(" ,-|")
    name = re.split(r",\s*(?:no artificial|source of|baked in|made with no|kosher)", name, flags=re.I)[0].strip(" ,-|")
    if name.isupper(): name = name.capitalize()
    if brand.isupper() and len(brand) > 3: brand = brand.title()
    if brand and name.lower().startswith(brand.lower() + " "): name = name[len(brand):].strip(" ,-"); name = name[:1].upper() + name[1:]
    return brand[:40], name[:90]

def brand_in(name, brands):
    """Walmart, Voilà and T&T put the brand first in the name: find the longest one we know."""
    words = re.sub(r"[®™,]", "", name or "").replace("’", "'").split()
    return next((" ".join(words[:n]) for n in (4, 3, 2, 1) if len(words) > n and " ".join(words[:n]).lower() in brands), None)

def label(n, least={}):
    """Per 100 g, or None when the numbers cannot all be right. Volunteers type these, so slips happen.
    least: what this food always has more of (backend/types.json); a number below it is left out."""
    g = lambda k: v if isinstance(v := n.get(k + "_100g"), (int, float)) and v >= 0 else None
    kcal, fat, carb, sugar, fibre, protein, sat, na = map(g, ("energy-kcal", "fat", "carbohydrates", "sugars", "fiber", "proteins", "saturated-fat", "sodium"))
    if sum(x is not None for x in (sugar, na, fibre, protein)) < 2: return None                   # too little to compare
    if sum(x or 0 for x in (fat, carb, protein)) > 105 or None not in (carb, sugar) and sugar > carb + 1 or fat is not None and (sat or 0) > fat + 1: return None
    if None not in (kcal, fat, carb, protein):                      # calories must fit the rest, allowing for rounding on small servings
        made = 9 * fat + 4 * carb + 4 * protein
        if kcal > 1.35 * made + 25 or kcal < .65 * (made - 4 * (fibre or 0)) - 25: return None
    slip = na is not None and (0 < na * 1000 < least.get("sodium_mg", 0) or na > 5); weak = protein is not None and protein < least.get("protein_g", 0)
    if slip: na = None                                     # e.g. 0.39 mg typed for 390 mg
    r = lambda x, d=1: None if x is None else round(x, d)
    return slip or weak, {"energy_kcal": r(kcal, 0), "protein_g": None if weak else r(protein), "fibre_g": r(fibre), "sugars_g": r(sugar), "saturated_fat_g": r(sat), "sodium_mg": None if na is None else round(na * 1000)}

def offers(rows, rule, brands, labelled):
    by = C.defaultdict(list)
    for x in rows:
        c, kind = code(x["upc"]), type_of(x["product_name"], rule)
        if not kind or not 8 <= len(c) <= 13: continue
        size = size_of(x)
        if not size or not rule["min"] <= size <= 5000: continue
        by[c].append({**x, "kind": kind, "size": size, "per": x["price"] / size * 100})
    if not by: return []
    usual = st.median(x["per"] for l in by.values() for x in l); out = []
    for c, l in by.items():
        sizes = C.Counter(x["size"] for x in l); size = sizes.most_common(1)[0][0]; mid = st.median(x["per"] for x in l)
        l = [x for x in l if abs(x["size"] / size - 1) < .03 and mid / APART < x["per"] < mid * APART and usual / 6 < x["per"] < usual * 8]
        if not l: continue
        l.sort(key=lambda x: BEST.index(x["vendor"]) if x["vendor"] in BEST else 99); shop = C.defaultdict(list)
        brand, name = next((b for x in l if (b := tidy(x["product_name"], x["brand"] or brand_in(x["product_name"], brands)))[0]), tidy(l[0]["product_name"]))
        for x in l: shop[STORES.get(x["vendor"], x["vendor"])].append(x["price"])
        out.append({"code": c, "type": l[0]["kind"], "brand": brand, "name": name, "amount": size, "day": max(x["day"] for x in l), "stores": [{"name": s, "price": round(st.median(p), 2)} for s, p in sorted(shop.items())]})
    # A product can get a new barcode: of two with the same words and size, keep the one with a label, then the newest
    keep = {}
    for x in sorted(out, key=lambda x: (x["code"] in labelled, x.pop("day"))): keep[x["brand"].lower(), x["name"].lower(), x["amount"]] = x
    return sorted(keep.values(), key=lambda x: (x["brand"].lower(), x["name"].lower(), x["code"]))

def by_weight(rows, rule):
    """Loose food has no brand: the middle price for 1 kg of each type, loose and in bags, when at least FEW stores have it."""
    got = C.defaultdict(lambda: C.defaultdict(list))
    for x in rows:
        kind, unit = type_of(x["product_name"], rule), per_100(x["price_per_unit"])
        if not kind or not unit or not .05 < unit < rule.get("max", 3): continue
        if rule.get("packs"): got[kind, "pack"][x["vendor"]].append(unit * 10); continue      # always sold in packs: no loose price to tell apart
        bag = re.search(r"bag|\d\s*(lb|kg)|\d\.\d", f"{x['product_name']} {x['units']}".lower()); got[kind, "bag" if bag else "loose"][x["vendor"]].append(unit * 10)
    return [{"type": k, "how": how, "per_kg": round(st.median(st.median(v) for v in s.values()), 2), "stores": len(s)} for (k, how), s in sorted(got.items()) if len(s) >= FEW]

def main():
    first, last, rows = hammer(); L = json.loads((RAW / "openfoodfacts/labels.json").read_text()); S = json.loads((RAW / "openprices/canada.json").read_text())
    asked = dt.date.fromtimestamp(max(x["asked"] for x in L.values())).isoformat(); since = (last - dt.timedelta(days=SEEN_DAYS)).isoformat()
    for d in ("offers", "labels", "seen"): (OUT / d).mkdir(parents=True, exist_ok=True)
    def write(d, food, x): (OUT / d / f"{food}.json").write_text(json.dumps({"id": food, **x}, ensure_ascii=False, separators=(",", ":")) + "\n")
    brands = {b.replace("’", "'").lower() for x in rows if (b := (x["brand"] or "").strip()) and len(b) > 2} | {"great value", "our finest", "compliments", "irresistibles"}
    brands -= {"greek", "organic", "smooth", "natural", "plain", "original", "white", "chicken", "crunchy", "smart", "italian", "yogurt", "bread", "pasta"}
    labelled = {c for c, x in L.items() if label(x.get("nutriments") or {})}
    for food, rule in RULES.items():
        when = {"from": str(first + dt.timedelta(days=1)), "until": str(last)}
        if rule.get("by_weight"): w = by_weight(rows, rule); write("offers", food, {"source": "kinds", **when, "products": [], "by_weight": w}); print(food, len(w), "prices by type"); continue
        o = offers(rows, rule, brands, labelled); kind = {x["code"]: x["type"] for x in o}; seen, labels, unsure, tag = C.defaultdict(list), [], [], "en:" + rule["category"]
        def sort(c, name, sure):                           # a product no store file has: use its own name, or leave it out
            return kind.get(c) or type_of(name, {**rule, "match": "."} if sure else rule)
        for x in S:
            p = x["product"] or {}; c = code(x["product_code"]); k = x["type"] == "PRODUCT" and not x["duplicate_of"] and x["currency"] == "CAD" and x["price"] and (x["date"] or "") >= since and sort(c, p.get("product_name") or "", tag in (p.get("categories_tags") or []))
            if k: seen[c].append({"type": k, "brand": (p.get("brands") or "").split(",")[0].split(" • ")[0], "name": tidy(p["product_name"], "-")[1] if p.get("product_name") else "", "amount": grams(p.get("quantity")) or p.get("product_quantity"),
                "price": x["price"], "sale": bool(x["price_is_discounted"]), "store": x["location"]["osm_name"], "city": x["location"]["osm_address_city"], "day": x["date"], "link": f"https://prices.openfoodfacts.org/prices/{x['id']}"})
        for c, x in L.items():
            if not 8 <= len(c) <= 13: continue             # a store's own number, not a barcode
            slip, n = label(x.get("nutriments") or {}, rule.get("least", {})) or (False, None); k = sort(c, x.get("product_name") or "", x.get("food") == food)
            if n and k and (c in kind or c in seen or x.get("food") == food and x.get("product_name") and x.get("brands")):
                labels.append({"code": c, "type": k, "brand": re.split(r",| • ", x.get("brands") or "")[0].strip()[:40], "name": tidy(x.get("product_name"), "-")[1], "amount": grams(x.get("quantity")), "changed": dt.date.fromtimestamp(x["last_modified_t"]).isoformat() if x.get("last_modified_t") else None, "per_100g": n, **({"left_out": True} if slip else {})})
            elif not n and c in kind and "nutriments" in x: unsure.append(c)
        have = {x["code"] for x in labels}; shelf = [{"code": c, **{k: v[0][k] for k in ("type", "brand", "name", "amount")}, "prices": sorted(({k: p[k] for k in ("price", "sale", "store", "city", "day", "link")} for p in v), key=lambda p: p["day"], reverse=True)[:5]} for c, v in sorted(seen.items())]
        write("offers", food, {"source": "kinds", **when, "products": o}); write("labels", food, {"source": "labels", "read": asked, "products": sorted(labels, key=lambda x: x["code"]), "unsure": sorted(unsure)}); write("seen", food, {"source": "seen", "read": asked, "products": shelf})
        print(f"{food}: {len(o)} with an online price, {len(labels)} with a label, {len(have & kind.keys())} with both; {len(shelf)} seen on shelves; {len(kind.keys() | have | seen.keys())} in all")
if __name__ == "__main__": main()
