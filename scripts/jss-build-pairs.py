"""Build picture/page pairs from the player's own visible-image catalog (docs/audit-sheets/_catalog.json, exported from app/jss-image-review.html) -> pairs-*.json"""
import json, os, re, collections, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W = os.path.join(R, 'art', 'web')
A = open(os.path.join(R, 'app', 'assets.js'), encoding='utf-8').read()
def mp(n):
    m = re.search(r'const ' + n + r' = [{](.*?)[}];', A, re.S); return dict(re.findall(r"['\"]?([\w-]+)['\"]?: '([^']+)'", m.group(1))) if m else {}
ICONS, PICS = mp('icons'), mp('pics')
def resolve(k):
    if k.startswith('char:'): return 'characters/' + k.split(':')[1] + '.png'
    if k.startswith('icon:'): return ('icons/' + ICONS[k[5:]]) if k[5:] in ICONS else PICS.get(k[5:])
    if k.startswith('pic:'): return PICS.get(k[4:])
    for p in (f'cut/{k}.png', f'cut/{k}', f'photos/{k}', f'sourced/{k}', f'scenes/{k}.jpg', k):
        if os.path.isfile(os.path.join(W, p)): return p
c = json.load(open(os.path.join(R, 'docs', 'audit-sheets', '_catalog.json'), encoding='utf-8'))
seen = {}; 
for r in c:
    if r['ref'].startswith('model:'): continue
    f = resolve(r['ref'])
    for u in r['uses']:
        if not u['visible']: continue
        k = (r['ref'], u['grade'], u['folder'], u['file'])
        if k in seen: seen[k]['uses'] += 1; continue
        seen[k] = dict(id=f"{u['grade']}|{u['folder']}|{u['file']}|t{u['ti']+1}|{r['ref']}", file=f or '', ref=r['ref'], grade=u['grade'], subject=u['folder'], module=u['file'], topic=u['topic'], section=u['section'], card=u['title'], caption=u['caption'], uses=1,
            line1=f"{r['ref']} - {r['label']}", line2=f"G{u['grade']} {u['folder']} {u['file'][:-5]} | {u['topic']}", line3=f"{u['section']}: {u['title']} - {re.sub(chr(32)+'+', chr(32), u['caption'])[:150]}")
P = sorted(seen.values(), key=lambda p: (p['grade'], p['subject'], p['module'], p['topic']))
nm = [p for p in P if p['subject'] != 'mathematics']; m = [p for p in P if p['subject'] == 'mathematics']
json.dump(nm, open(os.path.join(R, 'docs', 'audit-sheets', 'pairs-nonmaths.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(m, open(os.path.join(R, 'docs', 'audit-sheets', 'pairs-maths.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(nm), len(m), 'nofile', sum(1 for p in P if not p['file']))
