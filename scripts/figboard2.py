"""More drawn worked examples (see figboard.py): right-angled triangles (trigonometry), similar shapes and enlargements.
Each reader returns a board (mathdraw.seq) or None.  They are added to figboard.READERS."""
import re, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathdraw import *
import instruments as I
M_ = '−'
NUM = r'(\d+(?:\.\d+)?)'
def _n(x): return ('%g' % round(x, 2))
def _f(x): return float(x)

# ------------------------------------------------------------------ right-angled triangles
def right_triangle(opp=None, adj=None, hyp=None, theta=None, unit='cm', title='Right-angled triangle', ask=None, words=('opposite', 'adjacent', 'hypotenuse'), ground='the ground'):
    """draws the triangle with the right angle at the bottom right and the angle theta at the bottom left.  opp/adj/hyp: lengths (None = unknown); theta in degrees (None = unknown)"""
    o, a, h = opp, adj, hyp; th = theta
    if th is None:
        if o and a: th = math.degrees(math.atan2(o, a))
        elif o and h and o < h: th = math.degrees(math.asin(o / h))
        elif a and h and a < h: th = math.degrees(math.acos(a / h))
    if th is None: th = 37.0
    t = math.radians(th)
    if a is None and o is not None: a = o / math.tan(t)
    if o is None and a is not None: o = a * math.tan(t)
    if (o is None or a is None) and h is not None: o = h * math.sin(t); a = h * math.cos(t)
    if o is None or a is None: o, a = 3.0, 4.0
    k = min(360.0 / max(a, 0.001), 270.0 / max(o, 0.001)); X0 = 300; Y0 = 440
    A = (X0, Y0); Cc = (X0 + a * k, Y0); Bb = (Cc[0], Y0 - o * k)
    def side(v, unk): return ('%s %s' % (_n(v), unit)) if (v is not None and not unk) else '?'
    uo, ua, uh = opp is None, adj is None, hyp is None
    steps = [
        ('Step 1. Draw the base with a ruler and mark its ends A and C. Draw a vertical line up from C using a set square so that the angle at C is a right angle, 90 degrees.', [seg(A, Cc), named('A', A, -4, 40), named('C', Cc, 14, 40), RIGHT(Cc[0], Cc[1], 26, Y, -1, -1), seg(Cc, Bb, GR, 4)], I.setsquare(Cc, 180, 130)),
        ('Step 2. Join A to B to complete the triangle. The longest side, opposite the right angle, is the hypotenuse.', [named('B', Bb, 18, -14), seg(A, Bb, OR, 4), W(words[2] if True else '', (A[0] + Bb[0]) / 2 - 62, (A[1] + Bb[1]) / 2 - 18, s=28, c=OR, k='center')], I.ruler(A, Bb, max(2, int(D(A, Bb) / 40)), D(A, Bb) / max(2, int(D(A, Bb) / 40)), -1, 30, label=False)),
        ('Step 3. Mark the angle θ at A. It is %s. The side opposite θ is BC. The side next to θ, which is not the hypotenuse, is the adjacent side AC.' % ('%s degrees' % _n(th) if theta is not None else 'the angle we want'), [arc(A, 70, 0, th, PK), W('%s' % ('%s°' % _n(th) if theta is not None else 'θ'), A[0] + 100, A[1] - 22, s=32, c=PK, k='center'), W(words[0], Cc[0] + 74, (Cc[1] + Bb[1]) / 2, s=28, c=GR, k='center'), W(words[1], (A[0] + Cc[0]) / 2, A[1] + 38, s=28, c=GR, k='center')], I.protractor(A, 0, 100, mark=th) if theta is not None else []),
        ('Step 4. Write the lengths we know on the sides: opposite BC = %s, adjacent AC = %s, hypotenuse AB = %s. A question mark is the side or angle to find.' % (side(o, uo), side(a, ua), side(math.hypot(o, a), uh)), [lab(side(o, uo), ((Cc[0] + Bb[0]) / 2, (Cc[1] + Bb[1]) / 2), 40, 52, Y, 30) if False else W(side(o, uo), Cc[0] + 52, (Cc[1] + Bb[1]) / 2 + 30, s=30, c=Y, k='center'), W(side(a, ua), (A[0] + Cc[0]) / 2, A[1] + 78, s=30, c=Y, k='center'), W(side(math.hypot(o, a), uh), (A[0] + Bb[0]) / 2 - 62, (A[1] + Bb[1]) / 2 + 18, s=30, c=Y, k='center')]),
        ('The three ratios are sin θ = opposite ÷ hypotenuse, cos θ = adjacent ÷ hypotenuse and tan θ = opposite ÷ adjacent. Choose the ratio that has the side you know and the side you want.', [W('sin θ = opp ÷ hyp', 1000, 180, s=30, c=BL, k='center'), W('cos θ = adj ÷ hyp', 1000, 230, s=30, c=OR, k='center'), W('tan θ = opp ÷ adj', 1000, 280, s=30, c=GR, k='center')]),
    ]
    return autofit(seq(title, steps))

