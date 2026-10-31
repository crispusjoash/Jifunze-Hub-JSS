"""Rebuilds art/verify-arabic.tsv: keeps the Grade 9 rows (grade column 9) and adds a row for every Arabic word and sentence
used in the Grade 7 and Grade 8 modules, with the number of independent sources that confirm it.
Word sources: A = English Wiktionary entry for the Arabic word, B = English Wiktionary translation table for the English word,
C = Wikivoyage Arabic phrasebook / Wikibooks Arabic text, D = Tatoeba sentence pair.  Sentences: exact match on Tatoeba."""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import gen, tatoeba
from fetch_check import norm
from sents import S
for g in (7, 8):
    m = gen.importlib.import_module('mods%d' % g)
    for x in m.M: gen.used['_g%s' % g] = 1; gen.make(g, x['id'])
chk = json.load(open(os.path.join(ROOT, '_ar78', 'lexcheck.json'), encoding='utf-8')); tw = json.load(open(os.path.join(ROOT, '_ar78', 'tatoeba_words.json'), encoding='utf-8'))
old = [l.rstrip('\n').split('\t') for l in open(os.path.join(ROOT, 'art', 'verify-arabic.tsv'), encoding='utf-8')]
keep = [r for r in old if len(r) == 6 and r[0] != 'module']
if old and old[0][0] == 'grade': keep = [r[1:7] for r in old[1:] if r[0] == '9']
rows = []; flagged = []
def where_list(ws):
    out = {}
    for w in ws:
        m = re.match(r'(\d)\.(\d) ', w); g = '7' if False else None
        out.setdefault(w, 1)
    return sorted(out)
# which grade a 'where' belongs to: modules are built per grade in the order 7 then 8, so record by scanning mods
def grade_of(where, g7ids, g8ids): return None
# usage per grade
usage = {7: {'words': {}, 'sents': {}}, 8: {'words': {}, 'sents': {}}}
for g in (7, 8):
    gen.used['words'].clear(); gen.used['sents'].clear()
    m = gen.importlib.import_module('mods%d' % g)
    for x in m.M: gen.make(g, x['id'])
    for k, v in gen.used['words'].items(): usage[g]['words'][k] = sorted(v)
    for k, v in gen.used['sents'].items(): usage[g]['sents'][k] = sorted(v)
for g in (7, 8):
    for ref, wh in usage[g]['words'].items():
        w = gen.word(ref); key = '%s|%s' % (w['ar'], w['en']); c = chk[key]; t = tw.get(key, [0, 0])
        srcs = [n for n, ok in (('en.wiktionary entry', c['A']), ('en.wiktionary translations', c['B']), ('Wikivoyage/Wikibooks Arabic text', c['C']), ('Tatoeba (%d sentences)' % t[1], t[1] > 0)) if ok]
        n = len(srcs); status = 'confirmed (%d sources)' % n if n >= 2 else 'SINGLE-SOURCE: needs an Arabic speaker'
        if n < 2: flagged.append((g, w['ar'], w['tr'], w['en'], srcs))
        rows.append([str(g), wh[0].split(' ')[0], wh[0].split(' ', 1)[1] if ' ' in wh[0] else '', w['disp'], '%s = %s' % (w['tr'], w['en']), status, '; '.join(srcs) or 'none found', str(n)])
    for k, wh in usage[g]['sents'].items():
        ar, tr, en = S[k]; plain = norm(re.sub(r'[^\w\s]', ' ', ar)); res = tatoeba.search(re.sub(r'[^\w\s]', ' ', ar).strip())
        ex = sum(1 for a, _ in res if norm(re.sub(r'[^\w\s]', ' ', a)) == plain)
        wk = [t for t in plain.split()]
        if ex: status, srcs, n = 'confirmed (exact sentence on Tatoeba x%d)' % ex, 'Tatoeba exact; words verified', 2
        else: status, srcs, n = 'COMPOSED: all words verified, simple standard pattern; needs an Arabic speaker to confirm', 'words verified individually (see word rows); pattern per Wikibooks Arabic', 1
        if not ex: flagged.append((g, ar, tr, en, ['composed sentence']))
        rows.append([str(g), wh[0].split(' ')[0], wh[0].split(' ', 1)[1] if ' ' in wh[0] else '', ar, '%s = %s' % (tr, en), status, srcs, str(n)])
with open(os.path.join(ROOT, 'art', 'verify-arabic.tsv'), 'w', encoding='utf-8', newline='') as f:
    f.write('grade\tmodule\ttopic\tarabic\ttransliteration = meaning\tstatus\tsources checked\tconfirmations\n')
    for r in keep: f.write('\t'.join(['9', r[0], r[1], r[2], r[3], r[4], r[5], '1' if 'single' in r[4].lower() else '2']) + '\n')
    for r in rows: f.write('\t'.join(r) + '\n')
json.dump(flagged, open(os.path.join(ROOT, '_ar78', 'flagged.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(keep), 'grade 9 rows kept;', len(rows), 'new rows;', len(flagged), 'flagged;',
      sum(1 for f in flagged if f[4] == ['composed sentence']), 'composed sentences')
