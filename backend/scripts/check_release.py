"""Refuse a release that breaks the contract or looks wrong. No packages needed.

Run: python3 backend/scripts/check_release.py NEW_FOLDER [OLD_FOLDER]     exit code 0 = safe to publish
"""
import datetime as dt, hashlib, json, math, pathlib, re, sys
JUMP, MAX_FILE, MAX_AGE = .40, 200_000, 150     # price change against the old release; bytes; days since the newest price
MONTH, NUTRIENTS = re.compile(r"^20\d\d-(0[1-9]|1[0-2])$"), {"energy_kcal": 900, "protein_g": 100, "fibre_g": 100, "sugars_g": 100, "saturated_fat_g": 100, "sodium_mg": 40000}
num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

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
        for f in R["foods"]: need(not groups or f.get("group") in groups, f"{f['id']}: unknown group")
        for k, s in src.items(): need(all(s.get(a) for a in ("name", "url", "licence")), f"source {k}: name, url or licence missing")
        y, m = map(int, src["prices"]["data_until"].split("-")); need((today - dt.date(y, m, 1)).days <= MAX_AGE + 31, "newest prices are too old")
        found = {p.relative_to(new).as_posix() for p in new.rglob("*") if p.is_file()} - {"release.json"}
        need(found == set(R["files"]), f"files differ from the list: {sorted(found ^ set(R['files']))[:4]}")
        need(set(R["files"]) == {f"foods/{f}.json" for f in fids} | {f"regions/{r}.json" for r in regions}, "a food or region has no file")
        for p in found & set(R["files"]):
            b = (new / p).read_bytes(); need(hashlib.sha256(b).hexdigest() == R["files"][p]["sha256"], f"{p}: changed after it was built"); need(len(b) <= MAX_FILE, f"{p}: too big")
        if bad: return bad
        for f in R["foods"]:
            i = f["id"]; d = json.loads((new / f"foods/{i}.json").read_text()); need(d["id"] == i and d["name"] == f["name"], f"{i}: id or name differs")
            need(bool(d["price"]) == f["has_price"] == bool(d["pack"]), f"{i}: price, pack and has_price disagree")
            if d["pack"]: need(d["pack"]["unit"] in ("g", "ml", "each") and num(d["pack"]["amount"]) and d["pack"]["amount"] > 0 and text(d["pack"]["label"]) and all(text(d["pack"][k]) for k in ("one", "many") if k in d["pack"]), f"{i}: pack")
            need(set(d["price"]) | set(d["movement"]) | set(d["season"]) <= regions, f"{i}: unknown region")
            for r, p in d["price"].items():
                need(num(p["average"]) and 0 < p["average"] < 200, f"{i}, {r}: impossible price {p['average']}"); need(MONTH.match(p["month"]) and p["source"] in src, f"{i}, {r}: price has no month or source")
                need(p["per_dollar"] is None or all(v is None or num(v) and v >= 0 for v in p["per_dollar"].values()), f"{i}, {r}: value for $1")
            for r, v in d["movement"].items():
                need(MONTH.match(v["month"]) and MONTH.match(v["since"]) and v["source"] in src, f"{i}, {r}: movement has no month or source")
                need(len(v["index"]) > 12 and all(num(x) and 10 < x < 1000 for x in v["index"]), f"{i}, {r}: chart numbers"); need(v["year_change"] is None or num(v["year_change"]) and abs(v["year_change"]) < 1, f"{i}, {r}: year change")
            n = d["nutrition"]
            if n: need(n["source"] in src and set(n["per_100g"]) == set(NUTRIENTS) and all(v is None or num(v) and 0 <= v <= NUTRIENTS[k] for k, v in n["per_100g"].items()), f"{i}: nutrition")
            for s in d["season"].values(): need(1 <= s["cheapest_month"] <= 12 and 1 <= s["dearest_month"] <= 12 and num(s["swing"]), f"{i}: season")
            if "kinds" in d: need(text(d["kinds"].get("example")) and ("note" not in d["kinds"] or text(d["kinds"]["note"]) and d["kinds"].get("source") in src), f"{i}: kinds without example, text or source")
            for a in d["notes"]:
                need(text(a["text"]) and str(a.get("source_url", "")).startswith("https://") and a.get("source_name"), f"{i}: note without text or source")
                need(str(a.get("approved_by") or "").strip() and a.get("approved_by") != a.get("written_by"), f"{i}: note not approved by a person")
                need(set(a["regions"]) <= regions and dt.date.fromisoformat(a["from"]) <= dt.date.fromisoformat(a["until"]), f"{i}: note regions or dates")
        for r in regions:
            d = json.loads((new / f"regions/{r}.json").read_text()); need(d["id"] == r and d["source"] in src and set(d["usually_cheaper"]) == {str(m) for m in range(1, 13)}, f"{r}: months or source")
            for l in d["usually_cheaper"].values():
                for x in l: need(text(x["name"]) and num(x["below"]) and 0 < x["below"] < 1 and x["years_agree"] <= x["years"], f"{r}: seasonal food")
        if old and (pathlib.Path(old) / "release.json").exists():
            old = pathlib.Path(old); O = json.loads((old / "release.json").read_text())
            need(R["release"] >= O["release"], "older than the release online")
            for w, a, b in (("food", {f["id"] for f in O["foods"]}, fids), ("region", {r["id"] for r in O["regions"]}, regions)): need(a <= b, f"{w} disappeared: {sorted(a - b)}")
            for i in fids & {f["id"] for f in O["foods"]}:
                a, b = (json.loads((x / f"foods/{i}.json").read_text()) for x in (old, new)); need(set(a["price"]) <= set(b["price"]), f"{i}: prices disappeared")
                for r in set(a["price"]) & set(b["price"]):
                    p, q = a["price"][r], b["price"][r]; need(q["month"] >= p["month"], f"{i}, {r}: went back in time"); need(abs(q["average"] / p["average"] - 1) <= JUMP, f"{i}, {r}: jumped from {p['average']} to {q['average']}")
    except (KeyError, TypeError, ValueError, AttributeError) as e: bad.append(f"does not follow the contract: {type(e).__name__} {e}")
    return bad

if __name__ == "__main__":
    bad = check(*sys.argv[1:3]); print("\n".join(["REFUSED:"] + bad) if bad else "release is safe to publish"); sys.exit(bool(bad))
