"""Helpers for writing board lessons (app/engine28.js) as JSON.  The board is 1280 x 640 units; keep ink above y = 560 (the caption sits below).
Colours: yellow blue orange pink green red purple white grey.  Text may use x^2, x_1, x^{n+1} and \\f{3|4} for a fraction; use the real minus sign (U+2212)."""
Y, BL, OR, PK, GR, RD, PU, WH, GY = 'yellow', 'blue', 'orange', 'pink', 'green', 'red', 'purple', 'white', 'grey'
M = '−'     # minus sign
def n(v): return str(v).replace('-', M)   # -3 -> '-3' with the real minus

def W(t, x, y, s=42, c=WH, k=None, wt=None):
    o = {'o': 'w', 't': t, 'x': x, 'y': y, 's': s, 'c': c}
    if k: o['k'] = k
    if wt: o['wt'] = wt
    return o
def LN(a, b, c=WH, width=None, ctrl=None):
    o = {'o': 'ln', 'a': list(a), 'b': list(b), 'c': c}
    if width: o['width'] = width
    if ctrl: o['ctrl'] = list(ctrl)
    return o
def AR(a, b, c=WH, ctrl=None, width=None):
    o = {'o': 'ar', 'a': list(a), 'b': list(b), 'c': c}
    if ctrl: o['ctrl'] = list(ctrl)
    if width: o['width'] = width
    return o
def OV(x, y, rx, ry, c=Y): return {'o': 'ov', 'x': x, 'y': y, 'rx': rx, 'ry': ry, 'c': c}
def BX(x, y, w, h, c=WH): return {'o': 'bx', 'x': x, 'y': y, 'w': w, 'h': h, 'c': c}
def CK(x, y, c=GR, s=44): return {'o': 'ck', 'x': x, 'y': y, 'c': c, 's': s}
def DT(x, y, c=OR, r=9): return {'o': 'dt', 'x': x, 'y': y, 'c': c, 'r': r}
def PG(pts, c=WH, fill=None, close=True):
    o = {'o': 'pg', 'pts': [list(p) for p in pts], 'c': c, 'close': close}
    if fill: o['fill'] = fill
    return o
def CI(x, y, r, c=WH, fill=None):
    o = {'o': 'ci', 'x': x, 'y': y, 'r': r, 'c': c}
    if fill: o['fill'] = fill
    return o
def ARC(x, y, r, a0, a1, c=WH): return {'o': 'arc', 'x': x, 'y': y, 'r': r, 'a0': a0, 'a1': a1, 'c': c}
def IM(src, x, y, w, h):
    """a picture (a notes-kit picture key such as 'planks', 'icon:log' or 'pic:p-grain') that fades in on the board inside the box x, y, w, h"""
    return {'o': 'im', 'src': src, 'x': x, 'y': y, 'w': w, 'h': h}
def NL(mn, mx, marks=None, hops=None, x=140, y=300, w=1000, step=1, label=1, ls=26):
    return {'o': 'nl', 'x': x, 'y': y, 'w': w, 'min': mn, 'max': mx, 'step': step, 'label': label, 'marks': marks or [], 'hops': hops or [], 'ls': ls}
def AX(x, y, w, h, xmin, xmax, ymin, ymax, pts=None, ls=None, step=1, grid=True):
    return {'o': 'ax', 'x': x, 'y': y, 'w': w, 'h': h, 'xmin': xmin, 'xmax': xmax, 'ymin': ymin, 'ymax': ymax, 'pts': pts or [], 'ls': ls or [], 'step': step, 'grid': grid}
def MAT(rows, x, y, s=40, c=WH, k='center', hl=None):
    o = {'o': 'mat', 'rows': [[str(v) for v in r] for r in rows], 'x': x, 'y': y, 's': s, 'c': c, 'k': k}
    if hl: o['hl'] = hl
    return o
def BAR(vals, x, y, w, h, labels=None, c=BL, cols=None, mx=None):
    o = {'o': 'bar', 'vals': vals, 'x': x, 'y': y, 'w': w, 'h': h, 'c': c}
    if labels: o['labels'] = labels
    if cols: o['cols'] = cols
    if mx: o['max'] = mx
    return o

def head(t, c=Y):
    """a title in the top left with a chalk underline"""
    return [W(t, 60, 74, s=54, c=c), LN((58, 94), (58 + 24 * len(t), 98), c, width=4)]
def steps(lines, x, y0, dy=62, s=46, colors=None, k=None):
    """worked-example lines, each its own op so they are written one after another"""
    out = []
    for i, t in enumerate(lines):
        c = (colors[i] if colors and i < len(colors) else WH)
        out.append(W(t, x, y0 + i * dy, s=s, c=c, k=k))
    return out
def B(say, *ops, clear=False, dur=None):
    flat = []
    for o in ops:
        if isinstance(o, list): flat.extend(o)
        elif o: flat.append(o)
    b = {'say': say, 'ops': flat}
    tables = [o['tableData'] for o in flat if isinstance(o, dict) and o.get('tableData')]
    if tables:
        caption = next((o.get('t', '') for o in flat if o.get('o') == 'w' and o.get('y', 999) < 105), '')
        b['teaching'] = [dict(kind='table', caption=caption, source='authored-table-data', **table) for table in tables]
    if clear: b['clear'] = True
    if dur: b['dur'] = dur
    return b
