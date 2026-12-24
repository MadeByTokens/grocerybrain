# Backend: collect, calculate, check, publish

Runs on a volunteer's computer, not on a server. It writes `frontend/data/` in the format of [`contract/`](../contract/README.md).

```
python3 backend/update.py              dry run: download, calculate, check
python3 backend/update.py --publish    also replace frontend/data/
```
Needs Python 3.11 or later and `curl`. No other packages.

| Part | What it does |
|---|---|
| `update.py` | Runs everything in order. If any check fails, the site keeps its current data |
| `foods.csv` | The list of foods: one line each, in the order to show |
| `sections.csv` | The sections of the website, like the aisles of a supermarket, in the order to show |
| `basket.csv` | Health Canada's National Nutritious Food Basket (2019, 61 foods): which of our foods covers each one, or why none does |
| `scripts/catalog.py` | Reads and checks those three lists, and finds exact names and codes for a new food |
| `scripts/build_staples.py` | Statistics Canada and Health Canada files to `data/staples/` (our working files) |
| `scripts/build_flyers.py` | Lowtein's flyer prices of the week; run it alone to see them. `update.py` downloads them |
| `scripts/build_release.py` | Working files to the website's format |
| `scripts/check_release.py` | Refuses anything that breaks the contract or looks wrong |
| `types.json` | Types and brands: for each food, the words that put a product in it and in each type |
| `scripts/import_hammer.py` | Unpacks Project Hammer's store prices (needs polars) |
| `scripts/fetch_products.py` | Asks Open Food Facts for the labels of those products, and Open Prices for Canadian shelf prices (needs polars) |
| `scripts/build_products.py`, `products.py` | Sorts products into types and writes `data/products/`, one file per source (needs polars) |
| `scripts/daily_food_prices.py`, `compare_aafc.py` | Research only |
| `skills/` | Instructions for AI agents, in plain Markdown so any agent can follow them |
| `notes/` | Insights approved by a person, one file per food |
| `tests/` | Damages a good release in about 40 ways to prove that each is caught |

A real price change above 40% is refused too, on purpose: a person should look at it first.
