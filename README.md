# Claude_Veille

Science and technology watch on **information systems × management × AI**: detect technology, organizational and scientific developments, measure trends, and turn the connections between them into new article ideas. Runs in Claude Code, read in Obsidian, mapped with Graphify.

## Folder map
| Folder / file | Content |
|---|---|
| `notes/00_WATCH_PLAN.md` | The protocol: scope, six axes, batches, evidence rules |
| `notes/01_LEADS_MATRIX.md` | Central register: signals (SIG), article leads (LEAD), verification |
| `notes/01_PUBLICATIONS_MATRIX.md` | Scientific evidence: one row per publication (ART) and concept matrix |
| `notes/02_SEARCH_LOG.md` | Every query (QRY), trend measurements, screening, counts per cycle |
| `notes/03_SYNTHESIS_AND_LEADS.md` | Phase 2: ranked and deepened leads |
| `notes/04_WATCH_STATE.md` | Where the watch stands; the resume point |
| `notes/05_IDEA_MAP.md` | Idea map: cross-domain connections found in the graph and their check |
| `notes/papers/ART-nnn.md` | One record per publication, with properties (year, DOI, type, axes…) |
| `sources/web/SIG-nnn.md` | Snapshot of each technology / organizational signal |
| `sources/feeds/` | Dated digests of new RSS items (`python tools/fetch_feeds.py`, list in `tools/feeds.txt`) |
| `sources/leads/LEAD-nnn.bib` | Key references of a deepened lead, to import into Research Rabbit or Litmaps |
| `sources/` | PDFs and bibliographic exports you add |
| `graphify-out/`, `graph/` | Knowledge graph and its Obsidian export (`graph/graph.canvas`) |
| `methods/` | Reference copies of the three method skills |
| `.claude/skills/` | `research-watch` (runs the watch), `watch-library` (reuses the material: ask, refresh, export, review) and `graphify` (builds the graph) |
| `library/` | Outputs of `watch-library` (refresh reports, review drafts); excluded from the graph |
| `notes/06_REUSE_GUIDE.md` | How to reuse the material over time |
| `_archive/` | French originals of the pack |

## Run the watch
1. Open Claude Code on `D:\Claude_Veille`.
2. Collect — Sonnet 5.5 or Opus 5.5, medium effort: `/research-watch collect`
3. Idea map — Opus 5.5, high effort: `/research-watch ideas`
4. Synthesize — new session, Opus 5.5, high effort: `/research-watch synthesize`
5. Any time: `/research-watch status`

For a later cycle: "Resume from the watch state; search for what is new since the last cycle, keep the existing references and re-assess the leads against the new evidence."
