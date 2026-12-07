"""Picture review pass for every grade (run after apply-g9-review.py, before swlabels.py):  python scripts/apply-pic-review.py
Applies art/pic-review.json:
  * topics  'g<grade>:<folder>:<module>:<topic id>' -> ban: pictures taken off the topic's notes cards, video boards and revision figures;
                                                    swap: picture replaced by a relevant one (key and label) in the same places;
  * relabel picture key -> [old label, new label] in every lesson;
  * boards  the picture slots of one board screen, set by hand (laid out on the usual 2 x 2 grid, or 3 x 2 for five or six pictures);
  * replace / remove  pictures that are the wrong photo for their name, everywhere;
  * also_named  words that show a picture belongs although its own name is not used (milk: dairy);
  * strict placement (every subject except mathematics): the picture beside a worked example stays only if the example's own words name it; another subject's picture only if its page names it;
    any other photo or line drawing only if its page or topic names it, apart from the general pictures in keep_generic; reproductive diagrams stay in Integrated Science.
Idempotent."""
import json, os, glob, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
REV = json.load(open(os.path.join(R, 'art', 'pic-review.json'), encoding='utf-8'))
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}

def K(v): return v if isinstance(v, str) else None      # picture keys are strings; some 'img' fields hold drawing objects

def fix_pics(pics, ban, swap):
    """notes-card picture list: drop banned pictures (and shift the steps' 'on' indices), swap the others; returns (new list, removed indices) or None"""
    gone = [i for i, q in enumerate(pics) if K(q.get('img')) in ban]; ch = bool(gone)
    out = [dict(q) for i, q in enumerate(pics) if i not in gone]
    for q in out:
        if K(q.get('img')) in swap:
            new, lab = swap[q['img']]; q['img'] = new; ch = True
            if lab: q['label'] = lab
    if gone and len(out) in LAY:
        for q, (x, y, w) in zip(out, LAY[len(out)]): q.update(x=x, y=y, w=w)
    return (out, gone) if ch else None

def fix_beats(beats, ban, swap):
    ch = False
    for b in beats:
        ops = b.get('ops', [])
        if any(o.get('o') == 'im' and o.get('blend') and K(o.get('src')) in ban for o in ops): ops = [o for o in ops if not o.get('blend')]; b['ops'] = ops; ch = True     # a blended picture goes with its caption
        keep = []; i = 0; bch = False
        while i < len(ops):
            o = ops[i]
            if o.get('o') == 'im' and K(o.get('src')) in ban:
                bch = True; nxt = ops[i + 1] if i + 1 < len(ops) else None
                i += 2 if nxt and nxt.get('o') == 'w' and nxt.get('k') == 'center' else 1; continue
            if o.get('o') == 'im' and K(o.get('src')) in swap:
                new, lab = swap[o['src']]; o['src'] = new; bch = True
                nxt = ops[i + 1] if i + 1 < len(ops) else None
                if lab and nxt and nxt.get('o') == 'w' and (nxt.get('k') == 'center') and (nxt.get('blend') == o.get('blend')): nxt['t'] = lab if len(lab) <= 24 else lab[:22] + '.'
            keep.append(o); i += 1
        if bch: b['ops'] = keep; ch = True
    return ch

def fix_figs(o, ban, swap):
    ch = False
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'b' and isinstance(v, list):
                nb = []
                for blk in v:
                    if isinstance(blk, dict) and blk.get('k') == 'fig' and isinstance(blk.get('imgs'), list):
                        imgs = [dict(q) for q in blk['imgs'] if K(q.get('img')) not in ban]
                        for q in imgs:
                            if K(q.get('img')) in swap:
                                new, lab = swap[q['img']]; q['img'] = new
                                if lab: q['cap'] = lab
                        if imgs != blk['imgs']:
                            ch = True
                            if not imgs: continue
                            blk = dict(blk, imgs=imgs)
                            if blk.get('apic'): blk['cap'] = ', '.join(q.get('cap', '') for q in imgs)
                    nb.append(blk)
                o[k] = nb
            ch = fix_figs(o[k], ban, swap) or ch
    elif isinstance(o, list):
        for v in o: ch = fix_figs(v, ban, swap) or ch
    return ch

