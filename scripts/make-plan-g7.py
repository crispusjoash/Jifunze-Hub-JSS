"""Writes art/pic-plan-g7.json (which pictures go on every topic of every Grade 7 module of the non-maths subjects) and art/g7-new-pics-needed.tsv (topics that still lack fitting pictures).
Same shape as art/pic-plan-g8.json: {'pics': {key: {label, label_sw}}, 'place': {sub: {module id: {topic id: [keys]}}}, 'kw': {key: 'stems'}}.
  1. the pictures that sessions have added are in per-subject fragments art/pic-plan-g7-<code>.json (code = sci agri ss sw en cre hre ire pt cas):
       {"pics": {"key": {"label": "...", "label_sw": "..."}}, "kw": {"key": "stem stem"}, "place": {"1-1": {"t1": ["key", ...]}}}   (art/web/cut/x_<key>.png must exist)
  2. for every topic the fragment pictures come first, then the existing pool (art/web/cut/x_*.png with a keyword list in scripts/pic_kw_g8.py or a fragment) is searched by the
     words of the topic (module and topic titles, every board, the outcomes) and the best fitting ones fill the topic up to four pictures.
  3. topics that have fewer than three FITTING pictures are listed in art/g7-new-pics-needed.tsv (subject, module, topic, key, what the picture should show, svg|photo): draw or fetch
     them, see art/G7-PICTURES.md.  The plan still gets the best weak matches so no topic is left without pictures.
Usage: python scripts/make-plan-g7.py ; python scripts/apply-pics.py 7"""
import json, os, sys, glob, re, math, bisect
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
R = os.path.join(HERE, '..'); ART = os.path.join(R, 'art'); CUTD = os.path.join(ART, 'web', 'cut')
DIRS = {'sci': 'integrated-science', 'agri': 'agriculture-nutrition', 'ss': 'social-studies', 'sw': 'kiswahili', 'en': 'english', 'cre': 'christian-religious-education',
        'hre': 'hindu-religious-education', 'ire': 'islamic-religious-education', 'pt': 'pre-technical', 'cas': 'creative-arts-sports'}
SVGSUB = {'sci', 'pt', 'agri', 'cas'}
DIAGRAM_WORDS = ('cycle', 'diagram', 'structure', 'parts of', 'circuit', 'process', 'stages', 'flow', 'types of', 'layers', 'map of', 'chart')
from pic_kw_g8 import KW as KW8
G8 = json.load(open(os.path.join(ART, 'pic-plan-g8.json'), encoding='utf-8')); P9 = json.load(open(os.path.join(ART, 'pic-plan.json'), encoding='utf-8'))
WEAK = {'of', 'in', 'on', 'to', 'the', 'a', 'an', 'and', 'age', 'old', 'new', 'early', 'tool', 'list', 'group', 'hand', 'stone', 'light', 'water', 'line', 'good', 'help', 'use', 'work', 'time', 'people', 'home', 'life'}
STOP = WEAK | {'with', 'for', 'at', 'map', 'picture', 'photo', 'model', 'big', 'small', 'my', 'your', 'our', 'about', 'how', 'what', 'why', 'that', 'this', 'from', 'are', 'can', 'you', 'will', 'learn', 'topic',
               'explain', 'describe', 'identify', 'state', 'discuss', 'importance', 'examples', 'example', 'between', 'their', 'which', 'when', 'where', 'ya', 'wa', 'na', 'za', 'kwa', 'la', 'cha', 'vya'}

def strings(o, out):
    if isinstance(o, str): out.append(o)
    elif isinstance(o, list):
        for v in o: strings(v, out)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ('img', 'src', 'label', 'cap', 'label_sw'): strings(v, out)
def topic_text(m, t, full=True):
    s = [m['title'], t['title']]
    nt = next((i for i in t['items'] if i['id'] == 'nt'), None)
    if full and nt:
        for p in nt['pages']:
            if p['type'] != 'board' or p['title'].endswith(('worked examples', 'mifano iliyotatuliwa')): continue
            s.append(p['title'])
            for b in p['beats']:
                if not b.get('photo'): s += [o['t'] for o in b['ops'] if o.get('o') == 'w' and o.get('t')] + [b.get('full', b['say'])]
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ' '.join(s))).lower()
def toks(text): return sorted(set(re.findall(r'[a-z]+', text)))
def has(tk, stem):
    if len(stem) < 4: return stem in tk
    i = bisect.bisect_left(tk, stem); return i < len(tk) and tk[i].startswith(stem)

# ---- fragments
FR = {'pics': {}, 'kw': {}, 'place': {}}
for code in DIRS:
    p = os.path.join(ART, 'pic-plan-g7-%s.json' % code)
    if not os.path.exists(p): continue
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception as e: print('!! cannot read', p, e); continue
    for k, v in d.get('pics', {}).items(): FR['pics'][k] = v
    FR['kw'].update(d.get('kw', {}))
    for mid, ts in d.get('place', {}).items(): FR['place'].setdefault(code, {}).setdefault(mid, {}).update(ts)
HAVE = lambda k: os.path.exists(os.path.join(CUTD, 'x_%s.png' % k))
# ---- the pool: pictures with a keyword list and an image
KW = {k: v for k, v in KW8.items()}; KW.update(FR['kw'])
LABEL = {}
for k, v in P9['pics'].items(): LABEL[k] = dict(v)
for k, v in G8['pics'].items(): LABEL[k] = dict(v)
for k, v in FR['pics'].items(): LABEL[k] = dict(v)
POOL = sorted(k for k in KW if HAVE(k) and k in LABEL)
def lab(k): return LABEL[k].get('label', k)
ANCHOR = {k: set(w for w in re.findall(r'[a-z]+', k.lower() + ' ' + lab(k).lower()) if len(w) >= 3 and w not in STOP) for k in POOL}

