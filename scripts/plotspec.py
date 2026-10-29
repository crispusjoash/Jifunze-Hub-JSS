"""Reads a worked example about a Cartesian plane (points to plot, straight lines or curves to draw) and says WHAT to draw, so that the video board, the notes card and the
revision notes all show the same real graph with the example's own points and lines.
    parse(q, steps, ans, loose)  -> spec or None
        spec = {'xr': (lo, hi), 'yr': (lo, hi), 'xs': step, 'ys': step, 'pts': [(x, y, label)], 'lines': [(m, k, label)], 'curves': [(a, label)], 'join': bool, 'xl': 'x', 'yl': 'y'}
        a line is y = m x + k  (m None: the vertical line x = k); a curve is y = a x^2.  loose=True (modules about graphs): every example that has an equation or points is drawn.
    board_ops(spec, px, py, w, h)  -> (setup ops, reveal) ; reveal(step_text) gives the ink for the points / lines that step talks about, reveal(None) everything left.
Used by carddia.py (card + revision picture) and mathspec.py (video board)."""
import re, math
M = '−'
NUM = r'-?\d+(?:\.\d+)?'
PAIR = re.compile(r'(?:\b([A-Z])\s*)?\(\s*(%s)\s*,\s*(%s)\s*\)' % (NUM, NUM))
def norm(t): return (t or '').replace(M, '-').replace('½', '0.5').replace('¼', '0.25').replace('¾', '0.75').replace('²', '^2').replace('×', '*').replace('÷', '/').replace(' ', ' ').replace(' ', '').replace(',000', '000')
def fmt(v): return ('%g' % v).replace('-', M)
def plain(t): return re.sub(r'<[^>]+>', '', re.sub(r'<sup>([^<]*)</sup>', r'^\1', t or ''))

def _side(s, xv, yv):
    """'3x+2y-5' -> (coef of x, coef of y, constant)"""
    s = s.replace(' ', ''); cx = cy = c = 0.0
    for m in re.finditer(r'([+-]?)(\d*\.?\d*)\*?([a-zA-Z]?)(?![\w.^])', s):
        sg, num, var = m.groups()
        if (not num and not var) or num in ('.',): continue
        v = (-1 if sg == '-' else 1) * (float(num) if num else 1.0)
        if not var: c += v
        elif var == yv: cy += v
        elif var == xv: cx += v
        else: return None
    return cx, cy, c
TERM = r'(?:[+-]?\s*[\d.]*\s*\*?\s*(?<![a-zA-Z])[a-zA-Z](?![a-zA-Z])\s*|\s*[+-]?\s*[\d.]+\s*)+'
def equations(text):
    """straight lines in the text: y = mx + c, ax + by = c, 2y = 6x + 4 ... -> [(m, k)] ; y = a x^2 -> [('curve', a)]"""
    t = norm(plain(text)); out = []
    t = re.sub(r'(?:for|when|if|at|with|take)\s+[xy]\s*=\s*-?[\d.]+(?![\w(.]\w*)(?:\s*(?:,|and|or)\s*-?[\d.]+(?![\w(]))*', ' ', t)      # a value of x is not a line
    t = re.sub(r'(?<![\w.])[xy]\s*=\s*-?[\d.]+\s*(?=[:;,])', ' ', t)
    for m in re.finditer(r'(?<![\w.])([a-zA-Z])\s*=\s*(-?\d*\.?\d*)\s*\*?\s*([a-zA-Z])\s*\^2(?![\w^])', t):
        v, a, w = m.groups()
        if v in 'ydCTV': out.append(('curve', (-1.0 if a == '-' else 1.0 if a == '' else float(a))))
    for m in re.finditer('(' + TERM + ')=(' + TERM + r')(?![\w^(*/])', t):
        lhs, rhs = m.group(1), m.group(2)
        if '^' in lhs + rhs: continue
        letters = sorted(set(re.findall(r'[a-zA-Z]', lhs + rhs)))
        if len(letters) not in (1, 2): continue
        if len(letters) == 2:
            single = re.fullmatch(r'\s*([a-zA-Z])\s*', lhs); yv = 'y' if 'y' in letters else (single.group(1) if single else letters[1]); xv = [l for l in letters if l != yv][0]
        else: xv, yv = letters[0], None
        if len(letters) == 1 and letters[0] not in 'xy': continue
        L, R = _side(lhs, xv, yv), _side(rhs, xv, yv)
        if not L or not R: continue
        ax, ay, c = L[0] - R[0], L[1] - R[1], L[2] - R[2]
        if len(letters) == 2:
            if abs(ay) < 1e-9: continue
            out.append((round(-ax / ay, 6), round(-c / ay, 6)))
        elif xv == 'x' and abs(ax) > 1e-9 and re.fullmatch(r'\s*x\s*', lhs): out.append((None, round(-c / ax, 6)))
        elif xv == 'y' and re.fullmatch(r'\s*y\s*', lhs): out.append((0.0, round(-(L[2] - R[2]) if False else R[2] - L[2], 6)))
    seen = []; [seen.append(l) for l in out if l not in seen]
    return seen
