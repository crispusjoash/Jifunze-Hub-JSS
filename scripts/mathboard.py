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
