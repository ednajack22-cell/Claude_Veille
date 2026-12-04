"""Build graphify-out/graph3d.html, the idea-map viewer of the watch (redesign B, 2026-11-24).

Usage (from the project root):  python tools/viz/make_graph3d.py
Reads graphify-out/graph.json, notes/05_IDEA_MAP.md (gaps already checked) and notes/01_LEADS_MATRIX.md
(lead titles and statuses); writes graphify-out/graph3d.html from the template tools/viz/ideamap.html.
Also writes graphify-out/graph2d.html (copy of Graphify's graph.html plus a small add-on; graph.html itself
is never modified). Libraries are local copies in tools/viz/lib/ (no internet needed):
  3d-force-graph 1.80.2 (MIT, includes three.js) and force-graph 1.52.0 (MIT), from cdn.jsdelivr.net (npm), 2026-11-21.
Re-run after each `/research-watch ideas`. User guide: GUIDE_GRAPHE.md.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'graphify-out' / 'graph.json'
OUT = ROOT / 'graphify-out' / 'graph3d.html'

g = json.loads(SRC.read_text(encoding='utf-8'))
links_raw = g.get('links') or g.get('edges') or []
nodes = []
for n in g['nodes']:
    nodes.append({
        'id': n['id'],
        'l': str(n.get('label', n['id'])),
        'c': n.get('community', -1),
        'cn': n.get('community_name') or f"Community {n.get('community', '?')}",
        's': n.get('strand') or 'other',
        't': n.get('file_type') or '',
        'f': str(n.get('source_file') or '').replace('\\', '/'),
    })
ids = {n['id'] for n in nodes}
# P7: LEAD nodes (L), record IDs (r) and the leads that already use a record (U)
import re
REC = re.compile(r'(SIG|ART|LEAD|QRY)-\d+')
lead_nodes = {}
for n in nodes:
    m = REC.match(n['l'])
    if m:
        n['r'] = m.group(0)
        if n['id'].startswith('notes_01_leads_matrix_lead_') and m.group(1) == 'LEAD':
            n['L'] = 1
            lead_nodes[n['id']] = m.group(0)
used = {}
for e in links_raw:
    for a, b in ((e['source'], e['target']), (e['target'], e['source'])):
        if b in lead_nodes and a not in lead_nodes:
            used.setdefault(a, set()).add(lead_nodes[b])
art_leads = {}
for f in (ROOT / 'notes' / 'papers').glob('ART-*.md'):
    m = re.search(r'^leads:\s*\[(.*?)\]', f.read_text(encoding='utf-8')[:2000], re.M)
    if m:
        art_leads['notes/papers/' + f.name] = {x.strip() for x in m.group(1).split(',') if x.strip()}
for n in nodes:
    if 'r' in n and 'L' not in n:
        u = used.get(n['id'], set()) | (art_leads.get(n['f'], set()) if n['r'].startswith('ART') else set())
        if u:
            n['U'] = sorted(u)
links = [{'source': e['source'], 'target': e['target'],
          'k': e.get('confidence', 'EXTRACTED'), 'r': e.get('relation', '')} for e in links_raw]
# Bridging role (InfraNodus-style): betweenness centrality, normalised 0-1.
try:
    import networkx as nx
    Gx = nx.Graph(); Gx.add_nodes_from(ids)
    Gx.add_edges_from((e['source'], e['target']) for e in links if e['source'] in ids and e['target'] in ids)
    bc = nx.betweenness_centrality(Gx)
    mx = max(bc.values()) or 1
    for n in nodes: n['b'] = round(bc.get(n['id'], 0) / mx, 4)
except ImportError:
    for n in nodes: n['b'] = 0
hyper = []
for h in (g.get('hyperedges') or g.get('graph', {}).get('hyperedges') or []):
    mem = [m for m in h.get('nodes', []) if m in ids]
    if len(mem) >= 3:
        hyper.append({'id': h.get('id', ''), 'l': h.get('label', ''), 'n': mem, 'k': h.get('confidence', '')})
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from gaps import compute as compute_gaps, analyse
    gaps, influence = compute_gaps(g)
    analyse(g, gaps, influence)  # adds the bridge community and the gateway records to each gap
except ImportError:
    gaps, influence = [], []


def md_cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def plain(t):
    t = re.sub(r'\*\*|#axis/\S+', '', t)
    return re.sub(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', r'\1', t).strip()


# Gaps already checked by the watch (notes/05_IDEA_MAP.md section 10), matched by their pair of communities.
idea_md = ROOT / 'notes' / '05_IDEA_MAP.md'
sec = idea_md.read_text(encoding='utf-8') if idea_md.exists() else ''
sec = sec[sec.find('## 10.'):] if '## 10.' in sec else ''
m = re.search(r'Quick check[^\n]*?\((\d{4}-\d{2}-\d{2})', sec)
check_date = m.group(1) if m else ''
pairs, checked = {}, {}
for line in sec.splitlines():
    if not line.startswith('| '):
        continue
    c = md_cells(line)
    if len(c) >= 2 and c[0].isdigit() and '↔' in c[1]:
        a, b = c[1].split('↔', 1)
        pairs[c[0]] = frozenset((a.strip(), re.sub(r'\s*\(\d+\)\s*$', '', b).strip()))
    mm = re.match(r'(\d+)\s+\S', c[0])
    if mm and len(c) >= 4:
        checked[mm.group(1)] = {'verdict': plain(c[1]), 'decision': plain(c[3]),
                                'leads': sorted(set(re.findall(r'LEAD-\d+', c[3]))), 'date': check_date}
for x in gaps:
    num = next((k for k, v in pairs.items() if v == frozenset((x['an'], x['bn']))), None)
    x['done'] = checked.get(num)

# Leads: title and status from notes/01_LEADS_MATRIX.md section B.
leads = {}
mx_md = ROOT / 'notes' / '01_LEADS_MATRIX.md'
mtxt = mx_md.read_text(encoding='utf-8') if mx_md.exists() else ''
secb = mtxt[mtxt.find('## B.'):mtxt.find('## C.')] if '## B.' in mtxt else ''
for line in secb.splitlines():
    if line.startswith('| [[LEAD-'):
        c = md_cells(line)
        lid = re.search(r'LEAD-\d+', c[0]).group(0)
        leads.setdefault(lid, {'id': lid, 't': plain(c[1]), 'st': plain(c[-1]),
                               'recs': sorted(set(re.findall(r'(?:SIG|ART)-\d+', ' '.join(c[2:4]))))})

# Topic view: links between communities, watch synthesis (leads matrix) excluded as in gaps.py.
com_of = {n['id']: n['c'] for n in nodes}
tl = {}
for e in links_raw:
    a, b = e['source'], e['target']
    if a.startswith('notes_01_leads_matrix') or b.startswith('notes_01_leads_matrix') or a not in com_of or b not in com_of:
        continue
    ca, cb = com_of[a], com_of[b]
    if ca != cb:
        k = (min(ca, cb), max(ca, cb))
        tl[k] = tl.get(k, 0) + 1
tlinks = [{'a': a, 'b': b, 'w': w} for (a, b), w in tl.items()]

import datetime
built = datetime.datetime.fromtimestamp(SRC.stat().st_mtime).strftime('%Y-%m-%d')
data = json.dumps({'nodes': nodes, 'links': links, 'hyper': hyper, 'gaps': gaps, 'infl': influence,
                   'leads': leads, 'tlinks': tlinks, 'built': built}, ensure_ascii=False).replace('</', '<\\/')
TEMPLATE = Path(__file__).resolve().parent / 'ideamap.html'
OUT.write_text(TEMPLATE.read_text(encoding='utf-8').replace('__DATA__', data), encoding='utf-8')

# 2D: copy Graphify's graph.html and append the add-on (the original stays untouched).
ADDON = r'''<script id="ideamap-groups-addon">
// Added by tools/viz/make_graph3d.py: receives the "Groupes" selection from graph3d.html.
(function(){
  const ORIG_H = hyperedges.slice();
  const origNode = {}; nodesDS.get().forEach(n => { origNode[n.id] = n.color; });
  const origEdge = {}; edgesDS.get().forEach(e => { origEdge[e.id] = e.color; });
  let sel = [], hypOn = true, top = null, grpIds = new Set();
  function applyTop(){ nodesDS.update(nodesDS.get().map(n => ({id: n.id, hidden: !!top && !top.has(n.id) && !grpIds.has(n.id)}))); }
  const origFont = {}; nodesDS.get().forEach(n => { origFont[n.id] = n.font; });
  const byDeg = nodesDS.get().slice().sort((a,b) => (b.degree||0) - (a.degree||0)); const maxD = (byDeg[0] && byDeg[0].degree) || 1;
  function opts(m){ hypOn = m.hyp !== false;
    top = Array.isArray(m.top) ? new Set(m.top) : null; applyTop();
    if(!sel.length){ hyperedges.length = 0; if(hypOn) ORIG_H.forEach(h => hyperedges.push(h)); }
    if(m.labels){ const keep = new Set(byDeg.slice(0, 60).map(n => n.id));
      nodesDS.update(byDeg.map(n => ({id: n.id, font: Object.assign({}, origFont[n.id], {size: keep.has(n.id) ? Math.round(12 + 14*Math.sqrt((n.degree||0)/maxD)) : 0})}))); }
    else nodesDS.update(Object.keys(origFont).map(id => ({id, font: origFont[id]})));
    // the iframe was hidden (size 0) while the layout ran, so resize then fit, once now and once after the layout settles
    const doFit = () => { network.setSize('100%', '100%'); network.redraw(); network.fit({animation: {duration: 500}}); };
    if(m.fit){ setTimeout(doFit, 80); setTimeout(doFit, 1500); }
    network.redraw(); }
  network.on('afterDrawing', ctx => {
    sel.forEach(g => {
      const pos = g.n.map(id => network.getPositions([id])[id]).filter(p => p !== undefined);
      if(pos.length < 2) return;
      const cx = pos.reduce((s,p) => s+p.x, 0)/pos.length, cy = pos.reduce((s,p) => s+p.y, 0)/pos.length;
      const hull = convexHull(pos).map(p => ({x: cx+(p.x-cx)*1.2, y: cy+(p.y-cy)*1.2}));
      ctx.save(); ctx.fillStyle = g.color; ctx.strokeStyle = g.color; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(hull[0].x, hull[0].y); hull.slice(1).forEach(p => ctx.lineTo(p.x, p.y)); ctx.closePath();
      ctx.globalAlpha = 0.22; ctx.fill(); ctx.globalAlpha = 0.8; ctx.stroke();
      ctx.globalAlpha = 1; ctx.font = 'bold 13px sans-serif'; ctx.textAlign = 'center'; ctx.fillText(g.l, cx, cy - 8);
      ctx.restore();
    });
  });
  function apply(m){
    sel = (m.groups || []).filter(g => Array.isArray(g.n));
    hyperedges.length = 0;
    if(!sel.length){
      grpIds = new Set(); applyTop();
      if(hypOn) ORIG_H.forEach(h => hyperedges.push(h));
      nodesDS.update(Object.keys(origNode).map(id => ({id, color: origNode[id]})));
      edgesDS.update(Object.keys(origEdge).map(id => ({id: +id, color: origEdge[id], hidden: false})));
      network.redraw(); return;
    }
    const grp = {}; sel.forEach(g => g.n.forEach(id => { if(!(id in grp)) grp[id] = g.color; }));
    grpIds = new Set(Object.keys(grp)); applyTop();
    const dim = {background:'rgba(128,128,140,0.18)', border:'rgba(128,128,140,0.25)'};
    nodesDS.update(Object.keys(origNode).map(id => ({id, color: id in grp
      ? {background: grp[id], border: grp[id], highlight: {background: grp[id], border: '#ffffff'}} : dim})));
    edgesDS.update(edgesDS.get().map(e => { const ins = (e.from in grp) && (e.to in grp);
      return {id: e.id, hidden: !ins && !!m.only, color: ins ? {color: 'rgba(120,120,135,0.9)'} : {color: 'rgba(128,128,140,0.06)'}}; }));
    const ids = Object.keys(grp).filter(id => nodesDS.get(id));
    if(ids.length) network.fit({nodes: ids, animation: {duration: 800}});
    network.redraw();
  }
  window.addEventListener('message', e => {
    if(e.source !== window.parent) return;
    const m = e.data; if(!m || typeof m !== 'object') return;
    if(m.type === 'ideamap-groups') apply(m);
    else if(m.type === 'ideamap-opts') opts(m);
    else if(m.type === 'ideamap-focus' && typeof m.id === 'string' && nodesDS.get(m.id)) focusNode(m.id);
  });
})();
</script>
'''
SRC2D = ROOT / 'graphify-out' / 'graph.html'
OUT2D = ROOT / 'graphify-out' / 'graph2d.html'
html2d = SRC2D.read_text(encoding='utf-8')
cut = html2d.rfind('</body>')
OUT2D.write_text(html2d[:cut] + ADDON + html2d[cut:], encoding='utf-8')
print(f'Wrote {OUT2D} (copy of graph.html + Groupes add-on)')
print(f'Wrote {OUT} ({len(nodes)} nodes, {len(links)} links, {len(hyper)} groups, {len(gaps)} gaps)')