def board(title, beats): return {'type': 'board', 'title': title, 'beats': beats}
def solve(title, problems, intro=None):
    p = {'type': 'solve', 'title': title, 'problems': problems}
    if intro: p['intro'] = intro
    return p
def P_(q, a, hint, work, unit=None):
    """a problem for the Try it page: a is one accepted answer or a list"""
    o = {'q': q, 'a': a if isinstance(a, list) else [a], 'hint': hint, 'work': work}
    if unit: o['unit'] = unit
    return o

# ---- quiz questions
def mcq(topic, q, right, wrongs, outcome=None):
    d = {'topic': topic, 'q': q, 'options': [{'text': right, 'correct': True}] + [{'text': w_, 'correct': False} for w_ in wrongs]}
    if outcome: d['outcome'] = outcome
    return d
def tf(topic, q, answer, right=None, wrong=None):
    d = {'topic': topic, 'type': 'tf', 'q': q, 'answer': answer}
    if right: d['right'] = right
    if wrong: d['wrong'] = wrong
    return d
def fill(topic, text, answers):
    return {'topic': topic, 'type': 'fill', 'text': text, 'answers': answers, 'bank': list(answers)}

# NOTE: the explanation (the beat's `say` text) is written on the board in the strip from y = 498 down, up to three lines.
# Keep every drawing and label above y = 492, or it will overlap the written explanation.

# ---------------------------------------------------------------- more drawing helpers
import math
def F(a, b): return chr(92) + 'f{%s|%s}' % (a, b)     # a fraction inside text
def TBL(rows, x, y, cw, rh, s=34, colors=None, head=True, cws=None, wrap=False):
    """a chalk table: rows of strings, column width cw (or a list cws), row height rh; the first row is a yellow header when head=True"""
    cws = cws or [cw] * len(rows[0]); tw = sum(cws); out = []
    for r in range(len(rows) + 1): out.append(LN((x, y + r * rh), (x + tw, y + r * rh), GY, width=3))
    cx = x
    for c in range(len(cws) + 1):
        out.append(LN((cx, y), (cx, y + len(rows) * rh), GY, width=3)); cx += cws[c] if c < len(cws) else 0
    for r, row in enumerate(rows):
        cx = x
        for c, t in enumerate(row):
            col = Y if (head and r == 0) else (colors[r][c] if colors and colors[r][c] else WH)
            if wrap:
                import textwrap
                lines = textwrap.wrap(str(t), max(4, int((cws[c] - 22) / (s * .60))), break_long_words=False, break_on_hyphens=False) or ['']
                for i, line in enumerate(lines): out.append(W(line, cx + cws[c] / 2, y + r * rh + rh / 2 + (i - (len(lines) - 1) / 2) * s * 1.15 + s * .3, s=s, c=col, k='center'))
            else: out.append(W(str(t), cx + cws[c] / 2, y + r * rh + rh * 0.68, s=s, c=col, k='center'))
            cx += cws[c]
    out[0]['tableData'] = {'cols': [str(v) for v in rows[0]] if head else [], 'rows': [[str(v) for v in row] for row in (rows[1:] if head else rows)]}
    return out
def DIM(a, b, text, c=PK, off=(0, -28), s=32):
    """a dimension line: arrows both ways with a label"""
    mx, my = (a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]
    return [AR(a, b, c), AR(b, a, c), W(text, mx, my, s=s, c=c, k='center')]
