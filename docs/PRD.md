# Product Requirements Document — Obsidian Second Brain — Two-Vault AI Knowledge System

A local-first Two-Vault Obsidian starter system built for human clarity and AI agent interoperability — pairing an Active Engineering Hub (`projects.yaml`) with an Evergreen Knowledge Garden (PARA + `-1.atlas` MOCs + `.base` views), golden-ratio CSS typography snippets, a report-only vault linter, and a collision-proof `bot-inbox` outbox.

## 1. Problem

Single-vault PKM setups collapse once AI coding agents and background bots join the workflow: daily code logs drown evergreen notes, agents grep blindly across thousands of files, folder renames silently break Dataview dashboards, and unattended bots cause sync conflicts. Splitting active engineering from evergreen memory — backed by deterministic YAML registries, a 4-rung discovery cascade, and an append-only bot outbox — keeps both vaults fast, clean, and conflict-free.

## 2. Users and Jobs-to-be-Done

| Persona | Job-to-be-Done |
|---|---|
| Engineering Leader / Operator | Separate daily repo/architecture state (`engineering-hub`) from people, meetings, strategy, and book wisdom (`knowledge-garden`). |
| AI Coding & Research Agents | Locate exact project or topic context in 3 tool calls via `SEARCH.md` (`Open Brain -> YAML registry -> Atlas MOC -> ripgrep`). |
| Unattended Scheduled Bots | Deliver daily briefs and lint reports into `bot-inbox/` with zero risk of overwriting human-authored Markdown. |

## 3. Core Capabilities

- Ready-to-open dual Obsidian vaults (`vaults/engineering-hub/` and `vaults/knowledge-garden/`) with sample notes, `VAULT-RULES.md`, and `SEARCH.md`.
- Golden-ratio warm dark-mode CSS snippets (`golden-ratio-theme.css`, `typed-pages.css`, `footnotes-subtle.css`) ready to toggle in Obsidian Appearance settings.
- Native Obsidian `.base` view (`-1.atlas/active-projects.base`) alongside Dataview MOC indices.
- Report-only `bin/vault-linter.py` checking dead Dataview queries, folder depth ceilings, unbalanced markers, and PII phone/WhatsApp leaks.
- Collision-free `bin/bot-outbox-collect.py` enforcing single-writer safety for background agents.

## 4. Configurable Inputs

Adopters configure the system for their own organization without editing core application logic:

| Variable | Default / Example | Purpose |
|---|---|---|
| `GARDEN_VAULT_PATH` | `./vaults/knowledge-garden` | Path to your evergreen Obsidian knowledge vault |
| `ENGINEERING_VAULT_PATH` | `./vaults/engineering-hub` | Path to your active engineering hub vault |
| `BOT_OUTBOX_DIR` | `./tmp-outbox` | Staging directory where unattended bots drop new notes |
| `MAX_HUMAN_FOLDER_DEPTH` | `3` | Maximum human-opened folder depth enforced by vault-linter.py |

## 5. Phasing and Stability Exit Criteria

1. **Phase 1 (Local Synthetic Run):** Clone the repository, copy `.env.example` to `.env`, and run the quickstart commands against synthetic seed data. Exit criterion: smoke checks pass with zero external credentials.
2. **Phase 2 (Read-Only Shadow Wiring):** Connect read-only credentials or webhook listeners in shadow/dry-run mode. Exit criterion: 100 consecutive events or queries reconcile cleanly against source records.
3. **Phase 3 (Production Cutover):** Enable live writes, alerts, or routing behind bounded retry and idempotency guards.

## 6. Non-Goals

- Shipping organization-specific business rules hardcoded in application source.
- Storing credentials, personal customer records, or tenant URLs inside version control.
- Replacing deterministic validation or arithmetic with unconstrained model prompts.
