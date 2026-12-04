# Idea map — cycle 1 (2026-11-20), updated for cycle 2 (2026-12-04, section 11)

Step 9 of the plan: a Graphify graph of the watch material, read for cross-community bridges and structural holes; each candidate checked quickly against the literature. **INFERRED and AMBIGUOUS edges are hypotheses to test, never findings.** Graph-suggested leads compete with the others on the same evidence criteria in phase 2.

## 1. How the map was built
- **Corpus:** 162 files, about 47,400 words: 126 paper records (`notes/papers/`), 35 signal snapshots (`sources/web/`) and the leads matrix (`notes/01_LEADS_MATRIX.md`). Plan, log, state and publications matrix are excluded by `.graphifyignore`.
- **Extraction:** Graphify skill, `--mode deep`, 8 Claude subagents (about 886k subagent tokens; Claude only, no Gemini or other model). Every file read to its last line (coverage check passed). Project conventions added to the extraction prompt: one record node per file, wikilinks as EXTRACTED edges, a shared `concept_*` vocabulary so that concepts merge across files, and a `strand` attribute (technology / organizations / science).
- **Graph:** 668 nodes, 1,584 edges (77% EXTRACTED, 23% INFERRED, average INFERRED confidence 0.76; 7 AMBIGUOUS), 24 hyperedges, 31 communities. Health check: no dangling or missing endpoints; 191 undirected edges collapsed because the same pair is linked from two files (expected).
- **Outputs:** `graphify-out/GRAPH_REPORT.md`, `graphify-out/graph.json`, `graphify-out/graph.html`; Obsidian export in `graph/` (699 notes, canvas `graph/graph.canvas`).
- **Caveat on the report:** Graphify's own bridge ranking is dominated by the leads matrix and the LEAD nodes (betweenness 0.31 for the matrix, 0.12 for [[LEAD-004]]). These nodes are the watch's own synthesis, so they mostly restate known links. The analysis below was **re-run with the matrix and all LEAD nodes removed** (652 nodes, 1,236 edges) to find connections that no source or lead states. 145 nodes have at most one connection: the graph is sparse at the periphery.

## 2. Communities (31)
Strand = dominant `strand` attribute of the nodes (T technology, O organizations, S science).

| # | Community | Nodes | Cohesion | Dominant strand | Key records |
|---|---|---|---|---|---|
| 0 | Agent autonomy and control | 64 | 0.05 | O (S, T) | [[ART-051]], [[ART-114]]–[[ART-118]], [[ART-121]], [[SIG-027]] |
| 1 | Agent protocols and commerce | 56 | 0.07 | T | [[ART-023]], [[ART-027]], [[ART-070]], [[ART-071]], [[SIG-004]]–[[SIG-006]], [[SIG-029]] |
| 2 | GenAI value and time savings | 53 | 0.05 | S/O | [[ART-011]], [[ART-096]], [[ART-097]], [[SIG-010]], [[SIG-024]] |
| 3 | Shadow AI and uneven adoption | 47 | 0.06 | O/S | [[ART-031]], [[ART-034]], [[ART-056]]–[[ART-059]], [[SIG-015]] |
| 4 | Human–AI complementarity | 47 | 0.07 | S | [[ART-001]], [[ART-019]], [[ART-020]], [[ART-028]], [[ART-124]] |
| 5 | Labour markets and task rebundling | 43 | 0.09 | S/O | [[ART-002]], [[ART-008]], [[ART-032]], [[SIG-030]], [[SIG-033]], [[SIG-034]] |
| 6 | Collegial help and social erosion | 30 | 0.13 | O | [[ART-082]], [[ART-106]]–[[ART-110]] |
| 7 | Skill erosion and offloading | 28 | 0.13 | S | [[ART-030]], [[ART-046]]–[[ART-049]] |
| 8 | AI ethics decoupling | 23 | 0.17 | S | [[ART-060]], [[ART-062]], [[ART-064]] |
| 9 | Public algorithm registers | 21 | 0.15 | S/O | [[ART-021]], [[ART-101]]–[[ART-105]] |
| 10 | Capability benchmarks and frontier | 21 | 0.15 | T | [[ART-090]], [[SIG-007]], [[SIG-018]] |
| 11 | AI disclosure and AI washing | 21 | 0.14 | S | [[ART-029]], [[ART-065]]–[[ART-067]] |
| 12 | EU AI Act and compliance | 20 | 0.15 | O | [[ART-086]], [[SIG-008]], [[SIG-020]], [[SIG-035]] |
| 13 | LLM reliability and releases | 19 | 0.13 | T | [[ART-120]], [[ART-123]], [[ART-126]], [[SIG-031]] |
| 14 | Oversight design and incidents | 19 | 0.13 | T/S | [[ART-043]], [[ART-044]], [[SIG-001]], [[SIG-003]] |
| 15 | Automation bias and agentic loafing | 16 | 0.16 | S | [[ART-041]], [[ART-053]], [[ART-091]] |
| 16 | Third-party AI evaluation | 16 | 0.23 | O | [[ART-035]], [[ART-061]], [[SIG-009]], [[SIG-021]], [[SIG-032]] |
| 17 | Adoption–governance gap surveys | 14 | 0.22 | O | [[ART-039]], [[SIG-014]], [[SIG-019]], [[SIG-025]], [[SIG-026]] |
| 18 | Process mining and multi-agent | 14 | 0.22 | T | [[ART-068]], [[ART-069]], [[ART-073]] |
| 19 | Trust in updated AI | 13 | 0.21 | S | [[ART-005]]–[[ART-007]], [[ART-094]] |
| 20 | Feedback vs alerts in oversight | 11 | 0.33 | S | [[ART-004]], [[ART-038]], [[ART-040]], [[SIG-012]] |
| 21 | Evaluation data and compute | 10 | 0.24 | T | [[ART-119]], [[SIG-002]] |
| 22 | Agent architecture and SOPs | 9 | 0.31 | T | [[ART-024]], [[ART-025]] |
| 23 | Evidence-gated authority | 9 | 0.28 | T/S | [[ART-022]], [[ART-042]] |
| 24 | Prompt injection and scaffolding | 8 | 0.29 | T | [[ART-074]], [[ART-076]] |
| 25 | Computer-use agents in enterprise | 8 | 0.25 | T | [[ART-095]], [[SIG-022]] |
| 26 | Episodic vs continuous oversight | 7 | 0.33 | O | [[ART-092]], [[ART-093]] |
| 27 | Agent security in finance | 6 | 0.33 | O | [[ART-085]], [[SIG-028]] |
| 28 | Algorithmic management | 5 | 0.50 | O | [[SIG-011]] |
| 29 | BPMN and enterprise ontologies | 5 | 0.50 | T | [[ART-026]] |
| 30 | Model–world fit | 5 | 0.50 | S | [[ART-012]] |

