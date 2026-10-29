"""Step-by-step drawn worked examples, part 5 (see figboard.py): number work that is really a picture - integers on a number line, squares and square roots as grids of squares,
cubes as layers, fractions as bars, sharing in a ratio, equations on a balance, inequalities on a number line, and scale drawings.  Readers return a board or None."""
import re, math, sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
import instruments as I
from figboard3 import norm, _n, frac
M_ = '−'

# ------------------------------------------------------------------ integers on a number line
def jumps_board(a, ops):
    """start at a, then apply [(sign, b)] as hops on a number line"""
    pts = [a]
    for s, b in ops: pts.append(pts[-1] + s * b)
    lo, hi = int(min(pts + [0])) - 2, int(max(pts + [0])) + 2; n = hi - lo; X0, w = 140, 1000; P = lambda x: X0 + w * (x - lo) / float(n)
    base = [seg((X0, 330), (X0 + w, 330)), [LN((P(x), 320), (P(x), 340), WH, width=3) for x in range(lo, hi + 1)], [W(str(x).replace('-', M_), P(x), 372, s=24, c=GY if x else Y, k='center') for x in range(lo, hi + 1)]]
    st = [('Step 1. Draw a number line from %d to %d with equal spaces. Positive numbers are to the right of 0, negative numbers to the left.' % (lo, hi), base),
          ('Step 2. Start at %d: put a dot there.' % a, [dot((P(a), 330), PK, 10), lab(str(a).replace('-', M_), (P(a), 330), 0, -70, PK, 32)])]
    cols = [GR, OR, BL, PK]
    for i, (s, b) in enumerate(ops):
        x0, x1 = pts[i], pts[i + 1]
        word = ('move %d to the right (add %d)' % (b, b)) if s > 0 else ('move %d to the left (subtract %d)' % (b, b))
        st.append(('Step %d. %s. Draw a curved arrow of %d spaces from %d to %d.' % (i + 3, word.capitalize(), b, x0, x1), [{'o': 'ar', 'a': [P(x0), 300], 'b': [P(x1), 300], 'ctrl': [(P(x0) + P(x1)) / 2, 230], 'c': cols[i % 4], 'width': 5}, W(('+' if s > 0 else M_) + str(b), (P(x0) + P(x1)) / 2, 236, s=28, c=cols[i % 4], k='center'), dot((P(x1), 330), cols[i % 4], 9)]))
    st.append(('The arrow ends at %d, so the answer is %d.' % (pts[-1], pts[-1]), [W('answer = %s' % str(pts[-1]).replace('-', M_), 640, 470, s=40, c=PK, k='center')]))
    return autofit(seq('Integers on a number line', st))
def read_integers(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '1-1'), (9, '1-1')): return None
    tt = norm(q).replace('(', ' ( ').replace(')', ' ) ')
    m = re.search(r'(?:[Ww]ork out|[Ff]ind|[Cc]alculate)\s+((?:-?\s*\d+\s*(?:[+-]|\s)\s*)*-?\s*\(?\s*-?\d+\s*\)?(?:\s*[+-]\s*\(?\s*-?\s*\d+\s*\)?)*)', tt)
    expr = None
    if m:
        e = m.group(1); e = re.sub(r'\s+', '', e)
        if re.fullmatch(r'[-+()\d]+', e) and re.search(r'[+-]\(?-?\d', e[1:] or 'x') or re.fullmatch(r'-?\d+[+-]\(-?\d+\)', e): expr = e
    if not expr: return None
    toks = re.findall(r'[+-]?\(?-?\d+\)?', expr)
    vals = []
    sign = 1
    for tk in re.finditer(r'([+-]?)(\()?(-?)(\d+)\)?', expr):
        s0, par, neg, d = tk.groups(); v = int(d) * (-1 if neg else 1)
        if not vals and not par: vals.append(('start', (-1 if s0 == '-' else 1) * int(d) * (-1 if neg else 1))); continue
        op = -1 if s0 == '-' else 1; vals.append(('op', (op, v)))
    if not vals or vals[0][0] != 'start': return None
    a = vals[0][1]; ops = []
    for k, (typ, (op, v)) in [(i, x) for i, x in enumerate(vals) if x[0] == 'op']:
        s = op * (1 if v >= 0 else -1); ops.append((s, abs(v)))
    if not ops or len(ops) > 3 or abs(a) > 12 or any(b > 12 for s, b in ops): return None
    return jumps_board(a, ops)

