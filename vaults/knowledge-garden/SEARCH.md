# Discovery Cascade — How Agents Search the Two Vaults

Walk this order on every lookup and stop at the first rung that answers the question:

1. **Open Brain MCP (`search_chunks` / `search_summaries`):** Hybrid semantic + BM25 search with `[chunk:ID]` citations.
2. **Structured Registry (`vault.yaml` / `projects.yaml`):** Deterministic entity, project, and path resolution.
3. **Atlas MOC (`-1.atlas/<Domain> Index.md`):** Curated domain map and `.base` / Dataview queries.
4. **Targeted Ripgrep (`rg`):** Exact token search within the resolved folder.
