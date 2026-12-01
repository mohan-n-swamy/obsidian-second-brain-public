# AGENTS.md — Obsidian Second Brain — Two-Vault AI Knowledge System

Read this file first before modifying `obsidian-second-brain-public`.

## Purpose

A local-first Two-Vault Obsidian starter system built for human clarity and AI agent interoperability — pairing an Active Engineering Hub (`projects.yaml`) with an Evergreen Knowledge Garden (PARA + `-1.atlas` MOCs + `.base` views), golden-ratio CSS typography snippets, a report-only vault linter, and a collision-proof `bot-inbox` outbox.

## Commands

```bash
python3 bin/vault-linter.py vaults/knowledge-garden --strict
pytest -q tests/
# Open vaults/knowledge-garden and vaults/engineering-hub in Obsidian -> Settings -> Appearance -> CSS Snippets ON
```

## Module Map

  - `vaults/knowledge-garden/VAULT-RULES.md`: Canonical folder, naming, frontmatter, Shallow Surface, and one-way promotion rules
  - `vaults/knowledge-garden/SEARCH.md`: Four-rung agent discovery cascade
  - `vaults/knowledge-garden/.obsidian/snippets/`: Golden-ratio typography ladder and typed banner CSS snippets
  - `vaults/knowledge-garden/-1.atlas/active-projects.base`: Obsidian Bases table view over `1.field/projects`
  - `vaults/engineering-hub/projects.yaml`: Machine-readable repository and documentation registry
  - `bin/vault-linter.py`: Zero-mutation linter for Dataview queries, folder depth, markers, and PII
  - `bin/bot-outbox-collect.py`: Create-only collector moving bot outputs into `bot-inbox/`

## Invariants

1. Keep all organization names, credentials, domains, and thresholds in `.env` or external config files. Never hardcode company names, host IPs, or secrets in source files.
2. Deterministic business logic belongs in code and lookup tables, not inside LLM prompts.
3. Update `docs/HLD.md`, `docs/LLD.md`, and `.env.example` in the same commit whenever an interface or environment variable changes.
4. Run the repository smoke check and secret scan before opening a pull request.
