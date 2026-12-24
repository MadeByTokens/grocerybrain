"""The only way a price read from a store's website gets saved. Private: writes to data/raw/store-prices/, which is never published.

python3 backend/scripts/save_prices.py READ.json            check and save (READ.json: what backend/stores/read_pages.js or an agent wrote)
python3 backend/scripts/save_prices.py READ.json --dry      only show what would happen
python3 backend/scripts/save_prices.py --plan [STORE ...]   write the Playwright script that reads the pages of these stores (all, if none is named)
What to read is in backend/stores/watchlist.csv. Unlikely prices go to review.csv, for a person to look at.
"""
import csv, datetime as dt, html, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; HERE = ROOT / "backend/stores"; OUT = ROOT / "data/raw/store-prices"
FIELDS = ["day", "store", "place", "food", "product", "amount", "unit", "price", "regular", "deal", "until", "url"]
JUMP, FAR = .5, 4                                          # a change of 50% since last time, or 4 times the official average: a person looks

def money(x):
    m = re.fullmatch(r"\$?\s*(\d{1,4}(?:\.\d{1,2})?)", str(x or "").strip()); return float(m[1]) if m else None

def record(job, page, day):
    """One row to save, or a reason why not. The size comes from our list, and must be on the page too."""
    if page.get("wall") or page.get("status") in (401, 403, 429): return None, "blocked by the store"
    if page.get("status") != 200: return None, f"page not found ({page.get('status')})"
    price, shown, place = money(page.get("price")), html.unescape(page.get("shown") or ""), html.unescape(page.get("place") or "").strip()
    here = re.split(r"(?i)out of stock|currently in stock|in-stock|product description", shown)[0]      # after that come other products
    if not price: return None, "no price on the page"
    if page.get("currency") not in ("CAD", "", None): return None, f"not in Canadian dollars: {page['currency']}"
    if not place: return None, "the page does not say which location the price is for"
    if place != job["place"]: return None, f"wrong location: {place}, our list says {job['place']}"
    if not re.search(r"(?i)(?:currently )?in[- ]stock at", shown): return None, "not in stock at this location: the price can be old or general"
    seen = [float(x) for x in re.findall(r"\$\s?(\d+\.\d\d)", here)]
    if seen and price != seen[0]: return None, f"two prices disagree: {price} and {seen[0]}"
    if job["size_words"].lower() not in f"{page.get('name', '')} {here}".lower(): return None, f"the page does not say {job['size_words']!r}: is it still the same product?"
    was = re.search(r"\$(\d+\.\d\d)\s+\$(\d+\.\d\d)\s+SAVE", here); deal = re.search(r"(?i)\b(?:buy )?\d+ for \$\d+(?:\.\d\d)?", here); end = re.search(r"Offer Expires (\w{3} \d{1,2})", here)
    return {"day": day, "store": job["store"], "place": place, "food": job["food"], "product": page.get("name") or job["product"], "amount": job["amount"], "unit": job["unit"], "price": price,
            "regular": float(was[2]) if was else "", "deal": deal[0] if deal else "", "until": end[1] if end else "", "url": job["url"]}, None

def usual(food):
    """Official average for one g, ml or item, or None."""
    p = ROOT / f"frontend/data/foods/{food}.json"; d = json.loads(p.read_text()) if p.exists() else {}
    return (d["price"]["canada"]["average"] / d["pack"]["amount"], d["pack"]["unit"]) if d.get("price", {}).get("canada") else (None, None)

def unlikely(r, before):
    each, unit = usual(r["food"]); per = r["price"] / float(r["amount"])
    if each and unit == r["unit"] and not each / FAR < per < each * FAR: return f"{per / each:.1f} times the official average"
    last = [b for b in before if (b["store"], b["place"], b["url"]) == (r["store"], r["place"], r["url"])]
    if last and abs(r["price"] / float(last[-1]["price"]) - 1) > JUMP: return f"was {last[-1]['price']} on {last[-1]['day']}"

def rows(path):
    if not path.exists(): return []
    with open(path, encoding="utf-8", newline="") as f: return list(csv.DictReader(f))

def sort(pages, jobs, before, day):
    good, odd, no = [], [], []; by = {j["url"]: j for j in jobs}; done = {(b["day"], b["place"], b["url"]) for b in before}
    for store, l in pages.items():
        for x in l:
            if "stopped" in x: no.append((store, x["stopped"])); continue
            job = by.get(x.get("url")); r, why = record(job, x, day) if job and job["store"] == store else (None, "not on our list")
            if r and (r["day"], r["place"], r["url"]) in done: r, why = None, "already saved today"
            if not r: no.append((f"{store}, {job['food'] if job else x.get('url')}", why)); continue
            why = unlikely(r, before); (odd if why else good).append({**r, "why": why} if why else r)
    return good, odd, no

def add(path, l, fields):
    new = not path.exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields); new and w.writeheader(); w.writerows(l)

def plan(stores):
    jobs = [j for j in rows(HERE / "watchlist.csv") if not stores or j["store"] in stores]
    if not jobs: raise SystemExit(f"nothing on the list for {stores}")
    want = {}; [want.setdefault(j["store"], []).append(j["url"]) for j in jobs]; js = (HERE / "read_pages.js").read_text(encoding="utf-8"); js = js[js.index("async (page)"):]
    out, run = OUT / f"read-{dt.date.today()}-{'-'.join(want)}.json", ROOT / ".playwright-mcp/read-stores.js"; OUT.mkdir(parents=True, exist_ok=True); run.parent.mkdir(exist_ok=True)
    run.write_text(js.replace("__JOBS__", json.dumps(want)).replace("__FILE__", json.dumps(str(out))), encoding="utf-8")
    print(f"1. Run this file with Playwright: {run.relative_to(ROOT)}   ({len(jobs)} pages, slowly)\n2. python3 backend/scripts/save_prices.py {out.relative_to(ROOT)}\nLocations the pages must show:"); [print(f"   {s}: {p}") for s, p in sorted({(j["store"], j["place"]) for j in jobs})]

def main(args):
    if args[:1] == ["--plan"]: return plan(args[1:])
    files = [a for a in args if a != "--dry"]
    if len(files) != 1: raise SystemExit(__doc__)
    pages = json.loads(pathlib.Path(files[0]).read_text(encoding="utf-8")); good, odd, no = sort(pages, rows(HERE / "watchlist.csv"), rows(OUT / "prices.csv"), dt.date.today().isoformat())
    for r in good: print(f"ok      {r['store']}, {r['food']}: ${r['price']:.2f}" + (f" (regular ${r['regular']:.2f})" if r["regular"] else "") + (f", {r['deal']}" if r["deal"] else ""))
    for r in odd: print(f"REVIEW  {r['store']}, {r['food']}: ${r['price']:.2f}: {r['why']}")
    for what, why in no: print(f"no      {what}: {why}")
    if "--dry" not in args:
        OUT.mkdir(parents=True, exist_ok=True); add(OUT / "prices.csv", good, FIELDS); odd and add(OUT / "review.csv", odd, FIELDS + ["why"])
    print(f"{len(good)} {'would be ' if '--dry' in args else ''}saved, {len(odd)} for a person to check, {len(no)} not saved")
if __name__ == "__main__": main(sys.argv[1:])
