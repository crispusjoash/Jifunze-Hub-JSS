"""Spec-driven builder for Grade 8 Mathematics modules (same output shape as mathmod.assemble).
A module file gives ID, TITLE, KIQ, OUT, GLOSS, T (list of topic dicts), GAME and calls build().
Topic dict:
  name   topic title (used for the board pages and the quiz)
  beats  [(say, head, [lines], ops)]  two or three boards; lines are written down the middle of the board; ops (optional) are extra drawings
  prac   [(question, answer, hint, [working lines])]
  rev    ('ul', question, [items])  or  ('tb', question, [columns], [[row], ...])   (list of such tuples allowed via revs=[...])
  ex     (question, answer)
  quiz   [('m', question, right, [wrong, wrong, wrong]) | ('t', statement, True/False)]"""
import sys, os, re as _re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathmod import *

COLS = [BL, OR, GR, PK, Y, BL]

SUP = {'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'}
def _sup(t):
    out = ''; prev = False
    for ch in t:
        if ch in SUP:
            if not prev: out += '^'
            out += SUP[ch]; prev = True
        else: out += ch; prev = False
    return out

def _flat(x):
    out = []
    for o in x:
        if isinstance(o, list): out.extend(_flat(o))
        elif o: out.append(o)
    return out

def _lines(lines, has_ops):
    lines = [_sup(l) for l in lines]
    mx = max(len(l.replace(chr(92) + 'f', '')) for l in lines)
    s = 52 if mx <= 20 else 46 if mx <= 28 else 40 if mx <= 36 else 34
    y0 = 180; n = len(lines); dy = min(int(s * 1.3), int((440 - y0) / max(1, n - 1))) if n > 1 else 0
    if has_ops: return steps(lines, 90, 165, dy=44, s=36, colors=COLS)
    return steps(lines, 640, y0, dy=dy, s=s, colors=COLS, k='center')

def build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani'):
    assert len(OUT) == len(T), (ID, len(OUT), len(T))
    NT, PR, RV, EX, QZ = {}, {}, {}, {}, {}
    for i, t in enumerate(T):
        k = 't%d' % (i + 1)
        bs = []
        for j, bt in enumerate(t['beats']):
            say, hd, lines = bt[0], bt[1], bt[2]; ops = bt[3] if len(bt) > 3 else None
            short = say
            if len(say) > 240:
                sents = _re.split(r'(?<=[.?!])\s+', say); short = ''
                for x in sents:
                    if len((short + ' ' + x).strip()) <= 240: short = (short + ' ' + x).strip()
                    else: break
                if not short: short = say[:238].rsplit(' ', 1)[0] + '.'
            bb = B(short, head(hd), _lines(lines, bool(ops)), _flat(ops or []), clear=True)
            if short != say: bb['full'] = say
            bs.append(bb)
        NT[k] = [board(t['name'], bs)]
        PR[k] = solve(t['name'], [P_(q, a, h, w) for q, a, h, w in t['prac']])
        revs = t['revs'] if 'revs' in t else [t['rev']]
        sec = []
        for r in revs:
            kiq = r[-1] if isinstance(r[-1], bool) else False
            if r[0] == 'ul': sec.append(Q(r[1], UL(*r[2]), kiq=kiq))
            elif r[0] == 'ol': sec.append(Q(r[1], OL(*r[2]), kiq=kiq))
            else: sec.append(Q(r[1], TB(r[2], *r[3]), kiq=kiq))
        RV[k] = sec
        EX[k] = [t['ex']] if isinstance(t['ex'], tuple) else t['ex']
        qs = []
        for q in t['quiz']:
            if q[0] == 'm': qs.append(mcq(t['name'], q[1], q[2], q[3]))
            else: qs.append(tf(t['name'], q[1], q[2]))
        QZ[k] = qs
    try:
        import drawreg
        for ti, fs in drawreg.REG.get(ID, {}).items(): NT['t%d' % ti] = NT['t%d' % ti] + [f() for f in fs]
    except ImportError: pass
    mod = assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EX, QZ, GAME, hero)
    mod['id'] = 'g8-math-' + ID
    return mod