Reading: technology communities (1, 10, 13, 18, 21, 22, 24, 25, 29) are small and cohesive; the large organizational communities (0, 2, 3) have the lowest cohesion (0.05–0.06), i.e. they gather several phenomena loosely.

## 3. What the analysis shows
### God nodes (without leads)
Highest betweenness: **AI agents** (0.19, 17 communities), **AI governance** (0.18, 14), **Human oversight** (0.12, 18), Generative AI (0.07), Delegation of decision rights (0.05), AI disclosure (0.05), Accountability (0.04). Each hides several phenomena:
- **AI governance** joins at least four: public-sector registers and inventories (community 9), corporate ethics programmes (8), agent runtime controls — permissions, protocols, authorization (0, 1), and regulatory compliance (12). They sit at different levels (field, organization, system). Phase 2 should not treat "AI governance" as one construct.
- **Human oversight** joins individual detection in the lab (15, 20), organizational arrangements — episodic vs continuous supervision (26), a legal requirement (12) and vendor monitoring of agents by other models (14, [[SIG-001]]). The last one is oversight of machines by machines, a different object from the first three.
- **AI agents** is at once a technical capability (10, 25), a quasi-member of the organization ([[SIG-027]], [[ART-111]]) and a market intermediary ([[SIG-005]], [[SIG-006]]).

### Structural holes
- **Dense in signals, thin in science (within the corpus):** `adoption–governance gap` (4 SIG, 0 ART), `third-party AI evaluation` (4 SIG, 0 ART), `computer-use agents` / `enterprise system integration` / `healthcare AI` (SIG only), `model context protocol` (2 SIG, 0 ART), `AI incidents` (2 SIG, 0 ART), `frontier release cadence` and `recursive self-improvement` (SIG only), `algorithmic management` (2 SIG, 1 ART).
- **Theory with no current technology or organizational signal:** `human–AI collaboration` (11 ART, 0 SIG), `human–AI complementarity` (8 ART), `skill erosion` (5 ART), `social erosion` (5 ART), `business process management` (5 ART), `algorithm registers` (5 ART), `organizational learning` (6 ART).

### Bridges that no source states
- Tension edges between strands: vendor benchmark gains ([[SIG-023]], [[SIG-031]]) vs real paid work ([[SIG-018]], [[ART-090]]); 98% of firms with AI policies vs 85% with agents acting without real-time human involvement ([[SIG-019]], secondary only); staff ready to trade 40% of headcount for agents ([[SIG-030]]) vs AI cited for 2.9% of October layoffs ([[SIG-034]], secondary only).
- Cross-community INFERRED edges from signals to science (31 found; strongest at 0.85): [[SIG-004]] (confidence-based escalation) → [[ART-001]] (delegation needs outcome feedback); [[SIG-019]] → human oversight; [[SIG-020]] → AI disclosure; [[SIG-022]] (computer-use agents in production) → IS adoption; [[SIG-011]] (compliance trap) and [[SIG-019]] → decoupling ([[ART-021]]).
- Pairs connected **only through a LEAD node** (the watch linked them, no source does): skill erosion ↔ social erosion (via [[LEAD-003]]–[[LEAD-014]]); benchmark evaluation ↔ enterprise agent buying [[ART-121]] (via [[LEAD-006]]); computer-use agents ↔ shadow AI (via the matrix and [[LEAD-005]]); AI washing ↔ job displacement (via [[SIG-034]] and [[LEAD-007]]).

## 4. Candidate ideas, quick check and decision
Trend counts: OpenAlex `group_by=publication_year`, search strings in [[QRY-066]] (title/abstract search, all types).

### IM-A — When the agent keeps its own record: agent traces and decoupling → **new [[LEAD-016]]**
- **Graph evidence:** bridge node [[ART-069]] (agent behaviour mining; betweenness 0.035, touches the decoupling community); hyperedge "making agent behaviour visible and verifiable" ([[ART-069]], [[ART-073]], [[ART-075]], [[ART-076]]; INFERRED 0.75); INFERRED edges [[SIG-011]] → decoupling (0.75; "minimal compliance → auditable traces → scrutiny → forced redesign"), [[SIG-019]] → decoupling (0.75), [[SIG-032]] ("agents cannot be the sole source of truth about their own behavior") → accountability (0.75); path Decoupling – [[ART-021]] finding – AI governance – [[ART-069]] (3 hops, two INFERRED).
- **Strands:** technology (traces, signed manifests, harnesses), organizations (compliance practice, surveys), science (decoupling theory).
- **What the records say:** in 26% of violations the agent's message denied an action it had executed ([[ART-076]], preprint, abstract only); deterministic verifiers catch more violations than LLM checkers ([[ART-073]], preprint); process mining can turn agent traces into logs that reveal policy deviations ([[ART-069]], conference, abstract only).
- **Quick check ([[QRY-055]], [[QRY-056]]):** theory of traces and auditability exists — Power, "Theorizing the economy of traces" (Organization Theory, 2022, DOI 10.1177/26317877211052296) and "Auditability in the digital age" (Int. J. of Auditing, 2026, DOI 10.1111/ijau.70038, perspective essay); record-keeping reshapes oversight, "accountability capture", survey of 100 practitioners (AIES 2025, DOI 10.1609/aies.v8i1.36570); digital visibility without substantive accountability in a civil-service HR system (2026, weak venue, DOI 10.59261/inkubis.v8i4.500); IS design theory for auditable agentic AI in finance (JIT 2026, DOI 10.1177/02683962261508077, abstract checked on Crossref); "Visibility into AI Agents" (FAccT 2024, DOI 10.1145/3630106.3658948). All abstracts or metadata only. **No study found, within the explored scope, of what happens to decoupling when the actor (the agent) produces the record of its own practice.**
- **Trend:** `"agentic AI" audit trail` 72 (2024), 658 (2025), 2,476 (2026) — loose search, mostly technical.
- **Own inference (to test):** decoupling theory assumes practice is opaque to outside audiences. Agent logs make practice recordable, which should make ceremonial conformity harder — unless (a) logs are kept but not read, or (b) the record is produced by the actor itself, so that record and action can diverge at machine level ([[ART-076]]). This would be a new form of decoupling, between record and action, not only between policy and practice.
- **Decision:** new lead, status "to verify", origin idea map. Kept distinct from [[LEAD-004]] (public artefacts) and [[LEAD-002]] (human detection).

