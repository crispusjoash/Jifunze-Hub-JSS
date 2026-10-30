"""Blends a topic picture into a teaching beat of a Watch and learn board instead of giving it a picture screen of its own.
blend(beat, [(img, label), ...]) puts ONE picture and its caption into the free strip on the right of the beat (if the beat's own writing and drawings leave one);
strip(beats) removes the old picture-only screens and the blended pictures, so the apply-pics scripts can be repeated safely."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathboard import W, IM, Y

OLD_SAY = ('Look at this picture', 'Look at the picture', 'Look at these pictures', 'Pictures for this part', 'Tazama picha', 'Picha za sehemu hii')
ROOM, MAXW = 230, 330

def is_pic_screen(b): return bool(b.get('photo')) and b.get('say', '').startswith(OLD_SAY)
def strip(beats):
    """the beats without picture-only screens; blended pictures taken off the remaining beats"""
    out = []
    for b in beats:
        if is_pic_screen(b): continue
        if any(o.get('blend') for o in b.get('ops', [])): b['ops'] = [o for o in b['ops'] if not o.get('blend')]
        out.append(b)
    return out
def box(o):
    k = o['o']
    if k == 'w':
        n = len(o.get('t', '')); s = o.get('s', 42); w = 0.56 * s * n
        x = o['x'] - (w / 2 if o.get('k') == 'center' else 0); return x, o['y'] - s, x + w, o['y'] + 0.35 * s
    if k == 'ln' or k == 'ar':
        pts = [o['a'], o['b']] + ([o['ctrl']] if o.get('ctrl') else []); xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; return min(xs), min(ys), max(xs), max(ys)
    if k in ('im', 'bx'): return o['x'], o['y'], o['x'] + o['w'], o['y'] + o['h']
    if k in ('ci', 'dt', 'arc'): r = o.get('r', 6); return o['x'] - r, o['y'] - r, o['x'] + r, o['y'] + r
    if k == 'ov': return o['x'] - o['rx'], o['y'] - o['ry'], o['x'] + o['rx'], o['y'] + o['ry']
    if k == 'pg': xs = [p[0] for p in o['pts']]; ys = [p[1] for p in o['pts']]; return min(xs), min(ys), max(xs), max(ys)
    return 0, 0, 1280, 540        # unknown shape: assume it fills the board
def room(b):
    """left edge of the free strip on the right of a beat (the heading rows are ignored)"""
    r0 = 0
    for o in b['ops']:
        x0, y0, x1, y1 = box(o)
        if y1 > 120 and y0 < 500: r0 = max(r0, x1)
    return r0
def blend(b, picks):
    """picks: [(img, label)] in order of preference; the first that fits is placed. Returns the img placed or None"""
    if not picks or any(o.get('o') == 'im' for o in b['ops']): return None     # beats that already draw a picture are left alone
    r0 = room(b); width = 1262 - (r0 + 24)
    if width < ROOM: return blend_top(b, picks)
    img, label = picks[0]; w = min(MAXW, width); h = int(w * 0.86); x = 1262 - w - (width - w) // 2 + 0; x = max(r0 + 24, min(x, 1262 - w))
    y = 150 + (300 - h) // 2
    s = 28 if len(label) * 15.5 <= w + 60 else 22
    cx = x + w / 2; lim = min(w + 40, 2 * (1262 - cx), 2 * (cx - 14))
    if len(label) * 0.56 * s > lim: label = label[:max(4, int(lim / (0.56 * s)) - 1)].rstrip() + '.'
    ops = [IM('x_' + img if not img.startswith('x_') else img, x, y, w, h), W(label, x + w / 2, y + h + 38, s=s, c=Y, k='center')]
    for o in ops: o['blend'] = True
    b['ops'] = b['ops'][:2] + ops + b['ops'][2:] if b['ops'] and b['ops'][0].get('o') == 'w' and len(b['ops']) > 1 and b['ops'][1].get('o') == 'ln' else ops + b['ops']
    return img

def blend_top(b, picks):
    """no free strip on the right: a small picture beside the heading, at the top right (above the writing rows)"""
    r1 = 0
    for o in b['ops']:
        x0, y0, x1, y1 = box(o)
        if y0 < 176: r1 = max(r1, x1)
    width = 1262 - (r1 + 24)
    if width < 190: return None
    img = picks[0][0]; w = min(300, width); h = int(w * 0.55); x = 1262 - w
    op = IM('x_' + img if not img.startswith('x_') else img, x, 10, w, min(h, 160)); op['blend'] = True
    b['ops'] = b['ops'][:2] + [op] + b['ops'][2:] if b['ops'] and b['ops'][0].get('o') == 'w' and len(b['ops']) > 1 and b['ops'][1].get('o') == 'ln' else [op] + b['ops']
    return img
