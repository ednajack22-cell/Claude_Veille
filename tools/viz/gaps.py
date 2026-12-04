"""Structural gaps between communities of the idea map (idea borrowed from InfraNodus).

A gap = two communities that both carry much of the map's bridging influence but have few
direct links between them. Influence of a community = share of the summed betweenness
centrality of its nodes (computed without the watch-synthesis nodes). Each community
appears in at most two gaps, so that one hub community does not take them all. Connectivity is measured WITHOUT the leads matrix and LEAD nodes,
because those are the watch's own synthesis (same rule as notes/05_IDEA_MAP.md).

Used by make_graph3d.py; can also be run alone:  python tools/viz/gaps.py
"""
import json
import math
from collections import Counter
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parents[2]


def is_watch_synthesis(node_id: str) -> bool:
    return node_id.startswith('notes_01_leads_matrix')


def compute(g: dict, top_communities: int = 14, top_gaps: int = 8):
    links = g.get('links') or g.get('edges') or []
    nodes = {n['id']: n for n in g['nodes']}
    G = nx.Graph()
    keep = [n for n in nodes if not is_watch_synthesis(n)]
    G.add_nodes_from(keep)
    G.add_edges_from((e['source'], e['target']) for e in links if e['source'] in G and e['target'] in G)
    bc = nx.betweenness_centrality(G)
    for n in nodes:
        bc.setdefault(n, 0.0)
    total = sum(bc.values()) or 1
    comm = {}
    for nid, n in nodes.items():
        comm.setdefault(n.get('community', -1), []).append(nid)
    names = {c: (nodes[m[0]].get('community_name') or f'Community {c}') for c, m in comm.items()}
    infl = {c: sum(bc[m] for m in mem) / total for c, mem in comm.items()}
    # inter-community links, watch synthesis excluded
    inter = {}
    for e in links:
        a, b = e['source'], e['target']
        if a not in nodes or b not in nodes or is_watch_synthesis(a) or is_watch_synthesis(b):
            continue
        ca, cb = nodes[a].get('community', -1), nodes[b].get('community', -1)
        if ca == cb:
            continue
        key = tuple(sorted((ca, cb)))
        inter[key] = inter.get(key, 0) + 1
    size = {c: len([m for m in mem if not is_watch_synthesis(m)]) for c, mem in comm.items()}
    cand = sorted(infl, key=lambda c: -infl[c])[:top_communities]
    gaps = []
    for i, ca in enumerate(cand):
        for cb in cand[i + 1:]:
            k = inter.get(tuple(sorted((ca, cb))), 0)
            conn = k / math.sqrt(max(size[ca], 1) * max(size[cb], 1))
            score = infl[ca] * infl[cb] / (conn + 0.05)
            gaps.append({'a': ca, 'b': cb, 'an': names[ca], 'bn': names[cb], 'links': k,
                         'conn': round(conn, 3), 'score': score})
    gaps.sort(key=lambda x: -x['score'])
    # diversity: each community appears in at most two gaps (otherwise one hub community takes them all)
    used, picked = {}, []
    for x in gaps:
        if used.get(x['a'], 0) < 2 and used.get(x['b'], 0) < 2:
            picked.append(x)
            used[x['a']] = used.get(x['a'], 0) + 1
            used[x['b']] = used.get(x['b'], 0) + 1
        if len(picked) == top_gaps:
            break
    gaps = picked
    for x in gaps:
        for side in ('a', 'b'):
            mem = sorted((m for m in comm[x[side]] if not is_watch_synthesis(m)), key=lambda m: -bc[m])[:5]
            x[side + 'top'] = [nodes[m].get('label', m) for m in mem]
        x['score'] = round(x['score'] * 1000, 2)
    influence = sorted(({'c': c, 'name': names[c], 'pct': round(100 * infl[c], 1), 'size': len(comm[c])}
                        for c in comm), key=lambda d: -d['pct'])
    return gaps, influence


def _edge_index(g):
    idx = {}
    for e in g.get('links') or g.get('edges') or []:
        key = frozenset((e['source'], e['target']))
        old = idx.get(key)
        if old is None or (old.get('confidence') != 'EXTRACTED' and e.get('confidence') == 'EXTRACTED'):
            idx[key] = e
    return idx


