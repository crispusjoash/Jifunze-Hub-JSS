"""Turns the Arabic specs (mods7.py / mods8.py + lex*.tsv + sents.py) into module data for scripts/build-lang.py.
Every Arabic word comes from the verified lexicon and every Arabic sentence from sents.py; free text may only use
[[word]] / [[s:id]] placeholders, so nothing unverified can reach a lesson."""
import os, re, sys, json, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
if HERE not in sys.path: sys.path.insert(0, HERE)
from fetch_check import norm, load_lex
from sents import S

_LEX = {}; _CHK = {}; _TAT = {}
def _load():
    if _LEX: return
    for r in load_lex():
        if not any(x['en'] == r['en'] for x in _LEX.get(r['ar'], [])): _LEX.setdefault(r['ar'], []).append(r)
    p = os.path.join(ROOT, '_ar78', 'lexcheck.json')
    if os.path.exists(p): _CHK.update(json.load(open(p, encoding='utf-8')))
    p = os.path.join(ROOT, '_ar78', 'tatoeba_words.json')
    if os.path.exists(p): _TAT.update(json.load(open(p, encoding='utf-8')))

def word(ref):
    _load(); ar, _, sub = ref.partition(':'); rows = _LEX.get(ar)
    if not rows: raise KeyError('word not in lexicon: ' + ar)
    if sub: rows = [r for r in rows if sub.lower() in r['en'].lower()]
    if len(rows) != 1: raise KeyError('ambiguous or missing word %s (%d rows); use ar:gloss' % (ref, len(rows)))
    return _w(rows[0])

def _w(r0):
    r = dict(r0); c = _CHK.get('%s|%s' % (r['ar'], r['en']), {}); r['vocal'] = c.get('vocal') or ''
    r['disp'] = r['vocal'] if r['vocal'] and ' ' not in r['ar'] else r['ar']
    return r

def short(en):
    s = re.sub(r'\s*\([^)]*\)', '', en).split(',')[0].strip(); return s[:1].upper() + s[1:]

def gl(en):
    s = re.sub(r'\s*\([^)]*\)', '', en).strip(); return s if len(s) <= 30 else short(en)

used = {'words': {}, 'sents': {}}

def expand(txt, where=''):
    def one(m):
        k = m.group(1)
        if k.startswith('s:'):
            ar, tr, en = S[k[2:]]; used['sents'].setdefault(k[2:], set()).add(where); return '%s (%s)' % (ar.rstrip('.'), tr)
        w = word(k); used['words'].setdefault(k, set()).add(where); return '%s (%s)' % (w['disp'], w['tr'])
    return re.sub(r'\[\[([^\]]+)\]\]', one, txt)

def sentences_of(txt):
    return [p.strip() for p in re.split(r'(?<=[.!?:])\s+(?=[A-Z\[])', txt) if p.strip()]

def pack(parts, limit=240):
    out = ''
    for p in parts:
        if not out: out = p
        elif len(out) + 1 + len(p) <= limit: out += ' ' + p
        else: break
    return out

def chunk(parts, limit=240):
    chunks = []; cur = ''
    for p in parts:
        if len(p) > limit: p = p[:limit].rsplit(' ', 1)[0]
        if not cur: cur = p
        elif len(cur) + 1 + len(p) <= limit: cur += ' ' + p
        else: chunks.append(cur); cur = p
    if cur: chunks.append(cur)
    return chunks

def distractors(correct, pool, key, n=3):
    cw = set(re.findall(r'[a-z]{4,}', correct['en'].lower())); out = []; seen = {correct['ar']}
    for w in pool:
        if w['ar'] in seen: continue
        if cw & set(re.findall(r'[a-z]{4,}', w['en'].lower())): continue
        if short(w['en']).lower() == short(correct['en']).lower(): continue
        seen.add(w['ar']); out.append(w)
    return out[:n]

