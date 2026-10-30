"""Grade 8 pictures for the non-maths subjects (English, Kiswahili, CRE, IRE, HRE, Social Studies, Pre-Technical, Agriculture and Nutrition, Integrated Science).
Run through:  python scripts/apply-pics.py 8      (after build-lang.py and rv-enrich.py; it rebuilds the pictures from scratch each time, so it is safe to repeat)
  * Watch and learn: a lead picture beat for the topic (art/pic-plan-g8.json 'place'), then a picture beat after every other content beat, chosen from the words of that beat (art/pic-plan-g8.json 'kw')
  * Notes cards: each card (one per board) shows up to four pictures that suit that board
  * Revision notes: after each paragraph a figure with the pictures of that beat
Kiswahili modules only use pictures that have a Swahili label, and every caption and spoken line is in Swahili."""
import json, os, sys, glob, re, functools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathboard import W, B, IM, LN, head, Y
import blendpic       # pictures are blended into the teaching beats (no picture-only screens)
R = os.path.join(HERE, '..'); G8 = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8'))
GN = os.environ.get('PICS_GRADE', '8')            # '7': Grade 7 (art/pic-plan-g7.json, built by make-plan-g7.py); the shared pictures keep the Grade 8 meaning
GDIR = 'grade' + GN
PICS, KW = dict(G8['pics']), dict(G8['kw'])
DENY = {k: set(v) for k, v in G8.get('deny', {}).items()}      # 'g8:<folder>:<module>:<topic>': pictures that must not be used on that topic (a keyword hit that means something else there)
CUR = set()
if GN == '7':
    import g7plan; G7 = g7plan.plan(); g7plan.load(PICS, KW); G8 = dict(G8, place=G7['place'])
DIRS = {'sci': 'integrated-science', 'agri': 'agriculture-nutrition', 'ss': 'social-studies', 'sw': 'kiswahili', 'en': 'english', 'cre': 'christian-religious-education', 'hre': 'hindu-religious-education', 'ire': 'islamic-religious-education', 'pt': 'pre-technical', 'cas': 'creative-arts-sports'}
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
HAVE = lambda k: 'x_%s.png' % k in CUT
def _beat_texts():
    out = []
    for sub, dn in DIRS.items():
        for f in glob.glob(os.path.join(R, 'content', GDIR, dn, '[0-9]*-*.json')):
            for t in json.load(open(f, encoding='utf-8'))['topics']:
                nt = next((i for i in t['items'] if i['id'] == 'nt'), None)
                for p in (nt['pages'] if nt else []):
                    if p['type'] != 'board' or p['title'].endswith(('worked examples', 'mifano iliyotatuliwa')): continue
                    for b in p['beats']:
                        if b.get('photo'): continue
                        tx = [o['t'] for o in b['ops'] if o.get('o') == 'w' and o.get('t') and not o.get('blend')]
                        if tx: out.append(' '.join(tx + [b.get('full', b['say'])]).lower())
    return out
# a stem that matches many beats says nothing about one beat (and, time, group ...): drop it; stems shorter than 4 letters must be a whole word
ALL = _beat_texts(); VAGUE = set(); BLOB = chr(10).join(ALL)
@functools.lru_cache(maxsize=None)
def _pat(w): return re.compile(r'(?<![a-z])' + re.escape(w) + (r'(?![a-z])' if len(w) < 4 else ''))
for _k, _v in KW.items():
    for _w in _v.split():
        if len(_pat(_w).findall(BLOB)) > 0.035 * len(ALL): VAGUE.add((_k, _w))   # (counted over all text; a beat with several hits counts a little more, fine)
STEM = {k: re.compile('(?:' + '|'.join(_pat(w).pattern for w in v.split() if (k, w) not in VAGUE) + ')') if [w for w in v.split() if (k, w) not in VAGUE] else None for k, v in KW.items()}
AUDIT = []

def lab(k, sub): return PICS[k].get('label_sw') or PICS[k]['label'] if sub == 'sw' else PICS[k]['label']
def usable(k, sub): return HAVE(k) and (sub != 'sw' or PICS[k].get('label_sw'))
FIGOPS = ('ci', 'bx', 'ar', 'dt', 'ov', 'pg', 'arc', 'im')
def is_fig(b):
    """a drawn figure beat (note heads on a staff, a pulse diagram, a plot arc ...): its few words label the drawing, so no keyword picture is blended into it"""
    return any(o.get('o') in FIGOPS and not o.get('blend') for o in b['ops']) or sum(o.get('o') == 'ln' for o in b['ops']) > 1
def texts(b): return [o['t'] for o in b['ops'] if o.get('o') == 'w' and o.get('t') and not o.get('blend')]
def scored(text, sub):
    text = text.lower(); out = []
    for k, pats in STEM.items():
        if pats is None or not usable(k, sub): continue
        if k in CUR: continue
        sc = len(set(pats.findall(text)))
        if sc: out.append((sc, k))
    return sorted(out, key=lambda x: (-x[0], x[1]))
def pick(text, base, avoid, sub, n=2):
    """up to n pictures for a stretch of text: keyword matches first, then the topic's own pictures"""
    got = [k for _, k in scored(text, sub) if k not in avoid][:n]                       # keyword evidence only
    if not got:                                                                          # no evidence: the topic-level picture (one)
        got = [k for k in base if k not in avoid][:1] or base[:1]
    return got[:n]

def thead(t, c=Y):
    """the picture beat's title: shrinks (and is cut if needed) so long topic titles stay on the board"""
    t = t if len(t) <= 78 else t[:77].rsplit(' ', 1)[0] + '...'
    s = max(26, min(54, int(1170 / (0.47 * max(1, len(t)))))); return [W(t, 60, 74, s=s, c=c), LN((58, 94), (58 + int(0.47 * s * len(t)), 98), c, width=4)]
