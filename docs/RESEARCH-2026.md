# 2026 AI-Native PKM & Obsidian Architecture Notes

`obsidian-second-brain-public` addresses the two structural failure modes of AI-connected Obsidian vaults in 2026: **context pollution** (mixing noisy daily code logs with evergreen notes) and **concurrent write corruption** (autonomous agents mutating files while Obsidian Sync or iCloud is mid-merge).

## 1. Key Architectural Patterns Applied

1. **Physical Two-Vault Split (`engineering-hub` vs `knowledge-garden`):** Keeps high-churn code specs, PR receipts, and `projects.yaml` separate from people, meetings, journals, and evergreen knowledge, while sharing one unified read index via Open Brain MCP.
2. **PARA + `-1.atlas` MOCs + Native Obsidian `.base` Views:** Combines predictable disk placement (`0.capture`, `1.field`, `2.journal`, `wiki/garden`, `4.reference`) with curated navigation and Obsidian's native YAML `.base` table views.
3. **Single-Writer Bot Outbox (`bot-inbox/`):** Unattended cron/systemd agents never edit human notes; they emit new files to an outbox collected exclusively as non-overwriting files under `bot-inbox/<agent>/`.
4. **Report-Only Structural & PII Linter (`bin/vault-linter.py`):** Catches broken Dataview `FROM` paths, deep folder creep, unclosed HTML markers, and accidental phone/WhatsApp leaks without ever mutating user files.