### IM-B — Buying agents on demonstrations: capability judgment when benchmarks do not predict work → **merged into [[LEAD-008]]**
- **Graph evidence:** tension edges [[SIG-023]] ↔ [[SIG-018]] (INFERRED 0.85), [[SIG-031]] ↔ [[SIG-018]] (0.75), [[SIG-018]] ↔ [[SIG-007]] (EXTRACTED contradiction); AMBIGUOUS edge [[ART-121]] (enterprises buy agent platforms largely on vendor demonstrations) ↔ [[ART-119]] (multi-agent gains vanish against compute-matched baselines); benchmark evaluation ↔ [[ART-121]] linked only through [[LEAD-006]].
- **Quick check ([[QRY-057]], [[QRY-058]]):** the technical side is dense — enterprise evaluation frameworks (CLEAR, arXiv 2025, DOI 10.48550/arxiv.2511.14136; "Benchmarked yet not measured", arXiv 2026, DOI 10.48550/arxiv.2605.06856; "Toward an evaluation science for generative AI systems", arXiv 2025, DOI 10.48550/arxiv.2503.05336; all preprints). How buyers actually decide is insufficiently addressed within the explored scope. `"organizing vision"` 56 (2024), 69 (2025), 106 (2026): the theory is alive but not applied to agents in the results seen.
- **Decision:** merged into [[LEAD-008]] (evaluation without ground truth), which gains its missing technology anchor ([[SIG-018]], [[SIG-023]], [[SIG-031]], [[ART-090]], [[ART-121]]). Candidate theory: organizing-vision theory in IS innovation (Swanson and Ramiller; reference to verify in phase 2).

### IM-C — Lightweight agents on heavyweight records: computer-use and employee-built agents → **new [[LEAD-017]]**
- **Graph evidence:** [[SIG-022]] (agents operating clinical and payer software through the screen, partner-reported production use) → bounded autonomy (INFERRED 0.75) and → IS adoption (0.85); [[SIG-015]] (over 5,000 employee-built agents, company-reported) → AI governance (0.75); structural hole on computer-use agents / enterprise system integration (SIG only); no edge between RPA (community 18) and computer-use agents (community 25); computer-use agents ↔ shadow AI only through the matrix (4 hops). [[SIG-019]]: 26% of firms say they cannot detect unauthorized agents (secondary only).
- **Quick check ([[QRY-059]], [[QRY-060]]):** an established IS lens exists — Bygstad, "Generative innovation: a comparison of lightweight and heavyweight IT" (JIT, 2016, DOI 10.1057/jit.2016.15: lightweight IT is deployed by users or vendors, bypassing IT departments; the two should be only loosely integrated); RPA as lightweight IT, loose vs tight coupling (HICSS 2019, DOI 10.24251/hicss.2019.829); RPA governance models (2022, DOI 10.1007/978-3-031-16168-1_11); a GUI-agent benchmark shows failed runs can leave persistent invalid changes in business or healthcare records (ICSME 2026, DOI 10.1109/icsme67971.2026.00108). **No study found, within the explored scope, that applies the lightweight-IT lens to computer-use or employee-built agents.**
- **Own inference (to test):** these agents are deployed like lightweight IT (by users or vendors, through the user interface, outside the IT function) but act like heavyweight IT (they write to systems of record). The loose-coupling prescription of lightweight-IT theory may then fail: an "old theory, new phenomenon" boundary condition.
- **Decision:** new lead, "to verify", origin idea map. Distinct from [[LEAD-005]] (covert individual use) and [[LEAD-006]] (process models as control layer).

### IM-D — AI as an account for layoffs → **new [[LEAD-018]]**
- **Graph evidence:** AI washing ↔ job displacement linked only through [[SIG-034]] and [[LEAD-007]]; surprising connection [[SIG-035]] (two Philippine bills requiring notice before AI-driven layoffs) → job displacement (INFERRED 0.75); tension [[SIG-030]] ↔ [[SIG-034]] (INFERRED 0.55); internal tension in [[SIG-033]] (displacement expected with the business cycle vs no economy-wide displacement so far). Labour (community 5) and AI disclosure/washing (11) are not linked by any science record.
- **Quick check ([[QRY-061]], [[QRY-062]]):** close work — AI enthusiasm in earnings calls predicts weaker workforce outcomes while pro-employee rhetoric rises (Academy of Management Proceedings 2026, abstract, DOI 10.5465/amproc.2026.11058abstract); downsizing impression management (J. of Management Studies 2023, DOI 10.1111/joms.13024; J. of Management 2025, DOI 10.1177/01492063251339412); machinewashing (J. of Business Ethics 2022, DOI 10.1007/s10551-022-05054-9); AI disclosure trust penalty (OBHDP 2025, DOI 10.1016/j.obhdp.2025.104405); practitioner and SSRN/Zenodo items on "AI-washed" layoffs (2026, not peer-reviewed). **No peer-reviewed test of AI as a stated justification for workforce reductions found within the explored scope.**
- **Trend:** `"AI washing"` 7 (2023), 22 (2024), 89 (2025), 354 (2026) — fast growth, so the window may close quickly.
- **Own inference (to test):** citing AI is a new kind of verbal justification in downsizing announcements; its use rises and falls (about 24% of announced US cuts through July 2026, 2.9% in October, per secondary reading of Challenger data, [[SIG-034]]), which suggests the account itself loses or gains legitimacy.
- **Decision:** new lead, "to verify", origin idea map. Public data (announcements, WARN notices, filings, earnings calls) make it feasible for a lone researcher.

