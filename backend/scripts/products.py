"""Which store products belong to which food and type. Rules: backend/types.json. Needs polars and data/raw/hammer/."""
import datetime as dt, json, pathlib, re
import polars as pl
ROOT = pathlib.Path(__file__).resolve().parents[2]; RAW = ROOT / "data/raw"; DAYS = 90     # prices from the last 90 days of the file
RULES = json.loads((ROOT / "backend/types.json").read_text())
code = lambda x: re.sub(r"\D", "", str(x or "")).lstrip("0")                                # the same barcode, however a source pads it

def type_of(name, rule):
    """The type whose words are in the name; types marked "first" win (gluten-free white bread is gluten free)."""
    name = name.lower()
    if not re.search(rule["match"], name) or re.search(rule["not"], name): return None
    return next((t["id"] for t in sorted(rule["types"], key=lambda t: not t.get("first")) if re.search(t["match"], name)), None)

def hammer():
    """Each product with a price in the last DAYS days: its middle price in that time (so one sale day does not decide)."""
    p = pl.read_parquet(RAW / "hammer/product.parquet", columns=["id", "vendor", "product_name", "units", "brand", "upc"]).filter(pl.col("product_name").is_not_null())
    words = "(?i)" + "|".join(f"(?:{r['match']})" for r in RULES.values()); p = p.filter(pl.col("product_name").str.contains(words))
    raw = pl.scan_parquet(RAW / "hammer/raw.parquet"); last = raw.select(pl.col("day").max()).collect().item(); first = last - dt.timedelta(days=DAYS)
    r = raw.filter((pl.col("day") > first) & pl.col("price").is_not_null() & (pl.col("price") > 0)).filter(pl.col("product_id").is_in(p["id"].to_list()))
    r = r.group_by("product_id").agg(pl.col("price").median(), pl.col("price").sort_by("day").last().alias("last"), pl.col("price_per_unit").sort_by("day").last(), pl.col("day").max()).collect()
    return first, last, p.join(r, left_on="id", right_on="product_id").to_dicts()
