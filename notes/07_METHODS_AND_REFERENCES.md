# Methods and references behind the watch tooling
Started 2026-11-23. Documents the scientific methods and sources used to design the idea-map tooling
(`tools/viz/gaps.py`, `tools/viz/make_graph3d.py`, graphify) so they can be reused or cited later.
This is about the **tooling**, not the watch corpus (that is [[01_PUBLICATIONS_MATRIX]]).

Rules: only references actually retrieved in a session are listed; the "Checked via" column says how.
"Abstract only" means the full text was not read: do not cite detailed results from it.
Preprints are marked; they are not peer reviewed.

## 1. Methods in use (implemented)
| Method | What it does in the tooling | Where | Main reference(s) |
|---|---|---|---|
| Knowledge-graph extraction | Notes, paper records and sources become nodes (concepts, records) and edges (EXTRACTED / INFERRED / AMBIGUOUS) | graphify (`graphify-out/graph.json`), extraction by Claude only | — (tool, see graphify skill) |
| Community detection — Louvain | Groups nodes into communities | graphify `cluster.py` (Leiden via graspologic if installed; **not installed here, so Louvain from networkx is used**) | Blondel et al. 2008 [R1] |
| Betweenness centrality | Bridging role of a node; node size option "rôle de passerelle" | `make_graph3d.py`, `gaps.py` (networkx) | Freeman 1977 [R2] |
| Community influence | Share of summed betweenness of a community's nodes (synthesis nodes excluded) | `gaps.py` | Paranyushkin 2019 [R3] (same definition as InfraNodus) |
| Structural gaps | Two influential communities with few direct links; score = infl(A) × infl(B) / (connectivity + 0.05), connectivity = links / √(size A × size B); each community in at most 2 gaps | `gaps.py`, [[05_IDEA_MAP]] §10 | Burt 2004 [R4] (structural holes), Paranyushkin 2019 [R3] |
| Structure diagnosis (lot 1, 2026-11-23) | State biased / focused / diversified / dispersed. Inputs: modularity Q of the graphify communities, Shannon entropy (base 2, capped at 2) of the communities of the 4 highest-betweenness nodes, share of nodes in the largest community. Rule: biased if unbalanced (top node BC ≥ 2 × second, or top community influence ≥ 2.5 × second) or Q < 0.2; focused if the 2 most influential communities hold > 50 % of influence (**our threshold**: InfraNodus scales this test by 1/number of communities, which fires on any graph with ~50 communities; their value is still shown as `infranodus_focus`); dispersed if Q > 0.65, largest community < 50 %, entropy ≥ 1.5; diversified if Q ≥ 0.4 with the same two conditions; focused if Q > 0.2 and entropy ≥ 0.5; else biased. InfraNodus' absolute "top BC ≥ 0.9" tests are dropped (their BC scale is unknown). Result on 2026-11-23: diversified (Q 0.605, entropy 2, largest 7.6 %, top 2 hold 15.5 %) | `gaps.analyse()` (printed by `gaps.py`) | Paranyushkin 2019 [R3]; rule read in InfraNodus code (FINDINGS.md §1, §4b) |
| Gateways of a gap, ranked by Burt's constraint | Candidates = nodes in A with a neighbour in B, in B with a neighbour in A, or elsewhere with neighbours in both; the 4 most central nodes are excluded (generic hubs such as "Generative AI"). Lower constraint first (networkx `constraint`) | `gaps.analyse()` | Burt 2004 [R4]; Everett & Borgatti 2020 [R5] |
| A – gateway – B paths with edge justification (closed discovery) | For each gateway: its highest-betweenness neighbour in A and in B; every edge shows relation, confidence (INFERRED/AMBIGUOUS flagged as hypotheses), source file and location. No gateway: shortest path from A to B | `gaps.analyse()` | Swanson's ABC model [R6], [R7] |
| Bridge community C | Community with the largest min(links to A, links to B) | `gaps.analyse()` | — (our heuristic) |
| State-dependent triad | Diversified / dispersed: gap 1 with its bridge community (A – C – B). Biased / focused: top community plus the two latent topics (outside the top 4, > 2 nodes) most linked to it | `gaps.analyse()` | InfraNodus *Cognitive diversity* [W2]; skill text CC-BY-4.0 [W6], adapted |
| Main vs latent topics; latent brokers | Main = 4 most influential communities. Brokers = betweenness × 10 000 ÷ degree, 4 most central nodes excluded, first 13 | `gaps.analyse()` | InfraNodus *How it works* [W1]; FINDINGS.md §2, §4 |