def line_label(m, k):
    if m is None: return 'x = %s' % fmt(k)
    if m == 0: return 'y = %s' % fmt(k)
    body = 'x' if m == 1 else (M + 'x' if m == -1 else fmt(round(m, 3)) + 'x')
    return 'y = ' + body + ('' if k == 0 else (' + ' if k > 0 else ' ' + M + ' ') + fmt(round(abs(k), 3)))
def nice(span, n=10):
    raw = span / float(n)
    for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000):
        if s >= raw: return s
    return 10000

def parse(q, steps=(), ans='', loose=False):
    qt = ' '.join(q) if isinstance(q, (list, tuple)) else q
    low = norm(plain(qt)).lower()
    if not loose and not re.search(r'plot|graph|draw|sketch|join|line|coordinate|cartesian|point|gradient|axes|mark|quadrant|reflect|translat|midpoint|distance', low): return None
    st = [plain(s) if isinstance(s, str) else plain(s[0]) for s in steps]
    alltext = ' '.join([plain(qt)] + st + [plain(ans)])
    pts = []
    for m in PAIR.finditer(norm(alltext)):
        lab, x, y = m.group(1), float(m.group(2)), float(m.group(3))
        if abs(x) > 1e7 or abs(y) > 1e7: continue
        if (x, y) not in [(p[0], p[1]) for p in pts]: pts.append([x, y, lab or ''])
        elif lab:
            for p in pts:
                if (p[0], p[1]) == (x, y) and not p[2]: p[2] = lab
    eq = [e for e in equations(qt) if e[0] != 'curve'] ; cv = [e for e in equations(qt) if e[0] == 'curve']
    if not eq and not cv: eq = [e for e in equations(ans) if e[0] != 'curve']; cv = [e for e in equations(ans) if e[0] == 'curve']
    if not eq and not cv and loose:                                  # the answer is found in the working: the last equation written there
        found = [e for s in st for e in equations(s)]
        found = [e for e in found if e[0] != None]
        eq = [e for e in found[-1:] if e[0] != 'curve']; cv = [e for e in found[-1:] if e[0] == 'curve']
    eq = eq[:3]
    lines = [(m_, k_, line_label(m_, k_)) for m_, k_ in eq]; curves = [(a_, 'y = %sx²' % ('' if a_ == 1 else fmt(a_))) for _, a_ in cv[:1]]
    if not lines and not curves and len(pts) == 2 and re.search(r'line through|line joining|gradient|equation of the line|join|parallel|perpendicular|midpoint', low):
        (x1, y1, _), (x2, y2, _) = pts[0], pts[1]
        if x1 == x2: lines.append((None, x1, 'x = %s' % fmt(x1)))
        else: m_ = (y2 - y1) / (x2 - x1); lines.append((m_, y1 - m_ * x1, line_label(round(m_, 4), round(y1 - m_ * x1, 4)) if abs(m_ * 100 - round(m_ * 100)) < 1e-6 else ''))
    if (lines or curves) and not pts:                             # no point given: a short table of values of the first line
        if curves: a_ = curves[0][0]; pts = [[float(x), a_ * x * x, ''] for x in (-3, -2, -1, 0, 1, 2, 3)]
        else:
            m_, k_, _ = lines[0]
            if m_ is not None:
                cand = [-2, -1, 0, 1, 2, 3, 4, 5] if abs(k_) < 30 and abs(m_) < 20 else [0, 1, 2, 3, 4, 5]
                for x in cand:
                    y = m_ * x + k_
                    if abs(y - round(y)) < 1e-9 and len(pts) < 4: pts.append([float(x), float(round(y)), ''])
    if not pts and not lines and not curves and loose:
        t2 = norm(plain(qt)).replace(chr(160), ' ')
        mg = re.search(r'gradient (\d+(?:\.\d+)?)', t2)
        if mg and re.search(r'perpendicular', t2, re.I):
            g_ = float(mg.group(1)); lines = [(g_, 0.0, line_label(g_, 0.0)), (round(-1.0 / g_, 4), 0.0, line_label(round(-1.0 / g_, 4), 0.0))]
        mr = re.search(r'(?:rises?|reaches|climbs)\s+(\d+(?:\.\d+)?)\s*m\b.*?(\d+(?:\.\d+)?)\s*(km|m)\b', t2)
        if mr and not lines:
            rise, run = float(mr.group(1)), float(mr.group(2)) * (1000 if mr.group(3) == 'km' else 1)
            if run > 0: lines = [(rise / run, 0.0, '')]; pts = [[0.0, 0.0, ''], [run, rise, '']]
        mp = re.search(r'Ksh\s*(\d+(?:\.\d+)?)\s*plus\s*Ksh\s*(\d+(?:\.\d+)?)\s*per', t2)
        if mp and not lines: k_, m_ = float(mp.group(1)), float(mp.group(2)); lines = [(m_, k_, line_label(m_, k_))]
        mf = re.search(r'at\s+(\d+(?:\.\d+)?)\s*litres per minute starting from empty', t2)
        if mf and not lines: m_ = float(mf.group(1)); lines = [(m_, 0.0, line_label(m_, 0.0))]
        if lines and not pts and lines[0][0] is not None:
            m_, k_, _ = lines[0]
            for x in ((0, 1, 2, 3) if abs(m_) < 50 else (0, 1, 2)):
                y = m_ * x + k_
                if abs(y - round(y, 1)) < 1e-9 and len(pts) < 4: pts.append([float(x), round(y, 4), ''])
    if not pts and not lines and not curves: return None
    if len(pts) > 12: pts = pts[:12]
    join = bool(len(pts) >= 3 and not lines and not curves and re.search(r'join|shape|triangle|rectangle|square|quadrilateral|polygon|parallelogram|kite|trapezium|garden|plot', norm(alltext).lower()) and len(pts) <= 6)
    xs = [p[0] for p in pts] + [0]; ys = [p[1] for p in pts] + [0]
    for m_, k_, _ in lines:
        if m_ is None: xs.append(k_)
        else:
            for x in ((-3, 3) if not pts else (min(xs), max(xs))): ys.append(m_ * x + k_)
            if m_ != 0 and abs(-k_ / m_) < 3 * max(1, max(abs(v) for v in xs)): xs.append(-k_ / m_)
    for a_, _ in curves:
        xs += [-3, 3]; ys += [0, a_ * 9]
    if lines or curves: xs = xs + [-2, 3] if not pts else xs
    sx = nice(max(xs) - min(xs), 10); sy = nice(max(ys) - min(ys), 10)
    lo_x = math.floor(min(xs) / sx) * sx - (sx if min(xs) < 0 or True else 0); hi_x = math.ceil(max(xs) / sx) * sx + sx
    lo_y = math.floor(min(ys) / sy) * sy - sy; hi_y = math.ceil(max(ys) / sy) * sy + sy
    if min(xs) >= 0 and min(x for x in xs) == 0 and not any(p[0] < 0 for p in pts) and not any(m_ is None and k_ < 0 for m_, k_, _ in lines) and not lines and not curves: lo_x = -sx
    return {'xr': (lo_x, hi_x), 'yr': (lo_y, hi_y), 'xs': sx, 'ys': sy, 'pts': [tuple(p) for p in pts], 'lines': lines, 'curves': curves, 'join': join}