def _units(ql):
    return 'km' if re.search(r'\d\s*km\b', ql) else ('m' if re.search(r'\d\s*m\b', ql) else 'cm')
def read_trig(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '4-4') or not (1 <= t <= 6): return None
    ql = q.replace(M_, '-').replace(' ', ' '); low = ql.lower()
    u = _units(ql)
    if re.search(r'^use tables to find (sin|cos|tan) (\d+)', low) or re.search(r'find sin \d+°, cos|use a calculator to find sin', low):
        m = re.search(r'(sin|cos|tan) (\d+(?:\.\d+)?)\s*°', low); th = float(m.group(2)) if m else 40.0
        return right_triangle(None, None, None, th, u, 'The angle %s° in a right-angled triangle' % _n(th))
    m = re.search(r'(sin|cos|tan) θ = (\d+)/(\d+)', ql)
    if m:
        a_, b_ = int(m.group(2)), int(m.group(3)); fn = m.group(1)
        if fn == 'sin': o, h = a_, b_; ad = math.sqrt(max(h * h - o * o, 0.0001)); return right_triangle(o, ad, h, None, '', 'sin θ = %d/%d' % (a_, b_))
        if fn == 'cos': ad, h = a_, b_; o = math.sqrt(max(h * h - ad * ad, 0.0001)); return right_triangle(o, ad, h, None, '', 'cos θ = %d/%d' % (a_, b_))
        return right_triangle(a_, b_, None, None, '', 'tan θ = %d/%d' % (a_, b_))
    m = re.search(r'tan θ = (0\.\d+|\d+\.\d+)', ql)
    if m: v = float(m.group(1)); return right_triangle(v * 4, 4, None, None, '', 'tan θ = %s' % m.group(1))
    nums = [(float(m.group(1)), m.start(), m.end()) for m in re.finditer(NUM + r'\s*(?:m|cm|km)\b', ql)]
    th = None; mth = re.search(NUM + r'\s*°', ql); ask_angle = bool(re.search(r'find (?:the )?angle|find θ|angle of (?:the )?(?:slope|ramp)|angle it makes|find the angle', low))
    if mth and not ask_angle: th = float(mth.group(1))
    o = a = h = None
    def classify(val, s, e):
        after = low[e: e + 24]; before = low[max(0, s - 30): s]
        if re.match(r'\s*(?:long|hypotenuse|string|rope|ladder|rafter|slope)', after) or re.search(r'(?:ladder|string|rope|rafter|hypotenuse|ramp|slope)\s*(?:of|is)?\s*$', before): return 'h'
        if re.match(r'\s*(?:from|away|along|horizontal|adjacent|half-span|bank)', after) or re.search(r'(?:adjacent|horizontal(?: distance)?|from the wall|distance of|along the ground|half-span)\s*(?:of|is)?\s*$', before): return 'a'
        if re.match(r'\s*(?:high|up|tall|above|rise|opposite)', after) or re.search(r'(?:opposite|rises?|height|high|up|above)\s*(?:of|is)?\s*$', before): return 'o'
        return None
    got = {}
    for val, s, e in nums:
        c = classify(val, s, e)
        if c and c not in got: got[c] = val
    rest = [v for v, s, e in nums if v not in got.values()]
    sizes = sorted(v for v, s, e in nums)
    if len(nums) >= 3 and not got:
        got = {'h': sizes[-1], 'o': sizes[0], 'a': sizes[1]}
    for v in rest:
        for key in ('o', 'a', 'h'):
            if key not in got: got[key] = v; break
    o, a, h = got.get('o'), got.get('a'), got.get('h')
    if re.search(r'angle at the ground|angle at the holder|eaves', low) and not th: th = None
    # an unknown side the question asks for stays unknown
    if re.search(r'find the (?:height|vertical rise|opposite|rise|height reached|height of the tower)', low) and th is not None and (h or a): o = None
    if re.search(r'(?:find|calculate) the (?:distance|adjacent|span|horizontal span|hypotenuse|length)', low) and th is not None: a = None if not (o and h) else a
    if o is None and a is None and h is None: return None
    if th is None and sum(v is not None for v in (o, a, h)) < 2: return None
    if th is not None and sum(v is not None for v in (o, a, h)) < 1: return None
    ttl = 'Right-angled triangle for this problem'
    words = ('opposite', 'adjacent', 'hypotenuse')
    return right_triangle(o, a, h, th, u, ttl, None, words)

