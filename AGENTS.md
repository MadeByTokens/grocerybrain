# For AI agents

Read [docs/STATUS.md](docs/STATUS.md) first. Two parts, joined only by [contract/](contract/README.md):
[frontend/](frontend/README.md) (static website) and [backend/](backend/README.md) (collects data, runs offline).

Skills, usable by any agent: [update-grocery-data](backend/skills/update-grocery-data/SKILL.md),
[add-insight](backend/skills/add-insight/SKILL.md).

Always: facts with a source and date; "we don't know" when we don't; never publish `data/raw/`; never bypass
`check_release.py`; a person approves every insight; commit, push or publish only when the owner asks.
