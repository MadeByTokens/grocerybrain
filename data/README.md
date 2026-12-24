# Data

| Folder | In git? | What |
|---|---|---|
| `staples/` | Yes | Finished files for 50 foods, made by `backend/scripts/build_staples.py` |
| `raw/` | **No: private, never published** (owner's decision) | Everything downloaded for research and tests |
| `MANIFEST.csv` | Yes | Every raw file with its size, date and SHA-256 |

**`raw/` exists only on the maintainer's computer: back it up.** Sources change and old versions may disappear.
After adding files run `python3 -I tools/make_manifest.py`; to check nothing changed, add `--check`.

## Raw files
| File | Source | Terms | Get it again |
|---|---|---|---|
| `18100245-eng.zip` | Statistics Canada average prices, to October 2026 | StatCan Open Licence | URL in [DATA_SOURCES.md](../docs/DATA_SOURCES.md) |
| `18100004-eng.zip` | Statistics Canada CPI, to November 2026 | StatCan Open Licence | Same |
| `hammer/hammer-5-csv.zip` | Project Hammer, 2024-02-28 to 2026-12-21 | Free use, credit asked; not a formal licence | Same |
| `hammer/*.parquet` | Made from the zip | Same | `import_hammer.py`, `daily_food_prices.py` |
| `infohort/*.csv` | Weekly wholesale produce prices, 2025-12-05 to 2026-12-11 | Open Government Licence | URL in DATA_SOURCES.md |
| `lowtein/*.csv` | Lowtein, 2026-12-23 | CC BY 4.0 | Same |
| `openfoodfacts/ca-top100.json` | 100 most-scanned Canadian products | ODbL | Search API |
| `openprices/cad-prices.json` | All 979 prices in Canadian dollars, contributor names removed | ODbL | API |
| `cnf/*` | Canadian Nutrient File: food list and nutrients used (API), and the full **2015** edition; a 2026 one exists | Open Government Licence | API |
| `research-agents/*` | Files the research agents worked from, and early test scripts, unedited | Mixed: **do not publish** | Not needed |

Not kept: web pages read only through search or a page reader. Their links are in `research/raw/`.

## Scripts, in order
Needs Python 3.11+; `polars` for the Hammer scripts. Run from the repository root.

| Script | Does | Time here |
|---|---|---|
| `backend/scripts/build_staples.py` | Prices, index, seasons and nutrition for 50 foods | 5 s |
| `backend/scripts/import_hammer.py` | 84 million price rows to Parquet | 25 s |
| `backend/scripts/daily_food_prices.py` | One price per food per day, last 18 months | 25 s |
| `research/analysis/hammer_profile.py` | Coverage and gaps by store | 7 s |
| `research/analysis/usual_price.py` | Real usual price, sale frequency | 15 s |
| `research/analysis/seasonality.py`, `seasonality_by_province.py` | Seasons | seconds |
| `research/analysis/recipe_facts.py` | Nutrition and cost of a recipe | seconds |
| `research/analysis/additives_sample.py` | Additives and sizes in the stored sample | instant |
| `research/analysis/packaged_coverage.py` | 90 store products looked up in Open Food Facts | 7 min (their limit) |
| `research/analysis/packaged_summary.py` | Summary of those 90 lookups (`packaged_coverage.csv`) | instant |
| `tools/make_manifest.py`, `tools/check_links.py` | Housekeeping | seconds |

Saved outputs: `research/analysis/results/`. Problems, solutions and caveats:
[NOTEBOOK.md](../research/analysis/NOTEBOOK.md).
