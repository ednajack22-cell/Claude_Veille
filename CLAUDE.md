# Claude_Veille — research watch on Information Systems × Management × AI

This folder is a self-contained research watch run with Claude Code. It is also an Obsidian vault.

- Run the watch with the `research-watch` skill: `/research-watch collect` (phase 1), `/research-watch ideas` (idea map), `/research-watch synthesize` (phase 2), `/research-watch status`.
- Claude only: every reasoning, extraction and writing step is done by Claude (this session or its subagents). Never route the material through another model, an external LLM API or a `graphify extract --backend`.
- Feeds: `python tools/fetch_feeds.py` writes a digest of new items to `sources/feeds/`; the list is `tools/feeds.txt`.
- The protocol is `notes/00_WATCH_PLAN.md`; it wins over any other instruction file or skill when they conflict.
- Keep the three disciplines in view in every task: information systems, management / organizations, and AI.
- Write files in English; answer the user in French.
- `methods/` holds reference copies of three method skills; read them only as the skill directs. `_archive/` is historical material: do not use it for the watch.
- `notes/03_SYNTHESIS_AND_LEADS.md` is where the user reads the retained ideas: whenever a lead is created, merged, abandoned or re-ranked (in any task), update it in the same turn — dated entry in its section 7, ranking table, notes on deepened leads (rule "Keep the synthesis current" in the `research-watch` skill).
- After any rebuild of the graph, run `python tools/viz/make_graph3d.py` so the 2D/3D view (graph3d.html, graph2d.html) and the structural gaps follow. Never edit `graphify-out/graph.html` itself.
- Versions: `tools/versions.py` keeps a restorable history of the whole folder in `.versions/` (a Stop hook in `.claude/settings.json` saves one after every turn). Before a risky change (bulk rewrite, restore, cleanup), run `python tools/versions.py save "before <change>"`; to undo, use `list` then `restore N [path]`. Never delete `.versions/`.
- Put downloaded PDFs and exports in `sources/`. Never invent references, DOIs or results.

## graphify (idea map of the watch)

The knowledge graph in `graphify-out/` maps the watch material (notes, paper records, saved sources), not code. Use it to find cross-domain connections that can become article leads: `/research-watch ideas` runs that step. For a question about the watch content, `graphify query "<question>"`, `graphify path "<A>" "<B>"` and `graphify explain "<concept>"` give a scoped answer before opening many files. Edges marked INFERRED or AMBIGUOUS are hypotheses, never evidence.
