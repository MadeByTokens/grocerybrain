# Research agents

One JSON file per agent, in the format Claude Code accepts for `--agents` (name → description, model, tools, prompt).
The first run was on 2026-12-23, inside one Claude Code session: each sub-agent was told to read its file and
follow the `prompt`, on the `model` named there. The `tools` list documents what the agent needs; it was not
enforced in that run.

To re-run one, ask in a Claude Code session: "Run the agent in research/agents/02-open-source.json as a sub-agent".
Reports land in `research/raw/`, and the previous ones stay in git history.