def walk_topic(o, ban, swap):
    ch = False
    if isinstance(o, dict):
        if isinstance(o.get('pics'), list):
            r = fix_pics(o['pics'], ban, swap)
            if r:
                o['pics'], gone = r; ch = True
                for st in o.get('steps', []):
                    if isinstance(st, dict) and isinstance(st.get('on'), list) and gone:
                        st['on'] = [j - sum(1 for g in gone if g < j) for j in st['on'] if j not in gone]
        if isinstance(o.get('beats'), list): ch = fix_beats(o['beats'], ban, swap) or ch
        for k in (('diagram',) if 'steps' in o and 'answer' in o else ('img',) if o.get('k') == 'wk' else ()):      # worked example: card picture / revision picture
            if K(o.get(k)) in ban: del o[k]; ch = True
            elif K(o.get(k)) in swap: o[k] = swap[o[k]][0]; ch = True
        for k, v in o.items():
            if k not in ('pics', 'beats'): ch = walk_topic(v, ban, swap) or ch
    elif isinstance(o, list):
        for v in o: ch = walk_topic(v, ban, swap) or ch
    return ch

def relabel(o, rl):
    ch = False
    if isinstance(o, dict):
        key = o.get('img') or o.get('src')
        if isinstance(key, str) and key in rl:
            old, new = rl[key]
            for f in ('label', 'cap'):
                if o.get(f) == old: o[f] = new; ch = True
        if o.get('k') == 'fig' and isinstance(o.get('cap'), str) and any(isinstance(q.get('img'), str) and q['img'] in rl for q in o.get('imgs', [])):
            for q in o['imgs']:
                if isinstance(q.get('img'), str) and q['img'] in rl and rl[q['img']][0] in o['cap']: o['cap'] = o['cap'].replace(rl[q['img']][0], rl[q['img']][1]); ch = True
        for v in o.values(): ch = relabel(v, rl) or ch
    elif isinstance(o, list):
        for v in o: ch = relabel(v, rl) or ch
    return ch

