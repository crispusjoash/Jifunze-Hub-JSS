"""Builds the Grade 7 and Grade 8 rows of art/verify-german.tsv from scripts/de7/_themes.py and scripts/de8/_themes.py.
Every German word / sentence is checked automatically against (1) the KICD design PDF text, (2) the Goethe-Zertifikat A1 word list (words and example sentences)
and (3) de.wiktionary.org (word exists; noun gender must agree with the article we print).  What is NOT found word for word is listed with the pattern it was built from
and is flagged for a German speaker.   Needs: _de78/g7u.txt, g8u.txt (pdftotext of the designs), _de78/goethe.txt (decoded Goethe list).
Usage: python scripts/verify-german-g78.py [--offline]   (writes art/verify-german-g78.tsv; the rows are appended to art/verify-german.tsv by hand/--append)"""
import sys, os, re, json, importlib, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..'); W = os.path.join(R, '_de78')
OFF = '--offline' in sys.argv
def norm(s): return re.sub(r'[^a-zäöüß0-9]', '', s.lower())
def load(p): return open(os.path.join(W, p), encoding='utf-8').read()
PDF = {7: norm(load('g7u.txt')), 8: norm(load('g8u.txt'))}
GO = load('goethe.txt'); GON = norm(GO); GOS = re.sub(r'\s+', ' ', GO); GOW = set(re.findall(r'[A-Za-zÄÖÜäöüß]+', GO))
CACHE = os.path.join(W, 'wk.json'); wkc = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
def wk(t):
    if t in wkc: return wkc[t]
    if OFF: return None
    u = 'https://de.wiktionary.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&format=json&titles=' + urllib.parse.quote(t)
    import time
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'JifunzeHubCheck/1.0 (education app)'}), timeout=30))
            p = list(d['query']['pages'].values())[0]; wkc[t] = '' if 'missing' in p else p['revisions'][0]['slots']['main']['*']; break
        except Exception as e:
            time.sleep(2)
    else:
        return None
    json.dump(wkc, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False); return wkc[t]
ART = {'der': 'm', 'die': 'f', 'das': 'n'}
_gn = importlib.import_module('g78notes'); NOTES = _gn.NOTES; DWDS = _gn.DWDS     # German string -> (source note, flag)
rows = [('module', 'type', 'German', 'English', 'sources checked', 'status')]; stat = {}
def check(g, key, ti, kind, de, en):
    mod = 'G%d theme %d (%s)' % (g, ti + 1, key); n = norm(de); src = []
    if len(n) > 3 and n in PDF[g]: src.append('Curriculum PDF (Grade %d design), word for word' % g)
    isw = kind == 'vocab'; word = de.split(' ', 1)[1] if isw and de.split(' ', 1)[0] in ART else de
    if not isw:
        if len(n) >= 7 and n in GON: src.append('Goethe-Zertifikat A1 Wortliste, example sentence')
    else:
        if de in GOS: src.append('Goethe-Zertifikat A1 Wortliste (with this article)')
        elif word in GOW or all(w in GOW for w in word.split()): src.append('Goethe-Zertifikat A1 Wortliste (word, article not printed)')
        t = wk(word)
        if not t and t is not None: t = wk(word[0].lower() + word[1:]) or t
        if t:
            src.append('de.wiktionary.org')
            if de.split(' ', 1)[0] in ART:
                gen = re.findall(r'\|Genus[^=]*=\s*([mfn])', t)
                if gen and ART[de.split(' ', 1)[0]] not in gen[:3]: src.append('GENDER MISMATCH wiktionary=%s' % gen[:3])
        elif t == '' : src.append('wiktionary: page not found')
    if isw and word in DWDS: src.append('dwds.de (checked by hand)')
    note = NOTES.get(de)
    if note: src.append(note[0])
    exact = [x for x in src if x.startswith(('Curriculum', 'Goethe', 'de.wik', 'dwds'))]
    nsrc = len(exact)
    if any('MISMATCH' in x for x in src): st = 'GENDER MISMATCH - fix'
    elif isw: st = 'confirmed (%d sources)' % nsrc if nsrc >= 2 else ('SINGLE SOURCE - check' if nsrc == 1 else 'NOT FOUND - check')
    elif nsrc: st = 'confirmed (verbatim)'
    elif note and note[1] == 'ok': st = 'confirmed pattern (verbatim sentence with only a name/place/number/noun swapped)'
    else: st = 'SELF-COMPOSED from confirmed words - German speaker should check'
    rows.append((mod, kind, de, en, '[%d source%s] %s' % (nsrc, '' if nsrc == 1 else 's', '; '.join(src) if src else 'none')[:420], st)); k = st.split(' (')[0].split(' - ')[0]; stat[k] = stat.get(k, 0) + 1
for g in (7, 8):
    sys.path.insert(0, os.path.join(HERE, 'de%d' % g))
    for m in ('_themes', 'g78notes'):
        sys.modules.pop(m, None)
    T = importlib.import_module('_themes').THEMES; seen = set()
    for ti, th in enumerate(T):
        for de, en in th['vocab']: check(g, th['short'], ti, 'vocab', de, en)
        for de, en in th['phr']: check(g, th['short'], ti, 'phrase', de, en)
        for i, l in enumerate(th['dlg']):
            de = l.split(': ', 1)[1]
            if de not in [p for p, _ in th['phr']]: check(g, th['short'], ti, 'dialogue', de, '(dialogue line)')
        for de, en in zip(th['txt'], th['tr']):
            if de not in [p for p, _ in th['phr']] and de not in [l.split(': ', 1)[1] for l in th['dlg']]: check(g, th['short'], ti, 'text', de, en)
        for line in th['tip'][1]:
            rows.append(('G%d theme %d (%s)' % (g, ti + 1, th['short']), 'grammar tip', line, '(example line in the language tip)', 'illustrates a grammar rule with the confirmed words above; rule written by the author', 'rule explained by author - teacher check advised'))
        for de, en in th['pron']:
            rows.append(('G%d theme %d (%s)' % (g, ti + 1, th['short']), 'pronunciation', de, en, 'author approximation in English-style respelling', 'approximate'))
    sys.path.pop(0)
open(os.path.join(R, 'art', 'verify-german-g78.tsv'), 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in rows) + '\n')
print(len(rows) - 1, 'rows', stat)
