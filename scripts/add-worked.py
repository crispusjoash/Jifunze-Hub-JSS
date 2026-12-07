"""Adds worked-example pages to modules of the non-maths subjects, after they are built (any builder): a board for the video (Watch and learn),
the matching Notes cards, and a 'Worked examples' section at the end of the revision notes.  Data: scripts/workedx/*.py, each defining
WORKED[(directory under content, module number like '3-2', topic number)] = [(question, [(line, why) ...], answer), ...].
Idempotent: earlier worked pages of the topic are replaced.  Run after build-*.py and before rv-enrich.py.   Usage: python scripts/add-worked.py"""
import json, os, sys, glob, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'workedx'))
from workedboard import worked_board, worked_rev as _wr0, _say, _sup, B, W, BX, head, board, PK, Y, GR, COLS
from mathmod import cards
sys.path.insert(0, os.path.join(HERE, 'maths'))
import mathcard
def worked_cards(name, exs, pics, lang, hero):
    """one card per example: the question on the card, the whole working in the right-hand panel (maths worker's layout, scripts/mathcard.py); the panel's picture is the topic's own picture"""
    pic = pics[0]['img'] if pics else ''
    pg = mathcard.worked_cards(name, exs, '', guide=hero, grade=9, lang=lang, pic=pic)
    for p in pg: p['worked'] = 1
    return pg
_wr = _wr0
def worked_rev(ex):
    """the revision-note section; steps without an explanation get no empty brackets"""
    return json.loads(json.dumps(_wr(ex), ensure_ascii=False).replace(' &nbsp;<i>()</i>', ''))
R = os.path.join(HERE, '..', 'content')
import re
def sw_fix(o):
    """Kiswahili modules: the fixed words of the worked-example pages in Swahili ('Mfano', never 'Example')"""
    if isinstance(o, dict): return {k: sw_fix(v) for k, v in o.items()}
    if isinstance(o, list): return [sw_fix(v) for v in o]
    if isinstance(o, str):
        o = re.sub(r'^Now let us solve problems\. Here are (\d+) worked problems about this topic\..*$', r'Sasa tutatatua mifano. Hapa kuna mifano \g<1> ya mada hii. Tunaanza na rahisi kisha magumu zaidi. Kila hatua imeandikwa ubaoni.', o)
        o = o.replace('Now let us solve problems', 'Sasa tutatatua mifano')
        o = re.sub(r'^(\d+) worked problems$', r'Mifano \g<1>', o).replace('easy first, trickier later', 'rahisi kwanza, magumu baadaye').replace('every step is shown', 'kila hatua inaonyeshwa')
        o = re.sub(r'^Worked example (\d+) of (\d+)$', r'Mfano \g<1>', o)
        o = re.sub(r'^Worked example (\d+)\.', r'Mfano \g<1>.', o)
        o = re.sub(r'^Example (\d+): step (\d+) of (\d+)$', r'Mfano \g<1>: hatua ya \g<2>', o)
        o = re.sub(r'^Example (\d+): answer$', r'Mfano \g<1>: jibu', o)
        o = re.sub(r'^Step (\d+)\.', r'Hatua ya \g<1>.', o)
        o = o.replace('So the answer is:', 'Basi jibu ni:').replace(': worked examples', ': mifano iliyotatuliwa')
        o = re.sub(r'^Answer: ', 'Jibu: ', o); o = re.sub(r'^<b>Example (\d+)\.</b>', r'<b>Mfano \g<1>.</b>', o)
        o = o.replace('<b>Answer:</b>', '<b>Jibu:</b>')
        return 'Mifano iliyotatuliwa' if o == 'Worked examples' else o
    return o

def parse_board(bd):
    """reads (question, [(line, why)], answer) back out of a worked-example board (numeric or wrapped layout), for topics whose examples were built into the module"""
    exs = []; cur = None
    def tx(b): return [(o['t'], o.get('s', 0), o.get('c')) for o in b.get('ops', []) if o.get('o') == 'w' and o.get('t')]
    for b in bd['beats']:
        t = tx(b)
        if not t: continue
        h = t[0][0]
        if re.match(r'^(Worked example|Mfano) \d+( of \d+)?$', h) or re.match(r'^Worked example \d+ of \d+$', h):
            cur = [' '.join(x[0] for x in t[1:]), [], '']; exs.append(cur)
        elif cur is None: continue
        elif re.match(r'^(Example|Mfano) \d+: (step|hatua)', h):
            body = t[1:]; line = ' '.join(x[0] for x in body if x[1] != 28); why = ' '.join(x[0] for x in body if x[1] == 28)
            cur[1].append((line, why))
        elif re.match(r'^(Example|Mfano) \d+: (answer|jibu)', h): cur[2] = ' '.join(x[0] for x in t[1:])
        elif h.startswith(('Answer: ', 'Jibu: ')): cur[2] = h.split(': ', 1)[1]
        elif b['say'].startswith(('Step ', 'Hatua ')):
            line = h; rest = re.sub(r'^(Step|Hatua ya) \d+\.\s*', '', b['say']); why = ''
            m = re.search(r'\.\s+([^.]+\.)$', rest)
            if m:
                cand = m.group(1); a = set(re.findall(r'\w+', cand.lower())); bb = set(re.findall(r'\w+', line.lower()))
                if len(a & bb) < 0.6 * max(1, len(a)): why = cand
            cur[1].append((line, why))
    return [(q, st, a) for q, st, a in exs if q and st]
