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
| `foods.csv` | The list of foods: one line each |
| `scripts/build_staples.py` | Statistics Canada and Health Canada files to `data/staples/` (our working files) |
| `scripts/build_release.py` | Working files to the website's format |
| `scripts/check_release.py` | Refuses anything that breaks the contract or looks wrong |
| `scripts/import_hammer.py`, `daily_food_prices.py` | Project Hammer research files; not in the site yet (need polars) |
| `skills/` | Instructions for AI agents, in plain Markdown so any agent can follow them |
| `notes/` | Insights approved by a person, one file per food |
| `tests/` | Damages a good release in 24 ways to prove that each is caught |

A real price change above 40% is refused too, on purpose: a person should look at it first.
