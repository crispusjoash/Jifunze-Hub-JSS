"""Step-by-step drawn worked examples, part 4 (see figboard.py): solids with measurements (surface area, volume, sectors), mass / weight / density, speed and acceleration,
meeting problems, rounding and errors, longitude and time, compound interest and depreciation, logarithm ladders.  Each reader returns a board or None; added to figboard.READERS."""
import re, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
import instruments as I
import figboard3 as F3
from figboard3 import norm, _n, frac, amount_bar
M_ = '−'
def num(s): return float(str(s).replace(' ', ''))
def pival(t): return 22 / 7.0 if '22/7' in t else 3.14
def pis(t): return '22/7' if '22/7' in t else '3.14'

# ------------------------------------------------------------------ solids with measurements
def ob(x0, y0, w, h, d):
    """corner points of an oblique box: front rectangle w x h at (x0, y0) = top-left, depth d going up and to the right"""
    dx, dy = d * 0.8, -d * 0.55
    A, B, C, D_ = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h); o = lambda p: (p[0] + dx, p[1] + dy)
    return A, B, C, D_, o(A), o(B), o(C), o(D_)
def box_ops(x0, y0, w, h, d):
    A, B, C, D_, A2, B2, C2, D2 = ob(x0, y0, w, h, d)
    return [seg(A, B), seg(B, C), seg(C, D_), seg(D_, A), seg(A, A2, GY), seg(B, B2, GY), seg(C, C2, GY), seg(A2, B2), seg(B2, C2), DASH(D_, D2, GY, n=10), DASH(D2, A2, GY, n=10), DASH(D2, C2, GY, n=10)], (A, B, C, D_, A2, B2, C2, D2)
def mdim(q):
    t = norm(q); return [(float(a), u) for a, u in re.findall(r'(\d+(?:\.\d+)?)\s*(mm|cm|m)\b(?!\^)', t)]
