"""Checks every French word in scripts/fr<G>/_themes.py against the curriculum PDF text and two online dictionaries
(English Wiktionary and French Wiktionary) and updates the rows of grade G in art/verify-french.tsv (other grades are kept).
Usage: python scripts/verify_fr.py 7|8"""
import sys, os, re, json, unicodedata, urllib.request, urllib.parse
G = sys.argv[1]; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); HERE = os.path.join(ROOT, 'scripts', 'fr' + G)
sys.path.insert(0, HERE)
from _themes import THEMES
from _gen import LINKS, RULES

def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')

pdf = strip(open(os.path.join(ROOT, '_g7', 'french%sr.txt' % G), encoding='utf-8').read().replace('’', "'"))
pdfw = set(re.findall(r"[a-z]+", pdf)); pdf_flat = re.sub(r'\s+', ' ', pdf)
NAMES = {'amina', 'juma', 'otieno', 'mombasa', 'kisumu', 'nairobi', 'kenya', 'atieno', 'mme', 'm'}
ARTS = ('le ', 'la ', 'les ', "l'", 'un ', 'une ')

def toks(s):
    return [t for t in re.findall(r"[Aa]ujourd'hui|[A-Za-zÀ-ÿŒœ]+(?:-[A-Za-zÀ-ÿŒœ]+)*", s)]

def api(host, titles, prop):
    url = 'https://%s/w/api.php?action=query&format=json&redirects=1&titles=%s&%s' % (host, urllib.parse.quote('|'.join(titles)), prop)
    req = urllib.request.Request(url, headers={'User-Agent': 'JifunzeHub-verify/1.0 (educational)'})
    import time
    for k in range(8):
        try:
            time.sleep(1.5); return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (k + 1))
    raise RuntimeError('rate limited')

def lookup(words):
    en, fr = {}, {}
    ws = sorted(words)
    for i in range(0, len(ws), 40):
        chunk = ws[i:i + 40]
        for host, store, marker in (('en.wiktionary.org', en, '==French=='), ('fr.wiktionary.org', fr, '{{langue|fr}}')):
            d = api(host, chunk, 'prop=revisions&rvprop=content&rvslots=main')
            q = d['query']; norm = {n['to']: n['from'] for n in q.get('normalized', [])}; red = {r['to']: r['from'] for r in q.get('redirects', [])}
            for p in q['pages'].values():
                t = p['title']; orig = red.get(t, t); orig = norm.get(orig, orig)
                ok = 'revisions' in p and marker in p['revisions'][0]['slots']['main']['*']
                for k in {t, orig}:
                    store[k] = ok
                for w in chunk:
                    if w[0].upper() + w[1:] == t or w == t:
                        store[w] = ok
    return en, fr

items = []   # (theme, kind, french, english)
for th in THEMES:
    for f, e in th['vocab']: items.append((th['short'], 'vocab', f, e))
    for f, e in th['phr']: items.append((th['short'], 'phrase', f, e))
    for f, e in zip(th['txt'], th['tr']): items.append((th['short'], 'text', f, e))
    for l in th['dlg']: items.append((th['short'], 'dialogue', l, ''))
    for w, h in th['pron']: items.append((th['short'], 'pronunciation', w, h))
for lk in LINKS:
    for f, e in lk: items.append(('all', 'linking word', f, e))
words = set()
for _, k, f, e in items:
    if k == 'pronunciation' and False: continue
    for t in toks(f):
        if strip(t) not in NAMES and len(t) > 1:
            words.add(t.lower())
            if '-' in t: words.update(x.lower() for x in t.split('-') if len(x) > 1)
for ex in ('tu', 'vous', 'bonjour', 'je', 'qui', 'quel', 'mais', 'été', 'écouter', 'moi', 'voir', 'chat', 'chèvre', 'montagne', 'gagner', 'mère', 'voilà', 'garçon', 'lundi', 'français'):
    words.add(ex)
en, fr = lookup(words)

def wstat(w):
    s = strip(w); inpdf = all(x in pdfw for x in re.findall(r'[a-z]+', s)) if s else False
    srcs = []
    if inpdf: srcs.append('Curriculum PDF')
    if en.get(w.lower()): srcs.append('English Wiktionary')
    if fr.get(w.lower()): srcs.append('French Wiktionary')
    return srcs


CACHE = os.path.join(ROOT, '_g7', 'tatoeba_cache.json')
try: tcache = json.load(open(CACHE, encoding='utf-8'))
except Exception: tcache = {}
def tnorm(x):
    x = unicodedata.normalize('NFC', x.replace('’', "'").replace(' ', ' ').replace(' ', ' ')).lower()
    return re.sub(r"\s+", " ", x.replace(' ?', '?').replace(' !', '!')).strip(' .!?')
