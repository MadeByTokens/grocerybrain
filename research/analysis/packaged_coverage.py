"""Do real packaged foods have size, nutrition and ingredients in Open Food Facts?
Sample: barcodes on sale in the last 30 days of Project Hammer data: 60 sold by 2+ stores ("common") and 30 from any store.
Obeys the limit of 15 reads per minute, so it takes about 7 minutes.  Run: python3 research/analysis/packaged_coverage.py"""
import json, pathlib, re, time, urllib.error, urllib.request, polars as pl
D = pathlib.Path(__file__).resolve().parents[2] / "data/raw/hammer"
def ean(u):
    """Return a valid 13-digit code: some stores drop leading zeros, some also drop the check digit."""
    d = re.sub(r"\D", "", u or "").lstrip("0")
    ck = lambda s: (10 - sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(s)) % 10) % 10
    if not 7 <= len(d) <= 13: return None
    f = d.zfill(13)
    if ck(f[:12]) == int(f[12]): return f
    return (lambda g: g + str(ck(g)))(d.zfill(12)) if len(d) <= 11 else None
NON = r"(?i)shampoo|deterg|soap|clean|wipes|cat |dog |litter|toothp|lotion|cream wash|deodor|diaper|candle|bleach|razor|vitamin|tablet|makeup|conditioner|laundry|dish|pads|floral|bouquet|paper|napkin|bag"
last = pl.scan_parquet(D / "raw.parquet").filter(pl.col("day") >= pl.lit("2026-11-21").str.to_date()).select("product_id").unique()
p = (pl.scan_parquet(D / "product.parquet").join(last, left_on="id", right_on="product_id", how="semi")
     .filter(pl.col("upc").is_not_null() & pl.col("units").str.contains(r"(?i)\d\s*(g|kg|ml|l)$") & ~pl.col("product_name").str.contains(NON)).collect())
p = p.with_columns(ean=pl.col("upc").map_elements(ean, return_dtype=pl.String))
print("with a barcode:", len(p), "| usable barcode:", p["ean"].is_not_null().sum())
g = p.filter(pl.col("ean").is_not_null()).group_by("ean").agg(pl.col("vendor").n_unique(), pl.col("product_name").first(), pl.col("units").first()).sort("ean")
S = [("common", r) for r in g.filter(pl.col("vendor") >= 2).sample(60, seed=1).iter_rows(named=True)] + [("any", r) for r in g.sample(30, seed=2).iter_rows(named=True)]
out = []
for kind, r in S:
    u = f"https://world.openfoodfacts.org/api/v2/product/{r['ean']}?fields=product_name,product_quantity,product_quantity_unit,quantity,nutriments,ingredients_text,nova_group"
    for t in range(4):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "grocery-research/0.1"}), timeout=20)); break
        except urllib.error.HTTPError as e:
            if e.code == 404: d = {}; break
            d = None
        except Exception: d = None
        time.sleep(10)
    q = (d or {}).get("product") or {}; n = q.get("nutriments") or {}
    out.append({"kind": kind, "ean": r["ean"], "store_name": r["product_name"], "store_size": r["units"], "error": d is None, "found": bool(q), "off_name": q.get("product_name"),
        "off_size": f"{q.get('product_quantity')} {q.get('product_quantity_unit')}" if q.get("product_quantity") else None, "off_quantity_text": q.get("quantity"),
        "nutrition": all(n.get(k) is not None for k in ("energy-kcal_100g", "proteins_100g", "sugars_100g", "saturated-fat_100g", "sodium_100g")),
        "fibre": n.get("fiber_100g") is not None, "ingredients": bool(q.get("ingredients_text")), "nova": q.get("nova_group") is not None})
    time.sleep(4.1)
o = pl.DataFrame(out, infer_schema_length=None); o.write_csv(pathlib.Path(__file__).with_name("packaged_coverage.csv"))
print(o.group_by("kind").agg(pl.len(), *[pl.col(c).sum() for c in ("error", "found", "nutrition", "fibre", "ingredients", "nova")], size=pl.col("off_size").is_not_null().sum()))