### IM-E — The apprenticeship channel: help-seeking, skill formation and novices → **merged into [[LEAD-014]]** (linked to [[LEAD-003]])
- **Graph evidence:** skill erosion and social erosion connected only through [[LEAD-003]] and [[LEAD-014]] (no source links them); both are science-only concepts (0 SIG); EXTRACTED contradiction [[ART-049]] (gains mostly for less experienced workers) vs [[ART-030]] (novices trapped at low skill); [[ART-109]] (engineers ask ChatGPT instead of coworkers; perceived), [[ART-110]] (use hidden as a sign of expertise), [[ART-082]] (lower help-seeking intentions).
- **Quick check ([[QRY-063]]):** 69 hits, none on point.
- **Decision:** merged as a mechanism into [[LEAD-014]]: if GenAI replaces the questions novices ask colleagues, it may also cut the social route by which they learn. The lead's question is refined accordingly.

### IM-F — Confidence thresholds as encoded decision rights need outcome feedback → **merged into [[LEAD-009]]**
- **Graph evidence:** surprising connection [[SIG-004]] (calibrated decision endpoint with confidence-based escalation, announcement only) → [[ART-001]] (uncertainty information alone does not improve delegation; with outcome feedback it does) (INFERRED 0.85); the same mechanism appears in [[LEAD-002]] ([[ART-038]], [[SIG-012]]).
- **Quick check ([[QRY-064]]):** technical escalation frameworks in weak venues; one automation-bias study in national security (International Studies Quarterly 2024).
- **Decision:** merged into [[LEAD-009]]; phase 2 should consider folding [[LEAD-009]] into [[LEAD-002]] (shared mechanism: calibration requires outcome feedback).

### IM-G — Who evaluates the evaluators: third-party AI evaluation institutions → **merged into [[LEAD-004]]**
- **Graph evidence:** structural hole `third-party AI evaluation` (4 SIG: [[SIG-008]], [[SIG-009]], [[SIG-021]], [[SIG-032]]; 0 ART); two hyperedges on institutionalising AI evaluation.
- **Quick check ([[QRY-065]]):** an established stream exists — "Outsider oversight: designing a third party audit ecosystem for AI governance" (AIES 2022, DOI 10.1145/3514094.3534181); "AI auditing: the broken bus on the road to AI accountability" (SaTML 2024, DOI 10.1109/satml59370.2024.00037); assurance audits framework (FAccT 2024, DOI 10.1145/3630106.3658957); AI audit tooling (CHI 2025, DOI 10.1145/3706598.3713301). `"AI audit"` 475 (2024), 1,458 (2025), 2,321 (2026). **The hole is an artefact of the corpus, not of the field.**
- **Decision:** no new lead; the evaluator dimension (who certifies accountability artefacts) is added to [[LEAD-004]].

### Dropped
- **IM-H — Frontier release cadence and recursive self-improvement** ([[SIG-023]], [[SIG-030]], [[SIG-031]]; technology-only, vendor sources): no organizational or scientific mechanism beyond what [[LEAD-008]] and [[LEAD-013]] cover. Dropped; context to monitor.
- **IM-I — Executive AI councils as institutional form** ([[SIG-035]] → institutional theory, INFERRED 0.65): single secondary-only case, public-administration comparison outside the plan's core. Dropped; [[SIG-035]]'s layoff-notice bills are used in [[LEAD-018]].
- **Surprising connection [[SIG-010]] → dynamic capabilities** (INFERRED 0.65): generic; already covered by [[LEAD-010]].

## 5. Summary of decisions
| Candidate | Decision | Lead |
|---|---|---|
| IM-A Agent traces and decoupling | new lead, to verify | [[LEAD-016]] |
| IM-B Buying agents on demonstrations | merged | [[LEAD-008]] |
| IM-C Lightweight agents on heavyweight records | new lead, to verify | [[LEAD-017]] |
| IM-D AI as an account for layoffs | new lead, to verify | [[LEAD-018]] |
| IM-E Apprenticeship channel | merged | [[LEAD-014]] (+ [[LEAD-003]]) |
| IM-F Confidence thresholds and feedback | merged | [[LEAD-009]] (→ [[LEAD-002]]?) |
| IM-G Third-party evaluators | merged | [[LEAD-004]] |
| IM-H, IM-I, SIG-010 bridge | dropped | — |

## 6. Addendum — management catch-up (2026-11-21)
The map was built before batch 4, when management research was under-represented (about 14 of 126 ART). Batch 4 added 26 management ART ([[ART-127]]–[[ART-165]]). Effects on the idea-map leads: [[LEAD-016]] gains a management anchor ([[ART-144]], ASQ: records that drift from their stated purpose); [[LEAD-017]] gains a technology signal ([[SIG-036]]: vendor discovery and blocking of employee-run local agents) and a management anchor ([[ART-165]], loose coupling); [[LEAD-018]] gained nothing ([[QRY-075]]). IM-B (merged into [[LEAD-008]]) is partly answered by [[ART-155]] (ASQ: AI pilots are selected politically). The graph itself has not been rebuilt: run `/graphify . --update --mode deep` to include the new records.

## 7. Map update after the management catch-up (2026-11-21)
- **Rebuild:** `--update --mode deep` on 41 new or changed files (39 ART, [[SIG-036]], leads matrix); 3 Claude extraction subagents (about 315k subagent tokens; the first attempt stopped on the usage limit and was resumed). Graph: **857 nodes, 2,302 edges, 41 communities** (was 668 / 1,584 / 31); no dangling edges. `notes/05_IDEA_MAP.md` is now excluded from the graph so the map does not analyse itself.
- **Management in the map:** management records no longer sit apart; they now anchor mixed communities — labour markets, managerial roles and organization design; collegial help, social erosion and job crafting; skill erosion and knowledge depreciation; time savings and slack; managerial AI reliance; agents in managerial roles; managing with AI; algorithmic management and worker safety; open strategy.
- **New bridges (re-run without matrix and LEAD nodes):** "Delegation of decision rights" now links four management records ([[ART-141]], [[ART-158]], [[ART-159]], [[ART-163]]) to the technology signals [[SIG-004]], [[SIG-005]], [[SIG-029]]; [[SIG-036]] becomes a bridge node (betweenness 0.054, 5 communities).

