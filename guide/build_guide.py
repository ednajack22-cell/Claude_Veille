"""Build the user guide PDF of the watch (same layout as Guide_utilisation.pdf).

python guide/build_guide.py             -> captures + PDF
python guide/build_guide.py --no-shots  -> PDF only, from the existing captures

Needs: pip install playwright markdown pillow; Google Chrome installed; the folder
served on http://127.0.0.1:8765 (launch config "idea-map") for the captures.
Source text: guide/GUIDE_UTILISATION.md. Output: Guide_utilisation_veille.pdf.
"""
import re, sys, datetime
from pathlib import Path
import markdown
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / 'guide'
SHOTS = GUIDE / 'captures'
URL = 'http://127.0.0.1:8765/graphify-out/'
RED = (226, 0, 0)
SCALE = 2  # device pixels per CSS pixel

# name -> (page, actions before the shot, selectors to mark 1, 2, 3...)
# actions: ('click', selector) | ('fill', selector, text) | ('wait', ms) | ('press', key)
CAPTURES = {
    'c01_ecran': ('graph3d.html', [], ['#steps', '[data-view]', '[data-dim]', '#graph', '#drawer', '#search', '#gear', '#legend']),
    'c02_sujet': ('graph3d.html', [('click', '#drawer [data-sel^="topic:"] >> nth=0'), ('wait', 2500)],
                  ['#drawer .back', '#drawer .btn', '#drawer h3 >> nth=0', '#drawer h3 >> nth=1']),
    'c03_trous': ('graph3d.html', [('click', '.step >> nth=1'), ('wait', 1500)], ['.step >> nth=1', '#drawer .row >> nth=0']),
    'c04_trou': ('graph3d.html', [('click', '.step >> nth=1'), ('wait', 800), ('click', '#drawer [data-sel="gap:0"]'), ('wait', 2500)],
                 ['#drawer h2', '#drawer h3 >> nth=0', '#drawer h3 >> nth=1', '#drawer h3 >> nth=2']),
    'c05_pistes': ('graph3d.html', [('click', '.step >> nth=2'), ('wait', 1500)], ['.step >> nth=2', '#drawer .row >> nth=0']),
    'c06_piste': ('graph3d.html', [('click', '.step >> nth=2'), ('wait', 800), ('click', '#drawer [data-sel="lead:LEAD-004"]'), ('wait', 2500)],
                  ['#drawer h2', '#drawer h3 >> nth=0', '#drawer h3 >> nth=1']),
    'c07_noeuds2d': ('graph3d.html', [('click', '[data-view="nodes"]'), ('wait', 5000)], ['[data-view="nodes"]', '#legend', '#drawer']),
    'c08_noeuds3d': ('graph3d.html', [('click', '[data-view="nodes"]'), ('click', '[data-dim="3d"]'), ('wait', 6000)], ['[data-dim="3d"]', '#graph']),
    'c09_fiche': ('graph3d.html', [('click', '#q'), ('fill', '#q', 'ART-165'), ('wait', 800), ('click', '#qres .row >> nth=0'), ('wait', 3000)],
                  ['#search', '#drawer h2', '#drawer h3 >> nth=0', '#drawer h3 >> nth=1', '#drawer h3 >> nth=2', '#drawer h3 >> nth=3']),
    'c10_reglages': ('graph3d.html', [('click', '#gear'), ('wait', 800)], ['#gear', '#settings']),
    'c11_groupes': ('graph3d.html', [('click', '[data-view="nodes"]'), ('wait', 1500), ('click', '#drawer [data-sel^="group:"] >> nth=0'), ('wait', 3500)],
                    ['#drawer h2', '#drawer .rec']),
    'c13_animation': ('../guide/systeme_anime.html#overview/6', [('wait', 1200)], ['#scen', 'header .ctrl', '#speed', '#svg', '#side', '#bar']),
    'c12_graphify': ('graph2d.html', [('wait', 5000)], ['#graph', '#search-wrap', '#info-panel', '#legend-wrap']),
}


