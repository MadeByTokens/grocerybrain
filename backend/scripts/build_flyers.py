"""This week's best flyer prices, from Lowtein (https://lowtein.com/data, CC BY 4.0). Which of its foods is ours: column "flyer" in backend/foods.csv.

python3 backend/scripts/build_flyers.py     show what would go on the site (needs data/raw/lowtein/ca-prices.csv; update.py downloads it)
"""
import csv, datetime as dt, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; FILE = ROOT / "data/raw/lowtein/ca-prices.csv"
DAYS, FEW = 7, 10                                          # a flyer lasts about a week; "a typical city" needs at least 10 cities
UNITS = {"lb": ("1 lb", 453.592, "g"), "100g": ("100 g", 100, "g"), "L": ("1 litre", 1000, "ml"), "dozen": ("1 dozen", 12, "each")}

def flyers(foods, path=FILE):
    """One entry for each food with a price we can trust. None when there is no file."""
    if not path.exists(): return None
    with open(path, encoding="utf-8", newline="") as f: theirs = {r["cut"]: r for r in csv.DictReader(f)}
    out, left, days = {}, [], []
    for i, f in foods.items():
        r = theirs.get(f["flyer"]) if f["flyer"] else None
        if not r:
            if f["flyer"]: left.append(f"{i}: Lowtein has no {f['flyer']}")
            continue
        label, amount, unit = UNITS[r["unit"]]; typical, best, usual = (float(r[k] or 0) for k in ("median_city_best", "best_deal_price", "official_average"))
        if int(r["cities_with_offers"] or 0) < FEW: left.append(f"{i}: only {r['cities_with_offers']} cities"); continue
        if not 0 < best <= typical or usual and not usual / 10 < best <= typical < usual * 3: left.append(f"{i}: unlikely price {best} to {typical}"); continue
        days.append(r["updated"])
        out[i] = {"label": {"en": label}, "amount": amount, "unit": unit, "typical": typical, "cities": int(r["cities_with_offers"]), "checked": int(r["cities_checked"]),
                  "best": {"price": best, "store": r["best_deal_retailer"].strip(), "item": r["best_deal_item"].split(" | ")[0].strip()[:90]}}
    if not out: return None
    read = min(days); return {"source": "flyers", "read": read, "until": (dt.date.fromisoformat(read) + dt.timedelta(days=DAYS)).isoformat(), "foods": out, "left_out": left}

if __name__ == "__main__":
    from catalog import load
    d = flyers(load()[0]) or {"foods": {}, "left_out": ["no file"]}; print(json.dumps({k: v for k, v in d.items() if k != "foods"}, indent=1))
    for i, x in d["foods"].items(): print(f"{i}: typical ${x['typical']}, lowest ${x['best']['price']} for {x['label']['en']} at {x['best']['store']} ({x['best']['item']})")
