"""Make typical mistakes in the food list: each one must be caught, with a message.  Run: python3 backend/tests/test_catalog.py"""
import copy, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "backend/scripts")); from catalog import load, problems, rows
load()                                                      # the real list must be right
TYPES, KINDS = (json.loads((ROOT / "backend" / n).read_text(encoding="utf-8")) for n in ("types.json", "kinds.json"))
def food(i, **k): return lambda f, s, b: next(x for x in f if x["id"] == i).update(k)
CASES = {  # name: (mistake, words in the message; None = must be accepted)
 "untouched": (lambda f, s, b: None, None),
 "new section with a food": (lambda f, s, b: (s.append({"id": "deli", "name": "Deli", "picture": "🥪"}), food("hummus", section="deli")(f, s, b)), None),
 "food twice": (lambda f, s, b: f.append(dict(f[0])), "there twice"), "two foods with one name": (food("oats", name="Milk"), "two foods are called"),
 "unknown section": (food("milk", section="diary"), "unknown section"), "section without foods": (lambda f, s, b: s.append({"id": "deli", "name": "Deli", "picture": "🥪"}), "has no foods"),
 "no picture": (food("milk", picture=""), "picture missing"), "capital in the id": (food("milk", id="Milk"), "small letters"),
 "price without a pack": (food("milk", pack=""), "needs pack"), "amount is text": (food("milk", amount="4 l"), "needs pack"), "unknown unit": (food("milk", unit="litres"), "needs pack"),
 "no price and no rules": (food("milk", statcan_price=""), "types.json"), "each without words": (food("eggs", many=""), "one and many"),
 "one flyer price for two foods": (food("milk", flyer="butter"), "used by two foods"),
 "grams is text": (food("milk", grams="4 kg"), "grams must be"), "basket food removed": (lambda f, s, b: f.remove(next(x for x in f if x["id"] == "tofu")), "basket.csv, Tofu"),
 "basket gap without a reason": (lambda f, s, b: b[0].update(food="", remark=""), "say why"),
}
wrong, lists = 0, [rows(n) for n in ("foods.csv", "sections.csv", "basket.csv")]
for name, (mistake, words) in CASES.items():
    l = copy.deepcopy(lists); mistake(*l); bad = problems(*l, TYPES, KINDS); good = not bad if words is None else any(words in x for x in bad); wrong += not good
    print("ok  " if good else "FAIL", name, "->", bad[0][:90] if bad else "accepted")
print(f"{len(CASES)} cases, {wrong} wrong"); sys.exit(bool(wrong))