def font(size):
    for f in ('segoeuib.ttf', 'arialbd.ttf'):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def mark(png, boxes):
    """Red frame and numbered red disc on each box, like the captures of the model guide."""
    im = Image.open(png).convert('RGB')
    d = ImageDraw.Draw(im)
    f, r, gap = font(30), 22, 10
    frames, discs = [], []
    for i, b in enumerate(boxes, 1):
        if not b:
            continue
        pad = 3  # CSS px around the element
        x0, y0, x1, y1 = [v * SCALE for v in (b['x'] - pad, b['y'] - pad, b['x'] + b['width'] + pad, b['y'] + b['height'] + pad)]
        x0, y0 = max(x0, 3), max(y0, 3)
        x1, y1 = min(x1, im.width - 3), min(y1, im.height - 3)
        if x1 - x0 < 10 or y1 - y0 < 10:  # element scrolled out of the shot
            print('  mark', i, 'out of view')
            continue
        d.rectangle((x0, y0, x1, y1), outline=RED, width=6)
        frames.append((i, x0, y0, x1, y1))
    for i, x0, y0, x1, y1 in frames:
        my = (y0 + y1) / 2
        if y1 - y0 > 240:  # large zone: disc inside its top-left corner, as in the model
            spots = [(x0 + r + 24, y0 + r + 24), (x1 - r - 24, y0 + r + 24), (x0 + r + 24, y1 - r - 24)]
        else:  # small element: disc beside it (right, left, above, below), else inside its right end
            spots = [(x1 + gap + r, my), (x0 - gap - r, my), (x1 - r, y0 - gap - r), (x1 - r, y1 + gap + r)]
        spots.append((x1 - r - 8, my))

        def free(c):  # inside the image, off every other frame line and every placed disc
            cx, cy = c
            if not (r + 2 <= cx <= im.width - r - 2 and r + 2 <= cy <= im.height - r - 2):
                return False
            for j, a0, b0, a1, b1 in frames:
                inside = a0 + 8 < cx - r and cx + r < a1 - 8 and b0 + 8 < cy - r and cy + r < b1 - 8
                outside = cx + r < a0 - 4 or cx - r > a1 + 4 or cy + r < b0 - 4 or cy - r > b1 + 4
                if j != i and not (inside or outside):
                    return False
            return all(abs(cx - px) > 2 * r + 4 or abs(cy - py) > 2 * r + 4 for px, py, _ in discs)
        cx, cy = next((s for s in spots if free(s)), spots[-1])
        discs.append((cx, cy, i))
    for cx, cy, i in discs:  # discs last, so no frame covers them
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=(60, 0, 0), width=2)
        d.text((cx, cy), str(i), font=f, fill='white', anchor='mm')
    im.save(png, optimize=True)


def union(page, sel):
    boxes = [b for b in (l.bounding_box() for l in page.locator(sel).all()) if b and b['width'] and b['height']]
    if not boxes:
        print('  no box for', sel)
        return None
    x0, y0 = min(b['x'] for b in boxes), min(b['y'] for b in boxes)
    x1, y1 = max(b['x'] + b['width'] for b in boxes), max(b['y'] + b['height'] for b in boxes)
    return {'x': x0, 'y': y0, 'width': x1 - x0, 'height': y1 - y0}


def take_captures():
    SHOTS.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        for name, (page_name, actions, marks) in CAPTURES.items():
            ctx = browser.new_context(viewport={'width': 1400, 'height': 860}, device_scale_factor=SCALE)
            page = ctx.new_page()
            page.goto(URL + page_name)
            page.wait_for_timeout(5000)  # force layout settles
            for a in actions:
                if a[0] == 'click':
                    page.locator(a[1]).first.click()
                elif a[0] == 'fill':
                    page.locator(a[1]).fill(a[2])
                elif a[0] == 'press':
                    page.keyboard.press(a[1])
                elif a[0] == 'wait':
                    page.wait_for_timeout(a[1])
            page.mouse.move(1, 1)  # no hover tooltip in the shot
            png = SHOTS / f'{name}.png'
            page.screenshot(path=str(png))
            mark(png, [union(page, s) for s in marks])
            print('capture', png.name)
            ctx.close()
        browser.close()


