"""Keeps only pictures that really belong to the section they sit in (Grade 8 and Grade 9, every subject except mathematics), and tops the sections up with relevant ones.
A picture x_<key> (keyword list KW[key] in art/pic-plan-g8.json, label in the picture plans) is kept on a card, video board or revision strip only when
  * its own name is mentioned in the topic (an 'anchor': the key or a word of its label, e.g. 'drop' for the water-drop photo), and the topic has some more words of its keyword list, or
  * the keyword list is matched very strongly.
Keywords are weighted by how rare they are across all topics (a word like 'water' or 'clean' proves little, 'kaaba' proves a lot).
After removing the misfits, a notes card that has fewer than three pictures gets the best-matching pictures of ITS OWN text (anchor present in the card), so the section is
illustrated by something relevant.  Pictures without a keyword list (diagrams, line drawings, photos placed by hand) are never touched.
Run after apply-pics-cards.py (finish-all.sh does):  python scripts/prune-pics.py"""
import json, os, glob, re, math, bisect
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
G8 = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8')); P9 = json.load(open(os.path.join(R, 'art', 'pic-plan.json'), encoding='utf-8'))
KW = {k: [w for w in v.split() if len(w) >= 2] for k, v in G8['kw'].items()}
PICS = {**P9['pics'], **G8['pics']}
DENY = {k: set(v) for k, v in G8.get('deny', {}).items()}      # 'g8:<folder>:<module>:<topic>': pictures that must not be used on that topic
KEEP = {k: set(v) for k, v in G8.get('keep', {}).items()}      # same key: pictures that stay on that topic although the word test is too strict for them
CURD, CURK = set(), set()
import g7plan; _g7kw = {k: ' '.join(v) for k, v in KW.items()}; G7ONLY = g7plan.load(PICS, _g7kw)
for _k, _v in _g7kw.items(): KW.setdefault(_k, [w for w in _v.split() if len(w) >= 2])
CURG7 = False        # the Grade 7-only pictures are offered to Grade 7 sections only
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
WEAK = {'of', 'in', 'on', 'to', 'the', 'a', 'an', 'and', 'age', 'old', 'new', 'early', 'tool', 'list', 'group', 'hand', 'stone', 'light', 'water', 'line'}      # words too common to count
STOP = WEAK | {'with', 'for', 'at', 'map', 'picture', 'photo', 'model', 'big', 'small', 'my', 'your', 'our'}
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
def clean_text(o):
    """the words of a piece of content, without the captions of its pictures and the lines that only announce them"""
    s = []; strings(o, s); lab = set(); labels(o, lab)
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ' '.join(x for x in s if not re.match(r'(Look at these pictures|Pictures for this part|Pictures:)', x)))).lower()
    txt = re.sub(r'notes cards?|revision notes?|watch and learn|quick questions?|try it|worked examples?|let us work through it step by step|tufuate hatua kwa hatua|kadi za maelezo|maelezo ya marudio|mifano? iliyotatuliwa|jaribu mwenyewe|tazama na ujifunze|maswali mafupi|question|answer|swali|jibu|study|step by step', ' ', txt)      # words every lesson has prove nothing about its subject
    for l in sorted(lab, key=len, reverse=True):
        if len(l) > 2: txt = txt.replace(l.lower(), ' ')
    return txt
def toks(text): return sorted(set(re.findall(r'[a-z]+', text)))
def has(tk, stem):
    i = bisect.bisect_left(tk, stem); return i < len(tk) and tk[i].startswith(stem)
ANCHOR = {}
for k in KW:
    ANCHOR[k] = set(w for w in re.findall(r'[a-z]+', k.lower() + ' ' + PICS.get(k, {}).get('label', '').lower()) if len(w) >= 3 and w not in STOP)
