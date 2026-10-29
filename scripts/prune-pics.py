"""Removes loosely matched pictures from the Grade 8 notes cards and revision-note picture strips.
A picture x_<key> (keyword list KW[key] in art/pic-plan-g8.json) stays only when at least two different keywords of it occur in the topic's own text
(a single weak word such as 'stones' or 'dam' used to bring in a stone hand axe or a water dam on the Hajj lessons).  On a card the first picture is always kept.
Pictures without a keyword list (diagrams, line drawings, photos placed by hand) are never touched.
Run after apply-pics-cards.py (finish-all.sh does):  python scripts/prune-pics.py"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
G8 = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8')); KW = dict(G8['kw'])
WEAK = {'of', 'in', 'on', 'to', 'the', 'a', 'an', 'and', 'age', 'old', 'new', 'early', 'tool', 'list', 'group', 'hand', 'stone', 'light', 'water', 'line'}      # words too common to prove a picture belongs
STEM = {k: re.compile(r'(?<![a-z])(?:' + '|'.join(re.escape(w) for w in v.split() if w not in WEAK) + ')') for k, v in KW.items()}
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}
SKIP = {'img', 'src', 'label', 'cap', 'label_sw'}
def strings(o, out):
    if isinstance(o, str): out.append(o)
    elif isinstance(o, list):
        for v in o: strings(v, out)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in SKIP: strings(v, out)
def labels(o, out):
    if isinstance(o, list):
        for v in o: labels(v, out)
    elif isinstance(o, dict):
        for k in ('label', 'cap', 'label_sw'):
            if isinstance(o.get(k), str): out.add(o[k])
        for v in o.values(): labels(v, out)
def topic_text(t):
    """the topic's own words, without the captions of its pictures and the lines that only announce them"""
    s = []; strings(t, s); lab = set(); labels(t, lab)
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ' '.join(x for x in s if not re.match(r'(Look at these pictures|Pictures for this part|Pictures:)', x)))).lower()
    for l in sorted(lab, key=len, reverse=True):
        if len(l) > 2: txt = txt.replace(l.lower(), ' ')
    return txt
def hits(img, text):
    k = img[2:] if img.startswith('x_') else None
    return len(set(STEM[k].findall(text))) if k in STEM else 99      # not a keyword picture: keep
total = {'cards': 0, 'figs': 0, 'boards': 0, 'pics': 0}
for d in sorted(os.listdir(os.path.join(R, 'content', 'grade8'))):
    for f in glob.glob(os.path.join(R, 'content', 'grade8', d, '*-*.json')):
        m = json.load(open(f, encoding='utf-8'))
        if 'topics' not in m: continue
        ch = False
        for t in m['topics']:
            text = topic_text(t)
            for it in t['items']:
                for p in it.get('pages', []):
                    if p.get('type') == 'npad' and p.get('pics') and not p.get('work'):
                        ps = p['pics']; keep = [x for i, x in enumerate(ps) if i == 0 or hits(x['img'], text) >= 2]
                        if len(keep) < len(ps) and all(x['img'].startswith('x_') for x in ps):
                            total['pics'] += len(ps) - len(keep); total['cards'] += 1; ch = True
                            p['pics'] = [dict(x, x=LAY[len(keep)][i][0], y=LAY[len(keep)][i][1], w=LAY[len(keep)][i][2]) for i, x in enumerate(keep)]
                    if p.get('type') == 'board':
                        keep_beats = []
                        for b in p['beats']:
                            ims = [i for i, o in enumerate(b.get('ops', [])) if o.get('o') == 'im']
                            if b.get('photo') and len(ims) == 1 and b['ops'][ims[0]]['src'].startswith('x_') and hits(b['ops'][ims[0]]['src'], text) < 2:
                                total['pics'] += 1; total['boards'] += 1; ch = True; continue
                            if b.get('photo') and len(ims) == 2 and all(b['ops'][i]['src'].startswith('x_') for i in ims):
                                good = [i for i in ims if hits(b['ops'][i]['src'], text) >= 2]
                                if len(good) < 2:
                                    total['pics'] += 2 - len(good); total['boards'] += 1; ch = True
                                    if not good: continue
                                    gi = good[0]; old = [b['ops'][i + 1]['t'] for i in ims]; new = b['ops'][gi + 1]['t']
                                    b['ops'] = [o for j, o in enumerate(b['ops']) if j not in (set(ims) | set(i + 1 for i in ims)) or j in (gi, gi + 1)]
                                    for o in b['ops']:
                                        if o.get('o') == 'im': o['x'] = 360
                                        elif o.get('o') == 'w' and o.get('t') == new: o['x'] = 640.0
                                    b['say'] = b['say'].replace(', '.join(old), new).replace('these pictures', 'this picture').replace('They show', 'It shows')
                            keep_beats.append(b)
                        p['beats'] = keep_beats
                    if p.get('type') == 'revnotes':
                        for s in p.get('sections', []):
                            nb = []
                            for b in s.get('b', []):
                                if b.get('k') == 'fig' and b.get('apic'):
                                    k2 = [x for x in b['imgs'] if hits(x['img'], text) >= 2]
                                    if len(k2) < len(b['imgs']):
                                        total['pics'] += len(b['imgs']) - len(k2); total['figs'] += 1; ch = True
                                        if not k2: continue
                                        b['imgs'] = k2
                                nb.append(b)
                            s['b'] = nb
        if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(total)
