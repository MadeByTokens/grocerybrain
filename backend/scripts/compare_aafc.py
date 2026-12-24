"""Research only: compare Agriculture Canada's store prices (report 031N, from Nielsen) with Statistics Canada's averages.

Run: python3 -I backend/scripts/compare_aafc.py     (needs data/raw/other-prices/aafc-031N-YEAR-*.xlsx, downloaded by a person)
Do not publish these prices: see "Terms" in docs/DATA_SOURCES.md.
"""
import collections as C, csv, datetime as dt, html, io, pathlib, re, statistics as st, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; RAW = ROOT / "data/raw"
PAIRS = {"Fresh whole chicken": "Whole chicken, per kilogram", "Chicken boneless breast, skinless": "Chicken breasts, per kilogram", "Chicken thigh, boneless, skinless": "Chicken thigh, per kilogram",
         "Chicken thigh, other": "Chicken thigh, per kilogram", "Chicken drumstick": "Chicken drumsticks, per kilogram", "Pork Ribs": "Pork rib cuts, per kilogram", "Pork Chops": "Pork loin cuts, per kilogram",
         "Large Regular White Eggs": "Eggs, 1 dozen"}
PLACES = ("British Columbia", "Alberta", "Saskatchewan", "Manitoba", "Ontario", "Quebec", "Newfoundland and Labrador", "Canada")

def cells(path):
    """Rows of the first sheet as {column letter: text}. No packages needed."""
    z = zipfile.ZipFile(path); text = lambda s: html.unescape(re.sub("<[^>]+>", "", s)).replace("\xa0", " ").strip()
    shared = [text(s) for s in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
    sheet = next(n for n in z.namelist() if re.fullmatch(r"xl/worksheets/sheet1\.xml", n, re.I))         # they write "Sheet1.xml"
    for row in re.findall(r"<row .*?</row>", z.read(sheet).decode(), re.S):
        d = {}
        for a, b in re.findall(r"<c ([^>]*?)(?:/>|>(.*?)</c>)", row, re.S):
            if v := re.search(r"<v>(.*?)</v>", b or "", re.S): d[re.search(r'r="([A-Z]+)', a)[1]] = shared[int(v[1])] if 't="s"' in a else v[1]
        if d: yield d

def report():
    """{food: {place: {end of the 4 weeks: price}}}"""
    out, food, head, before = C.defaultdict(lambda: C.defaultdict(dict)), None, {}, None
    for p in sorted((RAW / "other-prices").glob("aafc-031N-*.xlsx")):
        for d in cells(p):
            a = d.get("A", "")
            if a == "Average Price": food, head = before, {k: re.sub(r" \(\d\)$", "", v) for k, v in d.items() if k != "A"}
            elif m := re.fullmatch(r".+ to (\w{3} \d\d/\d\d)", a):
                for k, v in d.items():
                    if k in head and re.fullmatch(r"[\d.]+", v): out[food][head[k]][dt.datetime.strptime(m[1], "%b %d/%y").date()] = float(v)
            before = a
    return out

def main():
    A, S, z = report(), C.defaultdict(dict), zipfile.ZipFile(RAW / "18100245-eng.zip")
    with z.open(next(n for n in z.namelist() if "Meta" not in n)) as f:
        for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig")):
            if r["VALUE"] and r["REF_DATE"] >= "2025-12": S[r["Products"].strip(), r["GEO"]][r["REF_DATE"]] = float(r["VALUE"])
    print("newest price, Canada and Ontario:")
    for food, g in A.items():
        last = max(max(x) for x in g.values()); print(f"  {food}: {last}, Canada {g['Canada'].get(last)}, Ontario {g['Ontario'].get(last)}, places with a price: {sum(last in x for x in g.values())} of 9")
    print("\nAgriculture Canada against Statistics Canada, same place, 4 weeks ending in that month:")
    for food, product in PAIRS.items():
        diff = C.defaultdict(list)
        for place in PLACES:
            for end, v in A[food][place].items():
                if (s := S[product, place].get(end.strftime("%Y-%m"))) and end.day >= 14: diff[place].append(v / s - 1)
        every = [x for p, l in diff.items() if p != "Canada" for x in l]
        if every: print(f"  {food} / {product}: middle {st.median(every):+.0%}, Canada {st.median(diff['Canada']):+.0%}, usual gap {st.median(map(abs, every)):.0%}, largest {max(map(abs, every)):.0%} ({len(every)} pairs)")
if __name__ == "__main__": main()