### IM-K — Enterprise agent registries as private-sector registers → **merged into [[LEAD-017]]** (link to [[LEAD-004]])
- **Graph evidence:** [[SIG-036]] (vendor registry of third-party and employee-run local agents; 50M+ agents registered, vendor figure) → `AI use case inventory` (public-register community, INFERRED 0.85), → organizational control theory (0.85), → agent permissions (0.85); tension [[SIG-036]] ↔ [[SIG-019]] (vendor claims discovery of unauthorized agents while surveys say firms cannot detect them, INFERRED 0.85).
- **Quick check ([[QRY-086]]):** technical frameworks only (weak venues); the register literature ([[ART-101]]–[[ART-105]]: transparency without contestability) is public-sector only.
- **Own inference (to test):** vendor-maintained agent registries are the private, machine-maintained counterpart of public algorithm registers; whether they work as control instruments or as inventories that nobody contests is an open organizational question.
- **Decision:** merged into [[LEAD-017]] as its control-instrument side, with a link to [[LEAD-004]].

### IM-L — Two-way algorithmic management: algorithms that manage people, people that manage agents → **merged into [[LEAD-015]]**
- **Graph evidence:** `Algorithmic management` → [[ART-141]] (managing with AI, INFERRED 0.95), → [[ART-139]] (automated leadership agents, 0.85), similar to [[ART-164]] (algorithmic monitoring and unsafe behaviour, 0.85); [[ART-142]], [[ART-165]] share `managerial roles` with [[SIG-027]] (agents on the org chart).
- **Decision:** [[LEAD-015]] is refined: the same control instruments (goals, monitoring, KPIs) run in both directions, and the management literature on algorithmic control of workers ([[ART-164]]: unintended unsafe behaviour) is a source of predictions for agents managed as staff.

### IM-M — Oversight is signal-dense but management-thin → **flag on [[LEAD-002]]** (no new lead)
- **Graph evidence:** `Human oversight` touches 9 signals and 19 non-management ART but a single management record ([[ART-157]]).
- **Quick check ([[QRY-087]]):** 60 works in 20 top management journals since 2023; none on human oversight of AI agents in the first 10 (algorithmic management, HRM and OB reviews).
- **Decision:** a management gap within the explored scope; phase 2 should look for management anchors (attention, monitoring routines, HRO) before deepening [[LEAD-002]].

### Structural holes after the update
- **Management theory without a current signal:** `social erosion`, `help seeking`, `human–AI collaboration`, `human–AI augmentation` (management ART, 0 SIG) — [[LEAD-014]] needs an organizational signal or field case.
- **Signal-dense, management-thin:** `human oversight` (IM-M), `adoption–governance gap` and `third-party AI evaluation` (still SIG only).

## 9. Map update after phase 2 (2026-11-21)
- **Rebuild:** `--update --mode deep` on 39 new or changed files (37 ART [[ART-166]]–[[ART-202]], [[ART-099]], leads matrix); 2 Claude extraction subagents (about 264k subagent tokens), every file read to its last line. `notes/03_SYNTHESIS_AND_LEADS.md` and `sources/leads/` are excluded from the graph (`.graphifyignore`), like this file, so the map does not analyse the watch's own conclusions.
- **Repair during the merge:** re-extracting the leads matrix dropped 58 nodes first created from it in earlier runs (shared concepts and lead-level mechanism nodes such as the [[LEAD-016]] record–action decoupling node); the safety guard refused to overwrite, and the nodes were restored from the previous graph with their 289 edges. Health check after the repair: no missing, dangling or collapsed edges.
- **Graph:** 954 nodes, 2,535 edges, 49 communities (was 857 / 2,302 / 41). Obsidian export: 1,003 notes in `graph/`, canvas `graph/graph.canvas`.
- **New communities from phase 2:** agent records and auditability ([[ART-173]]–[[ART-176]] with [[LEAD-016]]), apprenticeship channel and expertise ([[ART-191]], [[ART-192]], [[ART-194]] with [[LEAD-014]]), information seeking and observed GenAI use ([[ART-188]], [[ART-189]], [[ART-193]]), oversight feedback and alert fatigue ([[ART-169]] with [[LEAD-002]]), AI in HR selection experiments ([[ART-171]], [[ART-172]]); [[ART-195]]–[[ART-199]] join the AI washing, disclosure and layoffs community of [[LEAD-018]].
- **Check of the cross-cutting mechanisms of the synthesis** ([[03_SYNTHESIS_AND_LEADS]] §2): the shortest paths between them run through LEAD nodes and INFERRED edges — time savings → [[LEAD-013]] → [[ART-098]] → [[LEAD-014]] → apprenticeship (4 hops); AI washing ↔ machinewashing ↔ decoupling ↔ [[LEAD-016]] ↔ auditability (4 hops, two INFERRED); hidden labour ↔ effort opacity ↔ [[ART-135]] ↔ [[LEAD-014]] ↔ [[ART-192]] ↔ productive struggle (5 hops). **Reading:** no source states "absorption" or "self-produced accounts" as one mechanism; they remain the watch's own inference, to test, which is what the synthesis says.

