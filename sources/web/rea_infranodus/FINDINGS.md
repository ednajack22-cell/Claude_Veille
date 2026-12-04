# InfraNodus demo — what the shipped client code does (REA analysis, 2026-11-23)

Target: public demo `https://infranodus.com/demo/infranodus_home_page` (dark, maxnodes=120).
Method: REA `capture_browser_scenario` (headless Chrome, 12 s settle, response bodies kept) →
`export_web_scripts` → static reading of the exported files. No code was executed outside the page load.
Purpose: inform our own idea-map viewer (`tools/viz/gaps.py`, `tools/viz/make_graph3d.py`). Nothing here is copied code;
algorithms are restated in our words. Server-side logic (the current `diversity_score`, server gaps and the
role-tagged insight clusters) is NOT visible and stays unknown.

Evidence: capture `ev_c066af081723e073146d02b9724b9af855a4df6cd21d7ec77ec67950a931a189`,
script export `ev_5cdf3a4d7b9f7915fdcb6a8ea57b86b62e664c89665b69854f5457914a3c731c`.
Files: `document.html` (page with inline, non-minified legacy app code), `scripts2/files/.../980.js` (React UI),
`scripts2/files/isolated/source-37-*.js` (= `index.js`, state store).

## 1. Discourse-structure rating (legacy inline scorer, `polysingularity().calculateScore`)
Inputs: modularity Q (Louvain), % of nodes in the top topic, Shannon entropy of the communities of the
top influential nodes (top nodes chosen by a Jenks natural-breaks cut on betweenness, max 4; entropy capped at 2),
share of nodes in the giant component, per-community summed betweenness.
- "unbalanced" if top node BC ≥ 0.9, or top1/top2 BC ≥ 2, or (top2 ≥ 0.7 and top1 ≥ 0.8), or top community BC / second ≥ 2.5.
- "focusedStructure" if (BC share of the top 2 communities) / (2 / number of communities) > 3.
- Dispersed: not focused, not unbalanced, Q > 0.65, top topic < 50 % of nodes, entropy ≥ 1.5 (or degenerate zero-BC cases).
- Diversified: same but Q ≥ 0.4.
- Focused: 0.2 < Q < 0.4 with entropy ≥ 0.5, or Q > 0.4 with entropy > 0.5 (any top-topic size).
- Biased: everything else.
React fallback (when the server sends no score, `980.js`): Q < 0.2 or top-cluster BC ratio > 0.5 → biased; 0.2–0.4 focused;
0.4–0.6 diversified; ≥ 0.6 dispersed. The "43 %" in the demo badge is Q shown as a percentage.
Entropy labels in the UI: < 0.5 very low, < 0.9 low, ≤ 1.1 medium, > 1.1 high. Degree Gini is also displayed.

Advice attached to each state (UI text): biased → "develop" (hide the 3 most central concepts);
focused → "diversify" (hide the 3 most central concepts); diversified → "explore" (topics view);
dispersed → "connect" (gaps view: weakly connected topic pairs).

## 2. Topics, latent topics
Topics are sorted by BC share (`bcRatio`), then size. The first 4 are "Main Topics", the rest "Latent Topics";
clusters with ≤ 2 nodes beyond position 4 are hidden.

## 3. Gaps and insight clusters
- Initial pair: the two LEAST influential of the shown top-N communities.
- "Show another gap": all pairs of community centroids in the force layout (ForceAtlas2), ignoring clusters < 3 nodes,
  distance × mean weight where weight = clamp(10 / cluster size, 0.5, 2); largest first, skipping the current pair.
  So the client gap is a *layout distance* favouring small clusters, not a link count.
- Current app: insight clusters come from the server (`insight_clusters`, or `insight_clusters_by_target[state]`);
  fallback = first server gap (from/to community), else first and last cluster. A changelog string in the bundle
  says each insight cluster now carries a role: `gap`, `bridge` or `influence`, for the first four gap depths.

## 4. Latent brokers ("conceptual gateways", "entrance points")
Per node: diversity = BC × 10 000 / degree (influence per occurrence); locality = degree² / (BC × 10 000).
Gateways = nodes sorted by that ratio, excluding the Jenks top-influence nodes, first 13.

## 4b. GitHub repositories (read 2026-11-23; copies of the files read are in `sources/web/infranodus_github/`)
- `noduslabs/infranodus` — the old open version (frozen 2020, Node/Neo4j/Sigma). License: "Sustainable Personal Use
  License" (personal, non-commercial, no hosting). Its `PolysingularityLogic.ejs` is the original rating rule: the same
  Q / top-topic / entropy thresholds as §1, WITHOUT the later "unbalanced" and "focusedStructure" tests. Top nodes were
  simply the top 4 by BC (Jenks came later). Confirms §1 is the evolved form of a published rule.