# ------------------------------------------------------------------ squares, square roots and cubes
def squares_board(n, ask='square'):
    n = int(n); u = min(40, 330 // max(n, 1)); X0, Y0 = 440 - n * u // 2, 120
    grid = [[LN((X0, Y0 + i * u), (X0 + n * u, Y0 + i * u), WH, width=1) for i in range(n + 1)], [LN((X0 + i * u, Y0), (X0 + i * u, Y0 + n * u), WH, width=1) for i in range(n + 1)]]
    st = [('Step 1. A square has equal sides. Draw a square %d units by %d units with a ruler and set square.' % (n, n), [seg((X0, Y0), (X0 + n * u, Y0)), seg((X0 + n * u, Y0), (X0 + n * u, Y0 + n * u)), seg((X0 + n * u, Y0 + n * u), (X0, Y0 + n * u)), seg((X0, Y0 + n * u), (X0, Y0)), W(str(n), X0 + n * u / 2, Y0 - 14, s=30, c=Y, k='center'), W(str(n), X0 - 24, Y0 + n * u / 2 + 8, s=30, c=Y, k='center')]),
          ('Step 2. Divide it into unit squares: %d rows of %d squares.' % (n, n), [grid]),
          ('Step 3. Count the unit squares: %d × %d = %d. So the square of %d is %d, and the square root of %d is %d.' % (n, n, n * n, n, n * n, n * n, n), [W('%d² = %d' % (n, n * n), 1000, 250, s=44, c=PK, k='center'), W('√%d = %d' % (n * n, n), 1000, 330, s=44, c=GR, k='center')])]
    return autofit(seq('A square number as a square of squares', st))
def cube_board(n):
    n = int(n); u = min(36, 200 // n); d = 0.5 * u; X0, Y0 = 380, 230
    def layer(k, col):
        o = []
        for i in range(n):
            for j in range(n):
                x = X0 + i * u + k * d * 0.0; y = Y0 + j * u - k * (u * 0.55) - 0
                o.append(BX(X0 + i * u + k * 8, Y0 + j * u - k * 10, u, u, col))
        return o
    st = [('Step 1. A cube has all edges equal: here %d units. Draw one layer: %d × %d = %d unit cubes.' % (n, n, n, n * n), [layer(0, BL)]),
          ('Step 2. Stack %d layers like this on top of each other (drawn slightly shifted so you can see them).' % n, [layer(k, [BL, GR, OR, PK][k % 4]) for k in range(1, min(n, 4))]),
          ('Step 3. Count the unit cubes: %d × %d × %d = %d. So %d³ = %d, and the cube root of %d is %d.' % (n, n, n, n ** 3, n, n ** 3, n ** 3, n), [W('%d³ = %d' % (n, n ** 3), 1000, 250, s=44, c=PK, k='center'), W('∛%d = %d' % (n ** 3, n), 1000, 330, s=44, c=GR, k='center')])]
    return autofit(seq('A cube number as a stack of layers', st))
def read_powers(grade, mid, t, q, steps, ans):
    tt = norm(q)
    if (grade, mid) == (8, '1-4'):
        m = re.search(r'square of (\d+)', tt) or re.search(r'[Ff]ind (\d+)\^2', tt) or re.search(r'[Ff]ind √(\d+)', q) or re.search(r'square has side (\d+) m', tt)
        if m:
            v = int(m.group(1))
            if '√' in q: r = int(round(math.sqrt(v))); return squares_board(r) if r * r == v and r <= 13 else None
            if v <= 13: return squares_board(v)
        m = re.search(r'area (?:of )?(?:a )?(?:square [a-z]+ )?(?:has area )?(\d+) m', tt)
        if m and re.search(r'square', tt) and int(m.group(1)) in [x * x for x in range(2, 14)]: return squares_board(int(round(math.sqrt(int(m.group(1))))))
    if (grade, mid) == (9, '1-2') and t in (1, 5):
        m = re.search(r'[Ff]ind the cube of (\d+)', tt) or re.search(r'cubic box of side (\d+)', tt) or re.search(r'volume (\d+) cm', tt)
        if m:
            v = int(m.group(1))
            if 'volume' in tt and v in [x ** 3 for x in range(2, 10)]: return cube_board(round(v ** (1 / 3.0)))
            if 'volume' not in tt and 2 <= v <= 9: return cube_board(v)
    return None

# ------------------------------------------------------------------ ratio, equations on a balance, fractions
def ratio_board(total, parts, unit, nm):
    s = sum(parts); X0, w = 180, 880; k = w / float(s); cols = [BL, OR, GR, PK]
    st = [('Step 1. Add the parts of the ratio: %s = %d equal parts in all.' % (' + '.join(map(str, parts)), s), [[BX(X0 + sum(parts[:i]) * k, 230, parts[i] * k, 70, cols[i % 4]) for i in range(len(parts))], [W(str(p_), X0 + (sum(parts[:i]) + p_ / 2.0) * k, 275, s=34, c=WH, k='center') for i, p_ in enumerate(parts)], W('%d equal parts' % s, 640, 200, s=32, c=Y, k='center')]),
          ('Step 2. One part = total ÷ %d = %s ÷ %d = %s %s.' % (s, _n(total), s, _n(total / float(s)), unit), [W('1 part = %s %s' % (_n(total / float(s)), unit), 640, 380, s=36, c=GR, k='center')]),
          ('Step 3. Multiply each share by the value of one part: %s.' % ', '.join('%d × %s = %s' % (p_, _n(total / float(s)), _n(p_ * total / float(s))) for p_ in parts), [[W('%s %s' % (_n(p_ * total / float(s)), unit), X0 + (sum(parts[:i]) + p_ / 2.0) * k, 340 + 0 * i, s=28, c=cols[i % 4], k='center') for i, p_ in enumerate(parts)], W('check: ' + ' + '.join(_n(p_ * total / float(s)) for p_ in parts) + ' = ' + _n(total), 640, 450, s=30, c=PK, k='center')])]
    return autofit(seq('Sharing in a ratio', st))
def read_ratio(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-5'): return None
    tt = norm(q)
    m = re.search(r'[Ss]hare (?:Ksh\s*)?(\d[\d ]*)\s*(kg|litres|Ksh|km)? (?:of [a-z]+ )?in the ratio ((?:\d+\s*:\s*)+\d+)', tt)
    if m:
        total = float(m.group(1).replace(' ', '')); parts = [int(x) for x in re.split(r'\s*:\s*', m.group(3))]; unit = m.group(2) or ('Ksh' if 'Ksh' in tt else 'units')
        return ratio_board(total, parts, unit, 'share')
    m = re.search(r'Simplify the ratio (\d+) : (\d+)', tt)
    if m:
        a, b = int(m.group(1)), int(m.group(2)); g = math.gcd(a, b); X0 = 200; k = 40
        st = [('Step 1. Draw the first quantity as a bar of %d equal blocks and the second as %d blocks.' % (a // g, b // g), [[BX(X0 + i * 70, 230, 64, 60, BL) for i in range(a // g)], [BX(X0 + i * 70, 330, 64, 60, OR) for i in range(b // g)], W(str(a), 130, 270, s=30, c=BL, k='center'), W(str(b), 130, 370, s=30, c=OR, k='center')]),
              ('Step 2. Both numbers can be divided by their highest common factor %d: %d ÷ %d = %d and %d ÷ %d = %d.' % (g, a, g, a // g, b, g, b // g), [W('%d : %d = %d : %d' % (a, b, a // g, b // g), 640, 460, s=40, c=PK, k='center')])]
        return autofit(seq('Simplifying a ratio', st)) if g > 1 else None
    return None

def read_equations(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '2-2') or t != 1: return None
    tt = norm(q)
    m = re.search(r'Solve (\d*)x ?([+-]) ?(\d+) = (\d+)\.?$', tt.strip())
    m2 = re.search(r'Solve x ?([+-]) ?(\d+) = (\d+)', tt)
    if m2 and not m:
        sgn, a, c = m2.group(1), int(m2.group(2)), int(m2.group(3)); co = 1; b = a if sgn == '+' else -a
    elif m:
        co = int(m.group(1) or 1); b = int(m.group(3)) * (1 if m.group(2) == '+' else -1); c = int(m.group(4))
    else: return None
    if c - b < 0 or (c - b) % co: return None
    x = (c - b) // co; L, R = (X := 330), 910
    def blocks(cx, n_x, n_u, col_x=BL, col_u=OR, y=330):
        ops = []; xx = cx
        for i in range(n_x): ops += [BX(xx, y, 56, 56, col_x), W('x', xx + 28, y + 40, s=30, c=WH, k='center')]; xx += 62
        for i in range(n_u): ops += [BX(xx, y, 40, 40, col_u), W('1', xx + 20, y + 30, s=24, c=WH, k='center')]; xx += 46
        return ops
    bal = [seg((250, 400), (1000, 400), WH, 5), seg((625, 400), (625, 470), WH, 5), PG([(560, 470), (690, 470), (625, 440)], WH), W('=', 625, 340, s=44, c=Y, k='center')]
    st = [('Step 1. The equation is %s. Draw a balance: %s on the left pan and %d on the right pan. Each square x stands for the unknown number; each small block is 1.' % (re.sub(r'\s+', ' ', q.replace('Solve ', '').strip('.')), '%s%s' % (('%d x-boxes' % co) if co > 1 else 'one x-box', (' and %d blocks' % b) if b > 0 else (' and take away %d' % -b)), c), [bal, blocks(280, co, max(b, 0)), [BX(700 + i * 46, 360, 40, 40, OR) for i in range(min(c, 12))], W(str(c), 790, 450, s=30, c=OR, k='center')])]
    if b != 0:
        st.append(('Step 2. Keep the balance level: %s %d from BOTH sides. The left pan now has only the x-boxes; the right pan has %d − %d = %d.' % ('take away' if b > 0 else 'add', abs(b), c, b, c - b), [W('%s %d from both sides' % ('−' if b > 0 else '+', abs(b)), 625, 270, s=30, c=PK, k='center'), W('%d x = %d' % (co, c - b) if co > 1 else 'x = %d' % (c - b), 625, 230, s=34, c=GR, k='center')]))
    if co > 1: st.append(('Step %d. Share the %d equally among the %d x-boxes: x = %d ÷ %d = %d.' % (len(st) + 1, c - b, co, c - b, co, x), [W('x = %d' % x, 625, 520 - 20, s=40, c=PK, k='center')]))
    else: st.append(('So x = %d. Check: %d %s %d = %d ✓.' % (x, x, '+' if b >= 0 else '−', abs(b), c), [W('x = %d' % x, 625, 500, s=40, c=PK, k='center')]))
    return autofit(seq('An equation on a balance', st))

def read_fractions(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-2') or t not in (2, 3, 4): return None
    tt = q.replace('\\f{', '').replace('|', '/').replace('}', '')
    fr = lambda s: Fraction(int(s.split('/')[0]), int(s.split('/')[1]))
    m = re.search(r'Work out (\d+)/(\d+) ÷ (\d+)/(\d+)\.?$', tt)
    if m:
        a, b, c, d = (int(x) for x in m.groups()); res = Fraction(a, b) / Fraction(c, d); X0, w = 190, 880
        st = [('Step 1. Draw a bar for %d/%d: split it into %d equal parts and shade %d.' % (a, b, b, a), [[BX(X0 + i * w / b, 220, w / b, 60, BL if i < a else WH) for i in range(b)], W('%d/%d' % (a, b), X0 - 70, 258, s=30, c=BL, k='center')]),
              ('Step 2. To divide by %d/%d, MULTIPLY by its reciprocal %d/%d: %d/%d × %d/%d = %s.' % (c, d, d, c, a, b, d, c, '%d/%d' % (res.numerator, res.denominator) if res.denominator != 1 else str(res.numerator)), [W('÷ %d/%d  becomes  × %d/%d' % (c, d, d, c), 640, 360, s=34, c=PK, k='center'), W('= %s' % ('%d/%d' % (res.numerator, res.denominator) if res.denominator != 1 else str(res.numerator)), 640, 430, s=40, c=GR, k='center')])]
        return autofit(seq('Dividing fractions', st))
    m = re.search(r'(\d+)/(\d+) of it|sells (\d+)/(\d+)', tt)
    return None

# ------------------------------------------------------------------ inequalities on a number line
def ineq_board(txt):
    t = txt.replace(M_, '-').replace('≤', '<=').replace('≥', '>=')
    m2 = re.search(r'(-?\d+(?:\.\d+)?)\s*(<=|<)\s*x\s*(<=|<)\s*(-?\d+(?:\.\d+)?)', t)
    m1 = re.search(r'x\s*(<=|>=|<|>)\s*(-?\d+(?:\.\d+)?)', t)
    if m2: a, o1, o2, b = float(m2.group(1)), m2.group(2), m2.group(3), float(m2.group(4)); lo, hi = a, b; spec = ('range', a, o1 == '<=', b, o2 == '<=')
    elif m1: o, v = m1.group(1), float(m1.group(2)); lo, hi = v, v; spec = ('one', o, v)
    else: return None
    L, Hh = int(math.floor(min(lo, hi))) - 3, int(math.ceil(max(lo, hi))) + 3; n = Hh - L; X0, w = 140, 1000; P = lambda x: X0 + w * (x - L) / float(n)
    base = [seg((X0, 320), (X0 + w, 320)), [LN((P(x), 310), (P(x), 330), WH, width=3) for x in range(L, Hh + 1)], [W(str(x).replace('-', M_), P(x), 366, s=24, c=GY if x else Y, k='center') for x in range(L, Hh + 1)]]
    st = [('Step 1. Draw a number line with equal spaces and number it.', base)]
    if spec[0] == 'one':
        _, o, v = spec; closed = '=' in o; right = '>' in o
        st.append(('Step 2. The boundary is %s. Draw %s: %s.' % (_n(v), 'a CLOSED (filled) circle because the value itself is included' if closed else 'an OPEN circle because the value itself is NOT included', 'x %s %s' % (o.replace('<=', '≤').replace('>=', '≥'), _n(v))), [CI(P(v), 320, 11, YL := 'yellow', 'yellow') if closed else CI(P(v), 320, 11, 'yellow'), W('x %s %s' % (o.replace('<=', '≤').replace('>=', '≥'), _n(v)), 640, 240, s=34, c=Y, k='center')]))
        st.append(('Step 3. x is %s %s, so draw a thick arrow from the circle to the %s.' % ('greater than' if right else 'less than', _n(v), 'right' if right else 'left'), [AR((P(v) + (14 if right else -14), 320), (X0 + w + (0 if right else -w), 320) if right else (X0, 320), GR, width=8)]))
    else:
        _, a, ca, b, cb = spec
        st.append(('Step 2. Mark both boundaries: %s at %s (%s circle) and %s (%s circle).' % ('the lower end', _n(a), 'closed' if ca else 'open', _n(b), 'closed' if cb else 'open'), [CI(P(a), 320, 11, 'yellow', 'yellow') if ca else CI(P(a), 320, 11, 'yellow'), CI(P(b), 320, 11, 'yellow', 'yellow') if cb else CI(P(b), 320, 11, 'yellow')]))
        st.append(('Step 3. x lies BETWEEN the two circles: draw a thick line joining them.', [seg((P(a) + 12, 320), (P(b) - 12, 320), GR, 8), W('%s %s x %s %s' % (_n(a), '≤' if ca else '<', '≤' if cb else '<', _n(b)), 640, 240, s=34, c=Y, k='center')]))
    return autofit(seq('An inequality on a number line', st))
def read_inequalities(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '2-3'): return None
    for txt in (ans, ' '.join(s if isinstance(s, str) else s[0] for s in steps)[-120:], q):
        try: bd = ineq_board(txt or '')
        except Exception: bd = None
        if bd: return bd
    return None

# ------------------------------------------------------------------ scale drawing (Grade 8): the example drawn with a ruler on a scale
def read_scale8(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '4-3'): return None
    import carddia
    sp = carddia._scale_spec(q)
    if not sp: return None
    cm, per, un = sp['cm'], sp['per'], sp['unit']; real = sp.get('real') or cm * per
    cmv = min(cm, 12.0); u = 70; X0 = 200
    st = [('Step 1. The scale is 1 cm : %s %s. That means 1 cm on the drawing stands for %s %s on the ground. Mark 0 and 1 cm on a ruler.' % (_n(per), un, _n(per), un), [seg((X0, 260), (X0 + 12 * u, 260), WH), [LN((X0 + i * u, 248), (X0 + i * u, 272), WH, width=3) for i in range(13)], [W(str(i), X0 + i * u, 306, s=22, c=GY, k='center') for i in range(13)], W('1 cm = %s %s' % (_n(per), un), X0 + u / 2, 220, s=26, c=Y, k='center')], I.ruler((X0, 330), (X0 + 12 * u, 330), 12, u, 1, 40)),
          ('Step 2. Draw the line on the plan: %s cm long (%s). Use the ruler from 0.' % (_n(cm), 'drawn from the ground length %s %s ÷ %s = %s cm' % (_n(real), un, _n(per), _n(cm)) if sp.get('real') else 'given'), [seg((X0, 420), (X0 + cmv * u, 420), OR, 6), dot((X0, 420), OR, 8), dot((X0 + cmv * u, 420), OR, 8), W('%s cm' % _n(cm), X0 + cmv * u / 2, 394, s=30, c=OR, k='center')], I.ruler((X0, 420), (X0 + cmv * u, 420), int(math.ceil(cmv)), u, 1, 36)),
          ('Step 3. Each centimetre stands for %s %s, so %s cm × %s = %s %s on the ground.' % (_n(per), un, _n(cm), _n(per), _n(real), un), [W('%s cm × %s = %s %s' % (_n(cm), _n(per), _n(real), un), 640, 490, s=36, c=PK, k='center')])]
    return autofit(seq('Reading and drawing to a scale', st))

READERS = [read_integers, read_powers, read_ratio, read_equations, read_fractions, read_inequalities, read_scale8]

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.'); sys.path.insert(0, os.path.join(HERE, 'maths8')); import worked9, worked8
    tot = {}
    for g, W_ in ((9, worked9.WORKED), (8, worked8.WORKED)):
        for (mid, t), exs in sorted(W_.items()):
            for k, (q, st, a) in enumerate(exs):
                bd = None
                for r in READERS:
                    try: bd = r(g, mid, t, q, st, a)
                    except Exception as e: print('EXC', g, mid, t, k, repr(e)[:100]); bd = None
                    if bd: break
                n = tot.setdefault((g, mid), [0, 0]); n[1] += 1
                if bd: n[0] += 1; render(bd, os.path.join(out, 'g5_%d_%s_%d_%d' % (g, mid.replace('-', ''), t, k)))
    for key, (a, b) in sorted(tot.items()):
        if a: print(key, a, '/', b)