# how rare is each keyword over all non-mathematics topics
TOPICS = []
for g in ('grade8', 'grade9'):
    for d in sorted(os.listdir(os.path.join(R, 'content', g))):
        if d in ('mathematics', '_prekit') or not os.path.isdir(os.path.join(R, 'content', g, d)): continue
        TOPICS += glob.glob(os.path.join(R, 'content', g, d, '*-*.json'))
DF = {}; _N = 0
for f in TOPICS:            # keyword rarity is measured on Grades 8 and 9 only, so adding Grade 7 does not change their results
    m = json.load(open(f, encoding='utf-8'))
    for t in m.get('topics', []):
        tk = toks(clean_text(t)); _N += 1
        for ws in KW.values():
            for w in ws:
                if w not in WEAK and has(tk, w): DF[w] = DF.get(w, 0) + 1
def idf(w): return math.log((_N + 1.0) / (DF.get(w, 0) + 1.0))
def score(k, tk):
    ws = set(w for w in KW[k] if w not in WEAK and has(tk, w))
    return sum(idf(w) for w in ws), len(ws)
def ok(img, tk):
    """does the picture x_<key> belong in a section with these words?"""
    k = img[2:] if img.startswith('x_') else None
    if k in CURD: return False
    if k in CURK: return True
    if k not in KW: return True          # not a keyword picture: keep
    if k in G7ONLY and not CURG7: return True      # Grade 7-only picture: never judged by (or placed in) Grade 8/9 sections
    sc, n = score(k, tk); anchor = any(has(tk, a) for a in ANCHOR[k])
    return (anchor and sc >= 3.0) or (n >= 4 and sc >= 11.0)
def candidates(tk, have, want):
    out = []
    for k in KW:
        if 'x_' + k in have or 'x_%s.png' % k not in CUT or (k in G7ONLY and not CURG7) or k in CURD: continue
        sc, n = score(k, tk)
        if any(has(tk, a) for a in ANCHOR[k]) and sc >= 4.0: out.append((sc, k))
    return ['x_' + k for sc, k in sorted(out, reverse=True)[:want]]
def label_of(img, sw=False):
    v = PICS.get(img[2:], {}); return (v.get('label_sw') if sw and v.get('label_sw') else v.get('label', ''))

total = {'cards': 0, 'figs': 0, 'boards': 0, 'pics': 0, 'added': 0}
for d7 in sorted(os.listdir(os.path.join(R, 'content', 'grade7'))):
    if d7 not in ('mathematics', '_prekit') and os.path.isdir(os.path.join(R, 'content', 'grade7', d7)): TOPICS += glob.glob(os.path.join(R, 'content', 'grade7', d7, '*-*.json'))
