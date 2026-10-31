"""Source D: Tatoeba (community Arabic-English sentence pairs). For each lexicon entry and each composed sentence,
count Arabic sentences that contain the word / equal the sentence (normalised, no vowel marks) and, for words, whose
English translation contains one of the gloss words.  Results cached in _ar78/cache/tatoeba.json."""
import json, os, re, sys, time, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_check import norm, load_lex, ROOT, CACHE, UA
PATH = os.path.join(CACHE, 'tatoeba.json')
cache = json.load(open(PATH, encoding='utf-8')) if os.path.exists(PATH) else {}

def search(q):
    if q in cache: return cache[q]
    u = 'https://tatoeba.org/en/api_v0/search?' + urllib.parse.urlencode({'from': 'ara', 'to': 'eng', 'query': q, 'orphans': 'no', 'unapproved': 'no'})
    for tries in range(3):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)); break
        except Exception as e:
            time.sleep(2); d = None
    res = []
    for r in (d or {}).get('results', []):
        en = [t['text'] for g in r.get('translations', []) for t in g if t.get('lang') == 'eng']
        res.append([r['text'], en])
    cache[q] = res; json.dump(cache, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False); time.sleep(0.35); return res

def word_check(row):
    toks = norm(row['ar']).split(); res = search(row['ar'])
    gw = [w for w in re.findall(r'[a-z]{3,}', (row['en'] + ' ' + row['key']).lower()) if w not in ('the', 'and', 'for', 'male', 'female', 'masculine', 'feminine')]
    hits = 0; gl = 0
    for ar, ens in res:
        n = ' ' + norm(re.sub(r'[^\w\s]', ' ', ar)) + ' '
        if ' ' + norm(row['ar']) + ' ' in n or all((' ' + t + ' ') in n for t in toks):
            hits += 1
            if any(w in ' '.join(ens).lower() for w in gw): gl += 1
    return hits, gl

if __name__ == '__main__':
    out = {}
    for r in load_lex():
        out[r['ar'] + '|' + r['en']] = word_check(r)
    json.dump(out, open(os.path.join(ROOT, '_ar78', 'tatoeba_words.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('done', sum(1 for v in out.values() if v[1] > 0), 'of', len(out), 'with gloss-matching sentence')
