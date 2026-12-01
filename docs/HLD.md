# High-Level Design (HLD) — Obsidian Second Brain — Two-Vault AI Knowledge System

A local-first Two-Vault Obsidian starter system built for human clarity and AI agent interoperability — pairing an Active Engineering Hub (`projects.yaml`) with an Evergreen Knowledge Garden (PARA + `-1.atlas` MOCs + `.base` views), golden-ratio CSS typography snippets, a report-only vault linter, and a collision-proof `bot-inbox` outbox.

## 1. System Topology

```mermaid
flowchart LR
    Capture["0.capture/ Inbox"] -->|"weekly triage"| Field["1.field/ Active Work"]
    Field -->|"one-way promotion"| Garden["wiki/garden/ Evergreen"]
    Eng["engineering-hub (projects.yaml)"] -.->|"distilled lessons"| Garden
    Bots["Autonomous Agents"] -->|"write new .md"| Outbox["bot-outbox-collect.py"]
    Outbox -->|"create-only"| Inbox["bot-inbox/"]
    Linter["bin/vault-linter.py"] -->|"report-only"| Garden
```

## 2. Architectural Decisions and Rejected Alternatives

| Decision | Why It Holds | Rejected Alternative |
|---|---|---|
| Two vaults instead of one mega-vault | Separates high-frequency git-backed code specs from long-horizon personal/leadership notes and distinct sync cadences. | Single combined vault |
| PARA folders + `-1.atlas/` MOCs together | Folders enforce unambiguous file placement while MOCs and `.base` views support cross-cutting navigation. | Folderless tag-only Zettelkasten |
| Create-only `bot-inbox/` return route | Eliminates sync merge conflicts and makes untrusted bot output reviewable before entering `1.field/`. | Giving background bots direct write access to `1.field/` |

## 3. Data Flow and Failure Boundaries

1. **Configuration Boundary:** Startup validates `.env` variables and declarative config schemas before accepting traffic or running scheduled jobs.
2. **Adapter Boundary:** External services (databases, chat channels, HRMS, warehouses, or LLM providers) sit behind explicit adapter modules so failures stay isolated and testable with local mocks.
3. **Observability and Audit:** State transitions and job executions emit structured logs and deterministic status records rather than mutating state silently.

## 4. Scaling Notes

- **1x to 10x load:** Single-node Docker Compose or process supervisor handles standard team workloads with indexed database queries and bounded worker concurrency.
- **First bottleneck at 10x+:** High-frequency webhook or batch ingestion queues; mitigate by separating the stateless HTTP receiver from background worker processes sharing Redis or PostgreSQL locks.