TTLS = (': worked examples', ': mifano iliyotatuliwa')
def keep_cards(nc): return [p for p in nc['pages'] if not p.get('worked') and not p.get('title', '').endswith(TTLS)]
def topic_pics(nc):
    """the picture area of the topic's own notes cards (first card with real pictures); the worked-example cards show the same pictures"""
    for p in nc['pages']:
        if p.get('type') == 'npad' and not p.get('worked') and p.get('photo') and p.get('pics') and not all(x['img'].startswith('char:') for x in p['pics']): return p['pics']
    return None

# Integrated Science: worked examples (with their calculations) only where the topic really needs a calculation; every other science topic is concept work
SCI_KEEP = {('grade8', '2-1', 3), ('grade8', '2-2', 2), ('grade8', '3-1', 2), ('grade8', '3-1', 3), ('grade8', '3-2', 1), ('grade8', '3-2', 2), ('grade8', '3-2', 3),
            ('grade9', '1-1', 1), ('grade9', '1-1', 2), ('grade9', '1-2', 2), ('grade9', '2-1', 6), ('grade9', '2-2', 7), ('grade9', '2-4', 1), ('grade9', '2-4', 2), ('grade9', '2-4', 3),
            ('grade9', '3-1', 2), ('grade9', '3-1', 3), ('grade9', '3-2', 1), ('grade9', '3-2', 3), ('grade9', '3-2', 4), ('grade9', '3-2', 5)}
def sci_keep(d, mod, t): return not d.endswith('integrated-science') or (d.split('/')[0], mod, t) in SCI_KEEP
WORKED = {}
for f in sorted(sorted(glob.glob(os.path.join(HERE, 'workedx', 'x*.py')) + glob.glob(os.path.join(HERE, 'workedx', 'y*.py')))):
    w = importlib.import_module(os.path.basename(f)[:-3]).WORKED
    for k in w:
        if k in WORKED: print('!! duplicate key', k, 'in', os.path.basename(f))
    WORKED.update(w)
by = {}
for (d, mod, t), ex in WORKED.items():
    if sci_keep(d, mod, t): by.setdefault((d, mod), {})[t] = ex
done = 0
for (d, mod), topics in by.items():
    fs = glob.glob(os.path.join(R, d, mod + '-*.json'))
    if not fs: print('!! no module', d, mod); continue
    f = fs[0]; m = json.load(open(f, encoding='utf-8')); gl = [(g['term'], g['def']) for g in m.get('glossary', [])]
    for ti, ex in topics.items():
        t = m['topics'][ti - 1]; name = t['title']; items = {i['id']: i for i in t['items']}
        sw = 'kiswahili' in d; fix = sw_fix if sw else (lambda x: x); ttls = [name + x for x in TTLS]
        bd = fix(worked_board(name, ex))
        nt = items['nt']; nt['pages'] = [p for p in nt['pages'] if p.get('title') not in ttls] + [bd]
        if 'nc' in items: items['nc']['pages'] = keep_cards(items['nc']) + fix(worked_cards(name, ex, topic_pics(items['nc']), 'sw' if sw else 'en', m.get('hero', 'amani')))
        if 'rv' in items:
            pg = next((p for p in items['rv']['pages'] if p.get('type') == 'revnotes'), None)
            if pg: pg['sections'] = [s for s in pg['sections'] if s.get('h') not in ('Worked examples', 'Mifano iliyotatuliwa')] + [fix(worked_rev(ex))]
        done += 1
    json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(done, 'topics now have worked examples')