for f in TOPICS:
    CURG7 = (os.sep + 'grade7' + os.sep) in f or '/grade7/' in f
    sw = '/kiswahili/' in f.replace(chr(92), '/')
    m = json.load(open(f, encoding='utf-8'))
    if 'topics' not in m: continue
    ch = False
    for t in m['topics']:
        _key = 'g%s:%s:%s:%s' % (f.replace(chr(92), '/').split('/')[-3][5:], f.replace(chr(92), '/').split('/')[-2], '-'.join(os.path.basename(f).split('-')[:2]), t['id']); CURD = DENY.get(_key, set()); CURK = KEEP.get(_key, set())
        ttk = toks(clean_text(t))
        for it in t['items']:
            for p in it.get('pages', []):
                if p.get('type') == 'npad' and p.get('work') and str(p['work'].get('diagram') or '').startswith('x_') and not p['work']['diagram'].startswith('x_d_'):
                    dg = p['work']['diagram']          # the picture beside the working of a worked example must belong to THIS example
                    ctk = toks(clean_text(p) + ' ' + clean_text(p['work']))
                    if not ok(dg, ctk):
                        best = candidates(ctk, set(), 1) or candidates(ttk, set(), 1)
                        if best: p['work']['diagram'] = best[0]
                        else: p['work'].pop('diagram', None)
                        total['pics'] += 1; total['cards'] += 1; ch = True
                if p.get('type') == 'npad' and p.get('pics') and not p.get('work'):
                    ps = p['pics']
                    if not all(x['img'].startswith('x_') and not x['img'].startswith('x_d_') for x in ps): continue
                    keep = [x for x in ps if ok(x['img'], ttk)]
                    removed = len(ps) - len(keep)
                    if len(keep) < 3:      # top up from the words of this very card
                        ctk = toks(clean_text(p)); have = set(x['img'] for x in keep)
                        for key in candidates(ctk, have, 3 - len(keep)):
                            keep.append({'img': key, 'label': label_of(key, sw), 'x': 0, 'y': 0, 'w': 0}); total['added'] += 1
                    if [x['img'] for x in keep] != [x['img'] for x in ps]:
                        total['pics'] += removed; total['cards'] += 1; ch = True
                        if keep: p['pics'] = [dict(x, x=LAY[len(keep)][i][0], y=LAY[len(keep)][i][1], w=LAY[len(keep)][i][2]) for i, x in enumerate(keep)]
                        else: p['pics'] = [{'img': 'char:amani:point', 'label': '', 'x': 231, 'y': 11, 'w': 178}]
                if p.get('type') == 'board':
                    keep_beats = []
                    for b in p['beats']:
                        ims = [i for i, o in enumerate(b.get('ops', [])) if o.get('o') == 'im']
                        if b.get('photo') and len(ims) == 1 and b['ops'][ims[0]]['src'].startswith('x_') and not ok(b['ops'][ims[0]]['src'], ttk):
                            total['pics'] += 1; total['boards'] += 1; ch = True; continue
                        if b.get('photo') and len(ims) == 2 and all(b['ops'][i]['src'].startswith('x_') for i in ims):
                            good = [i for i in ims if ok(b['ops'][i]['src'], ttk)]
                            if len(good) < 2:
                                total['pics'] += 2 - len(good); total['boards'] += 1; ch = True
                                if not good: continue
                                gi = good[0]; old = [b['ops'][i + 1]['t'] for i in ims]; new = b['ops'][gi + 1]['t']
                                b['ops'] = [o for j, o in enumerate(b['ops']) if j not in (set(ims) | set(i + 1 for i in ims)) or j in (gi, gi + 1)]
                                for o in b['ops']:
                                    if o.get('o') == 'im': o['x'] = 360
                                    elif o.get('o') == 'w' and o.get('t') == new: o['x'] = 640.0
                                b['say'] = b['say'].replace(', '.join(old), new).replace('these pictures', 'this picture').replace('They show', 'It shows')
                        imb = next((o for o in b.get('ops', []) if o.get('blend') and o.get('o') == 'im'), None)
                        if imb and imb['src'].startswith('x_') and not ok(imb['src'], ttk):      # a picture blended into a teaching beat that does not suit the topic
                            b['ops'] = [o for o in b['ops'] if not o.get('blend')]; total['pics'] += 1; total['boards'] += 1; ch = True
                        keep_beats.append(b)
                    p['beats'] = keep_beats
                if p.get('type') == 'revnotes':
                    for s in p.get('sections', []):
                        nb = []
                        for b in s.get('b', []):
                            if b.get('k') == 'fig' and b.get('apic'):
                                k2 = [x for x in b['imgs'] if ok(x['img'], ttk)]
                                if len(k2) < len(b['imgs']):
                                    total['pics'] += len(b['imgs']) - len(k2); total['figs'] += 1; ch = True
                                    if not k2:
                                        extra = candidates(toks(clean_text(s)), set(), 2)      # the pictures that this section's own words call for
                                        if not extra: continue
                                        b['imgs'] = [{'img': e, 'cap': label_of(e, sw)} for e in extra]; total['added'] += len(extra)
                                    else: b['imgs'] = k2
                            nb.append(b)
                        s['b'] = nb
    if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(total)
