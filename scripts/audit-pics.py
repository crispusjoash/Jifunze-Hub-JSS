"""Picture relevance audit for the whole app (Grades 8 and 9, every subject).
For every picture shown on a notes card (npad) or placed on a video board (im op) it checks that the picture's own words (its label and, for Grade 8, its keyword list in pic_kw_g8.py)
appear somewhere in the text of that page or its topic.  Pictures with no overlap are reported as probable mismatches.
Usage: python scripts/audit-pics.py [--fix]      --fix removes the mismatched pictures from the notes cards and boards (they are re-applied by apply-pics only when they match)"""
import json, glob, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
R = os.path.join(HERE, '..', 'content')
try:
    from pic_kw_g8 import KW
except Exception: KW = {}
try:
    import g7plan; KW = dict(KW); [KW.setdefault(_k, _v) for _k, _v in g7plan.plan()['kw'].items()]
except Exception: pass
labels = {}
for f in ('pic-plan-g8.json', 'pic-plan.json', 'pic-plan-diagrams.json'):
    p = os.path.join(HERE, '..', 'art', f)
    if os.path.exists(p):
        try:
            d = json.load(open(p, encoding='utf-8'))
            for k, v in d.items():
                if isinstance(v, dict) and 'label' in v: labels.setdefault(k, v['label'])
        except Exception: pass
STOP = set('the and for with from that this into your their there what when which about make made used using also have has are was were can will not but all any one two like such than then them they its our out how why who'.split())
def words(t): return {w for w in re.findall(r"[a-zA-ZÀ-ɏ]{3,}", re.sub(r'<[^>]+>', ' ', t or '').lower()) if w not in STOP}
def key_of(img):
    k = img.split(':', 1)[1] if ':' in img and not img.startswith('char:') else img
    for pre in ('x_d_', 'x_', 'ld_', 'p-'):
        if k.startswith(pre): k = k[len(pre):]; break
    return re.sub(r'_s\d+$', '', k)
def stems_of(img, label):
    k = key_of(img); st = set(words(label)) | set(words(labels.get(k, ''))) | set(words(KW.get(k, ''))) | words(k.replace('_', ' '))
    return {s for s in st if len(s) >= 4}
def hit(stems, text):
    return any(w.startswith(s[:max(4, len(s) - 2)]) or s.startswith(w[:max(4, len(w) - 2)]) for s in stems for w in text if len(w) >= 4)