# ---- topics
MODS = {}
for code, dn in DIRS.items():
    for f in sorted(glob.glob(os.path.join(R, 'content', 'grade7', dn, '[0-9]*-*.json'))):
        m = json.load(open(f, encoding='utf-8'))
        if 'topics' not in m: continue
        mid = re.match(r'(\d+-\d+)-', os.path.basename(f)).group(1); MODS[(code, mid)] = m
DOCS = {}; DF = {}
for (code, mid), m in MODS.items():
    for t in m['topics']:
        tk = toks(topic_text(m, t)); DOCS[(code, mid, t['id'])] = tk
        for k in POOL:
            for w in KW[k].split():
                if w not in WEAK and has(tk, w): DF[w] = DF.get(w, 0) + 1
N = max(1, len(DOCS))
def idf(w): return math.log((N + 1.0) / (DF.get(w, 0) + 1.0))
def score(k, tk):
    ws = [w for w in KW[k].split() if w not in WEAK and has(tk, w)]
    return sum(idf(w) for w in set(ws)), len(set(ws))
def fits(k, tk):
    sc, n = score(k, tk); anchor = any(a in tk or a + 's' in tk or a + 'es' in tk for a in ANCHOR[k])
    return (anchor and sc >= 4.5) or (n >= 4 and sc >= 11.0)
def usable(k, code): return HAVE(k) and (code != 'sw' or LABEL.get(k, {}).get('label_sw'))

place, used, needs, fitcount = {}, set(), [], {}
slugs = set(POOL)
for (code, mid), m in sorted(MODS.items(), key=lambda x: (list(DIRS).index(x[0][0]), [int(n) for n in x[0][1].split('-')])):
    for t in m['topics']:
        tid = t['id']; tk = DOCS[(code, mid, tid)]
        own = [k for k in FR['place'].get(code, {}).get(mid, {}).get(tid, []) if usable(k, code)]
        cand = sorted(((score(k, tk)[0], k) for k in POOL if usable(k, code) and k not in own), reverse=True)
        good = [k for sc, k in cand if sc > 0 and fits(k, tk)]
        weak = [k for sc, k in cand if sc > 0 and k not in good]
        keys = list(dict.fromkeys(own + good))[:4]
        nfit = len(keys)
        if len(keys) < 2: keys = list(dict.fromkeys(keys + weak))[:2]
        if not keys: keys = [k for k in ('books', 'lightbulb', 'globe', 'hands') if usable(k, code)][:2]
        place.setdefault(code, {}).setdefault(mid, {})[tid] = keys; used.update(keys); fitcount[(code, mid, tid)] = nfit
        if nfit < 3:
            title = t['title']; short = re.sub(r'\s+', ' ', title)
            # distinctive words of the topic that no fitting picture covers yet
            covered = set(w for k in keys[:nfit] for w in KW[k].split())
            heads = toks(topic_text(m, t, full=False))
            terms = sorted((w for w in heads if len(w) >= 5 and w not in STOP and not any(c.startswith(w[:5]) for c in covered)), key=lambda w: -idf(w[:5]))
            for n in range(3 - nfit):
                term = terms[n] if n < len(terms) else (re.findall(r'[a-z]{4,}', short.lower()) or ['topic'])[0]
                key = re.sub(r'[^a-z0-9]', '', term)[:22] or 'pic'
                base = key; i = 2
                while key in slugs: key = '%s%d' % (base, i); i += 1
                slugs.add(key)
                diag = code in SVGSUB or any(w in (short + ' ' + m['title']).lower() for w in DIAGRAM_WORDS)
                needs.append((code, mid, tid, key, 'Picture of "%s" for the topic "%s" (module "%s")' % (term, short, m['title']), 'svg' if diag else 'photo'))

pics = {}
for k in sorted(set(POOL) | used):
    if not HAVE(k): continue
    e = dict(LABEL.get(k, {'label': k.capitalize()}))
    if k in G8['pics'] and 'label_sw' in G8['pics'][k] and 'label_sw' not in e: e['label_sw'] = G8['pics'][k]['label_sw']
    pics[k] = e
out = {'pics': pics, 'place': place, 'kw': {k: KW[k] for k in pics if k in KW}}
json.dump(out, open(os.path.join(ART, 'pic-plan-g7.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
with open(os.path.join(ART, 'g7-new-pics-needed.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(('subject', 'module', 'topic', 'key', 'what the picture should show', 'svg|photo')) + '\n')
    for r in needs: fh.write('\t'.join(r) + '\n')
ntop = len(fitcount); lack = collections = None
import collections
per = collections.Counter(c for (c, mid, tid), n in fitcount.items() if n < 3); allc = collections.Counter(c for (c, mid, tid) in fitcount)
print('%d topics planned; pool %d pictures; new pictures needed: %d' % (ntop, len(POOL), len(needs)))
for c in DIRS: print('  %-4s topics %3d   fewer than 3 fitting pictures: %3d   rows in the tsv: %3d' % (c, allc[c], per[c], sum(1 for r in needs if r[0] == c)))
