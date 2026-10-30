"""Makes sure EVERY notes card (npad) of the non-maths subjects, Grade 8 and Grade 9, shows relevant pictures beside the notepad instead of the guide character alone.
Run last of the picture steps (after add-worked.py): python scripts/apply-pics-cards.py
Cards that already carry real pictures are left alone.  For the others the pictures are chosen from the words of the topic and of the card (keyword list in
art/pic-plan-g8.json 'kw'; the pictures are the x_<key>.png files in art/web/cut); Kiswahili modules only use pictures that have a Swahili label.
If a topic's words match nothing, a few general pictures of the subject are used so no card is left without one."""
import json, os, sys, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
P9 = json.load(open(os.path.join(R, 'art', 'pic-plan.json'), encoding='utf-8')); G8 = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8'))
PICS = dict(P9['pics']); PICS.update(G8['pics']); KW = dict(G8['kw'])
DENY = {k: set(v) for k, v in G8.get('deny', {}).items()}      # 'g8:<folder>:<module>:<topic>': pictures that must not be used on that topic
CUR = set()
import g7plan; G7ONLY = g7plan.load(PICS, KW)       # Grade 7-only pictures are used on Grade 7 cards only (see scored())
DG = json.load(open(os.path.join(R, 'art', 'pic-plan-diagrams.json'), encoding='utf-8'))   # labelled diagrams (scripts/scidia.py): mirrors, lenses, circuits, cells, ...
PICS.update(DG['pics']); DIAG = set(DG['pics']); DRX = {k: re.compile(v) for k, v in DG['rx'].items()}
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
HAVE = lambda k: k in PICS and 'x_%s.png' % k in CUT
STEM = {k: re.compile(r'(?<![a-z])(?:' + '|'.join(re.escape(w) for w in v.split()) + ')') for k, v in KW.items()}
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}
GENERIC = {'english': ['books', 'diary', 'megaphone', 'microphone'],  'german': ['books', 'diary', 'megaphone', 'headphones'], 'indigenous-languages': ['books', 'diary', 'megaphone', 'microphone'], 'mandarin': ['books', 'globe', 'megaphone', 'diary'],'kiswahili': ['books', 'diary', 'megaphone', 'headphones'], 'arabic': ['books', 'diary', 'megaphone', 'headphones'], 'christian-religious-education': ['bible', 'cross', 'dove2', 'candle'],
           'islamic-religious-education': ['quran', 'mosque', 'minaret', 'tasbih'], 'hindu-religious-education': ['diya', 'lotus', 'incense', 'bangle'],
           'social-studies': ['globe', 'compassrose', 'kenyaflag', 'baobab'], 'agriculture-nutrition': ['maize', 'seedling', 'kale', 'compost'],
           'integrated-science': ['lightbulb', 'thermometer', 'leaf', 'globe'], 'pre-technical': ['hammer', 'tapemeasure', 'laptop', 'clock'],
           'creative-arts': ['palette', 'drum', 'piano', 'colourwheel'], 'creative-arts-sports': ['palette', 'drum', 'football', 'trophy']}
def sw(d): return d == 'kiswahili'
def lab(k, d): return (PICS[k].get('label_sw') or PICS[k]['label']) if sw(d) else PICS[k]['label']
def usable(k, d): return HAVE(k) and (not sw(d) or PICS[k].get('label_sw'))
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).lower()
def scored(text, d):
    out = []
    for k, pats in STEM.items():
        if not usable(k, d) or (k in G7ONLY and not G7) or k in CUR: continue
        sc = len(set(pats.findall(text)))
        if sc: out.append((sc, k))
    return [k for _, k in sorted(out, key=lambda x: (-x[0], x[1]))]
def pics(keys, d): return [{'img': 'x_' + k, 'label': lab(k, d), 'x': x, 'y': y, 'w': w} for k, (x, y, w) in zip(keys, LAY[len(keys)])]
def texts(b): return [o['t'] for o in b.get('ops', []) if o.get('o') == 'w' and o.get('t')]