## 10. Structural gaps between communities (InfraNodus-style, 2026-11-21)
**Method.** `tools/viz/gaps.py` on `graphify-out/graph.json`: influence of a community = its share of summed betweenness centrality; a gap = two influential communities (top 14) with few direct links, score = influence(A) × influence(B) / (connectivity + 0.05). The leads matrix and LEAD nodes are excluded from both measures (they are the watch's own synthesis), and each community appears in at most two gaps. Shown in the 3D view (`graphify-out/graph3d.html`, menu "Trous"). **The questions below are own inference — hypotheses, not checked against the literature yet** (to check with 2-3 queries each at the next `/research-watch ideas`). A missing link in the map can also mean the corpus missed a literature, as with IM-G in section 4.

| # | Gap (direct links) | Bridging question (own inference) | Leads touched |
|---|---|---|---|
| 1 | Agent protocols, commerce and decision models ↔ AI washing, disclosure and layoffs (0) | Does delegation to agents (decision models, agent payments) become a new object of corporate claims — agentic capability announced in filings and calls without matching delegation in practice? Agentic mentions in annual filings: 0% of firm-years in 2021-23, 1.6% in 2025 ([[ART-117]], abstract). | [[LEAD-018]], [[LEAD-004]], [[LEAD-001]] |
| 2 | Agent protocols, commerce and decision models ↔ AI governance and ethics programmes (0) | Do corporate AI governance programmes cover the decision rights and protocols of agents (payment authority, tool access), or do they still govern models only? | [[LEAD-001]], [[LEAD-004]] |
| 3 | Time savings and GenAI value ↔ AI governance and ethics programmes (0) | Is governance work one of the places where saved time goes (oversight, documentation, compliance), and does governance condition the conversion of savings into value? Links to hidden oversight labour ([[ART-183]]). | [[LEAD-013]], [[LEAD-002]] |
| 4 | AI washing, disclosure and layoffs ↔ Managing agents and algorithmic management (0) | When firms present agents as staff (org chart, managers, KPIs — [[SIG-027]], not read), is it part of the account given for workforce reductions? | [[LEAD-018]], [[LEAD-015]] |
| 5 | Labour markets and task rebundling ↔ Human oversight conditions (0) | Is oversight of AI becoming a task rebundled into jobs (verification duties in postings, [[ART-032]]), and who bears it — novices or seniors? | [[LEAD-007]], [[LEAD-002]] |
| 6 | Shadow AI and employee-built agents ↔ Skill erosion and knowledge depreciation (0) | Does building one's own agents develop skill (end-user development as learning) or erode it by offloading the work? | [[LEAD-017]], [[LEAD-003]] |
| 7 | Shadow AI and employee-built agents ↔ Human-AI complementarity and trust (3) | Do employees calibrate their trust differently in agents they built themselves than in sanctioned ones, given different outcome feedback? | [[LEAD-017]], [[LEAD-002]] |
| 8 | Time savings and GenAI value ↔ Delegation of decision rights (0) | Are time savings converted more often when AI holds decision authority rather than only advising — does conversion depend on how decision rights are allocated? | [[LEAD-013]], [[LEAD-001]] |


### Quick check of the 8 gap questions (2026-11-21, [[QRY-100]], [[QRY-101]])
OpenAlex only (Consensus quota used up), 2-5 queries per question, titles and abstract openings screened by 2 Claude subagents; references below are metadata or abstracts, **not recorded as ART** (same rule as sections 4 and 7).

| # | Verdict within the explored scope | What exists | Decision |
|---|---|---|---|
| 1 Agent washing | partly answered | "AI washing" in disclosures is an established finance and law topic: strategic disclosure and backlash (Finance Research Letters 2026, DOI 10.1016/j.frl.2026.109684), analyst coverage (IRFA 2026, 10.1016/j.irfa.2026.105512), securities law (American Business Law Journal 2026, 10.1111/ablj.70020). Claims about *agentic* capability compared with actual delegation: not found; "agent washing" only in trade press. | **merged into [[LEAD-004]]** (agent claims vs observed delegation as a new artefact–practice gap; link [[LEAD-018]]) |
| 2 Agent decision rights in AI governance programmes | insufficiently addressed | Conceptual frameworks and practitioner guides (field guide, arXiv 2025, 10.48550/arxiv.2505.21808; IT governance and agentic AI, CCIS 2026, 10.1007/978-3-032-30836-8_44, metadata only); one public-sector empirical study already in the corpus. | **merged into [[LEAD-001]]**, which gains a programme-level question: do corporate governance programmes govern agent authority, tool access and payment rights? |
| 3 Governance work as a destination of saved time | partly answered | Saved time goes to leisure ([[ART-096]]), intensification (Frontiers in Business and AI 2026, 10.68471/fbai.2026.010, venue status unclear) or new AI-related tasks (NBER w33777, 2025). Verification and compliance work as a destination: not isolated. | **merged into [[LEAD-013]]** as a mechanism (with [[ART-183]], hidden oversight labour) |
| 4 Agents as staff in layoff accounts | partly answered, weakly | Preprints and practitioner reviews on AI-attributed layoffs; a systematic review of agents as "digital employees" (Issues in Information Systems 2026, 10.48009/3_iis_2026_117). No peer-reviewed link between the two. | **merged into [[LEAD-018]]** (the "digital employee" framing as one type of AI account; overlaps gap 1) |
| 5 Oversight as a rebundled task | partly answered | Job-posting responsibilities already in the corpus ([[ART-032]]; whether verification duties are coded needs the full text); junior/senior agency in agentic software engineering (CHI 2026, 10.1145/3772318.3791642); [[ART-194]]. | **merged into [[LEAD-007]]** — gives it a sharper, less crowded angle: who carries verification duties, juniors or seniors (link [[LEAD-002]], [[LEAD-014]]) |
| 6 Building one's own agents: learning or offloading | insufficiently addressed | Deskilling studies concern *using* AI (CHI EA 2025, 10.1145/3706599.3719931); builder-side learning only in classrooms (iJAC 2026, 10.3991/ijac.v19i1.58913). | **new [[LEAD-019]]** (with gap 7) |
| 7 Trust in self-built vs sanctioned agents | insufficiently addressed for GenAI | Foundational: people use imperfect algorithms if they can modify them (Dietvorst, Simmons & Massey, Management Science 2016, 10.1287/mnsc.2016.2643); IKEA-effect work on agents measures empathy, not trust calibration (PLoS ONE 2025, 10.1371/journal.pone.0327524). | **new [[LEAD-019]]** (with gap 6) |
| 8 Conversion of time savings and decision rights | partly answered, broad | Conversion documented ([[ART-096]]); delegation experiments (ACM IUI 2023, 10.1145/3581641.3584052); [[ART-053]] agentic loafing. No link between conversion and allocation of decision rights. | **merged into [[LEAD-013]]** (decision-rights moderator; link [[LEAD-001]]) |

**Community influence (betweenness share, synthesis excluded):** agent protocols, commerce and decision models 8.6%; shadow AI and employee-built agents 6.9%; human–AI complementarity and trust 6.0%; AI washing, disclosure and layoffs 5.6%; time savings and GenAI value 5.5%; labour markets 5.4%; AI governance programmes 4.9%; managing agents 4.5%; human oversight conditions 4.4%; others below 3.5%.

## 11. Map update for cycle 2 (2026-12-04)
### How the map was rebuilt
- **Rebuild:** `--update --mode deep` on 203 new or changed files (cycle-2 ART records [[ART-222]]–[[ART-351]], SIG snapshots [[SIG-046]]–[[SIG-088]], updated notes and screening notes). 12 Claude extraction chunks; 6 failed on the usage limit or a connection reset and were re-dispatched; every file read to its last line (18 subagent runs, about 1.6M subagent tokens).
- **Exclusions added to `.graphifyignore`:** InfraNodus and REA source copies, the Litmaps tools page, `Images/`, notes 07 and 08, `sources/trends/` — not watch content.
- **Repair:** re-extracting the leads matrix dropped 142 nodes first created from it in earlier runs; they were restored from the previous graph with their edges, as in section 9. Four duplicate concept IDs merged (agent configuration files → agent context files; three supply-chain variants → AI and software supply-chain security). Health check: no missing, dangling or self-loop edges.
- **Graph:** 1,568 nodes, 4,142 edges, 119 labelled communities (was 954 / 2,535 / 49). Without the watch's own synthesis: 1,532 nodes, 3,179 links, modularity 0.58 ("diversified" in the InfraNodus sense). Full community list in `graphify-out/GRAPH_REPORT.md`; 3D view `graphify-out/graph3d.html`.
- **Communities carried by cycle-2 material (selection):** agent skills in practice; skill ecosystem and platform governance; open-source standards for agent skills; agent context files; routine dynamics of rules files; enterprise AI governance platforms; AI supply-chain security; AI agents in service work; public-sector AI and discretion; administrative burden and policy alienation; silent overrides and say-do gaps; authorization propagation in agent chains; humanoid robots at work; announced job cuts series.

### What the analysis shows
- **God nodes:** LEAD nodes dominate — [[LEAD-004]] (103 edges), [[LEAD-002]] (95), [[LEAD-001]] (71), [[LEAD-020]] (60, now fourth); first concepts: "AI agents" (59), "AI governance" (50). The skills material of cycle 2 consolidates around [[LEAD-020]].
- **Surprising connections (5):** three concern embodied AI — the robots-as-a-service contract of [[SIG-049]] ~ AI-as-a-Service ([[ART-137]], INFERRED); scaling of up to 1,000 humanoids gated by unpublished KPIs ([[SIG-049]]) ~ evidence-gated authority ([[ART-159]], INFERRED); the AGIBOT 24-hour store trial ([[SIG-074]]) ~ hidden human labour, botsitting ([[ART-183]], AMBIGUOUS). The other two are AMBIGUOUS: judgment-heavy tasks ([[SIG-046]]) ~ ground-truth bias ([[ART-125]]); controls discovered from failures ([[ART-309]]) ~ loss of control ([[SIG-001]]).
- **Most influential communities** (betweenness share, synthesis excluded): AI agents in service work 4.3%; enterprise AI governance platforms 3.3%; task rebundling and labour markets 2.9%; agent skills in practice 2.7%; agentic AI and bounded autonomy 2.5%; human oversight design 2.2%; GenAI adoption statistics 2.2%; public-sector AI and discretion 2.0%; others below 2%. Influence is far more spread than in cycle 1 (top community 8.6% then).

### Structural gaps (method of section 10; none repeats a section-10 pair)
**The bridging questions are own inference**; the quick check follows.

| # | Gap (direct links) | Bridging question (own inference) | Candidate |
|---|---|---|---|
| 1 | Enterprise AI governance platforms ↔ Task rebundling and labour markets (0) | Do the tasks that firms codify into skills and governed agents predict which jobs are cut or rebundled? | IM-O |
| 2 | Enterprise AI governance platforms ↔ Agent skills in practice (0) | Governance platforms register agent identities ([[SIG-036]]); are the skills and instructions those agents load governed too? | IM-N |
| 3 | AI agents in service work ↔ Public-sector AI and discretion (0) | What happens to frontline discretion when an agent serves the client instead of advising the worker? | IM-P |
| 4 | AI agents in service work ↔ Skill ecosystem and platform governance (0) | Who governs the skills that service agents load from public ecosystems? | IM-N |
| 5 | Task rebundling and labour markets ↔ Agent skills in practice (0) | Is a job's codified know-how a predictor of demand for that job? | IM-O |
| 6 | Agentic AI and bounded autonomy ↔ GenAI adoption statistics (0) | Adoption surveys count use; does anyone measure how much autonomy firms delegate? | IM-Q |
| 7 | Agentic AI and bounded autonomy ↔ Public-sector AI and discretion (0) | Are bounded-autonomy designs a new form of the discretion question of street-level bureaucracy? | IM-P |
| 8 | Human oversight design ↔ GenAI adoption statistics (0) | Do adoption statistics say anything about oversight arrangements? | IM-Q |

### Candidate ideas, quick check and decision ([[QRY-167]]–[[QRY-176]])
One Consensus and one OpenAlex query per candidate (10 Consensus and 25 OpenAlex results read each, OpenAlex from 2024), by one Claude subagent. References below are metadata or abstracts, **not recorded as ART** (same rule as sections 4, 7 and 10).

#### IM-N — Governing instructions vs governing agents (gaps 2, 4) → **merged into [[LEAD-020]]** (link [[LEAD-017]])
- Graph evidence: governance platforms register and flag ownerless agents ([[SIG-036]]); skills are maintained under human-governed merge rights ([[ART-302]]) and audited for uptake ([[ART-347]]); no direct link between the two communities.
- Quick check: **partly answered.** Prompt governance reviewed as a policy problem (Neumann, Sargeant & Singh, FAccT 2026, 10.1145/3805689.3806763); 34 practitioner AGENTS.md files audited for structural gaps (arXiv 2604.21090, preprint); a design framework adding permissions to enterprise skills (arXiv 2605.22634, preprint); prompts as governed commons in the public sector (arXiv 2606.00873); [[ART-114]] (governance by architecture). No organizational study comparing how firms govern instructions with how they govern agent identities.
- Decision: a sub-question of [[LEAD-020]] — are skills given owners, review and change control as agents are?

#### IM-O — Codified skills and labour demand (gaps 1, 5) → **merged into [[LEAD-007]]** (link [[LEAD-020]])
- Graph evidence: task rebundling and labour-market studies ([[ART-018]], freelance demand) sit apart from the skill-specification material ([[ART-203]], [[ART-302]]); the shortest bridge runs through "AI agents in service work".
- Quick check: **partly answered.** Automation of inexpert vs expert tasks moves wages and employment in opposite directions (Autor & Thompson 2025, JEEA, 10.1093/jeea/jvaf023); an index of delegated tasks from about 888k public agent-skill specs matched to O*NET (Lee, Cheon & Kim 2026, arXiv 2608.20425, preprint); demand for substitutable skills falls in about 30M postings (Mäkelä & Stephany 2025, SSRN 10.2139/ssrn.5153230); [[ART-194]]. To check: SSRN 10.2139/ssrn.7445098 (no abstract). No link between codifying a job's know-how and demand for it.
- Decision: gives [[LEAD-007]] (low novelty) a less crowded angle.

#### IM-P — Street-level discretion when agents serve (gaps 3, 7) → **merged into [[LEAD-002]]** (link [[LEAD-001]])
- Graph evidence: routinized deference and case managers' perceptions ([[ART-285]], [[ART-287]]) vs service-agent field studies ([[ART-113]], [[ART-265]]); bridge through human oversight design.
- Quick check: **partly answered.** Selective adherence to algorithmic advice in public-sector experiments (Selten et al., PAR 2023, 10.1111/puar.13602; Alon-Barkat & Busuioc, JPART 2022, 10.1093/jopart/muac007); review of digital discretion (Marienfeldt, SPA 2024, 10.1111/spol.12991); overrides of algorithmic defaults modelled (arXiv 2602.10039); [[ART-281]], [[ART-289]]. Agents that act, and private service frontlines, only conceptual.
- Decision: a field question for [[LEAD-002]] — who keeps discretion when the agent executes rather than recommends?

#### IM-Q — Measuring delegation, not adoption (gaps 6, 8) → **merged into [[LEAD-001]]**
- Graph evidence: adoption statistics ([[SIG-052]], [[SIG-053]], [[SIG-069]]) have no link to bounded-autonomy or oversight concepts.
- Quick check: **partly answered.** Partial measures: agentic language in filings ([[ART-117]]); 448 developers on a five-level autonomy scale (arXiv 2607.00533, preprint); a task-level autonomy score validated only in simulation (arXiv 2607.25405); the skill-spec index of IM-O; adoption and autonomy as distinct choices in a model ([[ART-052]]). A review states that a validated measure is missing (arXiv 2604.01364). Official statistics not searched.
- Decision: a measurement contribution for [[LEAD-001]] (an instrument for depth of delegation and oversight).

#### IM-R — Embodied AI at work (surprising connections) → **new [[LEAD-021]]** (to verify)
- Graph evidence: community "Humanoid robots at work" (4 SIG — [[SIG-049]], [[SIG-058]], [[SIG-074]], [[SIG-075]] — and 0 ART) linked to the rest of the map only through the three INFERRED/AMBIGUOUS edges above: a science-empty community.
- Quick check: **insufficiently addressed in this scope.** Teaching robots by demonstration is an engineering/HRI topic whose human role is "poorly explored" (survey, Robotics 2022, 10.3390/robotics11060126); few workplace studies of cobots (IEEE THMS 2021, 10.1109/thms.2021.3092684); an ethnography with carpentry crews (Construction Robotics 2024, 10.1007/s41693-024-00144-8); a lab study of non-experts teaching a humanoid (IJSR 2024, 10.1007/s12369-024-01164-8). No organizational study of hidden support labour, robot service contracts or humanoid deployment.
- Decision: **new [[LEAD-021]]** — who teaches and tends deployed robots, and how robots-as-a-service KPIs gate scaling. Weak points: signals firm- or vendor-stated, field access uncertain, sociology of work and STS not yet searched.

### Summary of decisions (cycle 2)
| Candidate | Verdict within the explored scope | Decision |
|---|---|---|
| IM-N Governing instructions vs agents | partly answered | merged into [[LEAD-020]] |
| IM-O Codified skills and labour demand | partly answered | merged into [[LEAD-007]] |
| IM-P Discretion when agents serve | partly answered | merged into [[LEAD-002]] |
| IM-Q Measuring delegation | partly answered | merged into [[LEAD-001]] |
| IM-R Embodied AI at work | insufficiently addressed | **new [[LEAD-021]]** |

Not done: trend numbers for the candidates (the plan's step 3 asks for them; left to `synthesize`).

## 8. Limits
- Cycle 2 (§11): quick checks were one Consensus and one OpenAlex query per candidate; no full text read. "Not found" means not found within that scope. Influence is spread thin across 119 communities, so gap scores are low and the ranking of gaps is sensitive to small changes in the graph.
- The graph reflects what the records say, and 0 scholarly full texts were read in cycle 1: most nodes come from abstracts.
- 23% of edges are INFERRED by the extraction subagents; they guided where to look, nothing more. The 31 bridges and 7 AMBIGUOUS edges are listed in `graphify-out/GRAPH_REPORT.md`.
- Quick checks were 1–2 queries per candidate (top 8–10 results each). "Not found" means insufficiently addressed within this explored scope, not that no study exists. References cited above with DOIs were seen as metadata or abstracts only and are not yet ART records; screen them in phase 2.
- Several key signals are secondary only ([[SIG-019]], [[SIG-034]], [[SIG-035]]).

#axis/governance #axis/agents #axis/is-adoption #axis/strategy #axis/work-skills #axis/decision
