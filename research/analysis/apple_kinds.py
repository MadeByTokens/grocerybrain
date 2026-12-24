"""Do apple prices differ by variety, bag or loose, and origin? Run from the repository root. Needs polars and data/raw/."""
import re
import polars as pl

V = "gala|honeycrisp|mcintosh|fuji|granny smith|red delicious|golden delicious|ambrosia|cortland|empire|spartan|pink lady|envy|cosmic crisp"
NOT = "organic|juice|sauce|cider|snack|chips|yogurt|drink|baby|pouch|dried|slice|candy|tea|tart|pie|cereal|bar"

def per_kg(s):
    m = re.search(r"\$?([\d.]+)\s*/?\s*(1?\s*kg|100\s*g|1?\s*lb)", s or "", re.I)
    if not m: return None
    v, u = float(m[1]), m[2].lower().replace(" ", "")
    return v if "kg" in u else v * 10 if "100g" in u else v / .45359237

def retail():  # Project Hammer: online shelf prices, one year; median per product, then per variety
    name = pl.col("product_name")
    q = pl.read_parquet("data/raw/hammer/product.parquet").filter(name.str.contains(r"(?i)\bapples?\b") & name.str.contains("(?i)" + V) & ~name.str.contains("(?i)" + NOT))
    r = pl.scan_parquet("data/raw/hammer/raw.parquet").filter(pl.col("product_id").is_in(q["id"].to_list()) & (pl.col("day") >= pl.date(2025, 12, 22))).select("day", "price_per_unit", "product_id").collect()
    bag = pl.concat_str([name, pl.col("units").fill_null("")], separator=" ").str.contains(r"(?i)bag|\d\s*(lb|kg)|\d\.\d")
    r = r.join(q.rename({"id": "product_id"}), on="product_id").with_columns(k=pl.col("price_per_unit").map_elements(per_kg, return_dtype=pl.Float64), v=name.str.to_lowercase().str.extract(f"({V})"), bag=bag).filter(pl.col("k").is_between(.5, 30))
    return r.group_by("v", "bag", "product_id", "vendor").agg(pl.col("k").median()).group_by("v", "bag").agg(pl.col("k").median().round(2), pl.len().alias("products"), pl.col("vendor").n_unique().alias("stores")).sort("bag", "k")

def origin():  # InfoHort wholesale: Canada against US, same week, city and variety
    d = pl.read_csv("data/raw/infohort/weekly-wholesale-55-weeks.csv", infer_schema_length=0, encoding="utf8-lossy", new_columns=["Date", "City", "CityF", "Cmd", "CmdF", "Var", "VarF", "Grade", "GradeF", "Cntry", "Prov", "Lo", "Hi", "Pkg", "PkgF", "Ct", "CtF", "Qty", "Wt", "U", "UF", "Size", "SizeF"])
    n, u, K = (lambda c: pl.col(c).cast(pl.Float64, strict=False)), pl.col("U").str.to_lowercase().str.strip_chars(), ["Date", "City", "Var"]
    a = d.filter(pl.col("Cmd") == "Apples").with_columns(kg=pl.when(n("Qty") > 0).then(n("Qty")).otherwise(1) * n("Wt") * pl.when(u.str.starts_with("lb")).then(.45359237).when(u == "kg").then(1.0)).with_columns(k=(n("Lo") + n("Hi")) / 2 / pl.col("kg")).filter(pl.col("k").is_between(.3, 15))
    w = a.group_by(K + ["Cntry"]).agg(pl.col("k").median())
    return w.filter(pl.col("Cntry") == "CA").join(w.filter(pl.col("Cntry") == "US"), on=K, suffix="_us")["k_us"] / w.filter(pl.col("Cntry") == "CA").join(w.filter(pl.col("Cntry") == "US"), on=K, suffix="_us")["k"]

if __name__ == "__main__":
    with pl.Config(tbl_rows=40): print(retail())
    r = origin(); print("US / Canada wholesale:", len(r), "pairs, median", round(r.median(), 2), "middle half", round(r.quantile(.25), 2), "to", round(r.quantile(.75), 2))
