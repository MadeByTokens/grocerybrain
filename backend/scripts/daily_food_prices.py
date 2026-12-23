"""One price per food-like product per day from Project Hammer, last 18 months.  Run once after import_hammer.py.
"Food-like" = size in g, kg, ml or l and no household or personal-care word in the name: a rough filter.
Walmart is left out: in this file its sizes are mostly missing and many prices are wrong by large factors."""
import pathlib, polars as pl
D = pathlib.Path(__file__).resolve().parents[2] / "data/raw/hammer"; END = pl.date(2026, 12, 21)
NON = r"(?i)shampoo|deterg|soap|clean|wipes|cat |dog |litter|toothp|lotion|deodor|diaper|candle|bleach|razor|vitamin|tablet|makeup|conditioner|laundry|dish|pads|paper|napkin|bag"
m = pl.col("raw_price").str.extract_groups(r"^(\d)/\$(\d+\.\d\d)$")          # "2/$7.00" becomes 3.50 each
prod = (pl.scan_parquet(D / "product.parquet").filter(pl.col("units").str.contains(r"(?i)\d\s*(g|kg|ml|l)$") & ~pl.col("product_name").str.contains(NON) & (pl.col("vendor") != "Walmart"))
        .select(product_id="id", vendor="vendor", name="product_name", units="units"))
(pl.scan_parquet(D / "raw.parquet").filter(pl.col("day") > END - pl.duration(days=545))
 .with_columns(price=pl.coalesce("price", m.struct.field("2").cast(pl.Float64) / m.struct.field("1").cast(pl.Float64))).filter(pl.col("price") > 0)
 .join(prod, on="product_id").group_by("product_id", "day").agg(pl.col("price", "old").last(), pl.col("vendor", "name", "units").first())
 .with_columns(sale=(pl.col("old") > pl.col("price") * 1.01).fill_null(False)).sort("product_id", "day").collect(engine="streaming").write_parquet(D / "day_food.parquet"))