def _path(nodes, idx, ids):
    def step(a, b):
        e = idx.get(frozenset((a, b)), {})
        return {'r': e.get('relation', ''), 'k': e.get('confidence', 'EXTRACTED'),
                'f': e.get('source_file') or '', 'loc': e.get('source_location') or '', 'note': e.get('note') or ''}
    return {'n': [{'id': i, 'l': nodes[i].get('label', i), 'f': nodes[i].get('source_file') or ''} for i in ids],
            'e': [step(a, b) for a, b in zip(ids, ids[1:])]}


def analyse(g: dict, gaps: list, influence: list, n_gateways: int = 6):
    """Lot 1 of the viewer: structure diagnosis, gateways per gap (Burt constraint), bridge community,
    state-dependent triad and latent brokers. Rules and thresholds: notes/07_METHODS_AND_REFERENCES.md."""
    links = g.get('links') or g.get('edges') or []
    nodes = {n['id']: n for n in g['nodes']}
    G = nx.Graph()
    G.add_nodes_from(n for n in nodes if not is_watch_synthesis(n))
    G.add_edges_from((e['source'], e['target']) for e in links if e['source'] in G and e['target'] in G)
    bc = nx.betweenness_centrality(G)
    com = {n: nodes[n].get('community', -1) for n in G}
    parts = {}
    for n in G:
        parts.setdefault(com[n], set()).add(n)
    idx = _edge_index(g)
    infl = {d['c']: d['pct'] / 100 for d in influence}
    names = {d['c']: d['name'] for d in influence}

    # 1. Diagnosis: InfraNodus' published rule (Q, top-topic share, entropy of the top-4 BC nodes' communities)
    # with our own "focused" test: an absolute share of bridging influence, not one scaled by 1/k.
    Q = nx.community.modularity(G, parts.values())
    top4 = sorted(G, key=lambda n: -bc[n])[:4]
    H = min(2.0, -sum(v / 4 * math.log2(v / 4) for v in Counter(com[n] for n in top4).values()))
    top_topic = max(len(p) for p in parts.values()) / G.number_of_nodes()
    ranked = sorted(infl.values(), reverse=True) + [0, 0]
    top2 = ranked[0] + ranked[1]
    b1, b2 = (bc[top4[0]], bc[top4[1]]) if len(top4) > 1 else (1, 0)
    unbalanced = (b2 == 0 or b1 / b2 >= 2) or (ranked[1] == 0 or ranked[0] / ranked[1] >= 2.5)
    focused = top2 > 0.5
    if unbalanced or Q < 0.2:
        state = 'biased'
    elif focused:
        state = 'focused'
    elif Q > 0.65 and top_topic < 0.5 and H >= 1.5:
        state = 'dispersed'
    elif Q >= 0.4 and top_topic < 0.5 and H >= 1.5:
        state = 'diversified'
    elif Q > 0.2 and H >= 0.5:
        state = 'focused'
    else:
        state = 'biased'
    diag = {'state': state, 'Q': round(Q, 3), 'H': round(H, 2), 'top_topic': round(100 * top_topic, 1),
            'top2': round(100 * top2, 1), 'k': len(parts), 'infranodus_focus': round(top2 / (2 / len(parts)), 2),
            'unbalanced': unbalanced, 'nodes': G.number_of_nodes(), 'links': G.number_of_edges()}

    # 2. Per gap: gateway nodes touching both communities, ranked by Burt constraint (low = broker),
    # each with its A - gateway - B path and the justification of every edge; else the shortest A..B path.
    strands = {}
    for n in G:
        strands.setdefault(com[n], Counter())[nodes[n].get('strand') or 'other'] += 1
    for x in gaps:
        A, B = parts.get(x['a'], set()), parts.get(x['b'], set())
        for side in ('a', 'b'):
            x[side + 'strand'] = dict(strands.get(x[side], {}))
        # the 4 most central nodes are generic hubs (e.g. 'Generative AI'): they touch every community
        cands = [n for n in G if n not in top4 and (n in A or any(m in A for m in G[n])) and (n in B or any(m in B for m in G[n]))]
        cons = nx.constraint(G, nodes=cands) if cands else {}
        gw = []
        for n in sorted(cands, key=lambda n: (cons.get(n, 1), -bc[n]))[:n_gateways]:
            pa = n if n in A else max((m for m in G[n] if m in A), key=lambda m: bc[m])
            pb = n if n in B else max((m for m in G[n] if m in B), key=lambda m: bc[m])
            ids = list(dict.fromkeys([pa, n, pb]))
            gw.append({'id': n, 'l': nodes[n].get('label', n), 'c': com[n], 'constraint': round(cons.get(n, 1), 3),
                       'deg': G.degree(n), 'path': _path(nodes, idx, ids)})
        x['gateways'] = gw
        x['shortest'] = None
        if not gw and A and B:
            dist, paths = nx.multi_source_dijkstra(G, A)
            reach = [b for b in B if b in dist]
            if reach:
                x['shortest'] = _path(nodes, idx, paths[min(reach, key=lambda b: dist[b])])
        # bridge community C: most links to both A and B
        best = None
        for c in parts:
            if c in (x['a'], x['b']):
                continue
            la = sum(1 for n in parts[c] for m in G[n] if m in A)
            lb = sum(1 for n in parts[c] for m in G[n] if m in B)
            if min(la, lb) and (best is None or (min(la, lb), infl.get(c, 0)) > (min(best['la'], best['lb']), infl.get(best['c'], 0))):
                best = {'c': c, 'name': names.get(c, f'Community {c}'), 'la': la, 'lb': lb}
        x['bridge'] = best

    # 3. Triad by state (interventions adapted from InfraNodus skills, CC-BY-4.0):
    # diversified/dispersed = bridge the first gap through C; biased/focused = develop the two latent
    # topics most linked to the top topic.
    main = [d['c'] for d in influence[:4]]
    if state in ('diversified', 'dispersed') and gaps and gaps[0]['bridge']:
        x = gaps[0]
        triad = {'role': 'bridge', 'gap': 0, 'c': [x['a'], x['bridge']['c'], x['b']]}
    else:
        top = main[0]
        lat = [d['c'] for d in influence[4:] if len(parts.get(d['c'], ())) > 2]
        lk = lambda c: sum(1 for n in parts[c] for m in G[n] if com.get(m) == top)
        triad = {'role': 'develop', 'gap': None, 'c': [top] + sorted(lat, key=lambda c: -lk(c))[:2]}
    triad['names'] = [names.get(c, f'Community {c}') for c in triad['c']]

    # 4. Latent brokers: influence per link (BC / degree), the 4 most central nodes excluded.
    brokers = sorted((n for n in G if n not in top4 and G.degree(n)), key=lambda n: -bc[n] / G.degree(n))[:13]
    brokers = [{'id': n, 'l': nodes[n].get('label', n), 'c': com[n], 'deg': G.degree(n),
                'div': round(bc[n] * 10000 / G.degree(n), 2)} for n in brokers]
    return {'diag': diag, 'triad': triad, 'brokers': brokers, 'main': main}


if __name__ == '__main__':
    g = json.loads((ROOT / 'graphify-out' / 'graph.json').read_text(encoding='utf-8'))
    gaps, influence = compute(g)
    an = analyse(g, gaps, influence)
    print('Diagnosis:', an['diag'])
    print('Triad:', an['triad']['role'], ' > '.join(an['triad']['names']))
    print('Community influence (top 14):')
    for d in influence[:14]:
        print(f"  {d['pct']:5.1f}%  {d['name']} ({d['size']} nodes)")
    print('\nStructural gaps:')
    for i, x in enumerate(gaps, 1):
        print(f"{i}. {x['an']}  <->  {x['bn']}   direct links: {x['links']}  (score {x['score']})")
        print('     A:', ' | '.join(t[:45] for t in x['atop']))
        print('     B:', ' | '.join(t[:45] for t in x['btop']))
        print('     bridge:', (x['bridge'] or {}).get('name'), '| gateways:',
              ' | '.join(f"{w['l'][:40]} ({w['constraint']})" for w in x['gateways']) or 'none')
        if x['shortest']:
            print('     shortest path:', ' > '.join(n['l'][:30] for n in x['shortest']['n']))
