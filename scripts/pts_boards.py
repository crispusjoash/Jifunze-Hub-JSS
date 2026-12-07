"""Builds the "Watch and learn" board videos for the Pre-Technical Studies modules.
Each card page (npad), picture explorer and reveal list of a topic is turned into a live chalkboard lesson in the same style as the Mathematics ones:
the pictures fade in on the board, the key words are written beside them and the full explanation is written in the strip under the board.
The board pages become the topic's Watch and learn lesson and the existing card pages move to a separate Notes cards lesson, so the learner can choose.  Idempotent.   Usage: python scripts/pts_boards.py"""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathboard import W, LN, B, IM, WH, Y, BL, GR, OR, PK, RD, GY
DIR = os.path.join(HERE, '..', 'content', 'grade9', 'pre-technical')
COLS = [Y, BL, GR, OR, PK]
SLOTS = [(30, 125), (320, 125), (30, 305), (320, 305)]
def head(t, c=Y):
    t = clip(t, 44); sz = 54 if len(t) <= 22 else 44 if len(t) <= 28 else 36 if len(t) <= 36 else 30
    return [W(t, 60, 74, s=sz, c=c), LN((58, 94), (58 + min(1180, len(t) * sz * 0.5), 98), c, width=4)]

def plain(h):
    t = re.sub(r'</(p|li|div)>|<br\s*/?>', '|', h or ''); t = re.sub(r'<[^>]+>', '', t)
    parts = [x.strip() for x in t.split('|') if x.strip()]
    t = ' '.join(x if x[-1] in '.?!:' else x + '.' for x in parts[:-1]) + (' ' if len(parts) > 1 else '') + (parts[-1] if parts else '')
    return re.sub(r'\s+', ' ', t).replace(' ,', ',').replace(' .', '.').strip()
def say(text, limit=240):
    text = plain(text)
    if len(text) <= limit: return text
    out = ''
    for s in re.split(r'(?<=[.?!])\s+', text):
        if len(out) + len(s) + 1 > limit: break
        out += (' ' if out else '') + s
    return out or text[:limit].rsplit(' ', 1)[0] + '.'
def keys(html, n=3):
    ks = [plain(x).rstrip(':. ') for x in re.findall(r'<b>(.*?)</b>', html or '')]
    ks = [k for k in ks if 2 < len(k) <= 40][:n]
    if ks: return ks
    t = plain(html).split(' ')[:5]
    return [' '.join(t)] if t else []
def clip(t, n=30): return t  # Layout/pagination must preserve every authored word.

def pics_ops(pics):
    ops = []
    for (x, y), pc in zip(SLOTS, pics[:4]):
        if pc.get('img', '').startswith('char:'): continue
        n = len(pics[:4]); w, h = (270, 140)
        ops.append(IM(pc['img'], x + 5, y, w, h))
        if pc.get('label'): ops.append(W(clip(pc['label'], 18), x + w / 2 + 5, y + h + 26, s=28, c=GY, k='center'))
    return ops

def board_npad(p):
    pics = [q for q in p.get('pics', []) if not q.get('img', '').startswith('char:')]; beats = []; bullets = []; first = True
    for i, st in enumerate(p['steps']):
        ks = keys(st['t'])
        if len(bullets) + len(ks) > 6: bullets = []; first = True
        ops = []
        if first: ops += [head(p['title'])] + pics_ops(pics) if pics else [head(p['title'])]
        for k in ks:
            y = 185 + 54 * len(bullets); c = COLS[len(bullets) % 5]; bullets.append(k)
            ops.append(W('• ' + clip(k, 28), 640 if pics else 90, y, s=40, c=c))
        beats.append(B(say(st['t']), *ops, clear=first)); first = False
    return {'type': 'board', 'title': p['title'], 'beats': beats}

def board_items(p):
    beats = []
    for i, it in enumerate(p['items']):
        ops = [head(p['title']), IM(it['img'], 40, 150, 520, 330)]
        beats.append(B(say(it.get('text', '')), *ops, W(clip(it.get('label', ''), 22), 880, 300, s=64, c=COLS[i % 5], k='center'), clear=True))
    return {'type': 'board', 'title': p['title'], 'beats': beats}

def board_points(p):
    beats = []; ops0 = [head(p['title'])]
    if p.get('img'): ops0.append(IM(p['img'], 30, 135, 620, 355))
    for i, pt in enumerate(p['points']):
        ops = (ops0 if i == 0 else []) + [W('%d  %s' % (i + 1, clip(pt.get('label', ''), 20)), 690, 180 + min(70, 300 // len(p['points'])) * i, s=42, c=COLS[i % 5])]
        beats.append(B(say(pt.get('text', '')), *ops, clear=(i == 0)))
    return {'type': 'board', 'title': p['title'], 'beats': beats}

def board_reveal(p):
    beats = []; ops0 = [head(p['title'])]
    for i, pt in enumerate(p['points']):
        ks = keys(pt['t'], 1)
        beats.append(B(say(pt['t']), *((ops0 if i == 0 else []) + [W('• ' + clip(ks[0] if ks else '', 40), 120, 185 + 56 * (i % 6), s=44, c=COLS[i % 5])]), clear=(i == 0 or i % 6 == 0)))
    return {'type': 'board', 'title': p['title'], 'beats': beats}

def make(p):
    t = p['type']
    try:
        if t == 'npad' and p.get('steps'): return board_npad(p)
        if t == 'explorer' and p.get('items'): return board_items(p)
        if t == 'explorer' and p.get('points'): return board_points(p)
        if t == 'reveal' and p.get('points'): return board_reveal(p)
    except KeyError: return None
    return None

def run():
    total = 0
    for path in sorted(glob.glob(os.path.join(DIR, '[1-5]-*.json'))):
        m = json.load(open(path, encoding='utf-8')); added = 0
        for t in m['topics']:
            if any(i['id'] == 'nc' for i in t['items']): continue
            k = next(j for j, i in enumerate(t['items']) if i['id'] == 'nt'); nt = t['items'][k]
            bs = [b for b in (make(p) for p in nt['pages']) if b and b['beats']]
            if not bs: continue
            t['items'].insert(k + 1, {'id': 'nc', 'type': 'lesson', 'title': 'Notes cards', 'pages': nt['pages']})   # the card notes stay as they were, in their own lesson; the lesson that opens first is the video
            nt['pages'] = bs; nt['title'] = 'Watch and learn'; added += len(bs)
        if added: json.dump(m, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(os.path.basename(path), '+', added, 'boards')
        total += added
    print(total, 'board pages added')

if __name__ == '__main__': run()
