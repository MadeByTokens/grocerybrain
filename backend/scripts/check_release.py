"""Refuse a release that breaks the contract or looks wrong. No packages needed.

Run: python3 backend/scripts/check_release.py NEW_FOLDER [OLD_FOLDER]     exit code 0 = safe to publish
"""
import datetime as dt, hashlib, json, math, pathlib, re, sys
JUMP, MAX_FILE, MAX_AGE = .40, 200_000, 150     # price change against the old release; bytes; days since the newest price
PARTS = ("offers", "labels", "seen")
MONTH, NUTRIENTS = re.compile(r"^20\d\d-(0[1-9]|1[0-2])$"), {"energy_kcal": 900, "protein_g": 100, "fibre_g": 100, "sugars_g": 100, "saturated_fat_g": 100, "sodium_mg": 40000}
DAY, CODE, KEEP = re.compile(r"^20\d\d-\d\d-\d\d$"), re.compile(r"^[1-9]\d{7,12}$"), .6    # date; barcode without leading zeros; share of products that must stay
num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def products(new, i, d, src, text, need):
    """Types and brands of one food: offers/, labels/ and seen/ hold one source each, joined by barcode."""
    kinds = {t["id"] for t in d["types"]}; need(kinds and all(text(t["name"]) for t in d["types"]), f"{i}: type without a name"); total = 0
    for part in d["product_files"]:
        w = f"{part}/{i}"; D = json.loads((new / f"{w}.json").read_text()); need(D["id"] == i and D["source"] in src, f"{w}: id or source")
        need(all(DAY.match(D[k]) for k in (("from", "until") if part == "offers" else ("read",))), f"{w}: no date"); codes = [x["code"] for x in D["products"]]; total += len(codes)
        need(len(codes) == len(set(codes)) and all(CODE.match(c) for c in codes), f"{w}: barcode wrong or twice")
        for x in D["products"]:
            v = f"{w}, {x['code']}"; need(x["type"] in kinds and isinstance(x["name"], str) and isinstance(x["brand"], str), f"{v}: type, name or brand"); need(x["amount"] is None and part != "offers" or num(x["amount"]) and 0 < x["amount"] <= 20000, f"{v}: amount")
            if part == "offers": need(x["name"] and x["stores"] and all(s["name"] and num(s["price"]) and 0 < s["price"] < 200 for s in x["stores"]), f"{v}: store or price")
            if part == "seen": need(x["prices"] and all(num(s["price"]) and 0 < s["price"] < 200 and DAY.match(s["day"]) and s["link"].startswith("https://prices.openfoodfacts.org/") for s in x["prices"]), f"{v}: price, day or link")
            if part == "labels": need(set(x["per_100g"]) == set(NUTRIENTS) and all(n is None or num(n) and 0 <= n <= NUTRIENTS[k] for k, n in x["per_100g"].items()), f"{v}: nutrition")
        need(all(CODE.match(c) and c not in codes for c in D.get("unsure", [])), f"{w}: unsure barcodes")
        for x in D.get("by_weight", []): need(x["type"] in kinds and x["how"] in ("loose", "bag", "pack") and num(x["per_kg"]) and 0 < x["per_kg"] < 100 and x["stores"] >= 3, f"{w}: price for 1 kg of {x['type']}")
        total += len(D.get("by_weight", []))
    return total