# ------------------------------------------------------------------ similar shapes
def similar_shapes(kind, dims1, dims2, verdict=None):
    """two shapes side by side: kind 'rect' (w, h) or 'tri' (a, b, c); drawn to scale, with the ratios of the matching sides"""
    steps = []
    if kind == 'rect':
        (w1, h1), (w2, h2) = dims1, dims2; k = min(240.0 / max(w1, w2), 190.0 / max(h1, h2)); X1, X2, Y0 = 130, 640, 430
        r1 = (X1, Y0 - h1 * k, w1 * k, h1 * k); r2 = (X2, Y0 - h2 * k, w2 * k, h2 * k)
        steps = [('Step 1. Draw the first rectangle with a ruler: %s by %s.' % (_n(w1), _n(h1)), [BX(*r1, BL), W('%s' % _n(w1), r1[0] + r1[2] / 2, r1[1] - 12, s=30, c=Y, k='center'), W('%s' % _n(h1), r1[0] - 26, r1[1] + r1[3] / 2 + 10, s=30, c=Y, k='center')], I.ruler((r1[0], r1[1] + r1[3]), (r1[0] + r1[2], r1[1] + r1[3]), max(2, int(w1)), r1[2] / max(1, int(w1)), 1, 30, label=False)),
                 ('Step 2. Draw the second rectangle: %s by %s.' % (_n(w2), _n(h2)), [BX(*r2, OR), W('%s' % _n(w2), r2[0] + r2[2] / 2, r2[1] - 12, s=30, c=Y, k='center'), W('%s' % _n(h2), r2[0] - 26, r2[1] + r2[3] / 2 + 10, s=30, c=Y, k='center')]),
                 ('Step 3. Compare the matching sides. Width ratio = %s ÷ %s = %s. Length ratio = %s ÷ %s = %s.' % (_n(w2), _n(w1), _n(w2 / w1), _n(h2), _n(h1), _n(h2 / h1)), [W('%s ÷ %s = %s' % (_n(w2), _n(w1), _n(w2 / w1)), 1060, 200, s=32, c=GR, k='center'), W('%s ÷ %s = %s' % (_n(h2), _n(h1), _n(h2 / h1)), 1060, 260, s=32, c=PK, k='center')]),
                 ('If the ratios are equal the shapes are similar. %s' % (('Here both ratios are %s, so the rectangles ARE similar.' % _n(w2 / w1)) if abs(w2 / w1 - h2 / h1) < 1e-9 else 'Here the ratios %s and %s are different, so the rectangles are NOT similar.' % (_n(w2 / w1), _n(h2 / h1))), [W('similar' if abs(w2 / w1 - h2 / h1) < 1e-9 else 'NOT similar', 1060, 340, s=38, c=Y, k='center')])]
        return autofit(seq('Are the rectangles similar?', steps))
    a1, a2 = dims1, dims2
    s1 = [x for x in a1]; s2 = [x for x in a2]; k = 230.0 / max(max(s1), max(s2))
    def tri(sides, X, Y0, col):
        a, b, c = sides; A = (X, Y0); B = (X + c * k, Y0); x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(max(b * b - x * x, 0.0)); Cc = (X + x * k, Y0 - y * k); return A, B, Cc
    A1, B1, C1 = tri(s1, 130, 430, BL); A2, B2, C2 = tri(s2, 620, 430, OR)
    steps = [('Step 1. Draw the first triangle with sides %s. Use the ruler for the base and compasses for the other two sides.' % ', '.join(_n(x) for x in s1), [PG([A1, B1, C1], BL), W(_n(s1[2]), (A1[0] + B1[0]) / 2, A1[1] + 36, s=28, c=Y, k='center'), W(_n(s1[1]), (A1[0] + C1[0]) / 2 - 24, (A1[1] + C1[1]) / 2, s=28, c=Y, k='center'), W(_n(s1[0]), (B1[0] + C1[0]) / 2 + 24, (B1[1] + C1[1]) / 2, s=28, c=Y, k='center')], I.compasses(A1, s1[1] * k, 55, names=False)),
             ('Step 2. Draw the second triangle with sides %s.' % ', '.join(_n(x) for x in s2), [PG([A2, B2, C2], OR), W(_n(s2[2]), (A2[0] + B2[0]) / 2, A2[1] + 36, s=28, c=Y, k='center'), W(_n(s2[1]), (A2[0] + C2[0]) / 2 - 24, (A2[1] + C2[1]) / 2, s=28, c=Y, k='center'), W(_n(s2[0]), (B2[0] + C2[0]) / 2 + 24, (B2[1] + C2[1]) / 2, s=28, c=Y, k='center')]),
             ('Step 3. Divide each side of the second triangle by the matching side of the first: %s.' % ', '.join('%s ÷ %s = %s' % (_n(y), _n(x), _n(y / x)) for x, y in zip(s1, s2)), [W('  '.join(_n(y / x) for x, y in zip(s1, s2)), 1000, 190, s=34, c=GR, k='center')]),
             ('If all the ratios are equal the triangles are similar. %s' % ('They are all %s, so the triangles ARE similar.' % _n(s2[0] / s1[0]) if all(abs(y / x - s2[0] / s1[0]) < 1e-9 for x, y in zip(s1, s2)) else 'The ratios are different, so they are NOT similar.'), [W('similar' if all(abs(y / x - s2[0] / s1[0]) < 1e-9 for x, y in zip(s1, s2)) else 'NOT similar', 1000, 260, s=38, c=Y, k='center')])]
    return autofit(seq('Are the triangles similar?', steps))