def solid_board(grade, mid, t, q):
    tt = norm(q); low = tt.lower(); pi = pival(tt); ask_sa = bool(re.search(r'surface area|paint|card|cardboard', low)); ask_v = bool(re.search(r'volume|holds? more|hold', low)) and not ask_sa
    ms = mdim(q); un = ms[0][1] if ms else 'cm'; vals = [a for a, u in ms]
    X0, Y0 = 330, 230
    # sector
    m = re.search(r'sector of radius (\d+(?:\.\d+)?) cm and angle (\d+)', tt)
    if m:
        r, th = float(m.group(1)), int(m.group(2)); R = 150; O = (400, 330); area = th / 360.0 * pi * r * r
        pts = [pol(O, R, a) for a in range(0, th + 1, 3)]
        st = [('Step 1. Draw a circle of radius %s cm with the compasses, centre O.' % _n(r), [dot(O), CI(O[0], O[1], R, WH)], I.compasses(O, R, 40, names=False)),
              ('Step 2. Draw one radius, then use the protractor to measure %d degrees from it and draw the second radius.' % th, [seg(O, pol(O, R, 0), OR), seg(O, pol(O, R, th), OR), arc(O, 60, 0, th, PK), lab('%d°' % th, O, 110 * math.cos(math.radians(th / 2)), -110 * math.sin(math.radians(th / 2)), PK, 32)], I.protractor(O, 0, 120, mark=th)),
              ('Step 3. The sector is %d out of 360 of the whole circle: the fraction %d/360 = %s.' % (th, th, frac(th, 360)), [PG([O] + pts, GR), W('%d/360 of the circle' % th, 900, 250, s=32, c=GR, k='center')]),
              ('Step 4. Area of sector = %d/360 × π × r² = %s × %s × %s × %s = %s cm².' % (th, frac(th, 360), pis(tt), _n(r), _n(r), _n(area)), [W('A = %s cm²' % _n(area), 900, 330, s=38, c=PK, k='center')])]
        return autofit(seq('Area of a sector', st))
    # cuboid
    m = re.search(r'cuboid (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm', tt) or re.search(r'(?:box|brick) (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm', tt)
    if m and (ask_sa or ask_v):
        l, w, h = (float(x) for x in m.groups()); k = 190.0 / max(l, w, h); ops, P_ = box_ops(X0, Y0 + 40, l * k, h * k, w * k); A, B, C, D_, A2, B2, C2, D2 = P_
        st = [('Step 1. Draw the cuboid with a ruler: length %s, height %s and width %s (cm). Dashed lines show the hidden edges.' % (_n(l), _n(h), _n(w)), [ops, W('l = %s' % _n(l), (D_[0] + C[0]) / 2, D_[1] + 40, s=28, c=OR, k='center'), W('h = %s' % _n(h), A[0] - 40, (A[1] + D_[1]) / 2 + 8, s=28, c=OR, k='center'), W('w = %s' % _n(w), (B[0] + B2[0]) / 2 + 34, (B[1] + B2[1]) / 2, s=28, c=OR, k='center')], I.ruler(D_, C, max(2, int(l * k / 40)), l * k / max(2, int(l * k / 40)), 1, 30, label=False))]
        if ask_sa:
            st.append(('Step 2. A cuboid has 3 pairs of equal faces: top and bottom %s × %s, front and back %s × %s, two sides %s × %s.' % (_n(l), _n(w), _n(l), _n(h), _n(w), _n(h)), [W('top + bottom: 2 × %s × %s = %s' % (_n(l), _n(w), _n(2 * l * w)), 1000, 190, s=26, c=BL, k='center'), W('front + back: 2 × %s × %s = %s' % (_n(l), _n(h), _n(2 * l * h)), 1000, 235, s=26, c=OR, k='center'), W('two sides: 2 × %s × %s = %s' % (_n(w), _n(h), _n(2 * w * h)), 1000, 280, s=26, c=GR, k='center')]))
            st.append(('Step 3. Add the six faces: surface area = %s + %s + %s = %s cm².' % (_n(2 * l * w), _n(2 * l * h), _n(2 * w * h), _n(2 * (l * w + l * h + w * h))), [W('surface area = %s cm²' % _n(2 * (l * w + l * h + w * h)), 1000, 360, s=34, c=PK, k='center')]))
        else:
            n_ = int(min(h, 6)); lay = [seg((A[0], A[1] + (D_[1] - A[1]) * i / h), (B[0], B[1] + (D_[1] - A[1]) * i / h), GR) for i in range(1, int(h))]
            st.append(('Step 2. Think of the cuboid as layers. The bottom layer has %s × %s = %s cm³ (that is the base area times 1 cm of height).' % (_n(l), _n(w), _n(l * w)), [lay[:6], W('base area = %s × %s = %s' % (_n(l), _n(w), _n(l * w)), 1000, 220, s=28, c=GR, k='center')]))
            st.append(('Step 3. There are %s layers, so volume = base area × height = %s × %s = %s cm³.' % (_n(h), _n(l * w), _n(h), _n(l * w * h)), [W('V = l × w × h = %s cm³' % _n(l * w * h), 1000, 320, s=34, c=PK, k='center')]))
        return autofit(seq('A cuboid: %s' % ('surface area' if ask_sa else 'volume'), st))
    # triangular prism
    m = re.search(r'right-angled triangle of sides (\d+), (\d+) and (\d+) cm at its ends and is (\d+) cm long', tt) or re.search(r'triangle of base (\d+(?:\.\d+)?) cm and height (\d+(?:\.\d+)?) cm at its ends and is (\d+) cm long', tt)
    if m and (ask_sa or ask_v):
        if len(m.groups()) == 4: a, b, c, L = (float(x) for x in m.groups()); area_t = a * b / 2; per = a + b + c
        else: a, b, L = (float(x) for x in m.groups()); area_t = a * b / 2; c = None; per = None
        k = 150.0 / max(a, b); A, B, Cp = (X0, 400), (X0 + a * k, 400), (X0, 400 - b * k); dx, dy = 130, -70; o = lambda p: (p[0] + dx, p[1] + dy)
        st = [('Step 1. Draw the triangle at the end: base %s cm and height %s cm, with a right angle.' % (_n(a), _n(b)), [seg(A, B), seg(B, Cp), seg(Cp, A), RIGHT(A[0], A[1], 22, Y, 1, -1), W('%s' % _n(a), (A[0] + B[0]) / 2, A[1] + 36, s=26, c=OR, k='center'), W('%s' % _n(b), A[0] - 30, (A[1] + Cp[1]) / 2, s=26, c=OR, k='center')], I.ruler(A, B, max(2, int(a * k / 40)), a * k / max(2, int(a * k / 40)), 1, 30, label=False)),
              ('Step 2. Draw the length of the prism, %s cm, as parallel slanting lines from each corner, and join them. The hidden edge is dashed.' % _n(L), [seg(A, o(A), GY), seg(B, o(B), GY), seg(Cp, o(Cp), GY), seg(o(Cp), o(B)), seg(o(Cp), o(A)), DASH(o(A), o(B), GY, n=10), W('length %s' % _n(L), A[0] + 200, A[1] - 150, s=26, c=GR, k='center')])]
        if ask_v: st.append(('Step 3. Volume = area of the triangle × length = ½ × %s × %s × %s = %s × %s = %s cm³.' % (_n(a), _n(b), _n(L), _n(area_t), _n(L), _n(area_t * L)), [W('V = %s cm³' % _n(area_t * L), 1000, 300, s=36, c=PK, k='center')]))
        else:
            if per is None: return None
            st.append(('Step 3. Surface area = 2 triangles + the 3 rectangles. Triangles: 2 × ½ × %s × %s = %s. Rectangles: perimeter × length = (%s + %s + %s) × %s = %s.' % (_n(a), _n(b), _n(2 * area_t), _n(a), _n(b), _n(c), _n(L), _n(per * L)), [W('ends: %s' % _n(2 * area_t), 1000, 220, s=30, c=GR, k='center'), W('sides: %s' % _n(per * L), 1000, 270, s=30, c=OR, k='center')]))
            st.append(('Step 4. Surface area = %s + %s = %s cm².' % (_n(2 * area_t), _n(per * L), _n(2 * area_t + per * L)), [W('surface area = %s cm²' % _n(2 * area_t + per * L), 1000, 340, s=34, c=PK, k='center')]))
        return autofit(seq('A triangular prism', st))
    # pyramid
    m = re.search(r'(?:square )?base (?:of )?side (\d+(?:\.\d+)?) cm (?:and|,) (slant height|height) (\d+(?:\.\d+)?) cm', tt) or re.search(r'square base of side (\d+(?:\.\d+)?) cm and (height) (\d+(?:\.\d+)?)', tt)
    mm = re.search(r'rectangular base (\d+(?:\.\d+)?) cm by (\d+(?:\.\d+)?) cm.*?height (\d+(?:\.\d+)?)', tt) if 'pyramid' in low else None
    if 'pyramid' in low and (m or mm):
        if m: s_, kind, hgt = float(m.group(1)), m.group(2), float(m.group(3)); p_, q_ = s_, s_
        else: p_, q_, hgt = (float(x) for x in mm.groups()); kind = 'height'; s_ = p_
        k = 150.0 / max(p_, hgt); w = p_ * k; x0 = 330; y0 = 430; dx, dy = 110, -70; A, B = (x0, y0), (x0 + w, y0); B2, A2 = (B[0] + dx, B[1] + dy), (A[0] + dx, A[1] + dy); apex = (x0 + (w + dx) / 2, y0 - hgt * k * 0.9)
        st = [('Step 1. Draw the base with a ruler. It is %s cm by %s cm; the hidden edges are dashed.' % (_n(p_), _n(q_)), [seg(A, B), seg(B, B2), DASH(B2, A2, GY, n=10), DASH(A2, A, GY, n=10), W('%s' % _n(p_), (A[0] + B[0]) / 2, A[1] + 36, s=26, c=OR, k='center')], I.ruler(A, B, max(2, int(w / 40)), w / max(2, int(w / 40)), 1, 30, label=False)),
              ('Step 2. Mark the apex above the middle of the base and join it to the corners. The %s is %s cm.' % ('slant height (the height of a triangular face)' if kind == 'slant height' else 'height (straight up from the middle of the base)', _n(hgt)), [seg(apex, A), seg(apex, B), seg(apex, B2), DASH(apex, A2, GY, n=12), named('apex', apex, 0, -22), W('%s %s' % ('slant' if kind == 'slant height' else 'h =', _n(hgt)), apex[0] + 80, (apex[1] + A[1]) / 2, s=26, c=PK, k='center')])]
        if kind == 'slant height' and not ask_v: sa = s_ * s_ + 4 * (0.5 * s_ * hgt); st.append(('Step 3. Surface area = base + 4 triangles = %s × %s + 4 × ½ × %s × %s = %s + %s = %s cm².' % (_n(s_), _n(s_), _n(s_), _n(hgt), _n(s_ * s_), _n(2 * s_ * hgt), _n(sa)), [W('surface area = %s cm²' % _n(sa), 1000, 300, s=34, c=PK, k='center')]))
        elif kind == 'height' or ask_v:
            vol = p_ * q_ * hgt / 3; st.append(('Step 3. Volume of a pyramid = ⅓ × base area × height = ⅓ × %s × %s = %s cm³.' % (_n(p_ * q_), _n(hgt), _n(vol)), [W('V = ⅓ × %s × %s = %s cm³' % (_n(p_ * q_), _n(hgt), _n(vol)), 1000, 300, s=30, c=PK, k='center')]))
        else: return None
        return autofit(seq('A pyramid', st))
    # cone, frustum
    m = re.search(r'cone of radius (\d+(?:\.\d+)?) cm and (slant height|height) (\d+(?:\.\d+)?) cm', tt)
    if m:
        r, kind, v = float(m.group(1)), m.group(2), float(m.group(3)); cx, rx, ry, base, apx = 560, 150, 45, 430, 140; sc = 130.0 / max(r, 1)
        h = v if kind == 'height' else math.sqrt(max(v * v - r * r, 0)); sl = v if kind == 'slant height' else math.hypot(r, h)
        st = [('Step 1. Draw the base ellipse and the apex, and join them. Mark the radius r = %s cm%s.' % (_n(r), (' and the %s %s cm' % (kind, _n(v)))), [arc_e(cx, base, rx, ry, 0, math.pi), arc_e(cx, base, rx, ry, math.pi, 2 * math.pi, GY), seg((cx, apx), (cx - rx, base)), seg((cx, apx), (cx + rx, base)), DASH((cx, base), (cx + rx, base), OR, n=10), W('r = %s' % _n(r), cx + rx / 2, base + 34, s=28, c=OR, k='center'), W('%s = %s' % ('l' if kind == 'slant height' else 'h', _n(v)), cx + rx / 2 + 50, (apx + base) / 2, s=28, c=PK, k='center'), DASH((cx, apx), (cx, base), GY, n=12) if kind == 'height' else []])]
        if re.search(r'surface area', low): sa = pi * r * r + pi * r * sl; st.append(('Step 2. Total surface area = base + curved side = πr² + πrl = %s × %s × %s + %s × %s × %s = %s + %s = %s cm².' % (pis(tt), _n(r), _n(r), pis(tt), _n(r), _n(sl), _n(pi * r * r), _n(pi * r * sl), _n(sa)), [W('surface area = %s cm²' % _n(sa), 1000, 300, s=34, c=PK, k='center')]))
        else: vol = pi * r * r * h / 3; st.append(('Step 2. Volume of a cone = ⅓πr²h = ⅓ × %s × %s × %s × %s = %s cm³.' % (pis(tt), _n(r), _n(r), _n(h), _n(vol)), [W('V = %s cm³' % _n(vol), 1000, 300, s=34, c=PK, k='center')]))
        return autofit(seq('A cone', st))
    m = re.search(r'cone of height (\d+) cm and radius (\d+) cm has a (?:small )?cone of height (\d+) cm and radius (\d+) cm cut off', tt)
    if m:
        H, R_, h, r = (float(x) for x in m.groups()); V1 = math.pi * R_ * R_ * H / 3; V2 = math.pi * r * r * h / 3; cx, base, apx = 560, 430, 120; sc = 300.0 / H; rx = R_ * sc * 0.6; ym = apx + (H - h) * sc
        st = [('Step 1. Draw the whole cone: height %s cm, radius %s cm.' % (_n(H), _n(R_)), [seg((cx, apx), (cx - rx, base)), seg((cx, apx), (cx + rx, base)), arc_e(cx, base, rx, 36, 0, math.pi), arc_e(cx, base, rx, 36, math.pi, 2 * math.pi, GY)]),
              ('Step 2. Cut off the small cone at the top: height %s cm and radius %s cm. What is left is a frustum.' % (_n(h), _n(r)), [seg((cx - rx * (1 - h / H), ym), (cx + rx * (1 - h / H), ym), OR), arc_e(cx, ym, rx * (1 - h / H), 22, 0, math.pi, OR)]),
              ('Step 3. Volume of the frustum = big cone − small cone = ⅓π × %s² × %s − ⅓π × %s² × %s = %s − %s = %s cm³ (π = 3.14).' % (_n(R_), _n(H), _n(r), _n(h), _n(3.14 * R_ * R_ * H / 3), _n(3.14 * r * r * h / 3), _n(3.14 * (R_ * R_ * H - r * r * h) / 3)), [W('frustum = %s cm³' % _n(3.14 * (R_ * R_ * H - r * r * h) / 3), 1000, 300, s=34, c=PK, k='center')])]
        return autofit(seq('A cone with its top cut off', st))
    # sphere
    m = re.search(r'(?:sphere|ball)[^.]*?(radius|diameter) (?:of )?(\d+(?:\.\d+)?) cm', tt)
    if m:
        r = float(m.group(2)) / (2 if m.group(1) == 'diameter' else 1); cx, cy, R = 560, 300, 150
        st = [('Step 1. Draw a circle with the compasses: the sphere seen from the side. Draw its equator and a radius r = %s cm.' % _n(r), [dot((cx, cy), PK, 6), CI(cx, cy, R, BL), arc_e(cx, cy, R, 44, 0, math.pi), arc_e(cx, cy, R, 44, math.pi, 2 * math.pi, GY), seg((cx, cy), (cx + R, cy), OR), W('r = %s' % _n(r), cx + R / 2, cy - 18, s=28, c=OR, k='center')], I.compasses((cx, cy), R, 35, names=False))]
        if re.search(r'surface area', low): st.append(('Step 2. Surface area of a sphere = 4πr² = 4 × %s × %s × %s = %s cm².' % (pis(tt), _n(r), _n(r), _n(4 * pi * r * r)), [W('surface area = %s cm²' % _n(4 * pi * r * r), 1000, 300, s=34, c=PK, k='center')]))
        else: st.append(('Step 2. Volume of a sphere = ⁴⁄₃πr³ = 4/3 × %s × %s × %s × %s = %s cm³.' % (pis(tt), _n(r), _n(r), _n(r), _n(4 / 3.0 * pi * r ** 3)), [W('V = %s cm³' % _n(4 / 3.0 * pi * r ** 3), 1000, 300, s=34, c=PK, k='center')]))
        return autofit(seq('A sphere', st))
    return None
