"""Damage a good release in many ways: each one must be refused.  Run: python3 backend/tests/test_check_release.py"""
import datetime as dt, hashlib, json, pathlib, shutil, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts")); from check_release import check
GOOD = ROOT / "frontend/data"; TODAY = dt.date.fromisoformat(json.loads((GOOD / "release.json").read_text())["release"])
NOTE = {"text": {"en": "x"}, "source_url": "https://example.org", "source_name": "x", "regions": [], "from": "2026-01-01", "until": "2026-02-01", "written_by": "agent", "approved_by": "Person"}
def food(change, fid="butter", rehash=True, part="foods"):
    def run(d):
        f = d / f"{part}/{fid}.json"; x = json.loads(f.read_text()); change(x); f.write_text(json.dumps(x))
        if rehash: rel(lambda r: r["files"][f"{part}/{fid}.json"].update(sha256=hashlib.sha256(f.read_bytes()).hexdigest()))(d)
    return run
def rel(change):
    def run(d): f = d / "release.json"; r = json.loads(f.read_text()); change(r); f.write_text(json.dumps(r))
    return run
price = lambda **k: food(lambda x: x["price"]["ontario"].update(**k))
part = lambda name, change: food(change, "bread", part=name)      # damage one product file of bread
first = lambda name, **k: part(name, lambda x: x["products"][0].update(**k))
def orphan(d): x = d / "seen/butter.json"; x.write_text("{}"); rel(lambda r: r["files"].update({"seen/butter.json": {"sha256": hashlib.sha256(b"{}").hexdigest()}}))(d)
def flyer(change):
    def run(d): f = d / "flyers.json"; x = json.loads(f.read_text()); change(x); f.write_text(json.dumps(x)); rel(lambda r: r["files"]["flyers.json"].update(sha256=hashlib.sha256(f.read_bytes()).hexdigest()))(d)
    return run
def no_flyers(d): (d / "flyers.json").unlink(); rel(lambda r: r["files"].pop("flyers.json"))(d)
CASES = {  # name: (damage, should it pass?)
 "untouched": (lambda d: None, True), "approved note": (food(lambda x: x["notes"].append(NOTE)), True),
 "price 100 times too high": (price(average=566.0), False), "price jumps 60%": (food(lambda x: x["price"]["ontario"].update(average=x["price"]["ontario"]["average"] * 1.6)), False),
 "price is zero": (price(average=0), False), "price is text": (price(average="5.66"), False), "price is NaN": (price(average=float("nan")), False), "price without source": (price(source="?"), False),
 "kinds note without source": (food(lambda x: x["kinds"].pop("source"), "apples"), False), "kinds without example": (food(lambda x: x["kinds"].pop("example"), "apples"), False),
 "past average is zero": (food(lambda x: x["price"]["ontario"]["past"].update({min(x["price"]["ontario"]["past"]): 0})), False), "past average from too long ago": (food(lambda x: x["price"]["ontario"]["past"].update({"2020-01": 5.0})), False),
 "past averages disagree with the newest": (food(lambda x: x["price"]["ontario"]["past"].update({x["price"]["ontario"]["month"]: 1.0})), False), "no past averages": (food(lambda x: x["price"]["ontario"].pop("past")), True),
 "no flyers": (no_flyers, True), "flyer price is zero": (flyer(lambda x: x["foods"]["butter"]["best"].update(price=0)), False), "flyer without a store": (flyer(lambda x: x["foods"]["butter"]["best"].update(store="")), False),
 "flyer shown for a month": (flyer(lambda x: x.update(until="2030-01-01")), False), "flyer for an unknown food": (flyer(lambda x: x["foods"].update(car=x["foods"]["butter"])), False), "flyer without a source": (flyer(lambda x: x.update(source="?")), False),
 "price without month": (price(month=""), False), "older month than online": (price(month="2020-01"), False), "province disappeared": (food(lambda x: x["price"].pop("ontario")), False),
 "food disappeared": (rel(lambda r: r["foods"].pop()), False), "file missing": (lambda d: (d / "foods/eggs.json").unlink(), False), "extra file": (lambda d: (d / "photo.jpg").write_text("x"), False),
 "file changed by hand": (food(lambda x: x.update(extra=1), rehash=False), False), "new contract version": (rel(lambda r: r.update(contract=2)), False), "source without licence": (rel(lambda r: r["sources"]["prices"].update(licence="")), False),
 "broken file": (lambda d: (d / "release.json").write_text("{"), False), "note not approved": (food(lambda x: x["notes"].append({**NOTE, "approved_by": None})), False),
 "note approved by its writer": (food(lambda x: x["notes"].append({**NOTE, "approved_by": "agent"})), False), "note without source": (food(lambda x: x["notes"].append({**NOTE, "source_url": ""})), False),
 "missing nutrient key": (food(lambda x: x["nutrition"]["per_100g"].pop("sodium_mg")), False), "name missing": (rel(lambda r: r["foods"][0]["name"].clear()), False), "product of unknown type": (first("offers", type="?"), False), "product price is zero": (first("offers", stores=[{"name": "x", "price": 0}]), False), "product without size": (first("offers", amount=None), False), "product without stores": (first("offers", stores=[]), False),
 "same barcode twice": (part("labels", lambda x: x["products"].append(x["products"][0])), False), "barcode is a word": (first("labels", code="abc"), False), "sugar over 100 g": (part("labels", lambda x: x["products"][0]["per_100g"].update(sugars_g=101)), False),
 "label source unknown": (part("labels", lambda x: x.update(source="?")), False), "shelf price without day": (part("seen", lambda x: x["products"][0]["prices"][0].update(day="")), False), "shelf price links elsewhere": (part("seen", lambda x: x["products"][0]["prices"][0].update(link="https://example.org")), False),
 "most products disappeared": (part("offers", lambda x: x["products"].clear()), False), "product file no food uses": (orphan, False), "food forgets its product files": (food(lambda x: [x.pop("types"), x.pop("product_files")], "bread"), False), "apple type price is zero": (food(lambda x: x["by_weight"][0].update(per_kg=0), "apples", part="offers"), False),
 "shelf photo price is zero": (food(lambda x: x["shelf"]["prices"][0].update(price=0), "butter"), False), "shelf photo without day": (food(lambda x: x["shelf"]["prices"][0].update(day=""), "butter"), False),
 "field missing": (food(lambda x: x.pop("movement")), False)}
wrong = 0
for name, (damage, ok) in CASES.items():
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t) / "data"; shutil.copytree(GOOD, d); damage(d); bad = check(d, GOOD, TODAY); good = (not bad) == ok; wrong += not good
        print("ok  " if good else "FAIL", name, "->", bad[0][:80] if bad else "accepted")
late = check(GOOD, None, TODAY + dt.timedelta(days=400)); wrong += not late; print("ok  " if late else "FAIL", "data over a year old ->", late[:1])
print(f"{len(CASES) + 1} cases, {wrong} wrong"); sys.exit(bool(wrong))