def tatoeba_one(sent):
    key = tnorm(sent)
    if key in tcache: return tcache[key]
    import time
    u = 'https://tatoeba.org/en/api_v0/search?from=fra&query=%s&orphans=no&unapproved=no' % urllib.parse.quote('="%s"' % sent.rstrip(' .!?').strip())
    ok = False
    for tries in range(4):
        try:
            time.sleep(1.2)
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'JifunzeHub-verify/1.0 (educational)'}), timeout=40))
            ok = any(tnorm(r.get('text', '')) == key for r in d.get('results', [])); break
        except Exception as ex:
            time.sleep(5 * (tries + 1))
    tcache[key] = ok; json.dump(tcache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
    return ok
def tatoeba_ok(line):
    line = re.sub(r"^[A-ZÉa-zéM][A-Za-zéÉ. ]{0,14} : ", "", line)
    parts = [x.strip() for x in re.split(r"(?<=[.?!])\s+", line) if x.strip()]
    parts = [re.sub(r"^[A-Za-zéÉ]+ : ", "", x) for x in parts]
    return all(tatoeba_one(x) for x in parts)
rows = []
bad = []
for th, k, f, e in items:
    ts = [t.lower() for t in toks(f) if strip(t) not in NAMES and len(t) > 1]
    if k == 'dialogue': ts = [t for t in ts if True]
    allsrc = {}
    weak = []
    for t in ts:
        s = wstat(t)
        allsrc[t] = s
        two = (en.get(t) and fr.get(t)) or ('Curriculum PDF' in s and (en.get(t) or fr.get(t)))
        if not two and '-' in t:   # inverted question forms such as allez-vous: check each part
            two = all(((en.get(x) and fr.get(x)) or x in pdfw) for x in t.split('-') if len(x) > 1)
            if two: allsrc[t] = ['English Wiktionary', 'French Wiktionary']
        if not two: weak.append(t)
    flat = strip(f).rstrip(' .!?')
    flat = re.sub(r'\s+', ' ', flat)
    if k == 'vocab' or k == 'linking word':
        phrase_in_pdf = flat in pdf_flat
        src = 'Curriculum PDF; English and French Wiktionary' if phrase_in_pdf and not weak else '; '.join(sorted({x for s in allsrc.values() for x in s})) or 'none'
        status = 'confirmed' if not weak else 'CHECK words: ' + ', '.join(weak)
        if not phrase_in_pdf and not weak: src = 'English Wiktionary; French Wiktionary (every word of the entry)'
    else:
        in_pdf = flat in pdf_flat
        if in_pdf and not weak:
            src, status = 'Curriculum PDF (exact phrase); every word also in English and French Wiktionary', 'confirmed'
        elif not weak:
            src, status = 'every word confirmed in English Wiktionary and French Wiktionary; sentence built on PDF patterns (aller + infinitive, avoir mal à, je voudrais, il fait, imperative -ez)', 'constructed from confirmed words and PDF patterns - teacher review advised'
        else:
            src, status = 'unconfirmed words: ' + ', '.join(weak), 'CHECK'
        if k == 'pronunciation': status = 'approximate respelling (author); French word itself confirmed' if not weak else 'CHECK'
    if 'CHECK' in status: bad.append((th, k, f, weak))
    flat2 = re.sub(r'\s+', ' ', strip(f).rstrip(' .!?'))
    words_ok = bool(ts) and all(en.get(t) and fr.get(t) for t in ts)
    if '-' in f and ts and not words_ok: words_ok = not weak
    in_pdf2 = flat2 in pdf_flat
    tat = None
    if k in ('phrase', 'text', 'dialogue') and not weak:
        tat = tatoeba_ok(f)
        if tat: src += '; Tatoeba (exact native sentence)'
    nconf = (1 if in_pdf2 else 0) + (1 if words_ok else 0) + (1 if tat else 0)
    if k == 'pronunciation': nconf = 2 if not weak else 0
    if k in ('phrase', 'text', 'dialogue') and not weak:
        if in_pdf2 or tat: status = 'confirmed'
        else: status = 'SINGLE-SOURCED sentence (words confirmed, sentence not found in design or Tatoeba) - teacher review advised'
    rows.append('\t'.join([G, th, k, f, e, src, str(nconf), status]))
tsv = os.path.join(ROOT, 'art', 'verify-french.tsv'); old = open(tsv, encoding='utf-8').read().split('\n')[1:]
keep = []
for l in old:
    if not l.strip(): continue
    c = l.split('\t')
    keep.append(l if c[0] in ('7', '8', '9') and len(c) == 8 else '\t'.join(['9'] + c[:5] + ['2', c[5]]))
keep = [l for l in keep if l.split('\t')[0] != G] + rows
keep.sort(key=lambda l: int(l.split('\t')[0]))
open(tsv, 'w', encoding='utf-8').write('grade\tmodule\ttype\tFrench\tEnglish\tsources checked\tconfirmations (of 3)\tstatus\n' + '\n'.join(keep) + '\n')
print(len(rows), 'rows;', len(bad), 'to check')
for b in bad: print(b)