def CUBOID(x, y, w, h, d, c=BL, fill=None):
    """a box in oblique view: front face top-left at (x, y), width w, height h, depth d (drawn up and to the right at 45 degrees)"""
    o = d * 0.6
    return [PG([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c, fill), PG([(x, y), (x + o, y - o), (x + w + o, y - o), (x + w, y)], c, fill), PG([(x + w, y), (x + w + o, y - o), (x + w + o, y + h - o), (x + w, y + h)], c, fill)]
def CYL(cx, ytop, rx, ry, h, c=GR):
    return [OV(cx, ytop, rx, ry, c), LN((cx - rx, ytop), (cx - rx, ytop + h), c), LN((cx + rx, ytop), (cx + rx, ytop + h), c), {'o': 'arc', 'x': cx, 'y': ytop + h, 'rx': rx, 'ry': ry, 'a0': 0, 'a1': math.pi, 'c': c}]
def CONE(cx, ytop, rx, ry, h, c=OR):
    return [LN((cx, ytop), (cx - rx, ytop + h), c), LN((cx, ytop), (cx + rx, ytop + h), c), OV(cx, ytop + h, rx, ry, c)]
def SPHERE(cx, cy, r, c=PK):
    return [CI(cx, cy, r, c), OV(cx, cy, r, r * 0.28, c)]
def PYRAMID(x, y, w, d, h, c=PU):
    """a square pyramid: base front-left corner (x, y), base width w and depth d, height h"""
    o = d * 0.6; fl, fr, br, bl = (x, y), (x + w, y), (x + w + o, y - o), (x + o, y - o); ap = ((x + w / 2) + o / 2, y - o / 2 - h)
    return [PG([fl, fr, br, bl], c), LN(fl, ap, c), LN(fr, ap, c), LN(br, ap, c), LN(bl, ap, c)]
def RIGHT(x, y, s=26, c=WH, dx=1, dy=-1):
    """a right-angle square at the corner (x, y); dx, dy give the direction of the two arms"""
    return PG([(x + dx * s, y), (x + dx * s, y + dy * s), (x, y + dy * s)], c, close=False)
def TRI(a, b, c_, col=WH, fill=None): return PG([a, b, c_], col, fill)

def MATBOX(rows, x, y, s=40, row=None, col=None, c=OR):
    """a box round one row or one column of a matrix drawn with MAT(rows, x, y, s) (centred at x, y)"""
    cw, rh = s * 1.6, s * 1.25; n, m = len(rows), len(rows[0]); tw, th = m * cw, n * rh; x0, y0 = x - tw / 2, y - th / 2
    if row is not None: return BX(x0 - 6, y0 + row * rh + 2, tw + 12, rh - 4, c)
    return BX(x0 + col * cw + 2, y0 - 6, cw - 4, th + 12, c)
def MATSIZE(rows, s=40): return len(rows[0]) * s * 1.6, len(rows) * s * 1.25

def DASH(a, b, c=WH, n=16, width=None):
    """a dashed line from a to b (n dashes)"""
    out = []
    for i in range(n):
        t0, t1 = i / n + 0.012, (i + 0.55) / n
        out.append(LN((a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1), c, width=width))
    return out
def NLX(v, mn, mx, x=140, w=1000): return x + (v - mn) / (mx - mn) * w     # pixel position of a value on NL(mn, mx, x=x, w=w)
def GPX(px, py, gx=130, gy=130, w=410, h=330, xmin=-2, xmax=8, ymin=-1, ymax=7):
    """pixel position of the point (px, py) on AX(gx, gy, w, h, xmin, xmax, ymin, ymax)"""
    return [gx + (px - xmin) / (xmax - xmin) * w, gy + h - (py - ymin) / (ymax - ymin) * h]

def POLYGON(cx, cy, r, n, rot=-90):
    """the corner points of a regular polygon with n sides and circumradius r (rot = angle of the first corner, degrees, -90 is straight up)"""
    return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
def SECTOR(cx, cy, r, a0, a1, c=WH, fill=None):
    """a circle sector from angle a0 to a1 (degrees, measured anticlockwise from the right, as on paper)"""
    p0 = (cx + r * math.cos(math.radians(-a0)), cy + r * math.sin(math.radians(-a0))); p1 = (cx + r * math.cos(math.radians(-a1)), cy + r * math.sin(math.radians(-a1)))
    out = [{'o': 'arc', 'x': cx, 'y': cy, 'r': r, 'a0': math.radians(-a0), 'a1': math.radians(-a1), 'c': c}, LN((cx, cy), p0, c), LN((cx, cy), p1, c)]
    return out
def TRIPRISM(x, y, b, h, d, c=BL, fill=None):
    """a triangular prism lying on a rectangular face: the front triangle has bottom-left corner (x, y), base b, height h; length d drawn up and to the right"""
    o = d * 0.6; a, bb, ap = (x, y), (x + b, y), (x + b / 2, y - h); sh = lambda q: (q[0] + o, q[1] - o)
    return [PG([a, bb, ap], c, fill), PG([ap, sh(ap), sh(bb), bb], c, fill), LN(bb, sh(bb), c), LN(sh(ap), sh(bb), c), LN(a, sh(a), GY), LN(sh(a), sh(bb), GY), LN(sh(a), sh(ap), GY)]

def BRG(cx, cy, r, bearing, c=WH, width=None):
    """a line from (cx, cy) of length r on a compass bearing (degrees clockwise from north, which is straight up)"""
    return LN((cx, cy), (cx + r * math.sin(math.radians(bearing)), cy - r * math.cos(math.radians(bearing))), c, width)
def BPT(cx, cy, r, bearing): return (cx + r * math.sin(math.radians(bearing)), cy - r * math.cos(math.radians(bearing)))
def BARC(cx, cy, r, b0, b1, c=OR):
    """an arc from bearing b0 to bearing b1 (clockwise) round (cx, cy)"""
    return {'o': 'arc', 'x': cx, 'y': cy, 'r': r, 'a0': math.radians(b0 - 90), 'a1': math.radians(b1 - 90), 'c': c}
def ANG(cx, cy, r, a0, a1, c=OR):
    """an arc from angle a0 to a1 (degrees measured anticlockwise from the right, as on paper)"""
    return {'o': 'arc', 'x': cx, 'y': cy, 'r': r, 'a0': math.radians(-a0), 'a1': math.radians(-a1), 'c': c}
def POL(cx, cy, r, angle):
    """the point at distance r and angle (degrees anticlockwise from the right)"""
    return (cx + r * math.cos(math.radians(angle)), cy - r * math.sin(math.radians(angle)))