def build_topic(spec, ti, mod_words, kiq, grade, mid, outcomes):
    name, words, sents, skill, pts = spec[:5]; actspec = spec[5] if len(spec) > 5 else None
    where = '%s.%s %s' % (mid.replace('-', '.'), ti + 1, name)
    ws = [word(r) for r in words.split('|')]
    for r, w in zip(words.split('|'), ws): used['words'].setdefault(r, set()).add(where)
    ss = [k for k in sents.split(',') if k]
    for k in ss: used['sents'].setdefault(k, set()).add(where)
    parts = [expand(p, where) for p in sentences_of(skill)]
    ch = chunk(parts)
    b1 = ch[0] if ch else 'Listen and repeat each word after the teacher.'
    items1 = ['%s: %s' % (w['disp'], gl(w['en'])) for w in ws[:4]]
    more = ws[4:]
    ex_sents = []
    for k in ss:
        ar, tr, en = S[k]
        if len(ar) + len(en) <= 46: ex_sents.append((k, ar, tr, en))
    rest = ch[1:]
    tail = []
    if more: tail.append('More words: ' + ', '.join('%s (%s) %s' % (w['disp'], w['tr'], gl(w['en']).lower()) for w in more[:3]) + '.')
    for k, ar, tr, en in ex_sents[:2]: tail.append('%s (%s) means "%s".' % (ar.rstrip('.'), tr, en.rstrip('.')))
    b2 = pack(rest + tail) or pack(tail) or b1
    items2 = ['%s: %s' % (ar, en) for k, ar, tr, en in ex_sents[:4]]
    for w in more + ws:
        if len(items2) >= 4: break
        it = '%s: %s' % (w['disp'], gl(w['en']))
        if it not in items2 and it not in items1[:0]: items2.append(it)
    items2 = items2[:4]
    match = []
    seen = set()
    for w in ws:
        e = short(w['en'])
        if e in seen or len(match) == 4: continue
        seen.add(e); match.append((w['disp'], e))
    act = actspec or ('Practise', 'Practise the words with a partner.', 'Say each word aloud after your teacher.|Point to the meaning of each word.|Make one short sentence with a partner.|Check each other\'s pronunciation.')
    act = (act[0], act[1], expand(act[2], where))
    rev = (kiq[ti % len(kiq)] if kiq else name, expand(pts, where))
    w0 = ws[0]
    ex = ('Write the Arabic for "%s". (1 mark)' % gl(w0['en']).lower(), '%s (%s).' % (w0['disp'], w0['tr']))
    pool = [w for w in mod_words if w['ar'] not in {x['ar'] for x in ws[:3]}]
    ca, cb, cc = ws[0], ws[1 % len(ws)], ws[2 % len(ws)]
    near = ws[3:] + [w for w in ws[:3]]
    d1 = distractors(ca, near + pool, 'en'); d2 = distractors(cb, near + pool, 'ar'); d3 = distractors(cc, near + pool, 'en')
    if len(d1) < 3 or len(d2) < 3 or len(d3) < 1: raise ValueError('not enough distractors in ' + where)
    q1 = ('The Arabic word %s means:' % ca['disp'], short(ca['en']), '|'.join(short(w['en']) for w in d1))
    q2 = ('Which Arabic word means "%s"?' % gl(cb['en']).lower(), cb['disp'], '|'.join(w['disp'] for w in d2))
    if ti % 2 == 0: q3 = ('%s means "%s".' % (cc['disp'], gl(cc['en']).lower()), True)
    else: q3 = ('%s means "%s".' % (cc['disp'], gl(d3[0]['en']).lower()), False)
    t = dict(name=name, beats=[(b1, 'Words to learn', '|'.join(items1)), (b2, 'In sentences' if ex_sents else 'More words', '|'.join(items2))], prac=[("match", "Match the Arabic with the meaning", match), ("act", act[0], act[1], act[2].split('|'))],
             rev=("ul", rev[0], rev[1].split('|'), True), ex=ex, quiz=[("m", q1[0], q1[1], q1[2].split('|')), ("m", q2[0], q2[1], q2[2].split('|')), ("t", q3[0], q3[1])])
    return t, ws

def spec_for(grade, mid):
    m = importlib.import_module('mods%d' % grade)
    for x in m.M:
        if x['id'] == mid: return x
    raise KeyError(mid)