- `noduslabs/infranodus-obsidian-plugin` (AGPL-3.0) — a thin client: it sends the vault text to the InfraNodus API
  (`/api/v1/graphAndStatements?…&optimize=develop`) and renders what comes back (`top_clusters`, `gaps_extracted` with
  from/to community). All analytics are server-side. Using it on this vault would send the watch material to an
  external service and its AI, which the CLAUDE.md "Claude only" rule forbids. UX ideas worth noting: launch the graph
  on a file, a folder, selected files, search results or bookmarks; link [[wikilinks]] that share a paragraph.
- `infranodus/datasets` — sample CSV/GEXF/JSON datasets (surveys, keyword volumes, C. elegans, yeast, arXiv graph-theory
  abstracts). Not on our topic; the GEXF networks could serve as neutral test graphs for `gaps.py`.
- `infranodus/mcp-server-infranodus` (MIT) — tool wrappers over the paid API (generate_content_gaps, develop_latent_topics,
  develop_conceptual_bridges, generate_research_questions…). Server logic not included.
- `infranodus/skills` — skill text under CC-BY-4.0 (code Apache-2.0). `skill-shifting-perspective` gives one
  intervention per state: biased → develop latent/smaller clusters via gateways; focused → expand through gateway
  concepts into adjacent clusters, keep coherence; diversified → bridge the gaps with research questions;
  dispersed → find bridge concepts that reconnect fragments, then synthesise. It needs their MCP server, but the
  strategies themselves can be adapted (with attribution) on top of our own local diagnosis.

## 4c. Obsidian plugin without sending the vault (REA, 2026-11-23)
Question from the user: can the plugin be used without sending vault content to the InfraNodus API and AI?
- Source (`src/settings/*.ts`): two endpoints are user-editable in the plugin settings — "InfraNodus API URL"
  (default `https://infranodus.com`; all analysis calls: `/api/v1/graphAndStatements`, `/api/v1/aiAdvice`,
  `/api/v1/graphAiAdvice`, `/api/v1/aiSearch`, `/api/v1/aiModels`, `/api/v1/userId`) and "InfraNodus Graph URL"
  (default `https://graph.infranodus.com`). The graph itself is NOT drawn by the plugin: `GraphView.tsx` loads
  the Graph URL in an iframe and sends it the graph by `postMessage`.
- REA capture of the hosted viewer `https://graph.infranodus.com/?iframe=true&action=true&app=obsidian`
  (evidence `ev_dfebf25ce6e105ffef9d875a05364456b45276953a290d8730537ecd5d0d74c0`, scripts
  `ev_a37d4abb25d57b1265148a528a63fe4f48f61bbeb759f3a286532b1fcb53031b`, files in `graphviewer/`):
  - observed at load, with no data: PostHog config + `posthog-recorder.js`, surveys, dead-click and web-vitals
    scripts, and a Mixpanel `POST /track` (page view).
  - static, bundle `assets/index-DxEcVT5x.js`: Mixpanel init (`track_pageview`, localStorage; its own session
    recording off, `record_sessions_percent: 0`) and PostHog init (EU host, `person_profiles: identified_only`);
    every UI event is sent to both with context properties.
  - PostHog remote config (`config.js`, observed): session recording ON with `recordCanvas: true` (3 fps),
    `masking: null`, console-log recording on, heatmaps `captureMode: all`.
  - Inference (not observed: the viewer was empty and no `/s/` upload happened in 10 s): once a graph is shown,
    a session recording could carry the canvas and panel text — i.e. vault concepts — to `eu.i.posthog.com`.
- Consequence: pointing only the API URL to a local server is not enough. Local-only use needs (1) a local server
  that answers the plugin's API calls with locally computed results, (2) a viewer that does not phone home
  (local copy with telemetry removed, or our own viewer), (3) the AI features disabled or answered locally.
  The plugin is AGPL-3.0; the hosted viewer bundle carries no licence notice (ask the user before reusing it).

## 5. Applied to our graph (2026-11-23, leads matrix excluded)
Q = 0.61, top-node entropy = 2.00, top topic = 6 % of nodes, 49 communities, top1/top2 BC = 1.16,
top community / second = 1.25 → not unbalanced; but top-2 share / (2/49) = 3.8 > 3 → "focusedStructure" → rating **Focused**.
Caveat: the focused test scales with 1/number of communities; with 49 communities it fires easily.
The rule was tuned for small text graphs (~5–10 clusters); ours needs its own documented threshold.
Done in lot 1 (`gaps.analyse()`): focused only if the top 2 communities hold > 50 % of influence → our graph is **diversified**
(rule and result in notes/07_METHODS_AND_REFERENCES.md §1).