def card_pics(keys, sub): return [{'img': 'x_' + k, 'label': lab(k, sub), 'x': x, 'y': y, 'w': w} for k, (x, y, w) in zip(keys, LAY[len(keys)])]
def pic_beat(title, keys, sub, lead):
    n = len(keys); w = min(560, (1240 - (n - 1) * 20) // n); ops = thead(title)
    for i, k in enumerate(keys):
        x = 20 + i * (w + 20) + (1240 - n * w - (n - 1) * 20) // 2; ops += [IM('x_' + k, x, 140, w, 290), W(lab(k, sub), x + w / 2, 470, s=34, c=Y, k='center')]
    ls = ', '.join(lab(k, sub) for k in keys)
    if sub == 'sw': say = 'Tazama picha: %s. Zinaonyesha mifano halisi inayohusiana na mada hii.' % ls if lead else 'Picha za sehemu hii: %s.' % ls
    else: say = 'Look at the picture: %s. It shows something from real life that connects to this topic.' % ls if lead and n == 1 else 'Look at these pictures: %s. They show real examples that connect to this topic.' % ls if lead else 'Pictures for this part: %s.' % ls
    b = B(say, *ops, clear=True); b['photo'] = True; return b

total = {'lead': 0, 'beat': 0, 'card': 0, 'fig': 0}
for sub, mods in G8['place'].items():
    d = os.path.join(R, 'content', GDIR, DIRS[sub])
    for mid, topics in mods.items():
        fs = glob.glob(os.path.join(d, mid + '-*.json'))
        if not fs: continue
        m = json.load(open(fs[0], encoding='utf-8'))
        for tid, base in topics.items():
            CUR = DENY.get('g%s:%s:%s:%s' % (GN, DIRS[sub], mid, tid), set())
            t = next((x for x in m['topics'] if x['id'] == tid), None); base = [k for k in base if usable(k, sub) and k not in CUR]
            if not t or not base: continue
            nc = next((i for i in t['items'] if i['id'] == 'nc'), None); nt = next((i for i in t['items'] if i['id'] == 'nt'), None); rv = next((i for i in t['items'] if i['id'] == 'rv'), None)
            boards = [p for p in nt['pages'] if p['type'] == 'board' and not p['title'].endswith(('worked examples', 'mifano iliyotatuliwa'))]   # worked-example boards get no picture beats
            for bd in boards: bd['beats'] = blendpic.strip([b for b in bd['beats'] if not b.get('photo')])          # start from the text beats only
            used, plan, newbeats = set(), [], {}                                                     # plan: pictures of every content beat, in order
            for bi, bd in enumerate(boards):
                out = []
                for b in bd['beats']:
                    tx = texts(b); out.append(b)
                    if not tx or is_fig(b): continue
                    text = ' '.join([tx[0], tx[0]] + tx[1:] + [b.get('full', b['say'])])
                    keys = base[:2] if not plan else pick(text, base, used, sub)
                    used.update(keys); plan.append(keys); AUDIT.append((sub, mid, tid, tx[0][:50], ','.join(keys), len(plan) == 1 or bool(scored(text, sub))))
                    if blendpic.blend(b, [(k, lab(k, sub)) for k in keys]): total['beat'] += 1
                bd['beats'] = out
            # Notes cards: one card per board; pictures that suit that board
            for pg in (nc['pages'] if nc else []):
                if pg['type'] != 'npad' or pg.get('worked') or pg['title'].endswith(('worked examples', 'mifano iliyotatuliwa')): continue
                bd = next((x for x in boards if x['title'] == pg['title']), boards[0])
                text = ' '.join(' '.join(texts(b) + [b.get('full', b['say'])]) for b in bd['beats'] if not b.get('photo'))
                ks = list(dict.fromkeys(base[:2] + pick(text, base, set(base[:2]), sub, 2)))[:4]
                pg['pics'] = card_pics(ks, sub); pg.pop('poses', None); pg['photo'] = True; total['card'] += 1
            # Revision notes: a figure after each paragraph
            pg = next((p for p in (rv['pages'] if rv else []) if p['type'] == 'revnotes'), None)
            if pg and pg.get('sections'):
                sec = pg['sections'][0]; sec['b'] = [b for b in sec['b'] if not b.get('apic')]
                heads = [texts(b)[0].rstrip('.:;, ') for bd in boards for b in bd['beats'] if not b.get('photo') and texts(b) and not is_fig(b)]
                at, pos = [], 0                                                                       # paragraph that belongs to each content beat, matched by its heading
                for h in heads:
                    j = next((i for i in range(pos, len(sec['b'])) if sec['b'][i].get('k') == 'p' and sec['b'][i].get('auto') and sec['b'][i]['p'].startswith('<b>' + h)), None)
                    at.append(j)
                    if j is not None: pos = j + 1
                if len(heads) == len(plan) and None not in at:
                    for i in reversed(range(len(at))):
                        figs = {'k': 'fig', 'auto': 1, 'apic': 1, 'cap': ', '.join(lab(k, sub) for k in plan[i]), 'imgs': [{'img': 'x_' + k, 'cap': lab(k, sub)} for k in plan[i]]}
                        sec['b'].insert(at[i] + 1, figs); total['fig'] += 1
                else: print('  paragraphs not matched in', os.path.basename(fs[0]), tid)
        if not os.environ.get('DRY'): json.dump(m, open(fs[0], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
open(os.path.join(R, 'art', 'pic-audit-g%s.tsv' % GN), 'w', encoding='utf-8').write(chr(10).join(chr(9).join(map(str, a)) for a in AUDIT))
print(total, 'vague stems dropped:', len(VAGUE))
print(sorted(VAGUE)[:40])
