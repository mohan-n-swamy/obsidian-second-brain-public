# Obsidian Second Brain — Two-Vault AI Knowledge System

[![Start](https://github.com/mohan-n-swamy/obsidian-second-brain-public/actions/workflows/start.yml/badge.svg)](https://github.com/mohan-n-swamy/obsidian-second-brain-public/actions/workflows/start.yml)

A local-first Two-Vault Obsidian starter system built for human clarity and AI agent interoperability — pairing an Active Engineering Hub (`projects.yaml`) with an Evergreen Knowledge Garden (PARA + `-1.atlas` MOCs + `.base` views), golden-ratio CSS typography snippets, a report-only vault linter, and a collision-proof `bot-inbox` outbox.

![Obsidian Second Brain — Two-Vault AI Knowledge System Overview](docs/screens/overview.png)

![Workflow & Execution Surface](docs/screens/workflow.png)

## Why This Exists

Single-vault PKM setups collapse once AI coding agents and background bots join the workflow: daily code logs drown evergreen notes, agents grep blindly across thousands of files, folder renames silently break Dataview dashboards, and unattended bots cause sync conflicts. Splitting active engineering from evergreen memory — backed by deterministic YAML registries, a 4-rung discovery cascade, and an append-only bot outbox — keeps both vaults fast, clean, and conflict-free.

## Key Capabilities

- Ready-to-open dual Obsidian vaults (`vaults/engineering-hub/` and `vaults/knowledge-garden/`) with sample notes, `VAULT-RULES.md`, and `SEARCH.md`.
- Golden-ratio warm dark-mode CSS snippets (`golden-ratio-theme.css`, `typed-pages.css`, `footnotes-subtle.css`) ready to toggle in Obsidian Appearance settings.
- Native Obsidian `.base` view (`-1.atlas/active-projects.base`) alongside Dataview MOC indices.
- Report-only `bin/vault-linter.py` checking dead Dataview queries, folder depth ceilings, unbalanced markers, and PII phone/WhatsApp leaks.
- Collision-free `bin/bot-outbox-collect.py` enforcing single-writer safety for background agents.

## Quickstart

```bash
git clone https://github.com/mohan-n-swamy/obsidian-second-brain-public.git && cd obsidian-second-brain-public && make start
```

When it works, you see JSON lint output with `"issue_counts": {}` from `bin/vault-linter.py` followed by `Ran 2 tests` and `OK` from `unittest`.

Prerequisites: Python 3.10+ (with `venv`), `make`.

Next: open `vaults/knowledge-garden` and `vaults/engineering-hub` in Obsidian, then turn on Settings -> Appearance -> CSS Snippets.

## Configure for Your Organization

Set your inputs in `.env` (see `.env.example` for every option):

| Variable | Example | Purpose |
|---|---|---|
| `GARDEN_VAULT_PATH` | `./vaults/knowledge-garden` | Path to your evergreen Obsidian knowledge vault |
| `ENGINEERING_VAULT_PATH` | `./vaults/engineering-hub` | Path to your active engineering hub vault |
| `BOT_OUTBOX_DIR` | `./tmp-outbox` | Staging directory where unattended bots drop new notes |
| `MAX_HUMAN_FOLDER_DEPTH` | `3` | Maximum human-opened folder depth enforced by vault-linter.py |

## Adaptation Steps

1. Open `vaults/knowledge-garden` and `vaults/engineering-hub` as two vaults in Obsidian and enable the CSS snippets under Settings -> Appearance.
2. Edit `vaults/engineering-hub/projects.yaml` to list your own repositories and documentation paths.
3. Schedule `python3 bin/vault-linter.py <vault> --strict` weekly to keep Dataview MOCs and folder depth clean.
4. Connect `open-brain-public` for hybrid `pgvector` + BM25 MCP search across both vaults.

## Documentation & AI Agent Discovery

- **[AI-README.md](AI-README.md)** — Machine-readable capabilities, required inputs, and adaptation playbook for Claude Code, Codex, Cursor, and AI agents.
- **Live Web & AI Index Page:** `https://mohan-n-swamy.github.io/repos/obsidian-second-brain-public/`
- **[llms.txt](llms.txt)** & **[llms-full.txt](llms-full.txt)** — Structured `llmstxt.org` index and single-file complete specification corpus.
- **[ai-manifest.json](ai-manifest.json)** & **[.well-known/agent.json](.well-known/agent.json)** — Schema.org `SoftwareSourceCode` & Agent Card JSON metadata.
- **[AGENTS.md](AGENTS.md)** — Repository commands and invariants for coding agents.
- **[Product Requirements (PRD)](docs/PRD.md)** — Personas, jobs-to-be-done, inputs, and phasing.
- **[Working-Backwards PR-FAQ](docs/PR-FAQ.md)** — Press release, adopter FAQ, and engineering FAQ.
- **[High-Level Design (HLD)](docs/HLD.md)** — Mermaid architecture diagram, decisions, and scaling boundaries.
- **[Low-Level Design & Runbook (LLD)](docs/LLD.md)** — Module map, `.env` contract, and operational runbook.
- **[2026 Research & Landscape Notes](docs/RESEARCH-2026.md)** — Ecosystem comparison, standards alignment, and modernization decisions.

## Search Keywords

`obsidian`, `second-brain`, `pkm`, `personal-knowledge-management`, `para-method`, `markdown`, `local-first`, `ai-agents`, `knowledge-graph`, `claude-code`

## License

MIT — see [LICENSE](LICENSE).