CSS = """
@page { size: A4; margin: 16mm 17mm 16mm 17mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10pt; line-height: 1.5; color: #1f2328; }
h1 { color: #0b3d91; font-size: 30pt; text-align: center; margin: 70px 0 30px; }
.cover .prod { text-align: center; font-weight: 700; font-size: 11pt; margin: 0 0 14px; }
.cover .sub, .cover .date { text-align: center; color: #3b4a5f; font-size: 10.5pt; margin: 6px 0; }
.cover ol { margin: 50px 0 0 40px; padding: 0; font-size: 9.5pt; line-height: 2.05; }
.cover { break-after: page; }
h2 { color: #0b3d91; font-size: 16pt; border-bottom: 2px solid #0b3d91; padding-bottom: 5px; margin: 0 0 16px; break-before: page; }
h3 { font-size: 11pt; margin: 18px 0 6px; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 10px 0 14px; font-size: 9pt; }
th { background: #f0f3f7; text-align: left; font-weight: 700; }
th, td { border: 1px solid #d5dbe3; padding: 6px 8px; vertical-align: top; }
tr { break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f0f2f5; border-radius: 3px; padding: 0 3px; }
pre { background: #f6f8fa; border: 1px solid #d5dbe3; border-radius: 4px; padding: 8px 10px; break-inside: avoid; }
pre code { background: none; padding: 0; }
figure { margin: 14px 0 18px; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; max-height: 190mm; border: 1px solid #c9d1db; }
figcaption { font-style: italic; color: #5a6472; font-size: 8.5pt; margin-top: 6px; }
blockquote { margin: 10px 0; padding: 6px 12px; border-left: 3px solid #0b3d91; background: #f5f8fc; }
.flow { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: 12px 0; font-size: 8.8pt; break-inside: avoid; }
.flow span { border: 1.5px solid #0b3d91; border-radius: 6px; padding: 5px 8px; background: #f5f8fc; text-align: center; }
.flow b { color: #0b3d91; }
"""


def build_pdf():
    md = (GUIDE / 'GUIDE_UTILISATION.md').read_text(encoding='utf-8')
    head, body = md.split('\n## ', 1)
    body = '## ' + body
    html = markdown.markdown(body, extensions=['tables', 'md_in_html', 'sane_lists'])
    n = 0

    def fig(m):  # <p><img alt=caption></p> -> numbered figure
        nonlocal n
        n += 1
        return f'<figure><img src="{m.group(2)}"><figcaption>Capture {n} : {m.group(1)}</figcaption></figure>'
    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', fig, html)
    sections = re.findall(r'<h2>(.*?)</h2>', html)
    lines = [l.strip() for l in head.strip().splitlines() if l.strip()]
    title, prod, sub = lines[0].lstrip('# '), lines[1], lines[2]
    months = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
    today = datetime.date.today()
    cover = (f'<div class="cover"><h1>{title}</h1><p class="prod">{prod}</p><p class="sub">{sub}</p>'
             f'<p class="date">{months[today.month - 1].capitalize()} {today.year} · {len(sections)} sections · {n} captures</p>'
             '<ol style="list-style:none">' + ''.join(f'<li>{s}</li>' for s in sections) + '</ol></div>')
    page = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title} - {prod}</title><style>{CSS}</style></head><body>{cover}{html}</body></html>'
    out_html = GUIDE / 'guide.html'
    out_html.write_text(page, encoding='utf-8')
    out = ROOT / 'Guide_utilisation_veille.pdf'
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        pg = b.new_page()
        pg.goto(out_html.as_uri())
        pg.wait_for_load_state('networkidle')
        pg.pdf(path=str(out), format='A4', print_background=True, prefer_css_page_size=True)
        b.close()
    assert out.stat().st_size > 50_000, 'PDF looks empty'
    print(f'{out.name}: {len(sections)} sections, {n} captures')


if __name__ == '__main__':
    if '--no-shots' not in sys.argv:
        take_captures()
    build_pdf()
