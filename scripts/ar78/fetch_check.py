"""Checks every lexicon entry (scripts/ar78/lex.tsv) against Wiktionary:
  A  the Arabic entry exists and one of its glosses contains the English key words
  B  the English entry (or its /translations page) lists the same Arabic word under Arabic
  C  the word occurs in the Wikivoyage Arabic phrasebook / Wikibooks Arabic text we fetched
Writes _ar78/lexcheck.json (per entry: vocalised headword, gender, counts) and prints a summary."""
import json, os, re, sys, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); CACHE = os.path.join(ROOT, '_ar78', 'cache'); os.makedirs(CACHE, exist_ok=True)
UA = {'User-Agent': 'JifunzeHub-verify/1.0 (educational app; contact crispusjoashalwala@gmail.com)'}

def api(host, titles):
    q = urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main', 'titles': '|'.join(titles), 'format': 'json', 'formatversion': 2, 'redirects': 1})
    req = urllib.request.Request('https://%s/w/api.php?%s' % (host, q), headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=60))

def fetch_many(host, titles, tag):
    path = os.path.join(CACHE, tag + '.json')
    have = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    todo = [t for t in titles if t not in have]
    for i in range(0, len(todo), 40):
        batch = todo[i:i + 40]; d = api(host, batch)['query']
        for n in d.get('normalized', []): pass
        red = {r['from']: r['to'] for r in d.get('redirects', [])}
        pages = {p['title']: (p['revisions'][0]['slots']['main']['content'] if 'revisions' in p else None) for p in d['pages']}
        for t in batch: have[t] = pages.get(red.get(t, t))
        json.dump(have, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    return have

HARAKAT = re.compile('[ً-ٰٟـ]')
def norm(s):
    s = HARAKAT.sub('', s); s = re.sub('[إأآٱ]', 'ا', s); s = s.replace('ى', 'ي').replace('ة', 'ه'); return re.sub(r'\s+', ' ', s).strip()

def load_lex():
    rows = []
    for fn in ('lex.tsv', 'lex2.tsv', 'lex3.tsv'):
        fp = os.path.join(HERE, fn)
        if not os.path.exists(fp): continue
        for l in open(fp, encoding='utf-8'):
            if l.startswith('#') or not l.strip(): continue
            p = l.rstrip(chr(10)).split(chr(9)); rows.append(dict(ar=p[0], tr=p[1], en=p[2], key=p[3], theme=p[4]))
    return rows

def arabic_section(txt):
    if not txt: return ''
    m = re.search(r'==\s*Arabic\s*==(.*?)(?=\n==[^=]|\Z)', txt, re.S); return m.group(1) if m else ''

def parse(sec):
    heads = re.findall(r'\{\{(?:ar-(?:noun|adj|verb|coll-noun|noun-pl|proper noun|nisba|adv|prep|conj|particle|num|pron|phrase)|head\|ar\|[a-z ]+)\|([^|}]+)([^}]*)\}\}', sec)
    voc = [h[0] for h in heads]; gender = []
    for h in heads:
        m = re.search(r'\|(m|f)(?:[|}]|$)', '|' + h[1].strip('|') + '|')
        gender.append(m.group(1) if m else '')
    gl = [re.sub(r"\{\{[^}]*\}\}|\[\[([^\]|]*\|)?([^\]]*)\]\]|'''?", lambda m: m.group(2) or '', g) for g in re.findall(r'^# ([^\n]+)', sec, re.M)]
    gl2 = [re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', g) for g in re.findall(r'^# ([^\n]+)', sec, re.M)]
    return voc, gender, (' ; '.join(gl2)).lower()

def trans_ar(txt):
    out = set()
    if not txt: return out
    for m in re.finditer(r'^\*\s*Arabic:(.*)$', txt, re.M):
        for t in re.findall(r'\{\{tt?\+?\|ar\|([^|}]+)', m.group(1)): out.add(norm(t))
    return out

def main():
    rows = load_lex(); ars = sorted({r['ar'] for r in rows}); keys = sorted({r['key'] for r in rows})
    ar_pages = fetch_many('en.wiktionary.org', ars, 'wikt_ar')
    en_pages = fetch_many('en.wiktionary.org', keys, 'wikt_en')
    en_tr = fetch_many('en.wiktionary.org', [k + '/translations' for k in keys], 'wikt_en_tr')
    ext = ''
    for f in ('voy.txt', 'wb.txt'):
        p = os.path.join(ROOT, '_ar78', 'src', f)
        if os.path.exists(p): ext += open(p, encoding='utf-8').read() + '\n'
    extn = norm(ext)
    res = {}
    for r in rows:
        sec = arabic_section(ar_pages.get(r['ar']))
        # Wiktionary sometimes keys entries under the hamza-less or alternative spelling: try normalised search in redirects
        voc, gen, gl = parse(sec) if sec else ([], [], '')
        words = [w for w in re.findall(r'[a-z]+', r['en'].lower().split('(')[0]) if w not in ('the', 'a', 'an', 'of', 'be', 'upon', 'and', 'i')] or [r['key'].lower()]
        keyw = [w for w in re.findall(r'[a-z\-]+', r['key'].lower())]
        A = bool(sec) and (any(w in gl for w in words) or any(w in gl for w in keyw))
        tr = trans_ar(en_pages.get(r['key'])) | trans_ar(en_tr.get(r['key'] + '/translations'))
        B = norm(r['ar']) in tr
        C = (' ' + norm(r['ar']) + ' ') in (' ' + re.sub(r'[^\w ]', ' ', extn) + ' ')
        vocal = next((v for v in voc if norm(v) == norm(r['ar'])), '')
        g = next((gg for v, gg in zip(voc, gen) if norm(v) == norm(r['ar']) and gg), '')
        res['%s|%s' % (r['ar'], r['en'])] = dict(ar=r['ar'], en=r['en'], tr=r['tr'], key=r['key'], theme=r['theme'], A=A, B=B, C=C, vocal=vocal, gender=g, gloss=gl[:160], entry=bool(sec))
    json.dump(res, open(os.path.join(ROOT, '_ar78', 'lexcheck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cnt = {}
    for v in res.values(): n = v['A'] + v['B'] + v['C']; cnt[n] = cnt.get(n, 0) + 1
    print('entries', len(res), 'by number of confirmations', cnt)
    for k, v in res.items():
        if v['A'] + v['B'] + v['C'] < 2: print('WEAK', k, 'A' if v['A'] else '-', 'B' if v['B'] else '-', 'C' if v['C'] else '-', 'entry' if v['entry'] else 'NOENTRY', v['gloss'][:60])

if __name__ == '__main__': main()