def make(grade, mid):
    """Returns (ID, TITLE, KIQ, OUT, GLOSS, T, GAME) for build()."""
    _load(); sp = spec_for(grade, mid)
    all_words = []
    for t in sp['topics']: all_words += [word(r) for r in t[1].split('|')]
    # extra pool words from the same lexicon themes so that every topic has distractors
    themes = {w['theme'] for w in all_words}
    for rows in _LEX.values():
        for r in rows:
            if r['theme'] in themes and len(r['ar'].split()) == 1 and r['theme'] not in ('misc',): all_words.append(_w(r))
    seen = set(); pool = []
    for w in all_words:
        if w['ar'] not in seen: seen.add(w['ar']); pool.append(w)
    T = []; tws = []
    for i, t in enumerate(sp['topics']):
        topic, ws = build_topic(t, i, pool, sp['kiq'], grade, mid, sp['out']); T.append(topic); tws.append(ws)
    OUT = [(chr(97 + i), o) for i, o in enumerate(sp['out'])]
    GLOSS = []
    for ws in tws:
        for w in ws[:2]: GLOSS.append(('%s (%s)' % (w['disp'], w['tr']), gl(w['en'])[:1].upper() + gl(w['en'])[1:] + '.'))
    GLOSS = GLOSS[:6]
    while len(GLOSS) < 6: GLOSS.append(('Arabic', 'The language of this subject.'))
    game = []; used_a = set()
    for ws in tws + [sum(tws, [])]:
        for w in ws:
            a = w['tr']
            if re.fullmatch(r'[a-z]{4,11}', a) and a not in used_a and len(game) < 4 and w['ar'].count(' ') == 0:
                used_a.add(a); game.append((short(w['en']) + ' in Arabic', a)); break
    for w in sum(tws, []):
        if len(game) >= 4: break
        a = w['tr']
        if re.fullmatch(r'[a-z]{4,11}', a) and a not in used_a: used_a.add(a); game.append((short(w['en']) + ' in Arabic', a))
    return mid, sp['title'], sp['kiq'], OUT, GLOSS, T, game

def cfg_map(grade):
    m = importlib.import_module('mods%d' % grade); names = {'1': 'Listening and Speaking', '2': 'Reading', '3': 'Writing'}
    MAP = []
    for s in '123':
        MAP.append((s, names[s], [(x['id'].replace('-', '.'), x['title'], 2) for x in m.M if x['id'].startswith(s)]))
    return MAP

def write_stubs(grade):
    d = os.path.join(HERE, '..', 'ar%d' % grade); os.makedirs(d, exist_ok=True)
    m = importlib.import_module('mods%d' % grade)
    open(os.path.join(d, 'cfg_ar%d.py' % grade), 'w', encoding='utf-8').write(
        "import os, sys\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar78'))\nfrom gen import cfg_map\n"
        "GRADE = %d; DIR = 'arabic'; AREA = 'Arabic'; SOURCE = 'KICD Arabic Grade %d curriculum design (2024). Outcomes are paraphrased; explanations are in English with Arabic words and phrases in Arabic script.'\nMAP = cfg_map(%d)\n" % (grade, grade, grade))
    open(os.path.join(d, '_h.py'), 'w', encoding='utf-8').write(open(os.path.join(HERE, '..', 'ar9', '_h.py'), encoding='utf-8').read())
    for x in m.M:
        a, b = x['id'].split('-')
        open(os.path.join(d, 'ar%d_%s_%s.py' % (grade, a, b)), 'w', encoding='utf-8').write(
            '"""Arabic Grade %d: %s %s (generated from scripts/ar78/mods%d.py)"""\nimport os, sys\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), \'..\', \'ar78\'))\nfrom _h import *\nfrom gen import make\n\n'
            'ID, TITLE, KIQ, OUT, GLOSS, T, GAME = make(%d, %r)\n\ndef module():\n    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)\n' % (grade, x['id'].replace('-', '.'), x['title'], grade, grade, x['id']))

if __name__ == '__main__':
    write_stubs(int(sys.argv[1]))
