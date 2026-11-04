"""Gives every notes card that still has no real picture the picture chosen for its title in art/pic-fill.json.
Last picture step of finish-all.sh, after audit-pics.py --fix, so the card titles are final.  The picture is marked 'hand', so the review pass and the audit leave it alone on a later run.
Idempotent.  Usage: python scripts/apply-pic-fill.py [--report]      --report lists the cards no group covers."""
import json, os, glob, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
FILL = json.load(open(os.path.join(R, 'art', 'pic-fill.json'), encoding='utf-8'))
LANGS = {'arabic', 'french', 'german', 'mandarin', 'kiswahili', 'english'}
BY = {}; BYFILE = {}
for key, label, titles in FILL['groups']:
    for t in titles:
        if '|' in t: a, b = t.split('|', 1); BYFILE[(a, b)] = (key, label)
        else: BY[t] = (key, label)
used = collections.Counter(); left = []; n = 0
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    parts = f.replace(os.sep, '/').split('/'); folder, base = parts[-2], parts[-1]
    if folder in ('mathematics', '_prekit') or base == 'curriculum-map.json': continue
    m = json.load(open(f, encoding='utf-8')); ch = False
    for t in m.get('topics', []):
        for it in t.get('items', []):
            if it.get('type') == 'quiz': continue
            for p in it.get('pages', []):
                if p.get('type') != 'npad' or p.get('work') or p.get('wide'): continue
                pics = p.get('pics') or []
                if any(not str(q.get('img')).startswith('char:') for q in pics): continue
                title = p.get('title', '')
                hit = next((v for (a, b), v in BYFILE.items() if b == title and base.startswith(a)), None) or BY.get(title)
                if not hit: left.append((parts[-3], folder, base[:40], title)); continue
                key, label = hit; used[key] += 1; n += 1; ch = True
                p['pics'] = [{'img': 'x_' + key, 'label': '' if folder in LANGS else label, 'x': 110, 'y': 30, 'w': 420, 'hand': True}]
                p.pop('poses', None)
                for st in p.get('steps', []):
                    if isinstance(st, dict) and st.get('on'): st['on'] = [0]
    if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('picture fill: %d cards given a picture, %d cards not covered, %d different pictures' % (n, len(left), len(used)))
missing = [k for k, _, _ in FILL['groups'] if not os.path.exists(os.path.join(R, 'art', 'web', 'cut', 'x_' + k + '.png'))]
if missing: print('MISSING PICTURE FILES:', sorted(set(missing)))
if '--report' in sys.argv:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for r in left: print(' | '.join(r))
