# Reusing the watch material over time
Written 2026-11-20, at the end of the cycle 1 collection (3 batches: 35 SIG, 126 ART, 15 LEAD, 54 QRY). See [[04_WATCH_STATE]] for the current state.

The files are the memory of the watch. Any Claude Code session can resume from them months later without redoing anything: IDs are stable (`SIG-nnn`, `ART-nnn`, `LEAD-nnn`, `QRY-nnn`), every item carries its access date, evidence level and what was read.

## How long each kind of material stays useful
| Material | Where | Useful life | What to do before reusing it |
|---|---|---|---|
| Technology signals (model releases, benchmarks, vendor announcements) | `sources/web/SIG-nnn.md`, [[01_LEADS_MATRIX]] section A | 3-12 months | Treat as a dated snapshot (see `accessed:`); re-check capabilities and numbers before citing. |
| Organizational signals (surveys, company cases, regulation) | same | 1-2 years | Re-verify figures and dates; signals marked "secondary only" or "to verify" must be opened first. |
| Peer-reviewed publications | `notes/papers/ART-nnn.md`, [[01_PUBLICATIONS_MATRIX]] | Durable | Base of the literature review; read the full text before citing any detailed result (records are abstract-based). |
| Preprints and working papers (about half of the ART) | same | Until published | Check whether a published version exists; link the two versions (same ART, note the DOI). |
| Article leads | [[01_LEADS_MATRIX]] sections B-D | Evolving | Statuses and dated history (section D) are re-assessed at each cycle. |
| Search log | [[02_SEARCH_LOG]] | Durable | Documents the method (queries, filters, counts) for a traceable literature-review section. |

## Five ways to reuse the material
1. **Check the state.** `/research-watch status` reports the phase, counts, last IDs and the next action in a few lines, without changing anything.
2. **Add new material.** A new cycle (`/research-watch collect`) keeps the existing IDs, screens the feed digests accumulated since the last run (the feed script runs every evening at 21:00), adds new SIG/ART, and re-assesses the old leads with a dated history. The idea map is updated incrementally (`/graphify . --update`): only new or changed files are re-extracted.
3. **Query the content.** Once the idea map exists (`/research-watch ideas`), ask questions without reopening files:
   - `graphify query "<question>"` — scoped answer from the graph;
   - `graphify path "<A>" "<B>"` — how two concepts are connected;
   - `graphify explain "<concept>"` — what the corpus says about a concept.
   In Obsidian (this folder is the vault), the graph view shows the links between ART, SIG and LEAD; `graph/graph.canvas` shows the idea map. Edges marked INFERRED or AMBIGUOUS are hypotheses, never evidence.
4. **Write an article.** Phase 2 (`/research-watch synthesize`) writes [[03_SYNTHESIS_AND_LEADS]] and one `sources/leads/LEAD-nnn.bib` per deepened lead (verified DOIs only), importable into Zotero, Research Rabbit or Litmaps. The paper records serve as the base of the literature review; the search log documents the method.
5. **Keep the watch alive.** Suggested rhythm: one collection per week or per month, and a full cycle (collect → ideas → synthesize) every 2-3 months. At each cycle, retire or re-verify signals older than 12 months and update preprints that have been published.

## Rules that still apply when reusing
- Never cite a SIG or ART beyond what its record says was read (abstract, page, secondary only).
- "Insufficiently addressed within the explored scope" — never "no study exists".
- Distinguish vendor claims, independent evaluations and documented organizational use.
- Claude only: no other model or external LLM API for extraction or writing.

## Methods behind the tooling
The scientific methods and references used to build the idea-map tooling (graph, communities, gaps, planned diagnosis) are in [[07_METHODS_AND_REFERENCES]]; reverse-engineering notes on InfraNodus are in `sources/web/rea_infranodus/FINDINGS.md`.