def read_similar(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '4-3') or t not in (1, 2, 5): return None
    ql = q.replace(M_, '-'); low = ql.lower()
    m = re.search(r'sides? (\d+(?:\.\d+)?), (\d+(?:\.\d+)?)(?:,| and) (\d+(?:\.\d+)?)[^.]*?(?:and|while|,)[^.]*?sides? (\d+(?:\.\d+)?), (\d+(?:\.\d+)?)(?:,| and) (\d+(?:\.\d+)?)', ql) or re.search(r'sides (\d+), (\d+) and (\d+)[^.]*sides (\d+), (\d+) and (\d+)', ql) or re.search(r'(\d+), (\d+), (\d+) m and (\d+), (\d+), (\d+) m', ql)
    if m and t == 1: g = [float(x) for x in m.groups()]; return similar_shapes('tri', g[:3], g[3:])
    m = re.search(r'(\d+(?:\.\d+)?) (?:cm|m)? ?by (\d+(?:\.\d+)?)[^.]*?(\d+(?:\.\d+)?) (?:cm|m)? ?by (\d+(?:\.\d+)?)', ql)
    if m and t == 1 and re.search(r'similar', low): g = [float(x) for x in m.groups()]; return similar_shapes('rect', (g[0], g[1]), (g[2], g[3]))
    m = re.search(r'(\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm[^.]*?(\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm', ql)
    if m and t == 5: g = [float(x) for x in m.groups()]; return similar_shapes('rect', (g[0], g[1]), (g[2], g[3]))
    m = re.search(r'photo(?:graph)? (?:is )?(%(n)s) cm by (%(n)s) cm.*?(?:enlargement|copy|photo) is (%(n)s) cm by (%(n)s) cm' % dict(n=r'%(d)s+(?:%(d)s.%(d)s+)?'), ql) if False else None
    m = re.search(r'(\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm.*?(\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm', ql)
    if m and t == 1 and re.search(r'similar', low): g = [float(x) for x in m.groups()]; return similar_shapes('rect', (g[0], g[1]), (g[2], g[3]))
    m = re.search(r'a (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm rectangle with scale factor (\d+(?:\.\d+)?)', ql) or re.search(r'logo is (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm.*?scale factor (\d+(?:\.\d+)?)', ql)
    if m and t == 2: w, h, k_ = (float(x) for x in m.groups()); return similar_shapes('rect', (w, h), (w * k_, h * k_))
    m = re.search(r'sides (\d+), (\d+) and (\d+) cm using scale factor 0.5', ql.replace(chr(189), '0.5'))
    if m and t == 2: g = [float(x) for x in m.groups()]; return similar_shapes('tri', g, [x / 2 for x in g])
    m = re.search(r'photograph? (\d+) cm by (\d+) cm is reduced so the longer side is (\d+)', ql)
    if m and t == 2: w, h, L = (float(x) for x in m.groups()); k_ = L / max(w, h); return similar_shapes('rect', (w, h), (w * k_, h * k_))
    m = re.search(r'photo (\d+) cm by (\d+) cm is reduced so that its width is (\d+) cm', ql)
    if m and t == 2: w, h, nw = (float(x) for x in m.groups()); k_ = nw / h; return similar_shapes('rect', (w, h), (w * k_, h * k_))
    m = re.search(r'rectangle similar to a (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm rectangle with scale factor (\d+(?:\.\d+)?)', ql)
    if m: w, h, k_ = float(m.group(1)), float(m.group(2)), float(m.group(3)); return similar_shapes('rect', (w, h), (w * k_, h * k_))
    return None

