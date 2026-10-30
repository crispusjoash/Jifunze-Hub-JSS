"""Gives every worked example in the revision notes the same diagram its notes card shows (number line, grid with the plotted points, shape, ...):
the nth 'wk' block of a topic gets 'img' = the diagram of the nth worked-example card (p.work.diagram), matched by order and checked by the question text.
Run after add-worked.py / apply-pics-cards.py (finish-all.sh does):  python scripts/add-rev-diagrams.py"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or '')).strip().lower()
tot = {'set': 0, 'cleared': 0, 'mismatch': 0}
for g in ('grade7', 'grade8', 'grade9'):
    for f in glob.glob(os.path.join(R, 'content', g, '*', '*-*.json')):
        if os.environ.get('ONLY') and os.environ['ONLY'] not in f.replace(os.sep, '/'): continue      # ONLY=grade7/mathematics limits a run to one folder
        m = json.load(open(f, encoding='utf-8'))
        if 'topics' not in m: continue
        ch = False
        for t in m['topics']:
            cards = [p for it in t['items'] if it['id'] == 'nc' for p in it['pages'] if p.get('work')]
            wks = [b for it in t['items'] for p in it.get('pages', []) if p.get('type') == 'revnotes' for s in p['sections'] for b in s.get('b', []) if b.get('k') == 'wk']
            if not wks: continue
            if len(cards) != len(wks):
                tot['mismatch'] += 1; continue
            for c, b in zip(cards, wks):
                cq = plain(c['steps'][0]['t']); bq = plain(' '.join(b['q']))
                dia = c['work'].get('diagram')
                ok = bq[:25] in cq
                if ok and dia and dia + '.png' in CUT and b.get('img') != dia: b['img'] = dia; tot['set'] += 1; ch = True
                elif ('img' in b) and not (ok and dia): b.pop('img'); tot['cleared'] += 1; ch = True
        if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(tot)
