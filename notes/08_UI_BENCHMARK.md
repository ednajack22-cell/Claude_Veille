# UI benchmark — knowledge-graph and literature-mapping tools
Written 2026-11-23 to improve our idea-map viewer (`graphify-out/graph3d.html`, built by `tools/viz/make_graph3d.py`).
Screenshots are in `Images/ui_benchmark/` (taken in this session) and `Images/` (sent by the user).
Methods behind each tool are in [[07_METHODS_AND_REFERENCES]]; InfraNodus internals in `sources/web/rea_infranodus/FINDINGS.md`.

## 0. Our viewer as it is (observed 2026-11-24, 1280×800, graph3d.html)
![[ours_3d_open.jpg]]
![[ours_3d_gap.jpg]]
![[ours_3d_node.jpg]]
![[ours_2d_open.jpg]]

Observed problems, compared with InfraNodus (§1), which opens on about 8 named topics with a list of the source texts beside the graph:
| # | Observed | Where |
|---|---|---|
| P1 | Opening view: 954 dots in a small ball (about 10 % of the screen), **no name on screen**; nothing can be read without hovering dot by dot | 3D, opening |
| P2 | The 33 blue group surfaces are on by default and form a purple haze over the whole graph, hiding communities and gaps | 3D, all states |
| P3 | Selecting a gap lights two colours but names no node on the graph; the explanation box covers the lower left of the graph; no list of the records concerned | 3D, gap |
| P4 | Clicking a node flies the camera into the cloud: large dark spheres fill the screen, still no labels; the card shows one record, not its neighbours | 3D, node |
| P5 | Two-line toolbar with 9 controls in technical words ("Disposition", "liens INFERRED/AMBIGUOUS", "groupes (bleu)"); no legend for colour and size | toolbar |
| P6 | 2D is a different app: opens zoomed into an arbitrary area, dense edges, overlapping labels, its own English side panel | 2D |
| P7 | Nothing on screen distinguishes LEAD nodes or the records already used by a lead, so the map does not show what is already a lead and what is still open | both |

