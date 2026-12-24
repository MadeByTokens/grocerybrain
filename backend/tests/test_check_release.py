"""Damage a good release in many ways: each one must be refused.  Run: python3 backend/tests/test_check_release.py"""
import datetime as dt, hashlib, json, pathlib, shutil, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts")); from check_release import check
GOOD = ROOT / "frontend/data"; TODAY = dt.date.fromisoformat(json.loads((GOOD / "release.json").read_text())["release"])
NOTE = {"text": {"en": "x"}, "source_url": "https://example.org", "source_name": "x", "regions": [], "from": "2026-01-01", "until": "2026-02-01", "written_by": "agent", "approved_by": "Person"}
def food(change, fid="butter", rehash=True):
    def run(d):
        f = d / f"foods/{fid}.json"; x = json.loads(f.read_text()); change(x); f.write_text(json.dumps(x))
        if rehash: rel(lambda r: r["files"][f"foods/{fid}.json"].update(sha256=hashlib.sha256(f.read_bytes()).hexdigest()))(d)
    return run
def rel(change):
    def run(d): f = d / "release.json"; r = json.loads(f.read_text()); change(r); f.write_text(json.dumps(r))
    return run
price = lambda **k: food(lambda x: x["price"]["ontario"].update(**k))
CASES = {  # name: (damage, should it pass?)
 "untouched": (lambda d: None, True), "approved note": (food(lambda x: x["notes"].append(NOTE)), True),
 "price 100 times too high": (price(average=566.0), False), "price jumps 60%": (food(lambda x: x["price"]["ontario"].update(average=x["price"]["ontario"]["average"] * 1.6)), False),
 "price is zero": (price(average=0), False), "price is text": (price(average="5.66"), False), "price is NaN": (price(average=float("nan")), False), "price without source": (price(source="?"), False),
 "kinds note without source": (food(lambda x: x["kinds"].pop("source"), "apples"), False), "kinds without example": (food(lambda x: x["kinds"].pop("example"), "apples"), False),
 "price without month": (price(month=""), False), "older month than online": (price(month="2020-01"), False), "province disappeared": (food(lambda x: x["price"].pop("ontario")), False),
 "food disappeared": (rel(lambda r: r["foods"].pop()), False), "file missing": (lambda d: (d / "foods/eggs.json").unlink(), False), "extra file": (lambda d: (d / "photo.jpg").write_text("x"), False),
 "file changed by hand": (food(lambda x: x.update(extra=1), rehash=False), False), "new contract version": (rel(lambda r: r.update(contract=2)), False), "source without licence": (rel(lambda r: r["sources"]["prices"].update(licence="")), False),
 "broken file": (lambda d: (d / "release.json").write_text("{"), False), "note not approved": (food(lambda x: x["notes"].append({**NOTE, "approved_by": None})), False),
 "note approved by its writer": (food(lambda x: x["notes"].append({**NOTE, "approved_by": "agent"})), False), "note without source": (food(lambda x: x["notes"].append({**NOTE, "source_url": ""})), False),
 "missing nutrient key": (food(lambda x: x["nutrition"]["per_100g"].pop("sodium_mg")), False), "name missing": (rel(lambda r: r["foods"][0]["name"].clear()), False), "field missing": (food(lambda x: x.pop("movement")), False)}
wrong = 0
for name, (damage, ok) in CASES.items():
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t) / "data"; shutil.copytree(GOOD, d); damage(d); bad = check(d, GOOD, TODAY); good = (not bad) == ok; wrong += not good
        print("ok  " if good else "FAIL", name, "->", bad[0][:80] if bad else "accepted")
late = check(GOOD, None, TODAY + dt.timedelta(days=400)); wrong += not late; print("ok  " if late else "FAIL", "data over a year old ->", late[:1])
print(f"{len(CASES) + 1} cases, {wrong} wrong"); sys.exit(bool(wrong))