def dias(t, d):
    """labelled diagrams whose subject the text talks about (distinctive phrases, see scripts/scidia.py)"""
    return [k for k, rx in DRX.items() if usable(k, d) and rx.search(t) and k not in CUR]
def has_dia(p, d):
    """does the card talk about something that has a labelled diagram? (then the diagram is put first in the picture panel)"""
    t = plain(' '.join(s_['t'] for s_ in p['steps'])) + ' ' + p['title'].lower()
    return bool(dias(t, d))
total = {'cards': 0, 'generic': 0, 'diagram': 0}
G7 = False
for g in ('grade7', 'grade8', 'grade9'):
    G7 = g == 'grade7'
    for d in sorted(os.listdir(os.path.join(R, 'content', g))):
        if d in ('mathematics', '_prekit') or not os.path.isdir(os.path.join(R, 'content', g, d)): continue
        gen = [k for k in GENERIC.get(d, []) if usable(k, d)]
        for f in glob.glob(os.path.join(R, 'content', g, d, '*-*.json')):
            m = json.load(open(f, encoding='utf-8'))
            if 'topics' not in m: continue
            ch = False
            for t in m['topics']:
                CUR = DENY.get('g%s:%s:%s:%s' % (g[5:], d, '-'.join(os.path.basename(f).split('-')[:2]), t['id']), set())
                nc = next((i for i in t['items'] if i['id'] == 'nc'), None); nt = next((i for i in t['items'] if i['id'] == 'nt'), None)
                if not nc: continue
                for p in nc['pages']:
                    if p.get('work'):
                        dk = dias(plain(' '.join(x['t'] for x in p['steps']) + ' ' + ' '.join(st['line'] for st in p['work']['steps'])), d)
                        if dk and p['work'].get('diagram') != 'x_' + dk[0]: p['work']['diagram'] = 'x_' + dk[0]; total['diagram'] += 1; ch = True
                for p in nc['pages']:      # a diagram stays only on a card that talks about its subject
                    if p.get('type') == 'npad' and not p.get('work') and any(x['img'].startswith('x_d_') for x in p.get('pics', [])):
                        txt = plain(' '.join(s_['t'] for s_ in p['steps'])) + ' ' + p['title'].lower(); okd = set('x_' + k for k in dias(txt, d))
                        if any(x['img'].startswith('x_d_') and x['img'] not in okd for x in p['pics']): p['pics'] = []; p.pop('dia', None); ch = True
                todo = [p for p in nc['pages'] if p.get('type') == 'npad' and (all(x['img'].startswith('char:') for x in p.get('pics', [])) or p.get('dia') or has_dia(p, d)) and not p.get('work')]
                if not todo: continue
                boards = [p for p in (nt['pages'] if nt else []) if p.get('type') == 'board']
                ttext = ' '.join([t['title']] + [b.get('full', b['say']) + ' ' + ' '.join(texts(b)) for bd in boards for b in bd['beats'] if not b.get('photo')]).lower()
                base = scored(ttext, d)[:3]
                if len(base) < 2:
                    base = list(dict.fromkeys(base + gen))[:3]
                    total['generic'] += 1
                for p in todo:
                    ctext = plain(' '.join(s['t'] for s in p['steps'])) + ' ' + p['title'].lower()
                    own = [k for k in scored(ctext, d) if k not in base[:1]]
                    dk = dias(ctext, d)[:2]; p.pop('dia', None)
                    ks = list(dict.fromkeys(dk + base[:2] + own[:2] + base[2:]))[:max(len(dk), 3 if len(base) > 2 else 2)]
                    if dk: p['dia'] = 1; total['diagram'] += 1
                    if not ks: continue
                    p['pics'] = pics(ks, d); p['photo'] = True; p.pop('poses', None); total['cards'] += 1; ch = True
            if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(total, 'cards given pictures')
