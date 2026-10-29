"""Attaches the black-and-white line drawings (art/web/cut/ld_<key>.png, made by scripts/linedraw.js) to the non-maths subjects, Grade 8 and Grade 9:
  * a notes card that talks about the thing (distinctive phrases in art/pic-plan-linedraw.json 'rx') shows the labelled drawing in its picture panel;
  * the revision notes of a topic get a 'Draw it' figure (the how-to-draw steps, then the finished labelled drawing) straight after the paragraph that describes the thing.
A drawing is never put on a card or paragraph that does not mention its subject.  Kiswahili modules only use the Swahili versions (ld_<key>_sw).
Run after apply-pics-cards.py (finish-all.sh does):  python scripts/apply-linedraw.py"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
PLAN = json.load(open(os.path.join(R, 'art', 'pic-plan-linedraw.json'), encoding='utf-8'))['drawings']
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
RX = {k: (re.compile(r'\b(?:' + v['rx'] + r')\b', re.I), re.compile(r'\b(?:' + v['rx_sw'] + r')\b', re.I) if v.get('rx_sw') else None) for k, v in PLAN.items()}
def sw(d): return d == 'kiswahili'
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or ''))
def best(text, d, head=''):
    """drawings whose subject the text is about: the heading names it, or at least two distinct cue words appear (one passing mention is not enough)"""
    out = []
    for k, (rx, rxs) in RX.items():
        v = PLAN[k]
        if sw(d):
            if not (v.get('sw') and rxs): continue
            pat = rxs
        else: pat = rx
        n = len(set(m.group(0).lower() for m in pat.finditer(text))); nh = len(set(m.group(0).lower() for m in pat.finditer(head)))
        if nh or n >= 2: out.append((n + 3 * nh, k))
    return [k for _, k in sorted(out, key=lambda x: (-x[0], x[1]))]
def name(k, d, s=None):
    suf = '_sw' if sw(d) else ''
    return 'ld_%s%s%s.png' % (k, '_s%d' % s if s else '', suf)
def title(k, d): return (PLAN[k].get('sw_title') or PLAN[k]['title']) if sw(d) else PLAN[k]['title']
def fig_blocks(k, d):
    n = PLAN[k]['steps']; step = 'Hatua' if sw(d) else 'Step'; fin = 'Mchoro kamili wenye majina' if sw(d) else 'The finished drawing with labels'
    imgs = [('ld_%s_s%d%s' % (k, i, '_sw' if sw(d) else ''), '%s %d' % (step, i)) for i in range(1, n + 1)] + [('ld_%s%s' % (k, '_sw' if sw(d) else ''), fin)]
    head = ('Chora: ' if sw(d) else 'Draw it: ') + title(k, d)
    blocks = []
    for j in range(0, len(imgs), 2):
        blocks.append({'k': 'fig', 'auto': 1, 'ld': 1, 'big': True, 'cap': head if j == 0 else head + (' (endelea)' if sw(d) else ' (continued)'), 'imgs': [{'img': a, 'cap': b} for a, b in imgs[j:j + 2]]})
    return blocks
total = {'cards': 0, 'figs': 0}
for g in ('grade8', 'grade9'):
    for d in sorted(os.listdir(os.path.join(R, 'content', g))):
        if d in ('mathematics', '_prekit') or not os.path.isdir(os.path.join(R, 'content', g, d)): continue
        for f in glob.glob(os.path.join(R, 'content', g, d, '*-*.json')):
            m = json.load(open(f, encoding='utf-8'))
            if 'topics' not in m: continue
            ch = False
            for t in m['topics']:
                nc = next((i for i in t['items'] if i['id'] == 'nc'), None); rv = next((i for i in t['items'] if i['id'] == 'rv'), None)
                if nc:
                    for p in nc['pages']:
                        if p.get('type') != 'npad' or p.get('work'): continue
                        if any(str(x.get('img', '')).startswith('ld_') for x in p.get('pics', [])):
                            p['pics'] = [x for x in p['pics'] if not str(x.get('img', '')).startswith('ld_')]; ch = True
                        ks = best(plain(' '.join(s['t'] for s in p['steps'])), d, plain(p.get('title', '')))
                        ks = [k for k in ks if name(k, d) in CUT][:1]
                        if not ks: continue
                        k = ks[0]
                        p['pics'] = [{'img': 'ld_%s%s' % (k, '_sw' if sw(d) else ''), 'label': ('Chora: ' if sw(d) else 'Draw it: ') + title(k, d), 'x': 50, 'y': 40, 'w': 540}]
                        p['photo'] = True; p.pop('poses', None); total['cards'] += 1; ch = True
                if rv:
                    for pg in rv['pages']:
                        if pg.get('type') != 'revnotes': continue
                        used = set(); done = 0
                        for sec in pg['sections']:
                            sec['b'] = [b for b in sec['b'] if not b.get('ld')]
                        for sec in pg['sections']:
                            i = 0
                            while i < len(sec['b']) and done < 2:
                                b = sec['b'][i]; i += 1
                                if b.get('k') not in ('p', 'ul', 'ol'): continue
                                txt = plain(b.get('p') or ' '.join(b.get('items', [])))
                                for k in best(txt, d, plain(sec.get('h', ''))):
                                    if k in used or name(k, d) not in CUT: continue
                                    fb = fig_blocks(k, d); sec['b'][i:i] = fb; i += len(fb); used.add(k); done += 1; total['figs'] += 1; ch = True; break
            if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(total, 'cards with a drawing; revision-note drawings (Draw it)')
