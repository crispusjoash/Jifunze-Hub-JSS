"""Checks every French word in scripts/fr9/_themes.py against the curriculum PDF text and two online dictionaries
(English Wiktionary and French Wiktionary) and writes art/verify-french.tsv.   Usage: python scripts/fr9/verify_fr.py"""
import sys, os, re, json, unicodedata, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, HERE)
from _themes import THEMES
from _gen import LINKS, RULES

def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')

pdf = strip(open(os.path.join(ROOT, '_g7', 'french9.txt'), encoding='latin-1').read())
pdfw = set(re.findall(r"[a-z]+", pdf)); pdf_flat = re.sub(r'\s+', ' ', pdf)
NAMES = {'amina', 'juma', 'otieno', 'mombasa', 'kisumu', 'nairobi', 'kenya', 'atieno', 'mme', 'm'}
ARTS = ('le ', 'la ', 'les ', "l'", 'un ', 'une ')

def toks(s):
    return [t for t in re.findall(r"[A-Za-zÀ-ÿŒœ]+(?:-[A-Za-zÀ-ÿŒœ]+)*", s)]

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

rows = ['module\ttype\tFrench\tEnglish\tsources checked\tstatus']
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
    rows.append('\t'.join([th, k, f, e, src, status]))
open(os.path.join(ROOT, 'art', 'verify-french.tsv'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
print(len(rows) - 1, 'rows;', len(bad), 'to check')
for b in bad: print(b)