## 2. Methods documented for a later version (not implemented)
| Method | Purpose | Reference(s) |
|---|---|---|
| Locality = degree² ÷ betweenness; Burt's effective size | Extra gateway measures (lot 1 uses constraint and BC ÷ degree only) | InfraNodus *How it works* [W1]; Burt 2004 [R4] |
| Jenks natural breaks | Cut the list of top influential nodes (lot 1 takes a fixed top 4, as the 2020 open version did) | InfraNodus code (FINDINGS.md §1) |
| Link prediction (common neighbours, Adamic–Adar) | Predict concept pairs likely to be linked later; back-test on `.versions/` | Krenn et al. 2023 [R8]; Gu & Krenn 2025 [R9]; Xu et al. 2023 [R10] |
| PageRank on the citation network | Rank "most important" items; sum per author / venue / institution | Inciteful dashboard templates [W9] |
| Similarity = Adamic–Adar + co-citation count | "Similar papers" ranking | Inciteful dashboard templates [W9] |
| Similarity = co-citation + bibliographic coupling, force layout, shortest path to origin | Similarity map; prior works (most cited by the set) and derivative works (cite most of the set) | Connected Papers in-app text [W10] |
| Review detection = papers citing the most items of the set | Flag likely reviews | Inciteful [W9] |
| Aggregated (community-level) view, progressive disclosure | Open on ~50 community nodes, expand on demand | yFiles guide [W4]; Context-KG [R11]; Semantic Bundling [R12] |

## 3. Why bridging gaps is worth it — theory to cite in a methods section
| Claim | Reference | Note |
|---|---|---|
| People and texts that span structural holes produce more novel ideas | Burt 2004 [R4] | Foundational |
| Brokerage pays only under some triad configurations | Llopis & D'Este 2022 [R13]; Balachandran & Hernández 2018 [R14] | Abstract only |
| Novelty often comes from local search, value from broad recombination: keep near gaps as well as distant ones | Kaplan & Vakili 2014 [R15] | Abstract only |
| Recombination as a lens on innovation | Xiao, Makhija & Karim 2021 [R16] | Review, abstract only |
| Filling holes draws attention; most higher-order holes stay unexplored | Luo & Evans 2026 [R17] | **Preprint**, abstract only |
| Holes of knowledge as higher-order structures in co-occurrence data | Salnikov et al. 2018 [R18] | Abstract only |
| Ranking themes on co-word networks with several metrics | Zhao, Mao & Lü 2017 [R19] | Abstract only |
| Emerging trends from dynamic co-word networks | Katsurai & Ono 2019 [R20] | Abstract only |

## 4. Reference list
Checked via: C = Consensus search result (metadata + abstract); W = web page read; S = web search summary only.

