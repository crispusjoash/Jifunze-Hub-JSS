"""Maths notes cards, last step of finish-all.sh:
  * every 'Drawing example N' card showed one figure for the whole topic (Constructing 105° showed the 120° figure).  It now shows its own drawing: the picture of worked example N,
    stepping through the frames of that drawing when there is one frame for each step of the card;
  * 'a 8 cm', 'a 80° angle' become 'an 8 cm', 'an 80° angle'.
Idempotent.  Usage: python scripts/fix-drawing-cards.py"""
import json, glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..'); CUT = os.path.join(R, 'art', 'web', 'cut')
AN = re.compile(r"\b([Aa]) (8\d?|11|18)(?=(?:\.\d+)?(?:°| ?cm\b| ?m\b| ?km\b| ?kg\b| degrees?\b|-))")
SKIP = {'img', 'src', 'diagram', 'pic', 'id', 'type', 'file'}
def has(k): return os.path.exists(os.path.join(CUT, k + '.png'))
def grammar(o):
    n = 0
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k not in SKIP:
                    new, c = AN.subn(lambda m: m.group(1) + 'n ' + m.group(2), v)
                    if c: o[k] = new; n += c
            else: n += grammar(v)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                new, c = AN.subn(lambda m: m.group(1) + 'n ' + m.group(2), v)
                if c: o[i] = new; n += c
            else: n += grammar(v)
    return n
cards = stepped = fixed = 0
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', 'mathematics', '*.json'))):
    if os.path.basename(f) == 'curriculum-map.json': continue
    m = json.load(open(f, encoding='utf-8')); before = json.dumps(m, sort_keys=True)
    for t in m.get('topics', []):
        for it in t.get('items', []):
            pages = it.get('pages', [])
            work = {}
            for p in pages:
                g = re.match(r'Worked example (\d+)', p.get('title', ''))
                if g and p.get('type') == 'npad' and isinstance(p.get('work'), dict) and isinstance(p['work'].get('diagram'), str): work[int(g.group(1))] = p['work']['diagram']
            for p in pages:
                g = re.match(r'Drawing example (\d+): ', p.get('title', ''))
                if not g or p.get('type') != 'npad': continue
                d = work.get(int(g.group(1)))
                if not d or not has(d): continue
                cards += 1
                pic = next((q for q in p.get('pics', []) if not str(q.get('img')).startswith('char:')), None)
                if pic is None: continue
                pic['img'] = d
                base, last = re.match(r'(.*)_(\d+)$', d).groups() if re.search(r'_\d+$', d) else (d, None)
                count = 0
                if last is not None:
                    while has('%s_%d' % (base, count)): count += 1
                S = p.get('steps', [])
                if count and count == len(S) and all(isinstance(s, dict) for s in S):
                    for i, s in enumerate(S): s['pic'] = '%s_%d' % (base, i)
                    stepped += 1
    grammar(m)
    if json.dumps(m, sort_keys=True) != before:
        fixed += 1; json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('drawing cards: %d show their own drawing, %d step through its frames, %d lessons changed' % (cards, stepped, fixed))
