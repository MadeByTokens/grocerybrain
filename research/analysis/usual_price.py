"""Can Project Hammer show a real usual price and how often something is 'on sale'?  Needs backend/scripts/daily_food_prices.py.
'On sale' = the store shows an old price above the current one. Exploratory: online prices, about one location per chain."""
import pathlib, polars as pl
D = pathlib.Path(__file__).resolve().parents[2] / "data/raw/hammer"; END = pl.date(2026, 12, 21); pct = lambda x: f"{x:.0%}"
day = pl.read_parquet(D / "day_food.parquet"); yr = day.filter(pl.col("day") > END - pl.duration(days=365))
s = yr.group_by("product_id").agg(n=pl.len(), share=pl.col("sale").mean(), usual=pl.col("price").median(), hi=pl.col("price").max()).filter(pl.col("n") >= 250)
print("products seen 250+ days:", len(s), "| on sale: ever", pct((s["share"] > 0).mean()), ">25% of days", pct((s["share"] > .25).mean()), ">50%", pct((s["share"] > .5).mean()))
e = (day.with_columns(prev=pl.col("sale").shift().over("product_id"), gap=(pl.col("day") - pl.col("day").shift().over("product_id")).dt.total_days())
     .filter(pl.col("sale") & (pl.col("prev") == False) & (pl.col("gap") <= 3) & (pl.col("day") > END - pl.duration(days=365))).select("product_id", start="day", was="old", now="price"))
for w in (90, 180):
    b = (e.join(day.select("product_id", "day", p="price"), on="product_id").filter((pl.col("day") < pl.col("start")) & (pl.col("day") >= pl.col("start") - pl.duration(days=w)))
         .group_by("product_id", "start").agg(pl.col("was", "now").first(), n=pl.len(), a=(pl.col("p") >= pl.col("was") * .99).mean(), med=pl.col("p").median()).filter(pl.col("n") >= w / 2))
    print(f"{w} days before {len(b)} sale starts: old price charged on 70%+ of days {pct((b['a'] >= .7).mean())}, 50%+ {pct((b['a'] >= .5).mean())}, under 25% {pct((b['a'] < .25).mean())}, never {(b['a'] == 0).mean():.1%}; sale price no better than usual {pct((b['now'] >= b['med'] * .99).mean())}")
# one worked example: Metro instant coffee 200 g, second half of 2026
c = yr.filter((pl.col("vendor") == "Metro") & (pl.col("name") == "Instant Coffee") & (pl.col("units") == "200g") & (pl.col("day") >= pl.date(2026, 7, 2)))
print("coffee since 2 July 2026: days", len(c), "| on sale", int(c["sale"].sum()), "| at $12.99", int((c["price"] == 12.99).sum()), "| median", c["price"].median())
