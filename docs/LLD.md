# Low-Level Design (LLD) & Operations Runbook — Obsidian Second Brain — Two-Vault AI Knowledge System

This document defines the module responsibilities, environment contract, and operational procedures for `obsidian-second-brain-public`.

## 1. Module and File Inventory

| Path | Responsibility |
|---|---|
| `vaults/knowledge-garden/VAULT-RULES.md` | Canonical folder, naming, frontmatter, Shallow Surface, and one-way promotion rules |
| `vaults/knowledge-garden/SEARCH.md` | Four-rung agent discovery cascade |
| `vaults/knowledge-garden/.obsidian/snippets/` | Golden-ratio typography ladder and typed banner CSS snippets |
| `vaults/knowledge-garden/-1.atlas/active-projects.base` | Obsidian Bases table view over `1.field/projects` |
| `vaults/engineering-hub/projects.yaml` | Machine-readable repository and documentation registry |
| `bin/vault-linter.py` | Zero-mutation linter for Dataview queries, folder depth, markers, and PII |
| `bin/bot-outbox-collect.py` | Create-only collector moving bot outputs into `bot-inbox/` |

## 2. Environment Variable Contract

| Variable | Default / Example | Required | Description |
|---|---|---|---|
| `GARDEN_VAULT_PATH` | `./vaults/knowledge-garden` | Yes | Path to your evergreen Obsidian knowledge vault |
| `ENGINEERING_VAULT_PATH` | `./vaults/engineering-hub` | Yes | Path to your active engineering hub vault |
| `BOT_OUTBOX_DIR` | `./tmp-outbox` | Yes | Staging directory where unattended bots drop new notes |
| `MAX_HUMAN_FOLDER_DEPTH` | `3` | Yes | Maximum human-opened folder depth enforced by vault-linter.py |

## 3. Extension Recipe

1. Open `vaults/knowledge-garden` and `vaults/engineering-hub` as two vaults in Obsidian and enable the CSS snippets under Settings -> Appearance.
2. Edit `vaults/engineering-hub/projects.yaml` to list your own repositories and documentation paths.
3. Schedule `python3 bin/vault-linter.py <vault> --strict` weekly to keep Dataview MOCs and folder depth clean.
4. Connect `open-brain-public` for hybrid `pgvector` + BM25 MCP search across both vaults.

## 4. Operations Runbook

### 1. Run strict vault lint in CI or nightly cron

```bash
python3 bin/vault-linter.py "$GARDEN_VAULT_PATH" --strict
```

### 2. Collect new notes from background bot outbox

```bash
python3 bin/bot-outbox-collect.py "$BOT_OUTBOX_DIR" "$GARDEN_VAULT_PATH/bot-inbox/ea"
```

### 3. Pair with Open Brain semantic memory MCP

```bash
git clone https://github.com/mohan-n-swamy/open-brain-public && python3 bin/ob-demo.py ../obsidian-second-brain-public/vaults/knowledge-garden
```