# ---------------------------------------------------------------------------------------------------------------------------------
# Every other topic of the non-maths subjects gets model answers built from its own revision notes: the exam-style question with its model answer, and
# the question headings of the revision notes with their points as the steps.  (Marked 'auto' so they are rebuilt, never doubled.)
CLEAN = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t).replace('&nbsp;', ' ')).strip()
def trim(t, n): return t  # Preserve complete model answers; the board layout wraps them.
def sentences(a): return [x.strip() for x in re.split(r'(?<=[.;!?])\s+', a) if x.strip()]
def auto_examples(rv, sw):
    ex = []; keyw = 'Wazo kuu: ' if sw else 'Key idea: '
    for e in rv.get('exam', [])[:1]:
        ss = sentences(CLEAN(e['a'])) or [CLEAN(e['a'])]
        ex.append((CLEAN(e['q']), [(trim(x, 150), '') for x in ss[:5]], trim(CLEAN(e['a']), 230)))
    seen = {ex[0][0]} if ex else set()
    for s in rv.get('sections', []):
        if s.get('t') != 'q' or s.get('h') in ('Worked examples', 'Mifano iliyotatuliwa') or len(ex) >= 3: continue
        h = CLEAN(s.get('h', '')); steps = []
        for b in s.get('b', []):
            if b.get('k') in ('ul', 'ol') and len(b['items']) >= 2: steps = [trim(CLEAN(i), 150) for i in b['items'][:5]]; break
            if b.get('k') == 'table' and len(b['rows']) >= 2: steps = [trim(CLEAN(r[0]) + ': ' + ', '.join(CLEAN(c) for c in r[1:]), 150) for r in b['rows'][:5]]; break
        if h and h not in seen and len(steps) >= 2:
            seen.add(h); ex.append((h, [(x, '') for x in steps], ('Muhtasari: ' if sw else 'Summary: ') + trim('; '.join(trim(x, 60) for x in steps), 200)))
    return ex
made = 0; skipped = 0
for g in ('grade7', 'grade8', 'grade9'):
    for d in sorted(os.listdir(os.path.join(R, g))):
        if d in ('mathematics', '_prekit') or not os.path.isdir(os.path.join(R, g, d)): continue
        sw = d == 'kiswahili'; fix = sw_fix if sw else (lambda x: x)
        for f in sorted(glob.glob(os.path.join(R, g, d, '*-*.json'))):
            m = json.load(open(f, encoding='utf-8'))
            if 'topics' not in m: continue
            gl = [(x['term'], x['def']) for x in m.get('glossary', [])]; ch = False
            for ti_, t in enumerate(m['topics']):
                items = {i['id']: i for i in t['items']}
                if 'nt' not in items or 'rv' not in items: continue
                if d == 'integrated-science' and not sci_keep(g + '/' + d, m['id'], ti_ + 1):     # concept topic: no worked-example pages at all
                    nt = items['nt']; n0 = len(nt['pages']); nt['pages'] = [p for p in nt['pages'] if not p.get('title', '').endswith(TTLS)]
                    if 'nc' in items: items['nc']['pages'] = keep_cards(items['nc'])
                    rv0 = next((p for p in items['rv']['pages'] if p.get('type') == 'revnotes'), None)
                    if rv0: rv0['sections'] = [x for x in rv0['sections'] if x.get('h') not in ('Worked examples', 'Mifano iliyotatuliwa')]
                    ch = True; continue
                nt = items['nt']; has = [p for p in nt['pages'] if p.get('title', '').endswith(TTLS)]
                if any(not p.get('auto') for p in has):          # examples built into the module: rebuild their Notes cards in the one-example-per-card layout
                    bds = [p for p in has if p.get('type') == 'board']
                    if bds and 'nc' in items:
                        exs = parse_board(bds[0])
                        if exs: items['nc']['pages'] = keep_cards(items['nc']) + fix(worked_cards(t['title'], exs, topic_pics(items['nc']), 'sw' if sw else 'en', m.get('hero', 'amani'))); ch = True
                    continue
                rv = next((p for p in items['rv']['pages'] if p.get('type') == 'revnotes'), None)
                ex = auto_examples(rv, sw) if rv else []
                if not ex: skipped += 1; continue
                name = t['title']; bd = fix(worked_board(name, ex)); bd['auto'] = 1
                nt['pages'] = [p for p in nt['pages'] if not p.get('title', '').endswith(TTLS)] + [bd]
                if 'nc' in items: items['nc']['pages'] = keep_cards(items['nc']) + fix(worked_cards(name, ex, topic_pics(items['nc']), 'sw' if sw else 'en', m.get('hero', 'amani')))
                rv['sections'] = [s for s in rv['sections'] if s.get('h') not in ('Worked examples', 'Mifano iliyotatuliwa')] + [fix(worked_rev(ex))]
                made += 1; ch = True
            if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(made, 'more topics now have model answers built from their revision notes;', skipped, 'topics had nothing to build from')