| ID | Reference | DOI / URL | Checked via |
|---|---|---|---|
| R1 | Blondel, Guillaume, Lambiotte & Lefebvre (2008). Fast unfolding of communities in large networks. *J. Stat. Mech.* 2008(10), P10008 | DOI not checked | W (cited on [W2]) |
| R2 | Freeman (1977). A set of measures of centrality based on betweenness. *Sociometry* 40(1), 35–41 | DOI not checked | W (cited on [W2]) |
| R3 | Paranyushkin (2019). InfraNodus: Generating insight using text network analysis. *WWW '19*, 3584–3589 | 10.1145/3308558.3314123 | C, W |
| R4 | Burt (2004). Structural holes and good ideas. *American Journal of Sociology* 110(2) | DOI not checked | S |
| R5 | Everett & Borgatti (2020). Unpacking Burt's constraint measure. *Social Networks* 62, 50–57 | DOI not checked | S |
| R6 | Recent advances and future directions in literature-based discovery. arXiv 2506.12385 | arXiv:2506.12385 | S — **preprint** |
| R7 | A survey on hypothesis generation for scientific discovery in the era of LLMs. arXiv 2504.05496 | arXiv:2504.05496 | S — **preprint** |
| R8 | Krenn, Buffoni, Coutinho et al. (2023). Forecasting the future of artificial intelligence with machine learning-based link prediction in an exponentially growing knowledge network. *Nature Machine Intelligence* 5, 1326–1335 | 10.1038/s42256-023-00735-0 | S |
| R9 | Gu & Krenn (2025). Forecasting high-impact research topics via machine learning on evolving knowledge graphs. *Machine Learning: Science and Technology* | 10.1088/2632-2153/add6ef | C |
| R10 | Xu, Sheng et al. (2023). Exploring and verbalizing academic ideas by concept co-occurrence. *ACL 2023* | 10.18653/v1/2023.acl-long.727 | C |
| R11 | Context-KG: Context-aware knowledge graph visualization with user preferences and ontological guidance. arXiv 2604.10384 | arXiv:2604.10384 | S — **preprint** |
| R12 | Semantic Bundling: Interactive node and edge bundling to simplify knowledge graphs using LLMs. arXiv 2608.04002 | arXiv:2608.04002 | S — **preprint** |
| R13 | Llopis & D'Este (2022). Brokerage that works: Balanced triads and the brokerage roles that matter for innovation. *J. Product Innovation Management* | 10.1111/jpim.12618 | C |
| R14 | Balachandran & Hernández (2018). Networks and innovation: Accounting for structural and institutional sources of recombination in brokerage triads. *Organization Science* | 10.1287/orsc.2017.1165 | C |
| R15 | Kaplan & Vakili (2014). The double-edged sword of recombination in breakthrough innovation. *Strategic Management Journal* | 10.1002/smj.2294 | C |
| R16 | Xiao, Makhija & Karim (2021). A knowledge recombination perspective of innovation: Review and new research directions. *Journal of Management* | 10.1177/01492063211055982 | C |
| R17 | Luo & Evans (2026). Filling holes in science draws collective attention, but most higher-order holes remain unexplored. arXiv | 10.48550/arxiv.2608.28822 | C — **preprint** |
| R18 | Salnikov, Cassese et al. (2018). Co-occurrence simplicial complexes in mathematics: identifying the holes of knowledge. *Applied Network Science* | 10.1007/s41109-018-0074-3 | C |
| R19 | Zhao, Mao & Lü (2017). Ranking themes on co-word networks: Exploring the relationships among different metrics. *Information Processing & Management* | 10.1016/j.ipm.2017.11.005 | C |
| R20 | Katsurai & Ono (2019). TrendNets: mapping emerging research trends from dynamic co-word networks via sparse representation. *Scientometrics* | 10.1007/s11192-019-03241-6 | C |

