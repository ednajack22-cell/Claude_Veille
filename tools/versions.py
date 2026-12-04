"""Versioned backups of the whole watch folder (notes, sources, tools, graph, guides).

Every saved version can be listed, inspected, exported or restored, so any earlier
state can be recovered. Storage is a private git history kept in `.versions/`
(hidden folder: Obsidian and Graphify ignore it); identical files are stored once,
so hundreds of versions take little space. Nothing is ever sent anywhere.

Usage (from the project root, D:\\Claude_Veille):
  python tools/versions.py save "message"     save a version now (skipped if nothing changed)
  python tools/versions.py list [N]           last N versions (default 30), newest first
  python tools/versions.py show V             files changed in version V
  python tools/versions.py export V           copy version V to versions_export/V-<date>.zip (nothing restored)
  python tools/versions.py restore V          put the WHOLE folder back as it was in version V
  python tools/versions.py restore V PATH     restore one file or folder only (e.g. notes/03_SYNTHESIS_AND_LEADS.md)

V is the number shown by `list` (1 = the first version ever saved) or a git hash.
Before any restore, the current state is saved first, so a restore can itself be undone.
A Claude Code hook (.claude/settings.json, Stop event) runs `save --auto` at the end of
every Claude turn, so each change made with Claude is versioned automatically.
"""
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GITDIR = ROOT / '.versions'
EXCLUDES = [
    '.versions/', 'versions_export/', '__pycache__/', '*.pyc',
    '.obsidian/workspace*', '.obsidian/cache', '.claude/settings.local.json',
    '*.tmp', '~$*', '.DS_Store', 'Thumbs.db',
]


def git(*args, check=True, capture=True):
    cmd = ['git', f'--git-dir={GITDIR}', f'--work-tree={ROOT}', '-c', 'core.autocrlf=false',
           '-c', 'core.quotepath=false', '-c', 'core.longpaths=true', *args]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=capture, text=True, encoding='utf-8', errors='replace')
    if check and r.returncode != 0:
        sys.exit(f'git error: {r.stderr.strip() or r.stdout.strip()}')
    return r.stdout if capture else ''


def init():
    if (GITDIR / 'HEAD').exists():
        return
    subprocess.run(['git', 'init', '--quiet', '--bare', str(GITDIR)], check=True)
    git('config', 'core.bare', 'false')
    git('config', 'user.name', 'Claude_Veille versions')
    git('config', 'user.email', 'versions@localhost')
    (GITDIR / 'info').mkdir(exist_ok=True)
    (GITDIR / 'info' / 'exclude').write_text('\n'.join(EXCLUDES) + '\n', encoding='utf-8')


def history():
    """[(number, hash, date, message)] oldest first."""
    if not git('rev-parse', '--verify', '-q', 'HEAD', check=False).strip():
        return []
    out = git('log', '--reverse', '--format=%h\t%ad\t%s', '--date=format:%Y-%m-%d %H:%M')
    rows = [line.split('\t', 2) for line in out.splitlines() if line]
    return [(i + 1, h, d, m) for i, (h, d, m) in enumerate(rows)]


def resolve(v):
    hist = history()
    if v.isdigit() and 1 <= int(v) <= len(hist):
        return hist[int(v) - 1]
    for row in hist:
        if row[1].startswith(v):
            return row
    sys.exit(f'Unknown version "{v}". Run: python tools/versions.py list')


def save(message, auto=False, quiet=False):
    init()
    git('add', '-A', '.')
    if not git('status', '--porcelain').strip():
        if not quiet:
            print('Nothing changed since the last version: no new version saved.')
        return None
    stamp = datetime.now().strftime('%Y-%m-%d %H:%M')
    msg = message or ('Automatic save ' + stamp if auto else 'Manual save ' + stamp)
    git('commit', '--quiet', '-m', msg)
    n = len(history())
    if not quiet:
        print(f'Version {n} saved: {msg}')
    return n


def cmd_list(limit=30):
    hist = history()
    if not hist:
        print('No version saved yet. Run: python tools/versions.py save "first version"')
        return
    print(f'{len(hist)} versions (newest first):')
    for n, h, d, m in reversed(hist[-limit:]):
        print(f'  {n:>4}  {d}  {h}  {m}')


def cmd_show(v):
    n, h, d, m = resolve(v)
    print(f'Version {n} ({d}) {m}')
    print(git('show', '--stat', '--format=', h).rstrip() or '  (first version: every file)')


def cmd_export(v):
    n, h, d, m = resolve(v)
    out_dir = ROOT / 'versions_export'
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f'{n}-{d[:10]}.zip'
    git('archive', '--format=zip', '-o', str(out), h)
    with zipfile.ZipFile(out) as z:
        k = len(z.namelist())
    print(f'Version {n} ({d}) exported to {out} ({k} files). Nothing in the folder was changed.')


def cmd_restore(v, path=None):
    n, h, d, m = resolve(v)
    before = save(f'Before restoring version {n}' + (f' ({path})' if path else ''), quiet=True)
    target = path or '.'
    if path and not git('ls-tree', '-r', '--name-only', h, '--', path).strip():
        sys.exit(f'"{path}" does not exist in version {n}.')
    git('restore', f'--source={h}', '--staged', '--worktree', '--', target)
    after = save(f'Restored version {n} ({d})' + (f': {path}' if path else ''), quiet=True)
    print(f'Restored {"the whole folder" if not path else path} to version {n} ({d}: {m}).')
    if before:
        print(f'The state just before is version {before}: restore it to undo.')
    if after:
        print(f'The restored state is saved as version {after}.')


def main(a):
    if not a or a[0] in ('-h', '--help', 'help'):
        print(__doc__)
        return
    c, rest = a[0], a[1:]
    if c == 'save':
        auto = '--auto' in rest
        quiet = '-q' in rest
        words = [x for x in rest if x not in ('--auto', '-q')]
        save(' '.join(words), auto=auto, quiet=quiet)
    elif c == 'list':
        init(); cmd_list(int(rest[0]) if rest else 30)
    elif c == 'show' and rest:
        init(); cmd_show(rest[0])
    elif c == 'export' and rest:
        init(); cmd_export(rest[0])
    elif c == 'restore' and rest:
        init(); cmd_restore(rest[0], rest[1] if len(rest) > 1 else None)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
