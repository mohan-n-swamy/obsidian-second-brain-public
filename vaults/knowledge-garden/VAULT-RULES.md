---
date: 2026-12-01
type: rules
tags: [vault, rules, para, moc, atlas]
---

# Knowledge Garden Vault Rules

This vault pairs **PARA folders** (where notes physically live) with **Atlas Maps of Content (`-1.atlas/`)** (how domains with 5+ notes are navigated).

## 1. The Two-Vault Split

| Vault | Purpose | Rule |
|---|---|---|
| `knowledge-garden` | Evergreen second brain: people, meetings, strategy, journals, distilled wisdom | Promote here only when worth keeping long-term |
| `engineering-hub` | Active engineering hub: `projects.yaml`, repo wikis, in-flight technical research | Daily coding and architecture state |

## 2. Shallow Surface Rule

- Layers 1 and 2 hold human-opened notes.
- Layer 3 holds attachments, source PDFs, and support assets only.
- Hidden paths (`.obsidian/`, `.processor/`, `bot-inbox/`) are exempt from human folder-depth checks.

## 3. Folder Map & One-Way Promotion

- `-1.atlas/` — MOCs, indices, and `.base` views
- `0.capture/` — Raw inbox triaged weekly
- `1.field/` — Active projects, people (`First Last.md`), and meetings (`YYYYMMDD - Topic.md`)
- `2.journal/1.daily/` — Daily rhythmic logs (`YYYY-MM-DD.md`)
- `wiki/garden/` — Evergreen distilled knowledge (one-way promotion: `0.capture` -> `1.field` -> `wiki/garden`)
- `4.reference/` — External books, templates, and policies
- `bot-inbox/` — Exclusive write zone for unattended bots; humans promote reviewed notes out of `bot-inbox/`