## 5. Tools and pages studied (design inspiration, not scientific sources)
| ID | Source | What was taken from it |
|---|---|---|
| W1 | InfraNodus, *How it works* — https://infranodus.com/about/how-it-works | 4-gram co-occurrence, betweenness sizing, gap detection, removing hubs, entrance points, periphery |
| W2 | InfraNodus, *Cognitive diversity* — https://infranodus.com/about/cognitive-diversity | Four states and the triad algorithm per state |
| W3 | InfraNodus tutorials — https://infranodus.com/tutorial (topical-clusters, content-gap-analysis, insight-clusters, advanced-insights) | Workflow; main vs latent topics |
| W4 | yFiles, guide to visualizing knowledge graphs — https://www.yfiles.com/resources/how-to/guide-to-visualizing-knowledge-graphs | Start with 20–50 nodes, progressive disclosure |
| W5 | InfraNodus demo, reverse-engineered with REA — `sources/web/rea_infranodus/FINDINGS.md` | Exact client-side rules (rating, latent topics, gaps, gateways) |
| W6 | GitHub: noduslabs/infranodus (old version, personal-use licence), noduslabs/infranodus-obsidian-plugin (AGPL-3.0), infranodus/datasets, infranodus/mcp-server-infranodus (MIT), infranodus/skills (text CC-BY-4.0) — copies in `sources/web/infranodus_github/` | Original rating rule; state-specific interventions |
| W7 | Literature-mapping tools: Connected Papers, Litmaps, ResearchRabbit, Inciteful (review pages, 2026) | Path between two items (Inciteful), time axis and alerts (Litmaps), collections (ResearchRabbit) |
| W8 | ResearchRabbit app, used with the user's account (2026-11-23, one seed: Paranyushkin 2019) | Seed → Grow → Analyze loop; map with x = publication date, y = citations, seeds marked, lines = citations; Grow from "Combined Citation Network", "Cites of Seeds" or "Refs of Seeds", ranked "Best Connected", 10/20/40 results; Analyze = dot histogram by year of the seeds' extended network (1 267 items) with keyword filters and suggested keywords (RR+); Library with Recently Found, Reading List, Alerts, nested collections, BibTeX and Zotero. Duplicates seen in results (same paper twice). Vendor states no LLM in its core recommendations (review pages, not verified) |

| W9 | Inciteful (incitefulmed.com/academic) — REA capture `ev_172824564c44511723ce8e19f6502b3b1ccfcc592260da356dd80e6b640e99db`; frontend repo inciteful-xyz/inciteful-web (AGPL-3.0), files in `sources/web/rea_litmaps_tools/inciteful/` | Data from OpenAlex; graph of the seeds to depth 2, pruned (~10 000 by default); SQL dashboards: similar = Adamic–Adar + co-citation, important = PageRank, reviews = most citing, authors/venues/institutions = summed PageRank; Literature Connector = paths between two papers (layered layout, node size grows with path count) |
| W10 | Connected Papers — REA capture `ev_101ec4357efc98431e1158b22a7237815738eb9d50fb938d810980eca2280df0`, files in `sources/web/rea_litmaps_tools/connectedpapers/` | ~50 000 candidates per graph, a few dozen kept; similarity from co-citation and bibliographic coupling; force-directed layout; size = citations, colour = year; Semantic Scholar corpus |
| W11 | UI notes and screenshots of all tools — [[08_UI_BENCHMARK]] | Layout, encodings, interactions; ranked list of patterns for our viewer |

## 6. History
- 2026-11-21 — gaps.py written (InfraNodus-style gaps), [[05_IDEA_MAP]] §10.
- 2026-11-23 — methods for lot 1 researched (web, Consensus, REA analysis of the InfraNodus demo, GitHub repositories); this file created.
- 2026-11-23 — Inciteful and Connected Papers analysed with REA; UI benchmark written ([[08_UI_BENCHMARK]]).
- 2026-11-23 — lot 1 implemented (`gaps.analyse()`, panel "Analyse" of graph3d.html, `tools/viz/analyse_panel.js`): diagnosis with our focused threshold, gateways by Burt constraint with sourced paths, bridge community, triad, latent brokers, request for Claude (option A).
- 2026-11-23 — test on gap 1: already checked on 2026-11-21 and merged into [[LEAD-004]]; all 8 current gaps were already checked, so the panel added nothing. Panel removed at the user's request; `gaps.analyse()` kept: `gaps.py` prints bridge community and gateways, read by Claude during `/research-watch ideas`, which now skips gaps already checked in [[05_IDEA_MAP]] §10.
