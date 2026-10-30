"""Grade 9 picture review pass (all subjects, mathematics included). Run last of the picture steps (after prune-pics.py / add-rev-diagrams.py, before swlabels.py):  python scripts/apply-g9-review.py
Applies the human review in art/pic-review-g9.json:
  * ban / use / set per topic: pictures that do not belong on that topic's notes cards, worked examples, blended board beats and revision figures are removed; the cards are topped up with the 'use' pictures;
  * a general rule for worked examples (every subject): the picture beside the working stays only if the example's own words are about it (its name, label or keywords appear in the text).
Idempotent.  Touches Grade 9 only."""
import json, os, re, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
REV = json.load(open(os.path.join(R, 'art', 'pic-review-g9.json'), encoding='utf-8'))
PICS = {}
for f in ('pic-plan.json', 'pic-plan-g8.json'): PICS.update(json.load(open(os.path.join(R, 'art', f), encoding='utf-8'))['pics'])
KW = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8')).get('kw', {})
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
DIRS = {'math': 'mathematics', 'arts': 'creative-arts', 'sci': 'integrated-science', 'agri': 'agriculture-nutrition', 'ss': 'social-studies', 'sw': 'kiswahili', 'en': 'english', 'cre': 'christian-religious-education', 'hre': 'hindu-religious-education', 'ire': 'islamic-religious-education', 'pt': 'pre-technical'}
CODE = {v: k for k, v in DIRS.items()}
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}
WEAK = {'water', 'light', 'stone', 'hand', 'list', 'group', 'line', 'tool', 'early', 'with', 'from', 'that', 'this'}
STOP = set('the and for with from that this into your their there what when which about make made used using also have has are was were can will not but all any one two like such than then them they its our out how why who'.split())
def words(t): return {w for w in re.findall(r"[a-zA-Z]{3,}", re.sub(r'<[^>]+>', ' ', t or '').lower()) if w not in STOP}
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or '')).lower()
def strings(o, out):
    if isinstance(o, str): out.append(o)
    elif isinstance(o, list):
        for v in o: strings(v, out)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ('img', 'src', 'label', 'cap', 'diagram', 'label_sw'): strings(v, out)
def text_of(o): s = []; strings(o, s); return plain(' '.join(s))
def anchored(img, text):
    """do the words of the card itself talk about this picture?"""
    k = img[2:] if img.startswith('x_') else img
    if k in REV['anchor'] and re.search(REV['anchor'][k], text): return True
    st = set(words(k.replace('_', ' ')) | words(PICS.get(k, {}).get('label', '')) | {w for w in words(KW.get(k, '')) if w not in WEAK})
    st = {s for s in st if len(s) >= 4 and s not in WEAK}; tw = [w for w in set(re.findall(r'[a-z]{4,}', text))]
    return any(w.startswith(s[:max(4, len(s) - 2)]) or s.startswith(w[:max(4, len(w) - 2)]) for s in st for w in tw)
def lab(k): return PICS.get(k, {}).get('label', k)
def spec_for(code, mid, tid):
    out = {'ban': set(), 'use': [], 'set': []}
    for key in ('%s/%s/*' % (code, mid), '%s/%s/%s' % (code, mid, tid)):
        s = REV['topics'].get(key)
        if not s: continue
        out['ban'] |= set(s.get('ban', [])); out['use'] += [u for u in s.get('use', []) if u not in out['use']]; out['set'] = s.get('set', out['set'])
    return out