def arc_e(cx, cy, rx, ry, a0, a1, col=WH): return {'o': 'arc', 'x': cx, 'y': cy, 'r': rx, 'rx': rx, 'ry': ry, 'a0': a0, 'a1': a1, 'c': col}

def read_solids(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((9, '3-1'), (9, '3-2'), (8, '3-2')): return None
    try: return solid_board(grade, mid, t, q)
    except Exception: return None

# ------------------------------------------------------------------ mass, weight, density and unit changes
def convert_board(v, a, b, factor, mult):
    X0 = 200; w = 800; top = max(v, v * factor if mult else v / factor)
    s1 = 'Step 1. 1 %s = %s %s. Draw two number lines: %s on top and %s below, both starting at 0.' % ((a, _n(factor if mult else 1.0 / factor), b, a, b) if mult else (b, _n(factor), a, a, b))
    sa = max(v, 1e-9); R_ = v * factor if mult else v / factor; hi1 = math.ceil(v) + (1 if v == int(v) else 0); hi2 = hi1 * factor if mult else hi1 / factor
    P = lambda x, hi: X0 + w * x / float(hi)
    st = [('Step 1. 1 %s = %s %s. Draw two number lines, %s on top and %s below, both starting at 0.' % (a if mult else b, _n(factor), b if mult else a, a, b), [seg((X0, 230), (X0 + w, 230), BL), seg((X0, 380), (X0 + w, 380), GR), W(a, X0 - 70, 240, s=32, c=BL, k='center'), W(b, X0 - 70, 390, s=32, c=GR, k='center'), W('0', X0, 280, s=26, c=GY, k='center'), W('0', X0, 430, s=26, c=GY, k='center'), W(_n(hi1), X0 + w, 280, s=26, c=GY, k='center'), W(_n(hi2), X0 + w, 430, s=26, c=GY, k='center')]),
          ('Step 2. Mark %s %s on the top line. The same quantity on the bottom line is %s %s %s = %s %s.' % (_n(v), a, _n(v), '×' if mult else '÷', _n(factor), _n(R_), b), [dot((P(v, hi1), 230), BL, 9), lab('%s %s' % (_n(v), a), (P(v, hi1), 230), 0, -24, BL, 30), dot((P(v, hi1), 380), GR, 9), lab('%s %s' % (_n(R_), b), (P(v, hi1), 380), 0, 54, GR, 30), DASH((P(v, hi1), 230), (P(v, hi1), 380), GY, n=10)])]
    return autofit(seq('Changing units', st))
def read_mass(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-3'): return None
    tt = norm(q); low = tt.lower()
    m = re.findall(r'(\d+(?:\.\d+)?)\s*(kg|g|tonnes?|t)\s+to\s+(kg|g|tonnes?|t)', tt) or []
    pairs = {('kg', 'g'): (1000, True), ('g', 'kg'): (1000, False), ('tonnes', 'kg'): (1000, True), ('tonne', 'kg'): (1000, True), ('kg', 'tonnes'): (1000, False), ('kg', 'tonne'): (1000, False), ('t', 'kg'): (1000, True), ('kg', 't'): (1000, False)}
    if m and t == 1:
        v, a, b = float(m[0][0]), m[0][1], m[0][2]
        if (a, b) in pairs: f, mult = pairs[(a, b)]; return convert_board(v, a, b, f, mult)
    mw = re.search(r'weight of a (\d+(?:\.\d+)?) kg', tt) or re.search(r'weight (\d+(?:\.\d+)?) N\.\s*Find its mass', tt)
    if mw and t == 2:
        if 'weight of a' in tt: mass = float(mw.group(1)); W_ = mass * 10; st = [('Step 1. The bag has MASS %s kg (the amount of matter). Draw it as a block on a spring balance.' % _n(mass), [BX(560, 300, 160, 100, BL), W('%s kg' % _n(mass), 640, 362, s=34, c=WH, k='center'), seg((640, 160), (640, 300), GY), CI(640, 150, 12, WH)]), ('Step 2. Gravity pulls the block down with a force called WEIGHT. Draw an arrow downwards. Weight = mass × g, where g = 10 N/kg.', [AR((640, 410), (640, 480), PK, width=6), W('W = ?', 740, 450, s=32, c=PK, k='center')]), ('Step 3. W = %s × 10 = %s N. Mass is in kilograms, weight is a force in newtons.' % (_n(mass), _n(W_)), [W('W = %s N' % _n(W_), 900, 350, s=40, c=PK, k='center')])]
        else: W_ = float(mw.group(1)); mass = W_ / 10; st = [('Step 1. The load has weight %s N. Draw it hanging on a spring balance with the weight arrow pointing down.' % _n(W_), [BX(560, 300, 160, 100, BL), W('?', 640, 362, s=40, c=WH, k='center'), seg((640, 160), (640, 300), GY), CI(640, 150, 12, WH), AR((640, 410), (640, 480), PK, width=6), W('%s N' % _n(W_), 760, 450, s=32, c=PK, k='center')]), ('Step 2. Weight = mass × g, so mass = weight ÷ g = %s ÷ 10 = %s kg.' % (_n(W_), _n(mass)), [W('m = %s kg' % _n(mass), 900, 350, s=40, c=PK, k='center')])]
        return autofit(seq('Mass and weight', st))
    md = re.search(r'mass (\d+(?:\.\d+)?) g and volume (\d+(?:\.\d+)?) cm', tt)
    mm = re.search(r'density (?:of )?(\d+(?:\.\d+)?) g/cm.*?(?:mass of )?(\d+(?:\.\d+)?) cm', tt) if re.search(r'density', tt) else None
    if re.search(r'density', tt) and (md or mm or re.search(r'float', tt)) and t in (3, 4, 5):
        if md and not re.search(r'float', tt): mass, vol = float(md.group(1)), float(md.group(2)); d = mass / vol; ask = 'density'
        elif md: mass, vol = float(md.group(1)), float(md.group(2)); d = mass / vol; ask = 'float'
        elif re.search(r'density of (\d+(?:\.\d+)?) g/cm.*?water (?:of )?(\d+(?:\.\d+)?)', tt) or re.search(r'(\w+) has a density of (\d+(?:\.\d+)?) g/cm', tt) and re.search(r'float', tt):
            ds = [float(x) for x in re.findall(r'(\d+(?:\.\d+)?) g/cm', tt)]; d = ds[0]; ask = 'float'; mass = vol = None
        elif mm: d, vol = float(mm.group(1)), float(mm.group(2)); mass = d * vol; ask = 'mass'
        else: return None
        st = []
        if mass is not None:
            st.append(('Step 1. Draw the object as a block and write its measurements: mass %s g, volume %s cm³.' % (_n(mass), _n(vol)), [BX(520, 250, 200, 130, BL), W('mass %s g' % _n(mass) if ask != 'mass' else 'mass = ?', 620, 300, s=30, c=WH, k='center'), W('volume %s cm³' % _n(vol), 620, 350, s=30, c=WH, k='center')]))
            if ask == 'mass': st.append(('Step 2. Density = mass ÷ volume, so mass = density × volume = %s × %s = %s g.' % (_n(d), _n(vol), _n(mass)), [W('mass = %s × %s = %s g' % (_n(d), _n(vol), _n(mass)), 1000, 300, s=32, c=PK, k='center')]))
            else: st.append(('Step 2. Density = mass ÷ volume = %s ÷ %s = %s g/cm³.' % (_n(mass), _n(vol), _n(d)), [W('density = %s g/cm³' % _n(d), 1000, 300, s=36, c=PK, k='center')]))
        if ask == 'float' or re.search(r'float|below the water', tt):
            wl = 330; floats = d < 1.0
            ob_y = (wl - 90 * d) if floats else (wl + 60)
            st.append(('%s Compare with water: water has density 1 g/cm³. Draw a tank of water.' % ('Step %d.' % (len(st) + 1)), [BX(700, 250, 380, 180, BL), seg((700, wl), (1080, wl), BL), W('water 1 g/cm³', 890, 460, s=28, c=BL, k='center')]))
            st.append(('Step %d. The object has density %s g/cm³, which is %s than water, so it %s.%s' % (len(st) + 1, _n(d), 'less' if floats else 'greater', 'FLOATS' if floats else 'SINKS', (' About %s%% of it is below the water line.' % _n(d * 100)) if floats else ''), [BX(840, ob_y, 100, 90, OR), W('%s g/cm³' % _n(d), 890, ob_y + 52, s=26, c=WH, k='center')]))
        return autofit(seq('Density', st))
    return None

# ------------------------------------------------------------------ speed, acceleration, meeting, longitude
def read_speed2(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-4'): return None
    tt = norm(q)
    m = re.search(r'travels (\d+(?:\.\d+)?) km in (\d+(?:\.\d+)?) hours?', tt)
    if m and t == 1:
        d, h = float(m.group(1)), float(m.group(2)); X0, w = 180, 880; n = int(max(1, round(h)))
        parts = [BX(X0 + i * w / h, 240, w / h, 80, [BL, OR][i % 2]) for i in range(int(h))] if h == int(h) else [BX(X0, 240, w, 80, BL)]
        st = [('Step 1. Draw the road as a bar for the whole journey: %s km.' % _n(d), [BX(X0, 240, w, 80, WH), W('%s km' % _n(d), X0 + w / 2, 220, s=34, c=Y, k='center')]),
              ('Step 2. The journey took %s hours. Cut the bar into %s equal parts, one for each hour.' % (_n(h), _n(h)), [parts, [W('1 h', X0 + (i + 0.5) * w / h, 290, s=28, c=WH, k='center') for i in range(int(h))] if h == int(h) else []]),
              ('Step 3. Speed = distance ÷ time = %s ÷ %s = %s km/h. That is the length of ONE hour part.' % (_n(d), _n(h), _n(d / h)), [W('%s km in each hour' % _n(d / h), 640, 400, s=36, c=GR, k='center'), W('speed = %s km/h' % _n(d / h), 640, 450, s=38, c=PK, k='center')])]
        return autofit(seq('Speed = distance ÷ time', st))
    m = re.search(r'(?:from|speed from) (\d+(?:\.\d+)?) (?:to|m/s to) (\d+(?:\.\d+)?) m/s in (\d+(?:\.\d+)?) s', tt) or re.search(r'moving at (\d+(?:\.\d+)?) m/s reaches (\d+(?:\.\d+)?) m/s in (\d+(?:\.\d+)?) s', tt)
    if m and t == 4:
        u, v, tm = (float(x) for x in m.groups()); px, py, w, h = 200, 150, 760, 300; X = lambda x: px + x / (tm * 1.2) * w; Y_ = lambda y: py + h - y / (max(u, v) * 1.25) * h
        st = [('Step 1. Draw a speed-time graph: time (s) along the bottom, speed (m/s) up the side.', [seg((px, py + h), (px + w, py + h)), seg((px, py + h), (px, py)), W('time (s)', px + w - 20, py + h + 44, s=26, c=Y, k='right'), W('speed (m/s)', px + 10, py - 14, s=26, c=Y, k='left')]),
              ('Step 2. Plot the start (0, %s) and the end (%s, %s) and join them with a ruler.' % (_n(u), _n(tm), _n(v)), [dot((X(0), Y_(u)), PK, 8), dot((X(tm), Y_(v)), PK, 8), seg((X(0), Y_(u)), (X(tm), Y_(v)), BL, 5), lab('(0, %s)' % _n(u), (X(0), Y_(u)), 50, -14, PK, 24), lab('(%s, %s)' % (_n(tm), _n(v)), (X(tm), Y_(v)), -10, -22, PK, 24)], I.ruler((X(0), Y_(u)), (X(tm), Y_(v)), 5, D((X(0), Y_(u)), (X(tm), Y_(v))) / 5, 1, 26, label=False)),
              ('Step 3. Acceleration is the gradient of the line = change in speed ÷ time = (%s − %s) ÷ %s = %s m/s².' % (_n(v), _n(u), _n(tm), _n((v - u) / tm)), [DASH((X(0), Y_(u)), (X(tm), Y_(u)), GY, n=12), DASH((X(tm), Y_(u)), (X(tm), Y_(v)), GY, n=8), W('rise = %s' % _n(v - u), X(tm) + 80, (Y_(u) + Y_(v)) / 2, s=24, c=GR, k='center'), W('acceleration = %s m/s²' % _n((v - u) / tm), 1000, 200, s=30, c=PK, k='center')])]
        return autofit(seq('Acceleration from a speed-time graph', st))
    m = re.search(r'(\d+) km apart.*?(?:at|and) (\d+) km/h and (\d+) km/h', tt) or re.search(r'(\d+) km apart travel towards each other at (\d+) km/h and (\d+) km/h', tt)
    if m and t == 7:
        D_, s1, s2 = (float(x) for x in m.groups()); X0, w = 200, 800; ti = D_ / (s1 + s2); P = lambda d: X0 + w * d / D_
        st = [('Step 1. Draw the %s km between the two trains as a line. Train A starts at the left end, train B at the right end.' % _n(D_), [seg((X0, 300), (X0 + w, 300)), BX(X0 - 40, 270, 40, 30, BL), W('A', X0 - 20, 330, s=26, c=BL, k='center'), BX(X0 + w, 270, 40, 30, OR), W('B', X0 + w + 20, 330, s=26, c=OR, k='center'), W('%s km' % _n(D_), X0 + w / 2, 260, s=32, c=Y, k='center')]),
              ('Step 2. Every hour the trains come %s + %s = %s km closer: that is their closing speed.' % (_n(s1), _n(s2), _n(s1 + s2)), [AR((X0 + 40, 380), (X0 + 40 + 90, 380), BL), W('%s km/h' % _n(s1), X0 + 90, 420, s=24, c=BL, k='center'), AR((X0 + w - 40, 380), (X0 + w - 130, 380), OR), W('%s km/h' % _n(s2), X0 + w - 90, 420, s=24, c=OR, k='center')]),
              ('Step 3. They meet when together they have covered %s km: time = %s ÷ %s = %s hours.' % (_n(D_), _n(D_), _n(s1 + s2), _n(ti)), [dot((P(s1 * ti), 300), PK, 10), lab('meet after %s h' % _n(ti), (P(s1 * ti), 300), 0, 60, PK, 28), lab('%s km from A' % _n(s1 * ti), (P(s1 * ti), 300), 0, 100, GR, 24)])]
        return autofit(seq('Two objects moving towards each other', st))
    m = re.search(r'(\d+) km at (\d+) km/h and then (\d+) km at (\d+) km/h', tt) or re.search(r'(\d+) km to town at (\d+) km/h and returns at (\d+) km/h', tt)
    if m and t == 2:
        g = [float(x) for x in m.groups()]
        if len(g) == 4: d1, v1, d2, v2 = g
        else: d1, v1, v2 = g; d2 = d1
        t1, t2_ = d1 / v1, d2 / v2; X0, w = 180, 880; tot_t = t1 + t2_; tot_d = d1 + d2
        st = [('Step 1. Draw a bar for the first part: %s km at %s km/h takes %s ÷ %s = %s hours.' % (_n(d1), _n(v1), _n(d1), _n(v1), _n(t1)), [BX(X0, 230, w * t1 / tot_t, 70, BL), W('%s km, %s h' % (_n(d1), _n(t1)), X0 + w * t1 / tot_t / 2, 275, s=26, c=WH, k='center')]),
              ('Step 2. Draw the second part to the same scale: %s km at %s km/h takes %s ÷ %s = %s hours.' % (_n(d2), _n(v2), _n(d2), _n(v2), _n(t2_)), [BX(X0 + w * t1 / tot_t, 230, w * t2_ / tot_t, 70, OR), W('%s km, %s h' % (_n(d2), _n(t2_)), X0 + w * (t1 + t2_ / 2) / tot_t, 275, s=26, c=WH, k='center')]),
              ('Step 3. Average speed = TOTAL distance ÷ TOTAL time = (%s + %s) ÷ (%s + %s) = %s ÷ %s = %s km/h. It is not the average of the two speeds.' % (_n(d1), _n(d2), _n(t1), _n(t2_), _n(tot_d), _n(tot_t), _n(tot_d / tot_t)), [W('average speed = %s km/h' % _n(tot_d / tot_t), 640, 400, s=38, c=PK, k='center')])]
        return autofit(seq('Average speed from two parts', st))
    return None

def read_longitude(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-4') or t not in (8, 9, 10): return None
    tt = norm(q)
    ls = [(float(a), b) for a, b in re.findall(r'(\d+(?:\.\d+)?)°\s*([EW])', tt)]
    if len(ls) < 1 or not re.search(r'longitude|time|noon|local', tt, re.I): return None
    sv = [a if b == 'E' else -a for a, b in ls]; lo, hi = min(sv + [0]) - 15, max(sv + [0]) + 15; lo, hi = math.floor(lo / 15) * 15, math.ceil(hi / 15) * 15
    X0, w = 160, 960; P = lambda x: X0 + w * (x - lo) / float(hi - lo)
    base = [seg((X0, 300), (X0 + w, 300)), [LN((P(x), 285), (P(x), 315), WH, width=3) for x in range(lo, hi + 1, 15)], [W('%d°%s' % (abs(x), 'E' if x > 0 else ('W' if x < 0 else '')), P(x), 345, s=22, c=GY, k='center') for x in range(lo, hi + 1, 15)], [W('%+d h' % (x // 15), P(x), 255, s=22, c=BL, k='center') for x in range(lo, hi + 1, 15)]]
    st = [('Step 1. Draw a line for the longitudes from %d° to %d°. Mark a point every 15°: the earth turns 15° in 1 hour (360° ÷ 24 h), so every 15° is a time step of 1 hour. East is ahead in time, west is behind.' % (lo, hi), base)]
    m = re.search(r'12 noon at (?:Greenwich|(\d+)° ?([EW]))[^.]*?(?:at|time at) (\d+)° ?([EW])', tt)
    if len(sv) >= 2 or (len(sv) == 1):
        a = sv[0]; bpt = sv[1] if len(sv) > 1 else 0
        if re.search(r'greenwich', tt, re.I) and len(sv) == 1: a, bpt = 0, sv[0]
        diff = bpt - a
        st.append(('Step 2. Mark the two places: %s and %s.' % ('%d°%s' % (abs(a), 'E' if a >= 0 else 'W'), '%d°%s' % (abs(bpt), 'E' if bpt >= 0 else 'W')), [[dot((P(x), 300), PK, 9) for x in (a, bpt)], [lab('%d°' % abs(x), (P(x), 300), 0, -60 if i == 0 else 70, PK, 28) for i, x in enumerate((a, bpt))]]))
        st.append(('Step 3. The difference in longitude = %s°. Time difference = %s ÷ 15 = %s hours. The place to the east (%s) is ahead.' % (_n(abs(diff)), _n(abs(diff)), _n(abs(diff) / 15), 'the right-hand one'), [seg((P(a), 400), (P(bpt), 400), GR, 5), W('%s° ÷ 15 = %s h' % (_n(abs(diff)), _n(abs(diff) / 15)), (P(a) + P(bpt)) / 2, 440, s=32, c=GR, k='center')]))
        mm = re.search(r'12 noon', tt)
        if mm:
            local = 12 + diff / 15.0; hh = int(local // 1); mi = int(round((local - hh) * 60)); ap = 'am' if local < 12 else 'pm'; d_ = hh % 12 or 12
            st.append(('Step 4. If it is 12 noon at the first place, the other place is %s hours %s: local time %d:%02d %s%s.' % (_n(abs(diff) / 15), 'ahead' if diff > 0 else 'behind', d_, mi, ap, ' (the next day)' if local >= 24 else (' (the day before)' if local < 0 else '')), [W('local time %d:%02d %s' % (d_, mi, ap), 640, 490, s=36, c=PK, k='center')]))
    return autofit(seq('Longitude and time', st))

# ------------------------------------------------------------------ rounding and errors
def read_errors(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-6'): return None
    tt = norm(q); X0, w = 160, 960
    m = re.search(r'[Rr]ound (\d+(?:\.\d+)?) to the nearest (hundred|ten|thousand|unit|whole number)', tt)
    if m:
        v = float(m.group(1)); u = {'hundred': 100, 'ten': 10, 'thousand': 1000, 'unit': 1, 'whole number': 1}[m.group(2)]; lo = math.floor(v / u) * u; hi_ = lo + u; mid_ = lo + u / 2.0; P = lambda x: X0 + w * (x - lo) / float(hi_ - lo)
        res = hi_ if v >= mid_ else lo
        st = [('Step 1. Draw a number line from %s to %s. These are the two multiples of %s on either side of %s.' % (_n(lo), _n(hi_), _n(u), _n(v)), [seg((X0, 300), (X0 + w, 300)), dot((P(lo), 300), WH, 8), dot((P(hi_), 300), WH, 8), W(_n(lo), P(lo), 350, s=30, c=Y, k='center'), W(_n(hi_), P(hi_), 350, s=30, c=Y, k='center')]),
              ('Step 2. Mark the halfway point %s. A number on or above the halfway point rounds UP; below it rounds DOWN.' % _n(mid_), [LN((P(mid_), 270), (P(mid_), 330), PK, width=4), W('halfway %s' % _n(mid_), P(mid_), 250, s=26, c=PK, k='center')]),
              ('Step 3. Mark %s. It is %s the halfway point, nearer to %s, so we round to %s.' % (_n(v), 'above' if v >= mid_ else 'below', _n(res), _n(res)), [dot((P(v), 300), GR, 10), lab(_n(v), (P(v), 300), 0, -34, GR, 32), AR((P(v), 300), (P(res), 300), OR, width=5), W('%s rounds to %s' % (_n(v), _n(res)), 640, 450, s=38, c=PK, k='center')])]
        return autofit(seq('Rounding on a number line', st))
    m = re.search(r'estimates? (?:a length |a mass )?(?:as|of) (\d+(?:\.\d+)?)\s*\w*\. It is actually (\d+(?:\.\d+)?)', tt) or re.search(r'estimate of (\d+(?:\.\d+)?) is made for an actual value of (\d+(?:\.\d+)?)', tt) or re.search(r'(\d+(?:\.\d+)?)\s*kg is estimated as (\d+(?:\.\d+)?)', tt)
    if m:
        a, b = float(m.group(1)), float(m.group(2))
        if 'is estimated as' in tt: actual, est = a, b
        elif 'actual value' in tt or 'It is actually' in tt: est, actual = a, b
        else: est, actual = b, a
        err = abs(est - actual); lo_, hi__ = min(est, actual), max(est, actual); span = (hi__ - lo_) or 1; lo2, hi2 = lo_ - span, hi__ + span; P = lambda x: X0 + w * (x - lo2) / float(hi2 - lo2)
        st = [('Step 1. Draw a number line and mark the ACTUAL value %s and the ESTIMATE %s.' % (_n(actual), _n(est)), [seg((X0, 300), (X0 + w, 300)), dot((P(actual), 300), GR, 10), lab('actual %s' % _n(actual), (P(actual), 300), 0, -34, GR, 28), dot((P(est), 300), OR, 10), lab('estimate %s' % _n(est), (P(est), 300), 0, 56, OR, 28)]),
              ('Step 2. The absolute error is the distance between them, always positive: |%s − %s| = %s.' % (_n(est), _n(actual), _n(err)), [seg((P(lo_), 400), (P(hi__), 400), PK, 6), W('absolute error = %s' % _n(err), (P(lo_) + P(hi__)) / 2, 450, s=34, c=PK, k='center')])]
        if re.search(r'percentage', tt, re.I): st.append(('Step 3. Percentage error = error ÷ actual value × 100 = %s ÷ %s × 100 = %s%%.' % (_n(err), _n(actual), _n(err / actual * 100)), [W('%s%% error' % _n(err / actual * 100), 640, 500, s=36, c=Y, k='center')]))
        return autofit(seq('Error on a number line', st))
    return None

# ------------------------------------------------------------------ growth and decay, logarithm ladders
def read_growth(grade, mid, t, q, steps, ans):
    tt = norm(q)
    if (grade, mid) == (9, '3-5'):
        m = re.search(r'compound interest on Ksh\s*(\d[\d ]*) at (\d+(?:\.\d+)?)% per year for (\d+) years', tt) or re.search(r'(?:Compare simple and compound interest on|savings) Ksh\s*(\d[\d ]*) at (\d+(?:\.\d+)?)% per year for (\d+) years', tt)
        m2 = re.search(r'(?:car|machine|phone)[^.]*?bought at Ksh\s*(\d[\d ]*) depreciates by (\d+(?:\.\d+)?)% each year[^.]*?after (\d+) years', tt)
        if m or m2:
            mm = m or m2; P0, r, n = num(mm.group(1)), float(mm.group(2)), int(mm.group(3)); f = 1 - r / 100 if m2 else 1 + r / 100; vals = [P0 * f ** i for i in range(n + 1)]
            X0, Y0, hh, bw = 250, 440, 240, min(150, 600 / (n + 1)); k = hh / max(vals); lbl = 'depreciation' if m2 else 'compound interest'
            st = []
            for i, v in enumerate(vals):
                st.append(('Step %d. %s: Ksh %s%s.' % (i + 1, 'Start' if i == 0 else 'After year %d' % i, _n(round(v, 2)), '' if i == 0 else ' (%s × %s)' % (_n(round(vals[i - 1], 2)), _n(f))), [BX(X0 + i * (bw + 50), Y0 - v * k, bw, v * k, [BL, GR, OR, PK][i % 4]), W('%s' % _n(round(v, 2)), X0 + i * (bw + 50) + bw / 2, Y0 - v * k - 12, s=24, c=Y, k='center'), W('year %d' % i, X0 + i * (bw + 50) + bw / 2, Y0 + 34, s=24, c=WH, k='center')]))
            st.append(('The %s is %s = Ksh %s.%s' % ('value after %d years' % n if m2 else 'amount after %d years' % n, '%s × %s^%d' % (_n(P0), _n(f), n), _n(round(vals[-1], 2)), '' if m2 else ' Compound interest = %s − %s = Ksh %s.' % (_n(round(vals[-1], 2)), _n(P0), _n(round(vals[-1] - P0, 2)))), [W('Ksh %s' % _n(round(vals[-1], 2)), 1000, 250, s=34, c=PK, k='center')]))
            return autofit(seq('Year-by-year growth (%s)' % lbl, st))
        m = re.search(r'costs Ksh\s*(\d[\d ]*) including VAT of (\d+(?:\.\d+)?)%', tt)
        if m:
            tot, r = num(m.group(1)), float(m.group(2)); base = tot / (1 + r / 100); X0, w = 180, 880; k = w / tot
            st = [('Step 1. The price with VAT is Ksh %s. It is 100%% + %s%% = %s%% of the price without VAT. Draw this as the whole bar.' % (_n(tot), _n(r), _n(100 + r)), [BX(X0, 240, w, 80, WH), W('%s%% = Ksh %s' % (_n(100 + r), _n(tot)), X0 + w / 2, 220, s=32, c=Y, k='center')]),
                  ('Step 2. Split the bar: the first part is the price without VAT (100%%), the last part is the VAT (%s%%).' % _n(r), [BX(X0, 240, base * k, 80, BL), BX(X0 + base * k, 240, (tot - base) * k, 80, PK), W('100%', X0 + base * k / 2, 290, s=30, c=BL, k='center'), W('VAT %s%%' % _n(r), X0 + base * k + (tot - base) * k / 2, 290, s=24, c=PK, k='center')]),
                  ('Step 3. Price without VAT = %s ÷ %s = Ksh %s.' % (_n(tot), _n(1 + r / 100), _n(round(base, 2))), [W('without VAT = Ksh %s' % _n(round(base, 2)), 640, 420, s=38, c=GR, k='center')])]
            return autofit(seq('Finding the price before VAT', st))
    if (grade, mid) == (9, '1-3') and t in (4, 5, 6):
        ms = re.search(r'1 000 and 0\.001|1000 and 0\.001', tt)
        m = re.search(r'magnitude (\d+).*?magnitude (\d+)', tt) or re.search(r'pH of [a-z ]+ is (\d+) and of [a-z]+ is (\d+)', tt)
        if m:
            a, b = int(m.group(1)), int(m.group(2)); hi_, lo_ = max(a, b), min(a, b); n = hi_ - lo_; X0 = 200; bw = 760 / (n + 1)
            st = [('Step 1. Each step up on the scale makes the quantity 10 times as big. Draw a row of boxes from %d to %d.' % (lo_, hi_), [[BX(X0 + i * (bw + 8), 300, bw, 70, [BL, GR, OR, PK][i % 4]) for i in range(n + 1)], [W(str(lo_ + i), X0 + i * (bw + 8) + bw / 2, 350, s=32, c=WH, k='center') for i in range(n + 1)]]),
                  ('Step 2. Between %d and %d there are %d steps, and each step multiplies by 10: 10 × ... (%d times).' % (lo_, hi_, n, n), [[AR((X0 + i * (bw + 8) + bw / 2, 270), (X0 + (i + 1) * (bw + 8) + bw / 2, 270), Y, width=4) for i in range(n)], [W('×10', X0 + i * (bw + 8) + bw + 4, 250, s=24, c=Y, k='center') for i in range(n)]]),
                  ('Step 3. The factor is 10^%d = %s times.' % (n, _n(10 ** n)), [W('10^%d = %s times' % (n, _n(10 ** n)), 640, 450, s=40, c=PK, k='center')])]
            return autofit(seq('Powers of 10 on a scale', st))
        if re.search(r'log', tt) or ms:
            X0, w = 180, 880; vals = [0.001, 0.01, 0.1, 1, 10, 100, 1000, 10000]; xs = [X0 + i * w / (len(vals) - 1) for i in range(len(vals))]
            lad = [seg((X0, 300), (X0 + w, 300)), [dot((x, 300), BL, 8) for x in xs], [W(_n(v) if v >= 1 else str(v), x, 350, s=24, c=Y, k='center') for v, x in zip(vals, xs)], [W('10^%d' % int(round(math.log10(v))), x, 255, s=22, c=GR, k='center') for v, x in zip(vals, xs)], [W('log = %d' % int(round(math.log10(v))), x, 400, s=22, c=PK, k='center') for v, x in zip(vals, xs)]]
            st = [('Step 1. Write the powers of 10 in a row. Each step to the right multiplies by 10, and the INDEX goes up by 1. The common logarithm of a power of 10 is its index.', lad)]
            for x in re.findall(r'(?<![\d.])(0\.\d+|\d[\d ]*\d|\d)(?![\d.])', tt)[:2]:
                try: v = float(x.replace(' ', ''))
                except Exception: continue
                if v > 0 and 0.001 <= v <= 10000:
                    lg = math.log10(v); px = X0 + w * (lg + 3) / 7.0
                    st.append(('Step %d. %s is between powers of 10: its logarithm is %s. (log %s = %s)' % (len(st) + 1, _n(v), _n(round(lg, 4)), _n(v), _n(round(lg, 4))), [dot((px, 300), PK, 10), lab(_n(v), (px, 300), 0, -80, PK, 28)]))
            return autofit(seq('Logarithms and powers of 10', st))
    return None

READERS = [read_solids, read_mass, read_speed2, read_longitude, read_errors, read_growth]

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.'); sys.path.insert(0, os.path.join(HERE, 'maths8')); import worked9, worked8
    tot = {}
    for g, W_ in ((9, worked9.WORKED), (8, worked8.WORKED)):
        for (mid, t), exs in sorted(W_.items()):
            if (g, mid) not in ((9, '3-1'), (9, '3-2'), (9, '3-3'), (9, '3-4'), (9, '3-5'), (9, '3-6'), (9, '1-3'), (8, '3-2')): continue
            for k, (q, st, a) in enumerate(exs):
                n = tot.setdefault((g, mid), [0, 0]); n[1] += 1; bd = None
                for r in READERS:
                    try: bd = r(g, mid, t, q, st, a)
                    except Exception as e: print('EXC', g, mid, t, k, repr(e)[:100]); bd = None
                    if bd: break
                if bd: n[0] += 1; render(bd, os.path.join(out, 'g4_%d_%s_%d_%d' % (g, mid.replace('-', ''), t, k)))
    for key, (a, b) in sorted(tot.items()): print(key, a, '/', b)