FILLER = {'x_handshake', 'x_hands', 'x_people', 'x_bubble', 'x_scroll', 'x_shield', 'x_lock', 'x_heart', 'x_apple', 'x_bread2', 'x_bed', 'x_calculator', 'x_saw', 'x_blocks', 'x_map', 'x_hen', 'x_cow', 'x_bowl', 'x_handwash', 'x_sun', 'x_family', 'x_books', 'x_tree', 'x_house', 'x_clock', 'x_calendar', 'x_checklist', 'x_gallery', 'x_notebook', 'x_pencil', 'x_openbook', 'x_swimdive2', 'x_sprintstart', 'x_camera', 'x_megaphone', 'x_radio', 'x_piano', 'x_goat', 'x_eye'}   # generic pictures that keep turning up on cards they do not belong to
SAFE = ('x_k_', 'icon:t', 'planks', 'bolt', 'pic:t-', 't_adj', 'icon:ghs', 'mir_ph', 'x_xray', 'ld_', 'x_river', 'x_baoboard')
bad = []; strict = []; total = 0
for f in sorted(glob.glob(os.path.join(R, 'grade[789]', '*', '[0-9]*.json'))):
    if '/mathematics/' in f.replace(os.sep, '/'): continue
    m = json.load(open(f, encoding='utf-8')); rel = os.path.relpath(f, R).replace(os.sep, '/')
    for t in m.get('topics', []):
        base = words(m['title'] + ' ' + t['title'])
        for it0 in t['items']:
            for p0 in it0.get('pages', []):
                if p0.get('type') == 'npad' and not p0.get('worked'): base |= words(p0.get('title', '') + ' ' + ' '.join(s_.get('t', '') for s_ in p0.get('steps', [])))
                elif p0.get('type') == 'board' and not p0.get('title', '').endswith(': worked examples'):
                    base |= words(p0.get('title', '') + ' ' + ' '.join(b0.get('say', '') + ' ' + b0.get('full', '') for b0 in p0.get('beats', [])))
        for it in t['items']:
            for p in it.get('pages', []):
                if p.get('type') == 'npad' and not p.get('work'):
                    text = base | words(p.get('title', '')) | words(' '.join(s.get('t', '') for s in p.get('steps', [])))
                    own = words(m['title'] + ' ' + t['title'] + ' ' + p.get('title', '') + ' ' + ' '.join(s.get('t', '') for s in p.get('steps', [])))
                    for x in p.get('pics', []):
                        if x['img'].startswith('char:') or x.get('hand'): continue
                        st = stems_of(x['img'], x.get('label'))
                        total += 1
                        if st and not hit(st, text): bad.append((rel, t['id'], 'card', p['title'], x['img'], x.get('label', '')))
                        elif st and x['img'] in FILLER and not hit(st, own): strict.append((rel, t['id'], 'card', p['title'], x['img'], x.get('label', '')))
                elif p.get('type') == 'board':
                    for b in p.get('beats', []):
                        ops_ = b.get('ops', [])
                        for oi, o in enumerate(ops_):
                            if o.get('o') != 'im' or str(o['src']).startswith('char:'): continue
                            text = base | words(p.get('title', '')) | words(b.get('say', '') + ' ' + b.get('full', ''))
                            lab = next((q.get('t', '') for q in ops_[oi + 1:oi + 3] if q.get('o') == 'w'), '')
                            st = stems_of(str(o['src']), lab); total += 1
                            if st and not hit(st, text): bad.append((rel, t['id'], 'board', p['title'], str(o['src']), b.get('say', '')[:50]))
bad = [r for r in bad if not r[4].startswith(SAFE)] + strict
c = collections.Counter(x[4] for x in bad)
print('%d pictures checked, %d probable mismatches' % (total, len(bad)))
for k, n in c.most_common(40): print('  %3d  %s' % (n, k))
with open(os.path.join(HERE, '..', 'art', 'pic-mismatch.tsv'), 'w', encoding='utf-8') as fh:
    for r in bad: fh.write('\t'.join(r) + '\n')
if '--fix' in sys.argv:
    badset = {(r[0], r[1], r[3], r[4]) for r in bad}; n = 0
    for f in sorted(glob.glob(os.path.join(R, 'grade[789]', '*', '[0-9]*.json'))):
        if '/mathematics/' in f.replace(os.sep, '/'): continue
        m = json.load(open(f, encoding='utf-8')); rel = os.path.relpath(f, R).replace(os.sep, '/'); ch = False
        for t in m.get('topics', []):
            for it in t['items']:
                for p in it.get('pages', []):
                    if p.get('type') == 'npad':
                        keep = [x for x in p.get('pics', []) if (rel, t['id'], p['title'], x['img']) not in badset]
                        if len(keep) != len(p.get('pics', [])):
                            n += len(p['pics']) - len(keep); ch = True
                            p['pics'] = keep or [{'img': 'char:zuri:point', 'label': '', 'x': 231, 'y': 11, 'w': 178}]
                    elif p.get('type') == 'board':
                        for b in p.get('beats', []):
                            ops = [o for o in b['ops'] if not (o.get('o') == 'im' and (rel, t['id'], p['title'], str(o['src'])) in badset)]
                            if len(ops) != len(b['ops']): n += 1; ch = True; b['ops'] = ops
        if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('removed', n, 'mismatched pictures')
