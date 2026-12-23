"""Convert the Project Hammer CSV archive to Parquet.  Run: python3 backend/scripts/import_hammer.py
In:  data/raw/hammer/hammer-5-csv.zip (https://www.projecthammer.org/get-the-data.html).  Credit: Project Hammer, Jacob Filipp."""
import pathlib, zipfile, polars as pl
D = pathlib.Path(__file__).resolve().parents[2] / "data/raw/hammer"
with zipfile.ZipFile(D / "hammer-5-csv.zip") as z: z.extractall(D)
prod = pl.read_csv(D / "hammer-4-product.csv", infer_schema=False).drop("concatted")
prod.write_parquet(D / "product.parquet")
(pl.scan_csv(D / "hammer-4-raw.csv", infer_schema=False, ignore_errors=True)
   .with_columns(day=pl.col("nowtime").str.slice(0, 10).str.replace_all("-", "").str.to_date("%Y%m%d", strict=False),
                 price=pl.col("current_price").str.strip_chars(" $").cast(pl.Float64, strict=False),
                 old=pl.col("old_price").str.strip_chars(" $").cast(pl.Float64, strict=False))
   .select("day", "price", "old", "price_per_unit", "other", "product_id", raw_price="current_price", raw_day="nowtime")
   .sink_parquet(D / "raw.parquet"))
for f in ("hammer-4-product.csv", "hammer-4-raw.csv"): (D / f).unlink()   # both can be re-extracted from the zip
r = pl.scan_parquet(D / "raw.parquet")
print(r.select(pl.len(), pl.col("day").min().alias("first"), pl.col("day").max().alias("last"), pl.col("day").null_count().alias("bad_day"),
      pl.col("price").null_count().alias("bad_price"), pl.col("product_id").n_unique().alias("products")).collect(engine="streaming"))