# ------------------------------------------------------------------ enlargement on the coordinate plane
def enlargement(pts, k, centre=(0, 0), names=None):
    """object points, scale factor k and centre of enlargement: draws the axes, the object, the rays from the centre and the image"""
    imgs = [(centre[0] + k * (x - centre[0]), centre[1] + k * (y - centre[1])) for x, y in pts]
    allx = [p[0] for p in pts + imgs + [centre]] + [0]; ally = [p[1] for p in pts + imgs + [centre]] + [0]
    x0, x1 = math.floor(min(allx)) - 1, math.ceil(max(allx)) + 1; y0, y1 = math.floor(min(ally)) - 1, math.ceil(max(ally)) + 1
    span = max(x1 - x0, y1 - y0); step = 1 if span <= 14 else 2
    px, py, w, h = 110, 118, 560, 318
    sc = min(w / (x1 - x0), h / (y1 - y0)); w2, h2 = sc * (x1 - x0), sc * (y1 - y0)
    P = lambda x, y: (px + (x - x0) * sc, py + h2 - (y - y0) * sc)
    nm = names or [chr(65 + i) for i in range(len(pts))]; nm2 = [n + "'" for n in nm]
    grid = [AX(px, py, w2, h2, x0, x1, y0, y1, step=step)]
    C = P(*centre); o = []
    steps = [('Step 1. Draw the axes and plot the object: %s.' % ', '.join('%s(%s, %s)' % (n, _n(p[0]), _n(p[1])) for n, p in zip(nm, pts)),
              grid + [ [dot(P(*p), BL, 8), lab(n, P(*p), 16, -14, BL, 32)] for n, p in zip(nm, pts) ] + ([PG([P(*p) for p in pts], BL)] if len(pts) > 2 else [])),
             ('Step 2. Mark the centre of enlargement %s%s. Draw a ray from the centre through each object point with a ruler. The scale factor is %s.' % ('O ' if centre == (0, 0) else 'C ', '(%s, %s)' % (_n(centre[0]), _n(centre[1])), _n(k)),
              [dot(C, PK, 9), lab('centre' if centre != (0, 0) else 'O', C, -24, 36, PK, 28)] + [LN(C, P(*(centre[0] + (k * 1.15) * (p[0] - centre[0]), centre[1] + (k * 1.15) * (p[1] - centre[1]))), GY, width=2) for p in pts], I.ruler(C, P(*imgs[0]), max(2, int(D(C, P(*imgs[0])) / 40)), D(C, P(*imgs[0])) / max(2, int(D(C, P(*imgs[0])) / 40)), 1, 30, label=False) if D(C, P(*imgs[0])) > 80 else []),
             ('Step 3. The distance from the centre to each image point is %s times the distance to the object point. So each image point is: %s.' % (_n(k), ', '.join("%s(%s, %s)" % (n, _n(p[0]), _n(p[1])) for n, p in zip(nm2, imgs))),
              [ [dot(P(*p), OR, 8), lab(n, P(*p), 18, -14, OR, 32)] for n, p in zip(nm2, imgs) ]),
             ('Step 4. Join the image points. The image %s the object, %s times as long in every direction.' % ('is similar to' if k else 'is', _n(k)), ([PG([P(*p) for p in imgs], OR)] if len(imgs) > 2 else [LN(P(*imgs[0]), P(*imgs[0]), OR)]) + [W('scale factor %s' % _n(k), 1000, 200, s=32, c=Y, k='center')])]
    return autofit(seq('Enlargement, scale factor %s' % _n(k), steps))

