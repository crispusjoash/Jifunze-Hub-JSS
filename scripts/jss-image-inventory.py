"""Inventory every picture reference in JSS content (grades 7-9). Writes docs/JSS-IMAGE-AUDIT-RAW.csv (one row per reference, no verdict yet).
Usage: python scripts/jss-image-inventory.py"""
import json, glob, os, re, csv, collections
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
W = os.path.join(R, 'art', 'web')
def strip(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|\[a-z]+\{|[{}]', ' ', str(s))).strip()
_A = open(os.path.join(R, 'app', 'assets.js'), encoding='utf-8').read()
def _map(name):
    m = re.search(r'const ' + name + r' = [{](.*?)[}];', _A, re.S)
    return dict(re.findall(r"['\"]?([\w-]+)['\"]?: '([^']+)'", m.group(1))) if m else {}
ICONS, PICS = _map('icons'), _map('pics')
def resolve(k):
    if not isinstance(k, str): return None
    if k.startswith('char:'):
        n = k.split(':')[1]; ps = k.split(':')[2] if k.count(':') > 1 else ''
        for p in ([f'characters/{n}-{ps}.png'] if ps else []) + [f'characters/{n}.png']:
            if os.path.isfile(os.path.join(W, p)): return p
        return None
    if k.startswith('icon:'):
        f = ICONS.get(k[5:]); p = 'icons/' + f if f else PICS.get(k[5:])
        return p if p and os.path.isfile(os.path.join(W, p)) else None
    if k.startswith('pic:'):
        p = PICS.get(k[4:]); return p if p and os.path.isfile(os.path.join(W, p)) else None
    for p in (f'cut/{k}.png', f'cut/{k}', f'photos/{k}', f'sourced/{k}', f'scenes/{k}.jpg', f'scenes/{k}', f'characters/{k}.png', f'icons/{k}', k):
        if os.path.isfile(os.path.join(W, p)): return p
    return None
def texts(o, limit=260):
    """collect nearby human text from a dict/list (shallow-ish)"""
    out = []
    def go(x, d=0):
        if len(' '.join(out)) > limit or d > 4: return
        if isinstance(x, str):
            if len(x) > 2 and not re.match(r'^[a-z_0-9]+$', x): out.append(strip(x))
        elif isinstance(x, dict):
            for k, v in x.items():
                if k in ('o', 'img', 'src', 'k', 'type', 'id', 'x', 'y', 'w', 'h', 'on', 'blend'): continue
                go(v, d + 1)
        elif isinstance(x, list):
            for v in x: go(v, d + 1)
    go(o); return ' | '.join(out)[:limit]
rows = []
def addrow(ctx, field, key, label, near, kind):
    f = resolve(key) if isinstance(key, str) else None
    size = os.path.getsize(os.path.join(W, f)) if f else 0
    rows.append(dict(grade=ctx['g'], subject=ctx['s'], file=ctx['f'], topic=ctx['t'], where=ctx['w'], field=field, key=key if isinstance(key, str) else '<obj>',
        resolved=f or '', bytes=size, kind=kind, label=strip(label)[:100], page_title=ctx['pt'], near=near))
def walk(o, ctx, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('img', 'src', 'diagram') and isinstance(v, str):
                kind = 'ld' if v.startswith('ld_') else 'x' if v.startswith('x_') else 'fb' if v.startswith('fb') else 'g7m' if v.startswith('g7m') else 'photo/other'
                lab = o.get('label') or o.get('cap') or o.get('caption') or o.get('alt') or ''
                addrow(ctx, k, v, lab, texts({kk: vv for kk, vv in o.items() if kk != k}) or ctx['near'], kind)
            elif k in ('img', 'src', 'diagram') and isinstance(v, dict):
                addrow(ctx, k, None, '', ctx['near'], 'drawing-object')
            else: walk(v, ctx, path + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, ctx, path + f'[{i}]')
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    g = f.split(os.sep)[-3][5:]; s = f.split(os.sep)[-2]; fn = os.path.basename(f)
    d = json.load(open(f, encoding='utf-8'))
    if d.get('hero'): addrow(dict(g=g, s=s, f=fn, t='', w='hero', pt=d.get('title', ''), near=''), 'hero', d['hero'], '', d.get('title', ''), 'character')
    for t in d.get('topics', []):
        for it in t.get('items', []):
            for pi, pg in enumerate(it.get('pages', []) or []):
                near = texts({k: v for k, v in pg.items() if k not in ('beats', 'cards', 'pics', 'b')}) if isinstance(pg, dict) else ''
                ctx = dict(g=g, s=s, f=fn, t=f"{t['id']} {t.get('title','')}", w=f"{it.get('type')}:{it.get('id')}/p{pi}:{pg.get('type')}", pt=pg.get('title', ''), near=near)
                # beats: per beat, put the say text next to its images
                if isinstance(pg.get('beats'), list):
                    for bi, b in enumerate(pg['beats']):
                        if not isinstance(b, dict): walk(b, ctx, ''); continue
                        c2 = dict(ctx, w=ctx['w'] + f'/beat{bi}', near=strip(b.get('say', ''))[:200] + ' || ' + texts([o for o in (b.get('ops') or []) if isinstance(o, dict) and o.get('o') == 'w'], 120))
                        walk((b.get('ops') or []), c2, '')
                    walk({k: v for k, v in pg.items() if k != 'beats'}, ctx, '')
                else: walk(pg, ctx, '')
            walk({k: v for k, v in it.items() if k != 'pages'}, dict(g=g, s=s, f=fn, t=f"{t['id']} {t.get('title','')}", w=f"{it.get('type')}:{it.get('id')}", pt=it.get('title', ''), near=''), '')
    for k in ('game', 'assessment', 'kiq', 'glossary'):
        if d.get(k): walk(d[k], dict(g=g, s=s, f=fn, t=k, w=k, pt=d.get('title', ''), near=''), '')
out = os.path.join(R, 'docs', 'JSS-IMAGE-AUDIT-RAW.csv')
with open(out, 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows ->', out)
cnt = collections.Counter((r['grade'], bool(r['resolved'])) for r in rows); print(cnt)
