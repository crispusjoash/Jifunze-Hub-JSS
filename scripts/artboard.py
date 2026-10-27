"""Helpers for the Creative Arts and Sports modules: music notation, a stick figure for sports, a piano keyboard, and the Try it page builders
(sort, match, order, scenario, activity).  Everything else (W, LN, B, board, head, steps, TBL, mcq, tf ...) comes from mathboard.py.
Board drawings must stay above y = 492 (the written explanation strip is below)."""
import math
from mathboard import *

# ---------------------------------------------------------------- music notation
GAP = 20          # space between stave lines
def STAVE(x, y, w, n=5, c=WH):
    """five stave lines; y is the top line"""
    return [LN((x, y + i * GAP), (x + w, y + i * GAP), c, width=3) for i in range(n)]
def PITCH(x, y, line, c=WH, ledger=True):
    """y position of a note: line 0 = the bottom line, 1 = first space, 2 = second line ... (y is the TOP line of the stave, so the bottom line is y + 4 GAP)"""
    return y + 4 * GAP - line * GAP / 2
def NOTE(x, y, kind='crotchet', pos=0, c=WH, up=True, dot=False):
    """a note on a stave whose top line is at y; pos counts half-spaces up from the bottom line; kind: semibreve, minim, crotchet, quaver"""
    ny = PITCH(x, y, pos); out = []
    if kind in ('minim', 'semibreve'): out.append(OV(x, ny, 13, 9, c))
    else: out.append(CI(x, ny, 9, c, fill=c))
    if kind != 'semibreve':
        sx = x + (11 if up else -11); ty = ny - 62 if up else ny + 62
        out.append(LN((sx, ny), (sx, ty), c, width=3))
        if kind == 'quaver': out.append(LN((sx, ty), (sx + 22, ty + (30 if up else -30)), c, width=3, ctrl=(sx + 18, ty + 4 if up else ty - 4)))
    if dot: out.append(DT(x + 24, ny - 4, c, 4))
    return out
def LEDGER(x, y, pos, c=WH):
    """a short ledger line through a note below or above the stave"""
    ny = PITCH(x, y, pos); return LN((x - 18, ny), (x + 18, ny), c, width=3)
def TIE(x1, x2, y, c=OR):
    return LN((x1, y), (x2, y), c, width=4, ctrl=((x1 + x2) / 2, y + 26))
def BARLINE(x, y, c=WH):
    return LN((x, y), (x, y + 4 * GAP), c, width=3)
def REST_CROTCHET(x, y, c=WH):
    m = y + 2 * GAP; pts = [(x + 6, m - 34), (x - 6, m - 18), (x + 8, m - 4), (x - 6, m + 12), (x + 4, m + 26)]
    return [LN(pts[i], pts[i + 1], c, width=4) for i in range(len(pts) - 1)]
def REST_MINIM(x, y, c=WH):
    r = y + 2 * GAP; return [PG([(x - 14, r), (x + 14, r), (x + 14, r - 10), (x - 14, r - 10)], c, fill=c)]
def REST_QUAVER(x, y, c=WH):
    m = y + 2 * GAP; return [LN((x - 6, m + 16), (x + 6, m - 20), c, width=4), DT(x + 6, m - 14, c, 5), LN((x + 6, m - 14), (x - 4, m - 8), c, width=3)]
def KEYS(x, y, w, h, labels='CDEFGAB', hi=(), c=WH):
    """one octave of piano keys plus the next C: white keys with their names, black keys as filled blocks; hi = names to ring in yellow"""
    n = len(labels) + 1; kw = w / n; out = [LN((x, y), (x + w, y), c, width=3), LN((x, y + h), (x + w, y + h), c, width=3)]
    for i in range(n + 1): out.append(LN((x + i * kw, y), (x + i * kw, y + h), c, width=3))
    for i, ch in enumerate(labels + 'C'):
        out.append(W(ch, x + i * kw + kw / 2, y + h - 14, s=32, c=Y if ch in hi else GY, k='center'))
    for i in (0, 1, 3, 4, 5):
        bx = x + (i + 1) * kw - kw * 0.28; out.append(PG([(bx, y), (bx + kw * 0.56, y), (bx + kw * 0.56, y + h * 0.6), (bx, y + h * 0.6)], c, fill='#101c19'))
    return out

# ---------------------------------------------------------------- a stick figure for sports
def STICK(x, y, s=100, tor=0, la=-20, ra=20, ll=(-8, -8), rl=(8, 8), c=WH, ball=None):
    """a stick figure with its hips at (x, y); s = body size; tor = lean of the trunk (degrees, + leans right); la / ra = left and right arm angles from hanging straight down;
    ll / rl = (thigh, shin) angles from straight down for each leg.  Positive angles swing to the right of the picture."""
    def seg(p, ln, a): return (p[0] + ln * math.sin(math.radians(a)), p[1] + ln * math.cos(math.radians(a)))
    hip = (x, y); neck = (x + 0.95 * s * math.sin(math.radians(tor)), y - 0.95 * s * math.cos(math.radians(tor)))
    head = (neck[0] + 0.3 * s * math.sin(math.radians(tor)), neck[1] - 0.3 * s * math.cos(math.radians(tor)))
    out = [LN(hip, neck, c, width=5), CI(head[0], head[1], 0.24 * s, c)]
    for a in (la, ra):
        e = seg(neck, 0.85 * s, a); out.append(LN(neck, e, c, width=4))
    for th, sh in (ll, rl):
        k = seg(hip, 0.55 * s, th); f = seg(k, 0.55 * s, sh); out += [LN(hip, k, c, width=5), LN(k, f, c, width=5)]
    if ball: out.append(CI(ball[0], ball[1], ball[2], OR, fill=OR))
    return out
def GROUND(x1, x2, y, c=GY): return LN((x1, y), (x2, y), c, width=3)

# ---------------------------------------------------------------- Try it pages (same shapes as the Pre-Technical practice pages)
_n = [0]
def _bg(): _n[0] += 1; return 'bright-%d' % (1 + _n[0] % 8)
def SORT(prompt, bins, items, char='amani'):
    """bins [(id, label)], items [(label, bin id)]"""
    return {'type': 'sort', 'bg': _bg(), 'char': char, 'prompt': prompt, 'bins': [{'id': i, 'label': l, 'icon': None} for i, l in bins], 'items': [{'label': l, 'icon': None, 'bin': b} for l, b in items]}
def MATCH(prompt, pairs, char='amani'): return {'type': 'match', 'bg': _bg(), 'char': char, 'prompt': prompt, 'pairs': [list(p) for p in pairs]}
def ORDER(prompt, items, char='amani'): return {'type': 'order', 'bg': _bg(), 'char': char, 'prompt': prompt, 'items': list(items)}
def SCEN(title, story, right, wrongs, char='amani'):
    """right = (text, feedback); wrongs = [(text, feedback), ...]"""
    return {'type': 'scenario', 'bg': _bg(), 'char': char, 'title': title, 'story': story, 'choices': [{'text': right[0], 'ok': True, 'feedback': right[1]}] + [{'text': t, 'ok': False, 'feedback': f} for t, f in wrongs]}
def ACT(title, intro, tasks, safety=None, guide='amani'):
    d = {'type': 'activity', 'title': title, 'intro': intro, 'tasks': list(tasks), 'materials': [], 'guide': guide}
    if safety: d['safety'] = safety
    return d
