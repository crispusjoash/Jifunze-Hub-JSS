"""Makes every revision note in the new subjects complete and independent: adds the full explanation of every video beat of the topic (nothing abbreviated)
and a diagram of the topic's key points, after the existing KICD-question block.  Idempotent (section flag 'full').  Run after build-*.py and apply-pics.py.
Usage: python scripts/rv-enrich.py"""
import json, os, glob, sys, re
from teaching_structures import structures, revision_block
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9')
DIRS = ['creative-arts', 'integrated-science', 'agriculture-nutrition', 'social-studies', 'kiswahili', 'english', 'christian-religious-education', 'hindu-religious-education', 'islamic-religious-education', '../grade8/english', '../grade8/kiswahili', '../grade8/christian-religious-education', '../grade8/islamic-religious-education', '../grade8/hindu-religious-education', '../grade8/social-studies', '../grade8/pre-technical', '../grade8/agriculture-nutrition', '../grade8/integrated-science', '../grade8/creative-arts-sports'] + ['../grade7/' + _d for _d in ('english', 'kiswahili', 'christian-religious-education', 'islamic-religious-education', 'hindu-religious-education', 'social-studies', 'pre-technical', 'agriculture-nutrition', 'integrated-science', 'creative-arts-sports')]

def texts(beat):
    return [o['t'] for o in beat['ops'] if o.get('o') == 'w' and o.get('t')]

def enrich(t):
    nt = next((i for i in t['items'] if i['id'] == 'nt'), None); rv = next((i for i in t['items'] if i['id'] == 'rv'), None)
    if not nt or not rv: return 0
    boards = [p for p in nt['pages'] if p['type'] == 'board' and not p.get('title', '').endswith(('worked examples', 'mifano iliyotatuliwa'))]   # worked examples have their own section
    if not boards: return 0
    pg = next((p for p in rv['pages'] if p['type'] == 'revnotes'), None)
    if not pg or not pg.get('sections'): return 0
    sec = pg['sections'][0]
    sec['b'] = [b for b in sec['b'] if not b.get('auto')]
    ps, dias = [], []
    for bd in boards:
        ink = []
        for b in bd['beats']:
            if b.get('photo'): continue
            if b.get('clear'): ink = []
            ink += b.get('ops', [])
            tx = texts(b)
            if not tx: continue
            head, rest = tx[0], tx[1:]
            say = b.get('full', b['say'])
            h2 = head.rstrip('.:;, ')
            ps.append({'k': 'p', 'auto': 1, 'p': ('<b>%s</b> %s' if h2.endswith(('?', '!')) else '<b>%s.</b> %s') % (h2, say)})
            data = structures(dict(b, ops=ink))
            if data:
                ps.extend(revision_block(item) for item in data)
                continue
            # a diagram only where it adds structure (term: meaning, formulas, flows); otherwise plain headed notes with bullet points
            items = []
            for x in rest:
                if x not in items and len(x) <= 46: items.append(x)
            explained = [x for x in items if re.search(r'[:=→]', x)]
            if len(items) >= 2 and len(h2) >= 3:
                ct = h2 if len(h2) <= 34 else h2[:34].rsplit(' ', 1)[0]
                if len(explained) >= 3 and len(explained) >= 0.6 * len(items):
                    dias.append({'k': 'dia', 'auto': 1, 'cap': 'Key points: ' + h2.rstrip('?!'), 'd': {'type': 'hub', 'centre': ct, 'items': items[:8]}})
                else:
                    ps.append({'k': 'ul', 'auto': 1, 'items': items[:8]})
    if not ps: return 0
    blocks = ps + dias
    sec['b'] = sec['b'] + blocks; sec['full'] = 1
    return 1

n = 0
for d in DIRS:
    for f in glob.glob(os.path.join(R, d, '*-*.json')):
        if os.path.basename(f) == 'curriculum-map.json': continue
        m = json.load(open(f, encoding='utf-8')); c = sum(enrich(t) for t in m['topics'])
        if c: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); n += c
print(n, 'revision notes completed')
__import__('runpy').run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'swlabels.py'), run_name='__main__')  # Kiswahili modules: Swahili labels and captions