def clip_line(spec, m, k):
    """end points (x, y) of the line y = m x + k inside the drawing area"""
    (x0, x1), (y0, y1) = spec['xr'], spec['yr']
    if m is None: return (k, y0), (k, y1)
    if m == 0: return (x0, k), (x1, k)
    pts = []
    for x in (x0, x1):
        y = m * x + k
        if y0 - 1e-9 <= y <= y1 + 1e-9: pts.append((x, y))
    for y in (y0, y1):
        x = (y - k) / m
        if x0 - 1e-9 <= x <= x1 + 1e-9: pts.append((x, y))
    pts = sorted(set((round(a, 9), round(b, 9)) for a, b in pts))
    return (pts[0], pts[-1]) if len(pts) >= 2 else ((x0, m * x0 + k), (x1, m * x1 + k))
def curve_pts(spec, a, n=40):
    (x0, x1), (y0, y1) = spec['xr'], spec['yr']; out = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; y = a * x * x
        if y0 <= y <= y1: out.append((x, y))
    return out
def point_name(x, y, lab, many):
    if lab: return '%s(%s, %s)' % (lab, fmt(x), fmt(y))
    return '(%s, %s)' % (fmt(x), fmt(y))

# ------------------------------------------------------------------ the video board
def board_ops(spec, px, py, w, h):
    from mathboard import AX, DT, W, LN, PG, Y, PK, GR, BL, OR, WH, GY
    (x0, x1), (y0, y1) = spec['xr'], spec['yr']; sx, sy = spec['xs'], spec['ys']
    P = lambda x, y: [px + (x - x0) / (x1 - x0) * w, py + h - (y - y0) / (y1 - y0) * h]
    ax = AX(px, py, w, h, x0, x1, y0, y1, step=max(sx, sy), grid=False); ax['nolab'] = True; ax['nogrid'] = True
    setup = [ax]
    ox, oy = P(0, 0)
    gridops = []
    v = math.ceil(x0 / sx) * sx
    while v <= x1 + 1e-9:
        if abs(v) > 1e-9:
            gridops += [LN(P(v, y0), P(v, y1), GY, width=1), W(fmt(v), P(v, 0)[0], min(py + h - 4, max(py + 18, oy + 22)), s=16, c=GY, k='center')]
        v += sx
    v = math.ceil(y0 / sy) * sy
    while v <= y1 + 1e-9:
        if abs(v) > 1e-9:
            gridops += [LN(P(x0, v), P(x1, v), GY, width=1), W(fmt(v), max(px + 16, min(px + w - 12, ox - 6)) - 2, P(0, v)[1] + 6, s=16, c=GY, k='right')]
        v += sy
    setup = gridops + setup
    shown_p, shown_l, shown_c = set(), set(), set(); cols = [BL, OR, GR, PK]; done = {'join': False}
    def point_ops(i):
        x, y, lab = spec['pts'][i]; pp = P(x, y); right = pp[0] < px + w * 0.62
        o = [DT(pp[0], pp[1], Y, 7)]
        if len(spec['pts']) <= 7: o.append(W(point_name(x, y, lab, 0), pp[0] + (12 if right else -12), pp[1] - 12, s=17, c=Y, k=None if right else 'right'))
        return o
    def line_ops(j):
        m, k, lab = spec['lines'][j]; a, b = clip_line(spec, m, k); a, b = P(*a), P(*b)
        o = [LN(a, b, cols[j % 4], width=5)]
        if lab: o.append(W(lab, min(max(b[0], a[0]) , px + w - 8) - 4, (b[1] if b[0] >= a[0] else a[1]) + (22 if (b[1] if b[0] >= a[0] else a[1]) < py + 40 else -10), s=18, c=cols[j % 4], k='right'))
        return o
    def curve_ops(j):
        a_, lab = spec['curves'][j]; pts = [P(x, y) for x, y in curve_pts(spec, a_)]
        o = [LN(pts[i], pts[i + 1], OR, width=5) for i in range(len(pts) - 1)] if len(pts) > 1 else []
        return o
    def reveal(text):
        out = []
        if text is None:
            for i in range(len(spec['pts'])):
                if i not in shown_p: shown_p.add(i); out += point_ops(i)
            for j in range(len(spec['lines'])):
                if j not in shown_l: shown_l.add(j); out += line_ops(j)
            for j in range(len(spec['curves'])):
                if j not in shown_c: shown_c.add(j); out += curve_ops(j)
            if spec['join'] and not done['join']: done['join'] = True; out.append(PG([P(p[0], p[1]) for p in spec['pts']], GR))
            return out
        t = norm(plain(text)); tl = t.lower(); ts = t.replace(' ', '')
        for i, (x, y, lab) in enumerate(spec['pts']):
            if i in shown_p: continue
            pat = r'\(\s*%s\s*,\s*%s\s*\)' % (re.escape('%g' % x), re.escape('%g' % y))
            if re.search(pat, t) or (lab and re.search(r'(?<![A-Za-z])%s(?![A-Za-z(])' % lab, plain(text))): shown_p.add(i); out += point_ops(i)
        if not out and re.search(r'\b(plot|mark|points?)\b', tl) and not re.search(r'\(\s*-?[\d.]+\s*,', t):      # 'Plot the three points': all of them appear
            for i in range(len(spec['pts'])):
                if i not in shown_p: shown_p.add(i); out += point_ops(i)
        join_words = re.search(r'join|draw (the |a )?(straight )?(line|graph)|ruler|extend|straight line|draw the (horizontal|vertical)|draw the curve|smooth', tl)
        for j, (m, k, lab) in enumerate(spec['lines']):
            if j in shown_l: continue
            lt = norm(lab).replace(' ', '')
            if (lt and lt in ts) or (join_words and (not lt or len(spec['lines']) == 1 or lt in ts)): shown_l.add(j); out += line_ops(j)
        if join_words:
            for j in range(len(spec['curves'])):
                if j not in shown_c: shown_c.add(j); out += curve_ops(j)
        if spec['join'] and not done['join'] and re.search(r'join|shape|triangle|rectangle|square', tl) and len(shown_p) == len(spec['pts']): done['join'] = True; out.append(PG([P(p[0], p[1]) for p in spec['pts']], GR))
        return out
    return setup, reveal
