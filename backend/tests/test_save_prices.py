"""Store pages that went wrong in typical ways: a wrong price must never be saved.  Run: python3 backend/tests/test_save_prices.py"""
import copy, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts")); from save_prices import HERE, rows, sort
JOBS = rows(HERE / "watchlist.csv") or rows(HERE / "watchlist.example.csv"); JOB = {"store": "s", "place": "Shop & Main", "food": "butter", "product": "x", "amount": "454", "unit": "g", "size_words": "454 g", "url": "https://x.example/butter"}
PAGE = {"url": JOB["url"], "status": 200, "name": "Butter 454 g", "price": "5.49", "currency": "CAD", "place": "Shop &amp; Main", "wall": False, "shown": "$5.49 454 G ($1.21 per 100g) Out of stock In-stock at Shop &amp; Main Change Store $3.00 Other thing"}
SALE = "$4.49 $5.99 SAVE $1.50 Offer Expires Dec 30 454 G Out of stock In-stock at Shop & Main"
old = lambda price, **k: [{"day": "2026-01-01", "store": "s", "place": "Shop & Main", "url": JOB["url"], "price": price, **k}]
CASES = {  # name: (change to the page, earlier rows, where it must end: good, odd or a word of the reason)
 "ordinary price": ({}, [], "good"), "on sale": ({"price": "4.49", "shown": SALE}, [], "good"), "a small change": ({}, old("5.99"), "good"),
 "loblaws stock wording": ({"shown": "454 g $5.49ea $1.21/ 100g ADD Currently in stock at Shop & Main PRODUCT DESCRIPTION"}, [], "good"),
 "no location": ({"place": ""}, [], "location"), "another location": ({"place": "Shop Far Away"}, [], "wrong location"), "no price": ({"price": None}, [], "no price"), "price is a word": ({"price": "soon"}, [], "no price"),
 "price of another product": ({"price": "3.00"}, [], "disagree"), "other size": ({"name": "Butter 250 g", "shown": "$5.49 250 G In-stock at Shop & Main"}, [], "same product"), "US dollars": ({"currency": "USD"}, [], "Canadian"),
 "not in stock there": ({"shown": "$5.49 454 G Out of stock Out of Stock at Shop & Main Change Store"}, [], "not in stock"), "page is gone": ({"status": 404}, [], "not found"), "blocked": ({"status": 403}, [], "blocked"), "are you a person": ({"wall": True}, [], "blocked"), "not on the list": ({"url": "https://x.example/other"}, [], "not on our list"),
 "ten times too high": ({"price": "54.90", "shown": "$54.90 454 G In-stock at Shop & Main"}, [], "odd"), "doubled since last time": ({}, old("2.60"), "odd"), "twice on one day": ({}, "today", "already"),
}
wrong = 0
for name, (change, before, end) in CASES.items():
    good, odd, no = sort({"s": [{**copy.deepcopy(PAGE), **change}]}, [JOB], old("5.49", day="2026-12-24") if before == "today" else before, "2026-12-24")
    ok = bool(good) if end == "good" else bool(odd) if end == "odd" else bool(no) and end in no[0][1]; wrong += not ok; print("ok  " if ok else "FAIL", name, "->", "saved" if good else "for a person: " + odd[0]["why"] if odd else no[0][1])
r = sort({"s": [{**PAGE, "price": "4.49", "shown": SALE}]}, [JOB], [], "2026-12-24")[0][0]; ok = (r["regular"], r["until"], r["place"]) == (5.99, "Dec 30", "Shop & Main"); wrong += not ok; print("ok  " if ok else "FAIL", "sale details")
foods = {f["id"] for f in rows(ROOT / "backend/foods.csv")}; bad = [j["url"] for j in JOBS if j["food"] not in foods or not j["place"] or not j["size_words"] or float(j["amount"]) <= 0 or j["unit"] not in ("g", "ml", "each")] + (["a page is there twice"] if len({j["url"] for j in JOBS}) != len(JOBS) else [])
wrong += bool(bad); print("ok  " if not bad else "FAIL", "the real list", *bad); print(f"{len(CASES) + 2} cases, {wrong} wrong"); sys.exit(bool(wrong))