Fixes derived from these problems (**done 2026-11-24**, each one a toggle in the viewer's "Options" panel, all on by default, saved in the browser; all off = the previous viewer; see GUIDE_GRAPHE.md §3 ter): open on named topics, expand on click (P1); blue groups off by default (P2); labels for the main nodes of the current selection (P1, P3, P4); a side panel listing the SIG/ART/LEAD records of the selection with Obsidian links, replacing the box over the graph (P3, P4, P7); one-line toolbar with a short legend, advanced options folded (P5); LEAD nodes and records already in a lead marked (P7); 2D opened fitted to the whole graph (P6).

## 1. InfraNodus (web app, 2026 demo + 2020 screenshots)
![[infranodus_demo_topics.jpg]]
![[infranodus_demo_gap_selected.jpg]]
![[infranodus_10366_screenshot_1602073507_kkowv.avif]]

**Layout.** Full-screen graph on a dark background. Left: collapsible "Source text" panel (the statements, "146 shown (100%)", filtered by the current selection). Right: an analytics panel with tabs *Topics / Concepts / Gaps / Narrative* (older version: *Essence / Insight / Trends / Stats*). Bottom: "Project Notes" and "AI Insights" buttons; bottom-right a structure badge ("biased · 43 % · advice: develop"). Top: "Hide content", "Filter by", "Compare to"; hidden nodes shown as removable chips.

**Encodings.** Default = topics view: one square per community, size = influence, thick curved edges between communities. Concepts view: node size = betweenness, colour = community, labels scaled by size. Selected gap: only the two communities expand into concepts, a dashed line marks the gap, everything else is greyed.

**Interactions.** Click a topic or gap → graph, statement list and AI context all follow the selection (one shared selection). "Main topics" (top 4 by influence) vs "Latent topics" (the rest). Gap list with reload ("show another gap"), insight-cluster chain A → B → C with a "Connect" button, "to AI" buttons that send the current selection to the chat. Remove the most central nodes ("reveal underlying ideas") and undo.

**Good.** One selection drives everything; the structure badge gives a one-word diagnosis plus a next action; aggregated view first; statements always one click away.
**Weak.** Very dense chrome (many unlabeled icons in the 2020 version); AI answers sit in a floating popup over the graph; tracking scripts in the viewer (see FINDINGS §4c).

## 2. ResearchRabbit (web app, signed in, 2026-11-23)
![[researchrabbit_add_seeds.jpg]]
![[researchrabbit_grow_map.jpg]]
![[researchrabbit_grow_settings.jpg]]
![[researchrabbit_analyze.jpg]]
![[researchrabbit_library.jpg]]

**Layout.** Two top tabs *Search / Library*; under Search a three-step bar *Add (n) → Grow (n) → Analyze (n)* with live counts. Left column = list of cards (author-year, title, venue, abstract); right = map. Project selector top-right.

**Encodings.** Map axes are meaningful: x = more recently published, y = more citations; seeds have a sprout icon, results are hollow circles; lines are citations. Filter chips *All / Seeds / Results*.

**Interactions.** Add seeds by keyword, DOI, upload or library; Grow settings: source (*Combined citation network / Cites of seeds / Refs of seeds*), rank (*Best connected*), number (10/20/40). Analyze = dot histogram by year of the whole extended network with keyword filters and suggested keywords. Library: *Recently found*, *All articles*, *Reading list*, *Alerts*, nested collections, BibTeX and Zotero buttons; list/table/column views.

**Good.** The workflow is the navigation (Add → Grow → Analyze); counts on each step; axes that carry meaning instead of a free force layout; "found" vs "to read" vs "kept" separated.
**Weak.** Duplicate records in results; key filters behind the paid plan; the map gets crowded quickly.

## 3. Inciteful (incitefulmed.com/academic, 2026-11-23)
![[inciteful_home.jpg]]
![[inciteful_paper_header_filters.jpg]]
![[inciteful_graph_similar.jpg]]

**Layout.** Single scrolling page per paper. Header with big number tiles (*Cited by 113 · Citing 47 · Published 2019 · Open access · Papers in graph 48 348 · Citations in graph 396 098 · Graph depth 2*). Then two forms side by side: *Paper filters* (Boolean keywords, min/max distance, min/max year) and *Add papers to the graph*. Then an interactive graph (zoom, fit, locate) with a year colour legend, then a stack of ranked tables: *Similar papers, Most important papers, Review papers, Recent papers by the top 100 authors, Most important recent papers, Top authors, Upcoming authors, Institutions, Top journals, Similar journals*.

**Encodings.** Bubble size = citations, colour = year (light → dark), labels "Author, year".

**Interactions.** Each table has a one-line explanation of its ranking ("These papers cite the same papers as your selected paper. They tend to bias towards newer papers"), its metric column (similarity, page_rank, num_citing), pagination, a purple "+" to add a row to the graph, "Add to review", and an **SQL** button that shows the query behind the table. Guided tour on first visit; Literature Connector (path between two papers) on its own page; Zotero plugin and MCP server offered.

**Good.** Every list says *why* it is ranked that way, with the metric visible and the query inspectable; the same graph seen through ten lenses; numbers up front.
**Weak.** Long page; the graph steals the mouse wheel (scrolling zooms instead of moving down the page).

## 4. Connected Papers (connectedpapers.com, 2026-11-23, example graph)
![[connectedpapers_home.jpg]]
![[connectedpapers_graph.jpg]]
![[connectedpapers_prior_works.jpg]]
![[connectedpapers_filters.jpg]]

**Layout.** Three columns: left = list of the graph's papers (origin first, highlighted), centre = graph, right = details of the selected paper (authors, year, venue, citations, TL;DR, "Open in" Semantic Scholar / DOI / Google Scholar, Save). Top bar: *Prior works · Derivative works · List view · Filters · More*.

**Encodings.** Not a citation tree: position = similarity (force layout), node size = citations, colour = year (legend 1963–2025), strong lines = similar papers. A short "How to read the graph" card on first view (four bullets). Selecting a node highlights its shortest path to the origin.

**Interactions.** *Prior works* = table of the papers most cited by the graph (seminal works), *Derivative works* = papers that cite many of them (reviews, recent work), both downloadable. *Filters* = keyword, PDF available, open access, code available, year histogram with a range slider.

**Good.** The three-column list ↔ graph ↔ details pattern (hover or click in any column updates the others); a four-line legend that explains the encoding; prior/derivative works as two plain tables.
**Weak.** Few dozen nodes only; free plan limited to a few graphs a month.

## 5. Patterns worth adopting in our viewer (ranked)
| # | Pattern | Seen in | What it would change in `graph3d.html` | Effort |
|---|---|---|---|---|
| 1 | One shared selection drives graph, list and details | InfraNodus, Connected Papers | Selecting a community, gap or node filters the record list and the side panel | medium |
| 2 | Three columns: records list · graph · details panel | Connected Papers | Replace the bottom-left info box by a right panel; add a left list of records (SIG/ART/LEAD) in the current selection, with Obsidian links | medium |
| 3 | Structure badge + one next action | InfraNodus | Badge "Focused — expand through gateways" from the diagnosis of lot 1 | small (after lot 1) |
| 4 | Every ranked list explains its ranking and shows its metric | Inciteful | Each list (gaps, gateways, main/latent topics) gets one sentence and the score column; a "how computed" link to [[07_METHODS_AND_REFERENCES]] | small |
| 5 | Aggregated topics view first, expand on demand | InfraNodus | Open on ~50 community nodes; click expands | medium |
| 6 | Four-line "how to read the graph" legend | Connected Papers | Small dismissible card: size = …, colour = …, edge = …, dashed = INFERRED | small |
| 7 | Meaningful axes option | ResearchRabbit | Layout "timeline": x = record date, y = degree or betweenness (needs dates on more nodes) | medium |
| 8 | Workflow as navigation with counts | ResearchRabbit | Tabs *Topics (n) → Gaps (n) → Leads (n)* matching the watch phases | small |
| 9 | Number tiles header | Inciteful | Nodes, links, communities, modularity, state, last build date | small |
| 10 | Prior / derivative tables | Connected Papers | "Most cited by the corpus" and "cites most of the corpus" tables for ART records | medium (needs references in records) |
| 11 | Hidden-node chips with undo | InfraNodus | Hide hubs (AI agents, AI governance…) and recompute; chips to restore | medium |
| 12 | "Send selection to AI" | InfraNodus | Button that prepares the request for Claude (see §6) | small |

Avoid: unlabeled icon toolbars, floating popups over the graph, scroll-wheel capture on a scrolling page, tracking scripts.

## 6. AI in our version: Claude
**Decision (user, 2026-11-23): option A**, to avoid API costs on top of the Claude subscription. A panel implementing patterns 3, 4, 8 and 12 was built, tested on gap 1 and **removed the same day**: the `/research-watch ideas` step already has Claude check every gap, so a copy-paste request added a step without adding results (see [[07_METHODS_AND_REFERENCES]] §6).

The AI features of these tools (gap questions, bridging ideas, summaries) can be provided by Claude. The two ways considered:
- **A — prepared request (current rule).** The viewer builds the request (selected communities, gap, gateway nodes, A–B–C paths with edge justifications) and copies it; the user pastes it into Claude Code, which answers with the watch files at hand and can write the result back (lead, note). Fits the CLAUDE.md rule "this session or its subagents".
- **B — direct call.** The viewer calls the Claude API itself (needs an API key stored locally). Faster, but the CLAUDE.md rule mentions "external LLM API": the user decides whether the Claude API counts as allowed.
