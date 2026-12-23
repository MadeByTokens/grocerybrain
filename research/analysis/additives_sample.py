"""Additives, sizes and nutrition in the 100 most-scanned Canadian products (stored copy, best case: popular products).
Run: python3 -I research/analysis/additives_sample.py    Reads data/raw/openfoodfacts/ca-top100.json"""
import json, pathlib, re
P = json.load(open(pathlib.Path(__file__).resolve().parents[2] / "data/raw/openfoodfacts/ca-top100.json"))["products"]
e = lambda p: [int(m[1]) for t in p.get("additives_tags") or [] if (m := re.match(r"en:e(\d+)", t))]
has = lambda w: sum(bool(re.search(w, p.get("ingredients_text") or "", re.I)) for p in P)
n = lambda k: sum((p.get("nutriments") or {}).get(k) is not None for p in P)
print("products", len(P), "| additive", sum(bool(p.get("additives_tags")) for p in P), "| colour (E100s)", sum(any(100 <= x < 200 for x in e(p)) for p in P),
      "| preservative (E200s)", sum(any(200 <= x < 300 for x in e(p)) for p in P), "| artificial flavour", has(r"artificial flavo|ar[oô]mes? artificiel"), "| any flavour", has(r"flavo|ar[oô]me"))
print("ingredients", sum(bool(p.get("ingredients_text")) for p in P), "| parsed size", sum(bool(p.get("product_quantity")) for p in P), "| size as text", sum(bool(p.get("quantity")) for p in P),
      "| protein", n("proteins_100g"), "| sugars", n("sugars_100g"), "| sodium", n("sodium_100g"), "| NOVA", sum(p.get("nova_group") is not None for p in P))