def grid(n):
    if n <= 4: return [(35 + 290 * (i % 2), 125 + 180 * (i // 2), 270, 140) for i in range(n)]
    return [(35 + 190 * (i % 3), 125 + 180 * (i // 3), 180, 120) for i in range(n)]

def set_board(m, spec):
    t = next((t for t in m['topics'] if t.get('id') == spec['topic']), None)
    pages = [p for it in (t or {}).get('items', []) for p in it.get('pages', []) if p.get('title') == spec['title'] and isinstance(p.get('beats'), list)]
    if not pages: return False
    ch = False
    for p in pages:
        b = p['beats'][spec['beat']]; ops = b['ops']; out = []; i = 0
        while i < len(ops):        # take out the old picture slots (picture and its centred grey label)
            o = ops[i]
            if o.get('o') == 'im' and not o.get('blend'):
                i += 2 if i + 1 < len(ops) and ops[i + 1].get('o') == 'w' and ops[i + 1].get('k') == 'center' else 1; continue
            out.append(o); i += 1
        new = []
        for (src, lab), (x, y, w, h) in zip(spec['slots'], grid(len(spec['slots']))):
            new += [{'o': 'im', 'src': src, 'x': x, 'y': y, 'w': w, 'h': h}, {'o': 'w', 't': lab, 'x': x + w / 2, 'y': y + h + 26, 's': 28 if w > 200 else 24, 'c': 'grey', 'k': 'center'}]
        head = 2 if len(out) >= 2 and out[0].get('o') == 'w' and out[1].get('o') == 'ln' else 0
        res = out[:head] + new + out[head:]
        if res != ops: b['ops'] = res; ch = True
    return ch

def keys_in(o, out):
    if isinstance(o, dict):
        for k in ('img', 'src'):
            if K(o.get(k)): out.add(o[k])
        for v in o.values(): keys_in(v, out)
    elif isinstance(o, list):
        for v in o: keys_in(v, out)
    return out

def sync_caps(o):
    """an automatic figure's caption lists its pictures; pictures taken out later (prune, audit, this pass) must leave the caption too"""
    ch = False
    if isinstance(o, dict):
        if o.get('k') == 'fig' and o.get('apic') and isinstance(o.get('imgs'), list):
            want = ', '.join(q.get('cap', '') for q in o['imgs'] if q.get('cap'))
            if o.get('cap') != want: o['cap'] = want; ch = True
        for v in o.values(): ch = sync_caps(v) or ch
    elif isinstance(o, list):
        for v in o: ch = sync_caps(v) or ch
    return ch

# ---- strict placement: a picture has to be named by the words around it
STOP = set('the and for with from that this into your their there what when which about make made used using use also have has are was were can will not but all any one two like such than then them they its our out how why who picture photo image drawing draw diagram finished labels good time people person group work kind place water hand light line day new big small first word name man woman life thing part way'.split())
def plain(t): return re.sub(r'<[^>]+>', ' ', str(t or '')).lower()
def stem(w):
    for suf in ('ies', 'ing', 'es', 'ed', 's'):
        if w.endswith(suf) and len(w) - len(suf) >= 3: return w[:-len(suf)]
    return w
def words(t): return {stem(w) for w in re.findall(r'[a-zà-ÿ]{3,}', plain(t)) if w not in STOP}
SKIPKEY = {'img', 'src', 'label', 'cap', 'label_sw', 'diagram', 'alt', 'x', 'y', 'w', 'h', 'o', 'c', 's', 'type', 'id', 'bg', 'char', 'on'}
def strings(o, out):
    if isinstance(o, str): out.append(o)
    elif isinstance(o, list):
        for v in o: strings(v, out)
    elif isinstance(o, dict):
        if o.get('o') == 'im' or o.get('blend') or o.get('k') == 'fig': return
        for k, v in o.items():
            if k not in SKIPKEY: strings(v, out)
def text_words(*objs):
    out = []
    for o in objs: strings(o, out)
    return words(' '.join(out))
PLANLAB = collections.defaultdict(set)
for _f in ('pic-plan.json', 'pic-plan-g8.json', 'pic-plan-g7.json', 'pic-plan-linedraw.json'):
    _d = json.load(open(os.path.join(R, 'art', _f), encoding='utf-8')); _d = _d.get('pics') or _d.get('drawings') or {}
    for _k, _v in _d.items():
        for _a in ('label', 'label_sw', 'title', 'sw_title'):
            if _v.get(_a): PLANLAB[_k].add(_v[_a])
def own_name(key):
    """the words that name a picture: its key and its label in the picture plans"""
    k = re.sub(r'^(x_ph\d+_[a-z]+_|x_ag\d+_|x_s\d+_|x_i\d+|x_cas_|x_ss_|x_pt|x_|ld_)', '', key); k0 = re.sub(r'^(x_|ld_)', '', key)
    n = words(re.sub(r'_s\d+$|_sw$', '', k).replace('_', ' '))
    for l in PLANLAB.get(k0, set()) | PLANLAB.get(re.sub(r'_sw$', '', k0), set()): n |= words(l)
    n |= words(REV.get('also_named', {}).get(key, ''))
    return n
FAMILY = sorted(REV.get('families', {}).items(), key=lambda x: -len(x[0])); SCIENCE = set(REV.get('science_only', [])); GEN = REV.get('keep_generic', {}); LANGS = set(REV.get('languages', []))
def family(key): return next((s for p, s in FAMILY if key.startswith(p)), None)
def judged(key): return bool(K(key)) and key.startswith(('x_', 'ld_')) and not key.startswith(('x_d_', 'x_k_'))       # diagrams, frames and pictures placed by hand are not judged
def misplaced(key, folder, near, topic, allowed):
    """near: the words of the page or revision section the picture is on; topic: the words of the whole topic"""
    if not judged(key) or key in allowed: return False
    if key in SCIENCE: return folder != 'integrated-science'
    n = own_name(key); owner = family(key)
    if owner == folder or key in GEN.get(folder, ()) or (folder in LANGS and key in GEN.get('language', ())): return False
    if owner: return not (n & near)      # another subject's picture must be named on the page itself
    return not (n & near) and not (n & topic)
def bad_worked(key, folder, example, allowed):
    """the picture beside a worked example stays only if the example's own words name it"""
    if not judged(key) or key in allowed: return False
    if key in SCIENCE: return folder != 'integrated-science'
    return not (own_name(key) & example)
def tidy_topic(t, folder, allowed):
    topic = text_words(t); n = 0
    for it in t.get('items', []):
        if it.get('type') == 'quiz': continue
        for p in it.get('pages', []):
            ty = p.get('type')
            if ty == 'npad':
                near = text_words(p); w = p.get('work')
                if isinstance(w, dict) and bad_worked(w.get('diagram'), folder, near, allowed): del w['diagram']; n += 1
                pics = p.get('pics') or []
                ban = {q['img'] for q in pics if not q.get('hand') and misplaced(q.get('img'), folder, near, topic, allowed)}
                if ban and walk_topic(p, ban, {}): n += 1
                seen = set(); dup = [i for i, q in enumerate(p.get('pics') or []) if K(q.get('img')) in seen or seen.add(K(q.get('img')))]
                if dup:
                    p['pics'] = [q for i, q in enumerate(p['pics']) if i not in dup]; n += 1
                    if len(p['pics']) in LAY:
                        for q, (x, y, w_) in zip(p['pics'], LAY[len(p['pics'])]): q.update(x=x, y=y, w=w_)
                if not p.get('pics') and not p.get('work') and not p.get('wide'): p['pics'] = [{'img': 'char:zuri:point', 'label': '', 'x': 231, 'y': 11, 'w': 178}]; n += 1      # no empty picture panel
                L = len(p.get('pics') or [])
                for st in p.get('steps', []):
                    if isinstance(st, dict) and isinstance(st.get('on'), list) and any(j >= L for j in st['on']): st['on'] = [j for j in st['on'] if j < L]; n += 1
            elif ty == 'board':
                for b in p.get('beats', []):
                    near = text_words(b) | words(p.get('title'))
                    ban = {o['src'] for o in b.get('ops', []) if o.get('o') == 'im' and misplaced(o.get('src'), folder, near, topic, allowed)}
                    if ban and fix_beats([b], ban, {}): n += 1
            elif ty == 'revnotes':
                for s in p.get('sections', []):
                    near = text_words(s)
                    for b in s.get('b', []):
                        if isinstance(b, dict) and b.get('k') == 'wk' and bad_worked(b.get('img'), folder, text_words(b), allowed): del b['img']; n += 1
                    ban = {q['img'] for b in s.get('b', []) if isinstance(b, dict) and b.get('k') == 'fig' for q in b.get('imgs', []) if misplaced(q.get('img'), folder, near, topic, allowed)}
                    if ban and fix_figs(s, ban, {}): n += 1
    return n
def swap_all(o, swap):
    """pictures that sit elsewhere (explorer items, cards, hubs...): the plain 'img' field"""
    ch = False
    if isinstance(o, dict):
        if K(o.get('img')) in swap:
            new, lab = swap[o['img']]; o['img'] = new; ch = True
            for f in ('label', 'cap'):
                if lab and f in o: o[f] = lab
        for v in o.values(): ch = swap_all(v, swap) or ch
    elif isinstance(o, list):
        for v in o: ch = swap_all(v, swap) or ch
    return ch

OWN = REV.get('own_subject', {}); ALLOW = {k: set(v) for k, v in REV.get('allow', {}).items()}
REPL = {k: tuple(v) for k, v in REV.get('replace', {}).items()}; GONE = set(REV.get('remove', []))
def main():
    stat = {'topics': 0, 'own': 0, 'relabel': 0, 'boards': 0, 'caps': 0, 'replaced': 0, 'strict': 0}
    for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
        parts = f.replace(os.sep, '/').split('/'); grade, folder, mod = parts[-3][5:], parts[-2], '-'.join(os.path.basename(f).split('-')[:2])
        if folder in ('mathematics', '_prekit') or os.path.basename(f) == 'curriculum-map.json': continue      # maths pictures are drawn for their own working
        m = json.load(open(f, encoding='utf-8')); ch = False
        for t in m.get('topics', []):
            tk = 'g%s:%s:%s:%s' % (grade, folder, mod, t.get('id'))
            if walk_topic(t, GONE, REPL) | fix_figs(t, GONE, REPL) | swap_all(t, REPL): ch = True; stat['replaced'] += 1
            spec = REV['topics'].get(tk)      # the hand-picked swaps come first, so the rules below judge the pictures that were chosen
            if spec:
                ban = set(spec.get('ban', [])); swap = {k: tuple(v) for k, v in spec.get('swap', {}).items()}
                if walk_topic(t, ban, swap) | fix_figs(t, ban, swap): ch = True; stat['topics'] += 1
            stray = {k for k in keys_in(t, set()) for p, subj in OWN.items() if k.startswith(p) and folder != subj} - ALLOW.get(tk, set())
            if stray and walk_topic(t, stray, {}) | fix_figs(t, stray, {}): ch = True; stat['own'] += 1
            n = tidy_topic(t, folder, ALLOW.get(tk, set()) | {v[0] for v in (spec or {}).get('swap', {}).values()})
            if n: ch = True; stat['strict'] += n
        if relabel(m, REV.get('relabel', {})): ch = True; stat['relabel'] += 1
        rel = '/'.join(parts[-3:])
        for spec in REV.get('boards', []):
            if spec['file'] == rel and set_board(m, spec): ch = True; stat['boards'] += 1
        if sync_caps(m): ch = True; stat['caps'] += 1
        if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('picture review: %(replaced)d topics with wrong photos replaced, %(strict)d misplaced pictures taken off, %(topics)d topics fixed by hand, %(own)d topics cleared of other subjects\' photos, %(relabel)d lessons relabelled, %(boards)d board screens set, %(caps)d lessons with figure captions resynced' % stat)


if __name__ == '__main__': main()
