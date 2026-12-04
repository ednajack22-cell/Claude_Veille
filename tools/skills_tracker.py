"""Track how the use of agent skills (SKILL.md packages, the Agent Skills standard) evolves across domains.

Usage (from the project root):  python tools/skills_tracker.py [--force]
Runs at most once a week (the nightly feed script calls it; --force runs it now).
Writes:
  sources/trends/skills_usage.csv    one row per date x source x domain (the history; never rewritten)
  sources/trends/SKILLS_TRACKER.md   latest snapshot by domain, with the change since the previous one

Measures (all public, no key, nothing about the user is sent):
  github  - public repositories tagged with the topic "agent-skills" that mention the domain word
            (what people build and share; GitHub search API, about 10 requests a minute without a key)
  news_title - Google News items of the last 7 days on agent skills whose headline names the domain (media attention;
            publisher names are ignored, so 'BigGo Finance' no longer counts as finance)
  openalex- scientific works mentioning "agent skills" since 2025, by OpenAlex field (research attention)
  arxiv   - preprints mentioning "agent skills" or "SKILL.md" in the abstract (total)
Counts are proxies, not adoption: a repository or a news item is not a firm using skills.
Read them as trends over several weeks, never as one-off figures.
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
import time
import urllib.parse
import urllib.request
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'sources' / 'trends'
CSV = OUT / 'skills_usage.csv'
MD = OUT / 'SKILLS_TRACKER.md'
UA = {'User-Agent': 'research-watch-skills-tracker'}

# domain -> (GitHub search words, Google News words)
DOMAINS = {
    'software engineering': ('coding', '"software engineering" OR developers OR coding'),
    'finance': ('finance', 'finance OR financial OR banking'),
    'accounting and audit': ('accounting', 'accounting OR audit OR tax'),
    'legal and compliance': ('legal', 'legal OR law OR compliance'),
    'marketing': ('marketing', 'marketing OR brand'),
    'sales': ('sales', 'sales OR CRM'),
    'customer support': ('support', '"customer support" OR "customer service"'),
    'human resources': ('hr', '"human resources" OR HR OR recruiting'),
    'healthcare': ('healthcare', 'healthcare OR medical OR clinical'),
    'education': ('education', 'education OR teaching OR university'),
    'research and science': ('research', 'research OR scientific OR science'),
    'design': ('design', 'design OR designers'),
    'cybersecurity': ('security', 'cybersecurity OR security'),
    'data analysis': ('data', '"data analysis" OR analytics'),
    'operations and supply chain': ('operations', 'operations OR "supply chain" OR logistics'),
}
SKILL_NEWS = '("agent skills" OR "Claude skills" OR "SKILL.md")'
# 'news' rows (up to 2026-11-28) counted every item; 'news_title' rows count only headlines naming the domain.
# New series key so the change column never compares the two methods.
NEWS = 'news_title'


def get(url, attempts=3):
    for k in range(attempts):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return r.read()
        except Exception as exc:  # rate limit or network: wait and retry, then give up on this measure
            if k == attempts - 1:
                raise
            time.sleep(20 * (k + 1))


def github_count(q):
    d = json.loads(get('https://api.github.com/search/repositories?per_page=1&q=' + urllib.parse.quote(q)))
    time.sleep(7)  # stay under the unauthenticated search limit
    return d['total_count']


def title_matches(title, source, words):
    """True if the headline itself, without the ' - Publisher' suffix, names the domain.
    Google News also matches publisher names and body text ('BigGo Finance', 'Financial News'), which inflated counts."""
    if source and title.endswith(' - ' + source):
        title = title[:-len(source) - 3]
    # shortcut: exact word forms only ('banks' does not match 'banking'); add forms to DOMAINS if a domain looks undercounted
    terms = [w.strip().strip('"') for w in words.split(' OR ')]
    return any(re.search(r'\b' + re.escape(t) + r'\b', title, re.IGNORECASE) for t in terms)


def news_count(words):
    q = f'{SKILL_NEWS} ({words}) when:7d'
    root = ET.fromstring(get('https://news.google.com/rss/search?hl=en-US&gl=US&ceid=US:en&q=' + urllib.parse.quote(q)))
    return sum(title_matches(i.findtext('title', ''), i.findtext('source', ''), words) for i in root.iter('item'))


def openalex_fields():
    u = ('https://api.openalex.org/works?search=%22agent%20skills%22'
         '&filter=from_publication_date:2025-01-01&group_by=primary_topic.field.id')
    d = json.loads(get(u))
    return d['meta']['count'], [(g['key_display_name'], g['count']) for g in d['group_by']]


def arxiv_total():
    x = get('https://export.arxiv.org/api/query?max_results=1&search_query='
            + urllib.parse.quote('abs:"agent skills" OR abs:"SKILL.md"')).decode('utf-8', 'replace')
    i = x.find('totalResults>')
    return int(x[i + 13:x.find('<', i)])


def load():
    if not CSV.exists():
        return []
    with CSV.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def due(rows, force):
    if force or not rows:
        return True
    last = max(r['date'] for r in rows)
    return (date.today() - date.fromisoformat(last)).days >= 7


def run(force=False):
    rows = load()
    if not due(rows, force):
        return 'skills tracker: not due (weekly)'
    today = date.today().isoformat()
    new, errors = [], []

    def add(source, domain, value):
        new.append({'date': today, 'source': source, 'domain': domain, 'value': value})

    for name, (gh, nw) in DOMAINS.items():
        try:
            add('github', name, github_count(f'topic:agent-skills {gh}'))
        except Exception as exc:
            errors.append(f'github {name}: {type(exc).__name__}')
        try:
            add(NEWS, name, news_count(nw))
        except Exception as exc:
            errors.append(f'news {name}: {type(exc).__name__}')
    for label, q in (('ALL agent-skills topic', 'topic:agent-skills'), ('ALL claude-skills topic', 'topic:claude-skills')):
        try:
            add('github', label, github_count(q))
        except Exception as exc:
            errors.append(f'github {label}: {type(exc).__name__}')
    try:
        total, fields = openalex_fields()
        add('openalex', 'ALL', total)
        for f, c in fields:
            add('openalex', f, c)
    except Exception as exc:
        errors.append(f'openalex: {type(exc).__name__}')
    try:
        add('arxiv', 'ALL', arxiv_total())
    except Exception as exc:
        errors.append(f'arxiv: {type(exc).__name__}')

    OUT.mkdir(parents=True, exist_ok=True)
    first = not CSV.exists()
    with CSV.open('a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['date', 'source', 'domain', 'value'])
        if first:
            w.writeheader()
        w.writerows(new)
    write_md(rows + [{k: str(v) for k, v in r.items()} for r in new], errors)
    return f'skills tracker: {len(new)} measures saved' + (f'; {len(errors)} failed ({", ".join(errors[:3])})' if errors else '')


def write_md(rows, errors):
    dates = sorted({r['date'] for r in rows})
    last = dates[-1]
    prev = dates[-2] if len(dates) > 1 else None
    val = {(r['date'], r['source'], r['domain']): int(r['value']) for r in rows}

    def cell(src, dom):
        v = val.get((last, src, dom))
        if v is None:
            return 'n/a'
        p = val.get((prev, src, dom)) if prev else None
        return f'{v}' if p is None else f'{v} ({v - p:+d})'

    L = [f'# Agent skills by domain — tracker',
         '',
         f'Latest snapshot: {last}' + (f'; change since {prev} in brackets.' if prev else ' (first snapshot: changes appear from the next one).'),
         'Written by `tools/skills_tracker.py` (weekly, called by the nightly feed script). History: `skills_usage.csv`.',
         'Counts are proxies (public repositories, news items, papers), not adoption by firms. Read trends over several weeks.',
         'Domain words are simple keywords: some are ambiguous on GitHub (support, data, design, security, accounting can match technical uses), so compare a domain with itself over time rather than domains with each other.',
         '',
         '## By domain',
         '',
         '| Domain | GitHub repos (topic agent-skills + domain word) | News items, last 7 days (domain word in headline) |',
         '|---|---|---|']
    for d in DOMAINS:
        L.append(f'| {d} | {cell("github", d)} | {cell(NEWS, d)} |')
    L += ['', 'News counts changed method on 2026-12-04: only items whose headline (publisher name removed) contains the domain word are counted; '
          'earlier counts (`news` rows in the CSV) also matched publisher names and body text and are not comparable.']
    L += ['', '## Overall', '',
          f'- GitHub repositories with topic agent-skills: {cell("github", "ALL agent-skills topic")}; with topic claude-skills: {cell("github", "ALL claude-skills topic")}',
          f'- arXiv preprints mentioning agent skills or SKILL.md: {cell("arxiv", "ALL")}',
          f'- OpenAlex works mentioning "agent skills" since 2025: {cell("openalex", "ALL")}',
          '', '## Research attention by scientific field (OpenAlex)', '',
          '| Field | Works |', '|---|---|']
    fields = sorted({r['domain'] for r in rows if r['source'] == 'openalex' and r['domain'] != 'ALL' and r['date'] == last},
                    key=lambda f: -val[(last, 'openalex', f)])
    for f in fields[:12]:
        L.append(f'| {f} | {cell("openalex", f)} |')
    if errors:
        L += ['', f'Measures that failed on {last}: ' + '; '.join(errors)]
    L += ['', 'Screening rule: a domain whose counts rise for three snapshots in a row, or a jump in news items, '
          'is a candidate signal for `/research-watch collect` (check the primary source before recording a SIG). '
          'See [[LEAD-020]].', '']
    MD.write_text('\n'.join(L), encoding='utf-8')


if __name__ == '__main__':
    print(run(force='--force' in sys.argv))
    print(f'See {MD}')