def pics_list(keys): return [{'img': 'x_' + k, 'label': lab(k), 'x': x, 'y': y, 'w': w} for k, (x, y, w) in zip(keys, LAY[len(keys)])]
stat = {'cards': 0, 'worked': 0, 'beats': 0, 'rev': 0}
for f in sorted(glob.glob(os.path.join(os.environ.get('G9ROOT') or os.path.join(R, 'content', 'grade9'), '*', '*-*.json'))):
    d = os.path.basename(os.path.dirname(f)); code = CODE.get(d)
    if not code: continue
    mm = re.match(r'(\d+-\d+)-', os.path.basename(f))
    if not mm: continue
    mid = mm.group(1)
    m = json.load(open(f, encoding='utf-8'))
    if 'topics' not in m: continue
    ch = False
    for t in m['topics']:
        sp = spec_for(code, mid, t['id']); ban = sp['ban']
        isx = lambda i: isinstance(i, str) and i.startswith('x_') and not i.startswith('x_d_')
        key = lambda i: i[2:]
        for it in t['items']:
            for p in it.get('pages', []):
                ty = p.get('type')
                if ty == 'npad':
                    if p.get('work'):      # worked example: the picture beside the working must be about THIS example
                        dg = p['work'].get('diagram'); txt = text_of(p)
                        if isx(dg) and (key(dg) in ban or not anchored(dg, txt)): p['work'].pop('diagram'); stat['worked'] += 1; ch = True
                        if p.get('pics') and all(isx(x['img']) for x in p['pics']):
                            keep = [x for x in p['pics'] if key(x['img']) not in ban and anchored(x['img'], txt)]
                            if len(keep) != len(p['pics']):
                                p['pics'] = [dict(x, x=LAY[len(keep)][i][0], y=LAY[len(keep)][i][1], w=LAY[len(keep)][i][2]) for i, x in enumerate(keep)] if keep else []
                                if not keep: p.pop('photo', None)
                                stat['worked'] += 1; ch = True
                    elif p.get('pics') and all(isx(x['img']) or x['img'].startswith('char:') for x in p['pics']) and any(isx(x['img']) for x in p['pics']):
                        cur = [key(x['img']) for x in p['pics'] if isx(x['img'])]
                        if sp['set']: new = [k for k in sp['set'] if 'x_%s.png' % k in CUT]
                        else:
                            new = [k for k in cur if k not in ban]
                            if len(new) < len(cur):
                                for u in sp['use']:
                                    if len(new) >= len(cur): break
                                    if u not in new and 'x_%s.png' % u in CUT: new.append(u)
                            elif sp['use'] and len(cur) < 3 and not ban:      # topic-only 'use' (no ban): add the extra picture
                                new = cur + [u for u in sp['use'] if u not in cur and 'x_%s.png' % u in CUT][:3 - len(cur)]
                        if new and new != cur: p['pics'] = pics_list(new[:4]); p['photo'] = True; stat['cards'] += 1; ch = True
                        elif not new and cur: p['pics'] = [{'img': 'char:amani:point', 'label': '', 'x': 231, 'y': 11, 'w': 178}]; p.pop('photo', None); stat['cards'] += 1; ch = True
                elif ty == 'board':
                    for b in p.get('beats', []):
                        ib = next((o for o in b.get('ops', []) if o.get('blend') and o.get('o') == 'im'), None)
                        if ib and isx(ib['src']) and key(ib['src']) in ban: b['ops'] = [o for o in b['ops'] if not o.get('blend')]; stat['beats'] += 1; ch = True
                elif ty == 'revnotes':
                    for s in p.get('sections', []):
                        nb = []
                        for b in s.get('b', []):
                            if b.get('k') == 'fig' and b.get('imgs'):
                                k2 = [x for x in b['imgs'] if not (isx(x['img']) and key(x['img']) in ban)]
                                if len(k2) != len(b['imgs']):
                                    stat['rev'] += 1; ch = True
                                    if not k2: continue
                                    b['imgs'] = k2
                            elif b.get('k') == 'wk' and isx(b.get('img')) and (key(b['img']) in ban or not anchored(b['img'], text_of(b))):
                                b.pop('img'); stat['rev'] += 1; ch = True
                            nb.append(b)
                        s['b'] = nb
    if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(stat, 'Grade 9 picture-review changes')