def check(new, old=None, today=None):
    new, bad, today = pathlib.Path(new), [], today or dt.date.today()
    def need(ok, msg):
        if not ok: bad.append(msg)
        return ok
    try: R = json.loads((new / "release.json").read_text())
    except Exception as e: return [f"release.json cannot be read: {e}"]
    if not need(R.get("contract") == 1, "contract version is not 1"): return bad
    try:
        L, src, regions, fids = R["languages"], R["sources"], {r["id"] for r in R["regions"]}, {f["id"] for f in R["foods"]}
        text = lambda t: isinstance(t, dict) and all(isinstance(t.get(l), str) and t[l].strip() for l in L)
        need(dt.date.fromisoformat(R["release"]) <= today, "release date is in the future"); need(L and regions and fids, "no languages, regions or foods")
        for x in R["regions"] + R["foods"]: need(text(x["name"]), f"{x['id']}: name missing in a language")
        groups = {g["id"] for g in R.get("groups", [])}
        for g in R.get("groups", []): need(text(g["name"]), f"group {g['id']}: name")
        for f in R["foods"]: need(not groups or f.get("group") in groups, f"{f['id']}: unknown group"); need("also" not in f or text(f["also"]), f"{f['id']}: other words")
        for k, s in src.items(): need(all(s.get(a) for a in ("name", "url", "licence")), f"source {k}: name, url or licence missing")
        y, m = map(int, src["prices"]["data_until"].split("-")); need((today - dt.date(y, m, 1)).days <= MAX_AGE + 31, "newest prices are too old")
        found = {p.relative_to(new).as_posix() for p in new.rglob("*") if p.is_file()} - {"release.json"}
        need(found == set(R["files"]), f"files differ from the list: {sorted(found ^ set(R['files']))[:4]}")
        parts = {f"{k}/{f}.json" for f in fids for k in PARTS}; extra = set(R["files"]) & parts
        need(set(R["files"]) - parts - {"flyers.json"} == {f"foods/{f}.json" for f in fids} | {f"regions/{r}.json" for r in regions}, "a food or region has no file")
        for p in found & set(R["files"]):
            b = (new / p).read_bytes(); need(hashlib.sha256(b).hexdigest() == R["files"][p]["sha256"], f"{p}: changed after it was built"); need(len(b) <= MAX_FILE, f"{p}: too big")
        if bad: return bad
        told, count = set(), {}
        for f in R["foods"]:
            i = f["id"]; d = json.loads((new / f"foods/{i}.json").read_text()); need(d["id"] == i and d["name"] == f["name"], f"{i}: id or name differs")
            need(bool(d["price"]) == f["has_price"] == bool(d["pack"]), f"{i}: price, pack and has_price disagree")
            if d["pack"]: need(d["pack"]["unit"] in ("g", "ml", "each") and num(d["pack"]["amount"]) and d["pack"]["amount"] > 0 and text(d["pack"]["label"]) and all(text(d["pack"][k]) for k in ("one", "many") if k in d["pack"]), f"{i}: pack")
            need(set(d["price"]) | set(d["movement"]) | set(d["season"]) <= regions, f"{i}: unknown region")
            for r, p in d["price"].items():
                need(num(p["average"]) and 0 < p["average"] < 200, f"{i}, {r}: impossible price {p['average']}"); need(MONTH.match(p["month"]) and p["source"] in src, f"{i}, {r}: price has no month or source")
                if "past" in p: need(1 <= len(p["past"]) <= 12 and all(MONTH.match(k) and num(v) and 0 < v < 200 for k, v in p["past"].items()) and max(p["past"]) == p["month"] and p["past"][p["month"]] == p["average"] and min(p["past"]) > f"{int(p['month'][:4]) - 1}{p['month'][4:]}", f"{i}, {r}: past averages")
                need(p["per_dollar"] is None or all(v is None or num(v) and v >= 0 for v in p["per_dollar"].values()), f"{i}, {r}: value for $1")
            for r, v in d["movement"].items():
                need(MONTH.match(v["month"]) and MONTH.match(v["since"]) and v["source"] in src, f"{i}, {r}: movement has no month or source")
                need(len(v["index"]) > 12 and all(num(x) and 10 < x < 1000 for x in v["index"]), f"{i}, {r}: chart numbers"); need(v["year_change"] is None or num(v["year_change"]) and abs(v["year_change"]) < 1, f"{i}, {r}: year change")
            n = d["nutrition"]
            if n: need(n["source"] in src and set(n["per_100g"]) == set(NUTRIENTS) and all(v is None or num(v) and 0 <= v <= NUTRIENTS[k] for k, v in n["per_100g"].items()), f"{i}: nutrition")
            for s in d["season"].values(): need(1 <= s["cheapest_month"] <= 12 and 1 <= s["dearest_month"] <= 12 and num(s["swing"]), f"{i}: season")
            if "kinds" in d: need(text(d["kinds"].get("example")) and ("note" not in d["kinds"] or text(d["kinds"]["note"]) and d["kinds"].get("source") in src), f"{i}: kinds without example, text or source")
            if "types" in d or "product_files" in d:
                told |= {f"{k}/{i}.json" for k in d["product_files"]}
                if need(set(d["product_files"]) <= set(PARTS) and "offers" in d["product_files"] and told <= extra, f"{i}: product files missing"): count[i] = products(new, i, d, src, text, need)
            if "shelf" in d:
                sh = d["shelf"]; need(sh.get("source") in src and isinstance(sh.get("prices"), list) and len(sh["prices"]) > 0, f"{i}: shelf source or list")
                for s in sh.get("prices", []):
                    need(DAY.match(str(s.get("day", ""))) and str(s.get("store", "")).strip() and str(s.get("product", "")).strip() and num(s.get("price")) and 0 < s["price"] < 200, f"{i}: shelf price")
                    need("regular" not in s or num(s["regular"]) and 0 < s["regular"] < 200, f"{i}: shelf regular price")
            for a in d["notes"]:
                need(text(a["text"]) and str(a.get("source_url", "")).startswith("https://") and a.get("source_name"), f"{i}: note without text or source")
                need(str(a.get("approved_by") or "").strip() and a.get("approved_by") != a.get("written_by"), f"{i}: note not approved by a person")
                need(set(a["regions"]) <= regions and dt.date.fromisoformat(a["from"]) <= dt.date.fromisoformat(a["until"]), f"{i}: note regions or dates")
        for r in regions:
            d = json.loads((new / f"regions/{r}.json").read_text()); need(d["id"] == r and d["source"] in src and set(d["usually_cheaper"]) == {str(m) for m in range(1, 13)}, f"{r}: months or source")
            for l in d["usually_cheaper"].values():
                for x in l: need(text(x["name"]) and num(x["below"]) and 0 < x["below"] < 1 and x["years_agree"] <= x["years"], f"{r}: seasonal food")
        if "flyers.json" in R["files"]:
            F = json.loads((new / "flyers.json").read_text()); a, b = (dt.date.fromisoformat(F[k]) for k in ("read", "until")); need(F["source"] in src and a <= today and 0 < (b - a).days <= 7, "flyers: source or dates")
            need(F["foods"] and set(F["foods"]) <= fids, "flyers: unknown food")
            for i, x in F["foods"].items():
                need(num(x["typical"]) and num(x["best"]["price"]) and 0 < x["best"]["price"] <= x["typical"] < 200, f"flyers, {i}: price"); need(text(x["label"]) and x["unit"] in ("g", "ml", "each") and num(x["amount"]) and x["amount"] > 0, f"flyers, {i}: amount")
                need(x["best"]["store"] and x["best"]["item"] and 0 < x["cities"] <= x["checked"], f"flyers, {i}: store, item or cities")
        need(told == extra, f"product files no food uses: {sorted(extra - told)[:4]}")
        if old and (pathlib.Path(old) / "release.json").exists():
            old = pathlib.Path(old); O = json.loads((old / "release.json").read_text())
            need(R["release"] >= O["release"], "older than the release online")
            for w, a, b in (("food", {f["id"] for f in O["foods"]}, fids), ("region", {r["id"] for r in O["regions"]}, regions)): need(a <= b, f"{w} disappeared: {sorted(a - b)}")
            for i in fids & {f["id"] for f in O["foods"]}:
                a, b = (json.loads((x / f"foods/{i}.json").read_text()) for x in (old, new)); need(set(a["price"]) <= set(b["price"]), f"{i}: prices disappeared")
                before = sum(len(x["products"]) + len(x.get("by_weight", [])) for k in a.get("product_files", []) for x in [json.loads((old / f"{k}/{i}.json").read_text())]); need(count.get(i, 0) >= KEEP * before, f"{i}: too many products disappeared")
                for r in set(a["price"]) & set(b["price"]):
                    p, q = a["price"][r], b["price"][r]; need(q["month"] >= p["month"], f"{i}, {r}: went back in time"); need(abs(q["average"] / p["average"] - 1) <= JUMP, f"{i}, {r}: jumped from {p['average']} to {q['average']}")
    except (KeyError, TypeError, ValueError, AttributeError) as e: bad.append(f"does not follow the contract: {type(e).__name__} {e}")
    return bad

if __name__ == "__main__":
    bad = check(*sys.argv[1:3]); print("\n".join(["REFUSED:"] + bad) if bad else "release is safe to publish"); sys.exit(bool(bad))
