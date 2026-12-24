"""Collect labels (Open Food Facts) for products with a store price, and shelf prices seen in Canada (Open Prices).

Run: python3 backend/scripts/fetch_products.py     (needs data/raw/hammer/). Asks for 100 at a time, one request at a time.
Kept in data/raw/. Barcodes asked in the last 60 days are not asked again, so running it twice is harmless.
"""
import json, subprocess, time
from products import RAW, RULES, code, hammer, type_of
OFF, OP, AGE = RAW / "openfoodfacts/labels.json", RAW / "openprices/canada.json", 60 * 86400
PAGES = 3
FIELDS = "code,product_name,brands,quantity,last_modified_t,nutriments"
KEEP = [k + "_100g" for k in ("energy-kcal", "proteins", "fiber", "sugars", "saturated-fat", "sodium", "carbohydrates", "fat")]

def ask(url):
    for wait in (5, 15, 30, 60):
        r = subprocess.run(["curl", "-sS", "--max-time", "60", "-A", "GroceryBrain/0.1", "-w", "\n%{http_code}", url], capture_output=True, text=True)
        body, _, status = r.stdout.rpartition("\n")
        if status == "200": return json.loads(body)
        time.sleep(wait)                                    # they are often busy (503)
    return None

tidy = lambda p: {**{k: p.get(k) for k in FIELDS.split(",")[1:-1]}, "nutriments": {k: v for k, v in (p.get("nutriments") or {}).items() if k in KEEP}}

def labels():
    have, now = json.loads(OFF.read_text()) if OFF.exists() else {}, time.time()
    want = sorted({code(x["upc"]) for x in hammer()[2] for r in RULES.values() if not r.get("by_weight") and type_of(x["product_name"], r)} - {""})
    want = [c for c in want if 8 <= len(c) <= 13 and now - have.get(c, {}).get("asked", 0) > AGE]; print(len(want), "barcodes to ask")
    for i in range(0, len(want), 100):
        part = want[i:i + 100]; d = ask(f"https://world.openfoodfacts.org/api/v2/search?code={','.join(c.zfill(13) for c in part)}&fields={FIELDS}&page_size=100")
        if d is None: print("no answer for", len(part), "barcodes: run this again later"); continue
        found = {code(p["code"]): p for p in d["products"]}
        for c in part:
            p = found.get(c); have[c] = {"asked": int(now)}
            if p: have[c] |= tidy(p)
        OFF.write_text(json.dumps(have, ensure_ascii=False)); print(i + len(part), "asked,", sum("nutriments" in x for x in have.values()), "labels found", flush=True); time.sleep(6)

def catalogue():
    """Products sold in Canada that Open Food Facts already has, most scanned first, even when no store file has their price."""
    have, now = json.loads(OFF.read_text()), time.time()
    for food, rule in RULES.items():
        for page in range(1, PAGES + 1) if rule.get("category") else ():
            d = ask(f"https://world.openfoodfacts.org/api/v2/search?categories_tags=en:{rule['category']}&countries_tags=en:canada&fields={FIELDS}&page_size=100&page={page}&sort_by=unique_scans_n")
            if d is None: print("no answer:", food, "page", page); break
            for p in d["products"]: have[code(p["code"])] = {"asked": int(now), **tidy(p), "food": food}
            OFF.write_text(json.dumps(have, ensure_ascii=False)); print(food, "page", page, len(d["products"]), "of", d["count"], flush=True); time.sleep(6)
            if page * 100 >= d["count"]: break

def seen():
    rows, page, pages = [], 1, 1
    while page <= pages:
        d = ask(f"https://prices.openfoodfacts.org/api/v1/prices?location__osm_address_country_code=CA&size=100&order_by=id&page={page}")
        if d is None: print("Open Prices did not answer: the old file stays"); return
        rows += d["items"]; pages = d["pages"]; page += 1; time.sleep(1)
    OP.parent.mkdir(exist_ok=True); OP.write_text(json.dumps(rows, ensure_ascii=False)); print(len(rows), "shelf prices seen in Canada")

if __name__ == "__main__": labels(); catalogue(); seen()
