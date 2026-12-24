# For AI agents

Read [docs/STATUS.md](docs/STATUS.md) first. Two parts, joined only by [contract/](contract/README.md):
[frontend/](frontend/README.md) (static website) and [backend/](backend/README.md) (collects data, runs offline).

Skills, usable by any agent: [update-grocery-data](backend/skills/update-grocery-data/SKILL.md),
[add-insight](backend/skills/add-insight/SKILL.md),
[collect-store-prices](backend/skills/collect-store-prices/SKILL.md) (private trial).

## Where things are
- **Foods, sections, basic basket:** `backend/foods.csv`, `sections.csv`, `basket.csv`. One line adds a food or a section; no code changes.
  Check with `python3 backend/scripts/catalog.py`. How: [update-grocery-data](backend/skills/update-grocery-data/SKILL.md), "Add a food".
- **Never edit `frontend/data/` by hand.** `python3 backend/update.py --publish` writes it (on this computer only, despite the name).

## Publishing
A push to `main` that changes `frontend/` publishes the site by itself (`.github/workflows/pages.yml`). Nothing else to do, but:
1. Before: run every `run:` test line of that workflow here. See what will go out with `git log origin/main..HEAD`: older local commits go too.
2. After: wait for the run (`gh run watch ID --exit-status`), then look for the change on the live page. A push is not proof.
3. The run failed? Read `gh run view ID --log-failed` first. **"No artifacts named github-pages were found"** is a delay at GitHub, not our mistake
   (seen on 2026-12-24): the workflow tries once more by itself. If that fails too, start a new run: `gh workflow run pages.yml --ref main`.

Always: facts with a source and date; "we don't know" when we don't; never publish `data/raw/`; never bypass
`check_release.py`; a person approves every insight; commit, push or publish only when the owner asks.