def read_enlarge(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '4-3') or t not in (3, 4): return None
    ql = q.replace(M_, '-').replace('½', '0.5')
    k = None
    m = re.search(r'scale factor (-?\d+(?:\.\d+)?)', ql)
    if m: k = float(m.group(1))
    if k is None: return None
    pts = [(float(a), float(b)) for a, b in re.findall(r'\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)', ql)]
    centre = (0.0, 0.0)
    mc = re.search(r'centre (?:C)?\(?\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)', ql) or re.search(r'about the centre \(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)', ql)
    if mc:
        centre = (float(mc.group(1)), float(mc.group(2)))
        pts = [p for p in pts if p != centre] or pts
    elif re.search(r'C\(\s*1,\s*1\s*\)', ql):
        centre = (1.0, 1.0); pts = [p for p in pts if p != centre]
    if not pts: return None
    if len(pts) > 6: pts = pts[:6]
    return enlargement(pts, k, centre)

READERS = [read_trig, read_similar, read_enlarge]

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.'); sys.path.insert(0, os.path.join(HERE, 'maths')); import worked9
    for mid in ('4-4', '4-3'):
        n = tot = 0
        for (m_, t), exs in sorted(worked9.WORKED.items()):
            if m_ != mid: continue
            for k, (q, st, a) in enumerate(exs):
                tot += 1; bd = None
                for r in READERS:
                    try: bd = r(9, mid, t, q, st, a)
                    except Exception as e: print('EXC', t, k, repr(e)[:120]); bd = None
                    if bd: break
                if bd: n += 1; render(bd, os.path.join(out, 'g2_%s_%d_%d' % (mid.replace('-', ''), t, k)))
                else: print('NO', mid, t, k, q[:100])
        print(mid, n, '/', tot)
