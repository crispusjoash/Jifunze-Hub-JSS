"""Step-by-step boards for the constructions added after the KICD check (audit items C01/C02):
Grade 8 4.1: perpendicular and parallel lines, dividing a line, angle properties of polygons, regular and irregular polygons up to a hexagon;
Grade 7 4.2: 105° and other multiples of 7.5° (angle_by).
Every figure is computed, so a length or angle the learner is told to measure is the true one (see closing()).
Run  RENDER_DIR=<folder> python scripts/maths8/draw8_41b.py  to render every board for checking."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *
import instruments as I
import draw8_41 as C

def _n(x):
    x = round(float(x), 2); return str(int(x)) if x == int(x) else ('%g' % x)
def along(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def chev(a, b, col=PK, t=0.5, k=1):
    """arrow marks on a line (k arrows), the sign for parallel lines"""
    p = along(a, b, t); h = ang(a, b); out = []
    for i in range(k):
        q = pol(p, 16 * i, h); out += [LN(pol(q, 18, h + 150), q, col, width=4), LN(pol(q, 18, h - 150), q, col, width=4)]
    return out
def needle(c, p): return I.compasses(c, D(c, p), ang(c, p), names=False)

# ================================================================== perpendicular lines
def perp_from_point():
    L1, L2 = (200, 350), (1040, 350); P = (600, 150); r = 250; Q, R_ = (450, 350), (750, 350); r2 = 170; S = cc(Q, r2, R_, r2)[1]; F = (600, 350)
    return autofit(seq('Perpendicular from a point to a line', [
        ('We drop a perpendicular from a point P to a line AB using a ruler and compasses. Step 1. Draw the line AB and mark the point P above it.', [seg(L1, L2), named('A', L1, 0, 38), named('B', L2, 0, 38), named('P', P, 26, -8)]),
        ('Step 2. Put the compass point on P. Open the compasses wide enough to reach past the line, and draw an arc that cuts AB at two points. Mark them Q and R.', [thru(P, r, Q, 8), thru(P, r, R_, 8), named('Q', Q, -14, 38), named('R', R_, 14, 38)], needle(P, R_)),
        ('Step 3. Put the compass point on Q. Open the compasses to more than half of QR and draw an arc below the line.', [thru(Q, r2, S, 22)], needle(Q, S)),
        ('Step 4. Keep the same width. Put the compass point on R and draw an arc that crosses the first arc. Mark the crossing point S.', [thru(R_, r2, S, 22), named('S', S, 26, 14)], needle(R_, S)),
        ('Step 5. Place the ruler on P and S and draw the line. It meets AB at F. This line is perpendicular to AB.', [seg(P, S, OR, 4), named('F', F, 26, 38, OR)]),
        ('Angle PFB is 90 degrees. PF is the shortest distance from P to the line AB, so it is how we measure the distance from a point to a line. Check the right angle with a set square.', [RIGHT(F[0], F[1], 26, PK, 1, -1), W('PF is at 90° to AB', 1000, 200, s=34, c=Y, k='center')]),
    ]))

def perp_at_point():
    L1, L2 = (180, 420), (1000, 420); M = (560, 420); r1 = 150; X, Y_ = (M[0] - r1, 420), (M[0] + r1, 420); r2 = 220; Z = cc(X, r2, Y_, r2)[0]
    return autofit(seq('Perpendicular at a point on a line', [
        ('We construct a perpendicular at a point M on a line. Step 1. Draw the line and mark the point M on it.', [seg(L1, L2), named('M', M, 0, 38)]),
        ('Step 2. Put the compass point on M and draw an arc on each side of M. They cut the line at X and Y, so MX = MY.', [thru(M, r1, X, 12), thru(M, r1, Y_, 12), named('X', X, 0, 38), named('Y', Y_, 0, 38)], needle(M, Y_)),
        ('Step 3. Open the compasses wider. Put the point on X and draw an arc above the line.', [thru(X, r2, Z, 22)], needle(X, Z)),
        ('Step 4. Keep the same width. Put the point on Y and draw an arc that crosses the first one at Z.', [thru(Y_, r2, Z, 22), named('Z', Z, 26, -10)], needle(Y_, Z)),
        ('Step 5. Join M to Z with a ruler.', [seg(M, ext(M, Z, 0.12), OR, 4)]),
        ('MZ is perpendicular to the line, so angle ZMY is 90 degrees. Check the corner with a set square.', [RIGHT(M[0], M[1], 28, PK, 1, -1), W('angle ZMY = 90°', 1010, 200, s=36, c=Y, k='center')]),
    ]))

def perp_setsquare():
    L1, L2 = (200, 420), (1040, 420); P = (620, 190); F = (620, 420); p0 = (360, 420)
    return autofit(seq('Perpendicular with a set square', [
        ('A set square has a right angle, so it gives a perpendicular quickly. Step 1. Draw the line AB and mark the point P above it.', [seg(L1, L2), named('A', L1, 0, 38), named('B', L2, 0, 38), named('P', P, 28, -6)]),
        ('Step 2. Lay one short edge of the set square exactly along AB, with the right-angle corner on the line.', [], I.setsquare(p0, 0, 260)),
        ('Step 3. Hold a ruler firmly along AB. Slide the set square along it until its other short edge touches P.', [], I.setsquare(F, 0, 260) + I.ruler((160, 420), (1080, 420), 23, 40, 1, 40, False)),
        ('Step 4. Hold the set square still and draw a line along its edge, from P down to the line AB. Mark F where it meets AB.', [seg(P, F, OR, 4), named('F', F, 26, 38, OR)], I.setsquare(F, 0, 260)),
        ('Angle PFB is 90 degrees because the corner of the set square is a right angle. PF is the perpendicular from P to AB.', [RIGHT(F[0], F[1], 26, PK, 1, -1), W('PF is at 90° to AB', 1000, 220, s=34, c=Y, k='center')]),
    ]))

# ================================================================== parallel lines
def parallel_setsquare():
    L1, L2 = (180, 420), (1060, 420); P = (470, 200); p0 = (360, 420); p1 = (360, 200); Cp, Dp = (180, 200), (1060, 200)
    rul = lambda: I.ruler((360, 462), (360, 142), 8, 40, -1, 44, False)
    return autofit(seq('Parallel line with a set square and ruler', [
        ('We draw a line through a point P parallel to a line AB. Step 1. Draw AB and mark the point P above it.', [seg(L1, L2), named('A', L1, 0, 38), named('B', L2, 0, 38), named('P', P, 28, -14)]),
        ('Step 2. Lay one short edge of the set square exactly along AB.', [], I.setsquare(p0, 0, 200)),
        ('Step 3. Place a ruler firmly against the other short edge of the set square. Hold the ruler still. It must not move from now on.', [], I.setsquare(p0, 0, 200) + rul()),
        ('Step 4. Slide the set square up along the ruler until the edge that was on AB passes through P.', [], I.setsquare(p1, 0, 200) + rul()),
        ('Step 5. Hold the set square still and draw a line along that edge through P. Take the tools away and extend the line. Call it CD.', [seg(Cp, Dp, OR, 4), named('C', Cp, 0, -18, OR), named('D', Dp, 0, -18, OR)], I.setsquare(p1, 0, 200) + rul()),
        ('CD is parallel to AB. Arrows on the lines show that they are parallel. The gap between them is the same everywhere. Check by measuring it at two places.', [chev(L1, L2, PK, 0.72), chev(Cp, Dp, PK, 0.72), DASH((820, 200), (820, 420), GY, 8), DASH((960, 200), (960, 420), GY, 8), W('CD is parallel to AB', 500, 320, s=36, c=Y, k='center')]),
    ]))

def parallel_rhombus():
    L1, L2 = (160, 400), (1060, 400); P = (480, 190); r = 270; Q = (310, 400); R_ = (580, 400); S = (750, 190)
    return autofit(seq('Parallel line with compasses', [
        ('We can draw a parallel line with compasses and a ruler only, by making a rhombus. Step 1. Draw the line AB and mark the point P above it.', [seg(L1, L2), named('A', L1, 0, 38), named('B', L2, 0, 38), named('P', P, -10, -20)]),
        ('Step 2. Put the compass point on P. Open the compasses to reach the line and draw an arc that cuts AB at Q. Do not change this width from now on.', [thru(P, r, Q, 8), named('Q', Q, 0, 38)], needle(P, Q)),
        ('Step 3. Keep the same width. Put the compass point on Q and draw an arc that cuts AB at R.', [thru(Q, r, R_, 8), named('R', R_, 0, 38)], needle(Q, R_)),
        ('Step 4. Keep the same width. Put the compass point on R and draw an arc above the line, to the right of P.', [thru(R_, r, S, 12)], needle(R_, S)),
        ('Step 5. Keep the same width. Put the compass point on P and draw an arc that crosses the last arc. Mark the crossing point S.', [thru(P, r, S, 10), named('S', S, 10, -20)], needle(P, S)),
        ('Step 6. Place the ruler on P and S and draw a long line. This line is parallel to AB.', [seg((230, 190), (1000, 190), OR, 4)]),
        ('PQRS has four equal sides, so it is a rhombus. Opposite sides of a rhombus are parallel, so the line through P and S is parallel to AB.', [seg(P, Q, GR), seg(S, R_, GR), chev(Q, R_, PK), chev(P, S, PK), W('PS is parallel to QR', 1000, 300, s=30, c=Y, k='center')]),
    ]))

def parallel_distance(d=4, u=45):
    L1, L2 = (180, 440), (1080, 440); X, Y_ = (340, 440), (880, 440); H = d * u; r1, r2 = 90, 130
    def perp(V):
        a, b = (V[0] - r1, 440), (V[0] + r1, 440); Z = cc(a, r2, b, r2)[0]
        return [thru(V, r1, a, 12), thru(V, r1, b, 12), thru(a, r2, Z, 16), thru(b, r2, Z, 16), seg(V, (V[0], 440 - H - 40), GR), RIGHT(V[0], V[1], 22, PK, 1, -1)]
    Pp, Qp = (X[0], 440 - H), (Y_[0], 440 - H)
    return autofit(seq('Parallel line %d cm away' % d, [
        ('We construct a line parallel to AB and exactly %d cm from it. Step 1. Draw the line AB and mark two points X and Y on it, far apart.' % d, [seg(L1, L2), named('A', L1, 0, 38), named('B', L2, 0, 38), named('X', X, 0, 38), named('Y', Y_, 0, 38)]),
        ('Step 2. Construct a perpendicular at X: equal arcs on the line from X, then wider equal arcs that cross above X. Join X to the crossing.', [perp(X)]),
        ('Step 3. Construct a perpendicular at Y in the same way. The two perpendiculars are parallel to each other.', [perp(Y_)]),
        ('Step 4. Open the compasses to %d cm on the ruler. From X mark P on the first perpendicular, and from Y mark Q on the second.' % d, [thru(X, H, Pp, 8), thru(Y_, H, Qp, 8), named('P', Pp, -26, 8), named('Q', Qp, 26, 8)], needle(Y_, Qp)),
        ('Step 5. Draw a line through P and Q with the ruler.', [seg((180, Pp[1]), (1080, Pp[1]), OR, 4)]),
        ('This line is parallel to AB, and every point on it is %d cm from AB.' % d, [chev(L1, L2, PK, 0.5), chev((180, Pp[1]), (1080, Pp[1]), PK, 0.5), W('%d cm' % d, X[0] + 60, 440 - H / 2 + 8, s=34, c=Y, k='center'), W('%d cm' % d, Y_[0] + 60, 440 - H / 2 + 8, s=34, c=Y, k='center')]),
    ]))

# ================================================================== dividing a line
def _div_geo(cm, parts, u=None):
    u = u or min(72, 880 / cm); A = (150, 150); B_ = (150 + cm * u, 150); sl = -30; w = min(100, 300 / (parts * math.sin(math.radians(30))))
    return u, A, B_, sl, w, [pol(A, w * i, sl) for i in range(parts + 1)]

def _slide(Cs, B_, k):
    """the set square with an edge on the line from C_k parallel to C_last-B, and the ruler held against its other edge"""
    last = Cs[-1]; a0 = ang(last, B_); p = pol(last, 70, a0 + 180); q = foot(Cs[k], p, pol(p, 100, a0 + 90))
    return I.setsquare(q, a0, 190) + I.ruler(pol(p, 90, a0 - 90), pol(p, 330, a0 + 90), 10.5, 40, -1, 36, False)

def divide_equal(cm, parts, u=None):
    u, A, B_, sl, w, Cs = _div_geo(cm, parts, u); Ps = [along(A, B_, i / parts) for i in range(parts + 1)]; last = Cs[-1]; each = cm / parts
    marks = [[thru(Cs[i], w, Cs[i + 1], 7, GR), dot(Cs[i + 1], GR), lab(str(i + 1), Cs[i + 1], -6, 40, GR, 30)] for i in range(parts)]
    return autofit(seq('Dividing a %s cm line into %d equal parts' % (_n(cm), parts), [
        ('We divide a line AB of %s cm into %d equal parts with a ruler and a set square. Step 1. Draw AB. From A draw a second line AC at an acute angle to AB.' % (_n(cm), parts), [seg(A, B_), named('A', A, -6, -18), named('B', B_, 6, -18), lab('%s cm' % _n(cm), mid(A, B_), 0, -18, GR, 30), seg(A, pol(A, w * parts + 50, sl), WH), lab('C', pol(A, w * parts + 76, sl), 0, 12, WH, 34)]),
        ('Step 2. Set the compasses to any small width. Starting from A, step along AC and mark %d equal lengths. The number of steps must equal the number of parts. Number the marks.' % parts, marks, needle(Cs[0], Cs[1])),
        ('Step 3. Join the last mark, number %d, to B with the ruler.' % parts, [seg(last, B_, OR, 4)]),
        ('Step 4. Lay one edge of the set square along the line from mark %d to B. Place the ruler firmly against another edge of the set square and hold it still.' % parts, [], _slide(Cs, B_, parts)),
        ('Step 5. Slide the set square along the ruler to mark %d. Draw a line from that mark up to AB. It is parallel to the line from mark %d to B.' % (parts - 1, parts), [seg(Cs[parts - 1], Ps[parts - 1], OR, 3)], _slide(Cs, B_, parts - 1)),
        ('Step 6. Do the same at every other mark. All these lines are parallel, so they cut AB into %d equal parts.' % parts, [seg(Cs[i], Ps[i], OR, 3) for i in range(1, parts - 1)]),
        ('Parallel lines through equal steps on AC make equal steps on AB. Each part is %s ÷ %d = %s cm. Measure with the ruler to check.' % (_n(cm), parts, _n(each)), [tick(mid(Ps[i], Ps[i + 1]), 0) for i in range(parts)] + [W('each part = %s cm' % _n(each), 960, 420, s=36, c=Y, k='center')]),
    ]))

def divide_ratio(cm, m_, n_, u=None):
    parts = m_ + n_; u, A, B_, sl, w, Cs = _div_geo(cm, parts, u); P = along(A, B_, m_ / parts); last = Cs[-1]; ap, pb = cm * m_ / parts, cm * n_ / parts
    marks = [[thru(Cs[i], w, Cs[i + 1], 7, GR), dot(Cs[i + 1], GR), lab(str(i + 1), Cs[i + 1], -6, 40, GR, 30)] for i in range(parts)]
    return autofit(seq('Dividing a %s cm line in the ratio %d : %d' % (_n(cm), m_, n_), [
        ('We divide a line AB of %s cm in the ratio %d : %d. The ratio has %d + %d = %d parts. Step 1. Draw AB. From A draw a second line AC at an acute angle to AB.' % (_n(cm), m_, n_, m_, n_, parts), [seg(A, B_), named('A', A, -6, -18), named('B', B_, 6, -18), lab('%s cm' % _n(cm), mid(A, B_), 40, -18, GR, 30), seg(A, pol(A, w * parts + 50, sl), WH), lab('C', pol(A, w * parts + 76, sl), 0, 12, WH, 34)]),
        ('Step 2. Set the compasses to a small width and step %d equal lengths along AC from A. Number the marks.' % parts, marks, needle(Cs[0], Cs[1])),
        ('Step 3. Join the last mark, number %d, to B with the ruler.' % parts, [seg(last, B_, OR, 4)]),
        ('Step 4. The ratio starts with %d, so we use mark %d. Lay the set square along the line from mark %d to B, hold a ruler against it and slide the set square to mark %d.' % (m_, m_, parts, m_), [dot(Cs[m_], PK, 9)], _slide(Cs, B_, m_)),
        ('Step 5. Draw a line from mark %d up to AB, along the set square. It cuts AB at P and it is parallel to the line from mark %d to B.' % (m_, parts), [seg(Cs[m_], P, PK, 4), named('P', P, 0, -18, PK)], _slide(Cs, B_, m_)),
        ('P divides AB in the ratio %d : %d. Check: AP = %d ÷ %d × %s = %s cm and PB = %d ÷ %d × %s = %s cm. Measure them with the ruler.' % (m_, n_, m_, parts, _n(cm), _n(ap), n_, parts, _n(cm), _n(pb)), [W('AP = %s cm' % _n(ap), 960, 390, s=36, c=Y, k='center'), W('PB = %s cm' % _n(pb), 960, 445, s=36, c=Y, k='center')]),
    ]))

def divide_compass(cm, parts, u=None):
    u = u or min(62, 560 / cm); A = (340, 300); B_ = (340 + cm * u, 300); w = 170 / (parts - 1); r = 80
    Cs = [pol(A, w * i, -60) for i in range(parts)]; Ds = [pol(B_, w * i, 120) for i in range(parts)]; Ps = [along(A, B_, i / parts) for i in range(parts + 1)]
    X = (A[0] + r, 300); Y_ = pol(A, r, -60); X2 = (B_[0] - r, 300); Y2 = pol(B_, r, 120); each = cm / parts; L = w * (parts - 1) + 40
    return autofit(seq('Dividing a %s cm line with compasses' % _n(cm), [
        ('We divide a line AB of %s cm into %d equal parts with a ruler and compasses only. Step 1. Draw AB.' % (_n(cm), parts), [seg(A, B_), named('A', A, -24, -14), named('B', B_, 24, 26), W('AB = %s cm' % _n(cm), A[0] - 60, 180, s=32, c=GR, k='center')]),
        ('Step 2. Construct an angle of 60 degrees below AB at A: an arc from A cuts AB, then an arc of the same width from that point cuts the first arc. Draw a line from A through the crossing.', [arc(A, r, -70, 8), thru(X, r, Y_, 22), seg(A, pol(A, L, -60), WH)]),
        ('Step 3. Construct an angle of 60 degrees above AB at B in the same way. The two new lines are parallel because the alternate angles are equal.', [arc(B_, r, 110, 188), thru(X2, r, Y2, 22), seg(B_, pol(B_, L, 120), WH)]),
        ('Step 4. Set the compasses to a small width. Step %d equal lengths along each new line, from A and from B. Keep the same width for both lines.' % (parts - 1), [[thru(Cs[i], w, Cs[i + 1], 8, GR), dot(Cs[i + 1], GR), lab(str(i + 1), Cs[i + 1], -24, 8, GR, 28), thru(Ds[i], w, Ds[i + 1], 8, GR), dot(Ds[i + 1], GR), lab(str(i + 1), Ds[i + 1], 24, 8, GR, 28)] for i in range(parts - 1)], needle(Cs[0], Cs[1])),
        ('Step 5. Join the marks across AB: mark 1 on the line from A to the last mark on the line from B, mark 2 to the next one, and so on. Use the ruler.' , [seg(Cs[i], Ds[parts - i], OR, 3) for i in range(1, parts)]),
        ('The joining lines cut AB into %d equal parts. Each part is %s ÷ %d = %s cm. Measure with the ruler to check.' % (parts, _n(cm), parts, _n(each)), [tick(mid(Ps[i], Ps[i + 1]), 0) for i in range(parts)] + [W('each part = %s cm' % _n(each), 1090, 180, s=34, c=Y, k='center')]),
    ]))

# ================================================================== polygons: shared geometry
NAMES = 'ABCDEF'; PNAME = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon'}

def walk(sides, angles):
    """corners in cm (paper coordinates, y up): A, then B after sides[0] along the x-axis, turning left at B, C, ... with the given interior angles"""
    pts = [(0.0, 0.0)]; h = 0.0
    for i, s in enumerate(sides):
        p = pts[-1]; pts.append((p[0] + s * math.cos(math.radians(h)), p[1] + s * math.sin(math.radians(h))))
        if i < len(angles): h += 180 - angles[i]
    return pts

def closing(sides, angles):
    """(closing side from the last corner to A in cm, angle at the last corner, angle at A) of a polygon drawn from all its sides but one"""
    pts = walk(sides, angles); A, Z = pts[0], pts[-1]; Y0 = pts[-2]; B0 = pts[1]
    def between(c, p, q):
        a = math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]) - math.atan2(q[1] - c[1], q[0] - c[0])); a = abs(a) % 360
        return min(a, 360 - a)
    return math.hypot(Z[0] - A[0], Z[1] - A[1]), between(Z, Y0, A), between(A, Z, B0)

def _pixels(cm_pts, x0=560, y0=290, maxw=640, maxh=300, umax=66):
    xs, ys = [p[0] for p in cm_pts], [p[1] for p in cm_pts]; u = min(umax, maxw / (max(xs) - min(xs)), maxh / (max(ys) - min(ys))); cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return u, [(x0 + (x - cx) * u, y0 - (y - cy) * u) for x, y in cm_pts]

def _out(p, O, k=34):
    a = ang(O, p); return pol(p, k, a)

def _name(t, p, O, col=Y):
    q = _out(p, O, 34); return [dot(p, col), W(t, q[0], q[1] + 14, s=36, c=col, k='center')]

def _side(t, a, b, O, col=GR):
    m_ = mid(a, b); q = _out(m_, O, 44); return W(t, q[0], q[1] + 10, s=28, c=col, k='center')

def polygon_chain(title, sides, angles, intro, regular=False):
    """a polygon drawn side by side: at each corner the protractor gives the angle and the compasses give the length of the next side; the last side closes the figure"""
    k = len(sides) + 1; cm_pts = walk(sides, angles); u, pts = _pixels(cm_pts); O = (sum(p[0] for p in pts) / k, sum(p[1] for p in pts) / k); nm = NAMES[:k]
    cl, zlast, zA = closing(sides, angles)
    st = [('%s Step 1. Draw a rough sketch first. Then draw %s%s = %s cm with the ruler.' % (intro, nm[0], nm[1], _n(sides[0])), [seg(pts[0], pts[1]), _name(nm[0], pts[0], O), _name(nm[1], pts[1], O), _side('%s cm' % _n(sides[0]), pts[0], pts[1], O)])]
    pend = []
    for i in range(1, k - 1):
        V, prev, nx = pts[i], pts[i - 1], pts[i + 1]; base = ang(V, prev); A_ = angles[i - 1]; a0 = base - A_
        say = 'Step %d. At %s put the protractor centre on %s and its 0 line on %s%s. Mark %s°. Draw a line from %s through the mark. Open the compasses to %s cm and cut this line at %s.' % (i + 1, nm[i], nm[i], nm[i], nm[i - 1], _n(A_), nm[i], _n(sides[i]), nm[i + 1])
        tools = I.protractor(V, base, 130, flip=True, mark=A_)
        if V[1] > 300: tools = tools + needle(V, nx)
        st.append((say, [seg(V, nx, WH), thru(V, sides[i] * u, nx, 7, OR), _name(nm[i + 1], nx, O)] + pend, tools))
        pend = [arc(V, 30, a0, base, PK), W('%s°' % _n(A_), *_in_angle(V, a0, base, 66), s=26, c=PK, k='center'), _side('%s cm' % _n(sides[i]), V, nx, O)]      # written once the protractor has lifted away
    Vz = pts[-1]; Va = pts[0]
    def corner(V, nx, pv, t, col=PK):
        a0, a1 = ang(V, nx), ang(V, pv); a1 = a1 + 360 if a1 < a0 else a1; return [arc(V, 30, a0, a1, col), W(t, *pol(V, 66, (a0 + a1) / 2), s=26, c=col, k='center')]
    st.append(('Step %d. Join %s to %s with the ruler. This is the last side.' % (k, nm[-1], nm[0]), [seg(Vz, Va, OR, 4)] + pend))
    if regular:
        st.append(('All %d sides measure %s cm and all %d angles measure %s degrees, so this is a regular %s. Measure the last side and the last two angles to check your drawing.' % (k, _n(sides[0]), k, _n(angles[0]), PNAME[k]),
                   [_side('%s cm' % _n(sides[0]), Vz, Va, O, OR), corner(Vz, Va, pts[-2], '%s°' % _n(angles[0])), corner(Va, pts[1], Vz, '%s°' % _n(angles[0]))] + [tick(mid(pts[i], pts[(i + 1) % k]), ang(pts[i], pts[(i + 1) % k])) for i in range(k)] + [W('(%d − 2) × 180 ÷ %d = %s°' % (k, k, _n(angles[0])), 1040, 170, s=28, c=Y, k='center')]))
    else:
        st.append(('The figure is complete. Measure the last side: %s%s is about %.1f cm. Measure the angles at %s and %s: they are about %.0f and %.0f degrees. All %d angles add up to %d degrees.' % (nm[-1], nm[0], cl, nm[-1], nm[0], zlast, zA, k, (k - 2) * 180),
                   [_side('≈ %.1f cm' % cl, Vz, Va, O, OR), corner(Vz, Va, pts[-2], '≈%.0f°' % zlast, OR), corner(Va, pts[1], Vz, '≈%.0f°' % zA, OR), W('sum of angles = %d°' % ((k - 2) * 180), 1060, 170, s=26, c=Y, k='center')]))
    return autofit(seq(title, st))

def _in_angle(V, a0, a1, r):
    return pol(V, r, (a0 + a1) / 2)

def regular_chain(k, cm):
    A_ = (k - 2) * 180.0 / k
    return polygon_chain('Regular %s of side %s cm' % (PNAME[k], _n(cm)), [cm] * (k - 1), [A_] * (k - 2), 'One angle of a regular %s is (%d − 2) × 180 ÷ %d = %s degrees.' % (PNAME[k], k, k, _n(A_)), regular=True)

# ================================================================== angle properties of polygons
def angle_sum(k):
    O = (420, 300); R_ = 175; pts = [pol(O, R_, 90 - 360.0 * i / k) for i in range(k)]; S = (k - 2) * 180; ra = 2 * k - 4
    cols = [BL, OR, GR, PK]
    return autofit(seq('Angles of a %s' % PNAME[k], [
        ('Step 1. Draw a %s. It has %d sides and %d angles.' % (PNAME[k], k, k), [PG(pts, WH)] + [dot(p, Y) for p in pts]),
        ('Step 2. From one corner draw lines to all the other corners. The lines cut the %s into %d triangles, which is 2 fewer than the number of sides.' % (PNAME[k], k - 2), [seg(pts[0], pts[i], OR, 3) for i in range(2, k - 1)] + [W('%d − 2 = %d triangles' % (k, k - 2), 960, 180, s=34, c=OR, k='center')]),
        ('Step 3. The angles of each triangle add up to 180 degrees, which is 2 right angles. So the angles of the %s add up to %d × 180 = %d degrees.' % (PNAME[k], k - 2, S), [W('180°', (pts[0][0] + pts[i][0] + pts[i + 1][0]) / 3, (pts[0][1] + pts[i][1] + pts[i + 1][1]) / 3 + 10, s=26, c=cols[i % 4], k='center') for i in range(1, k - 1)] + [W('%d × 180° = %d°' % (k - 2, S), 960, 250, s=34, c=Y, k='center')]),
        ('Step 4. In right angles this is 2 × %d − 4 = %d right angles, and %d × 90 = %d degrees. The number of right angles is twice the number of sides, minus 4.' % (k, ra, ra, S), [W('(2 × %d − 4) right angles' % k, 960, 320, s=30, c=GR, k='center'), W('= %d right angles' % ra, 960, 370, s=30, c=GR, k='center')]),
        ('Step 5. In a regular %s all the angles are equal, so each one is %d ÷ %d = %s degrees.' % (PNAME[k], S, k, _n(S / k)), [W('each = %d ÷ %d = %s°' % (S, k, _n(S / k)), 960, 440, s=30, c=PK, k='center')]),
    ]))

def right_angle_table():
    xs = [250, 520, 760, 1010]; rows = [(3, 'triangle'), (4, 'quadrilateral'), (5, 'pentagon'), (6, 'hexagon')]; top = 170
    head_ = [W(t, xs[i], top, s=30, c=Y, k='center') for i, t in enumerate(['polygon', 'sides n', 'right angles', 'degrees'])] + [LN((90, top + 14), (1150, top + 14), GY)]
    st = [('We can list the angle sum of each polygon. A triangle has 3 sides. Its angles add up to 2 right angles, which is 180 degrees.', head_ + [W('triangle', xs[0], top + 56, s=30, k='center'), W('3', xs[1], top + 56, s=30, k='center'), W('2', xs[2], top + 56, s=30, c=GR, k='center'), W('180°', xs[3], top + 56, s=30, c=OR, k='center')])]
    for j, (k, nm) in enumerate(rows[1:], 2):
        y = top + 56 * j; st.append(('A %s has %d sides. Its angles add up to 2 × %d − 4 = %d right angles, which is %d × 90 = %d degrees.' % (nm, k, k, 2 * k - 4, 2 * k - 4, (k - 2) * 180), [W(nm, xs[0], y, s=30, k='center'), W(str(k), xs[1], y, s=30, k='center'), W(str(2 * k - 4), xs[2], y, s=30, c=GR, k='center'), W('%d°' % ((k - 2) * 180), xs[3], y, s=30, c=OR, k='center')]))
    st.append(('The rule: each extra side adds 2 right angles. For n sides the angles add up to 2n − 4 right angles, which is the same as (n − 2) × 180 degrees.', [BX(160, top + 244, 960, 58, PK), W('sum = (2n − 4) right angles = (n − 2) × 180°', 640, top + 284, s=32, c=PK, k='center')]))
    return seq('Right angles and the number of sides', st)

def exterior(k):
    O = (420, 300); R_ = 150; pts = [pol(O, R_, 90 - 360.0 * i / k) for i in range(k)]; e = 360.0 / k; ink = []
    for i in range(k):
        a, b = pts[i], pts[(i + 1) % k]; h = ang(a, b); ink += [seg(b, pol(b, 76, h), GY, 3), arc(b, 34, h - e, h, PK)]
    return autofit(seq('Exterior angles of a regular %s' % PNAME[k], [
        ('Step 1. Draw a regular %s. Going round it, extend each side in the same direction. The angle between the extended line and the next side is an exterior angle.' % PNAME[k], [PG(pts, WH)] + ink),
        ('Step 2. Walk round the polygon. At each corner you turn through the exterior angle, and by the time you are back at the start you have made one full turn. So the exterior angles add up to 360 degrees.', [W('sum of exterior angles = 360°', 900, 190, s=28, c=Y, k='center')]),
        ('Step 3. A regular %s has %d equal exterior angles, so each one is 360 ÷ %d = %s degrees.' % (PNAME[k], k, k, _n(e)), [W('each = 360 ÷ %d = %s°' % (k, _n(e)), 900, 260, s=30, c=PK, k='center')]),
        ('Step 4. An interior angle and its exterior angle lie on a straight line, so each interior angle is 180 − %s = %s degrees.' % (_n(e), _n(180 - e)), [W('interior = 180 − %s = %s°' % (_n(e), _n(180 - e)), 900, 330, s=30, c=GR, k='center')]),
    ]))

def missing_angle(known, s1=(5, 3, 3)):
    """a true pentagon with the given four angles; the fifth is found from the angle sum"""
    x = 540 - sum(known); ang_ = list(known) + [x]; h = 0.0; hs = []; pts = [(0.0, 0.0)]
    for i in range(5): hs.append(h); h += 180 - ang_[(i) % 5]
    for i in range(3): s = s1[i]; p = pts[-1]; pts.append((p[0] + s * math.cos(math.radians(hs[i])), p[1] + s * math.sin(math.radians(hs[i]))))
    p = pts[-1]; c3, s3, c4, s4 = math.cos(math.radians(hs[3])), math.sin(math.radians(hs[3])), math.cos(math.radians(hs[4])), math.sin(math.radians(hs[4])); det = c3 * s4 - c4 * s3; t = (-p[0] * s4 + p[1] * c4) / det
    pts.append((p[0] + t * c3, p[1] + t * s3))
    u, px = _pixels(pts, 420, 300, 520, 300); O = (sum(q[0] for q in px) / 5, sum(q[1] for q in px) / 5); names = 'ABCDE'; ink = [PG(px, WH)]
    for i in range(5):
        V = px[i]; pv = px[i - 1]; nx = px[(i + 1) % 5]; a0, a1 = ang(V, nx), ang(V, pv); a1 = a1 + 360 if a1 < a0 else a1; ink += _name(names[i], V, O)
        t_ = 'x' if ang_[(i + 1) % 5] == x and False else None
    def lbl(i, t, col):
        V = px[i]; pv = px[i - 1]; nx = px[(i + 1) % 5]; a0, a1 = ang(V, nx), ang(V, pv); a1 = a1 + 360 if a1 < a0 else a1; q = pol(V, 58, (a0 + a1) / 2); return W(t, q[0], q[1] + 9, s=26, c=col, k='center')
    # ang_[i] is the angle at corner i + 1 (B first); the unknown is at A
    labels = [lbl((i + 1) % 5, '%s°' % _n(ang_[i]), PK) for i in range(4)] + [lbl(0, 'x', Y)]
    return autofit(seq('Finding a missing angle in a pentagon', [
        ('A pentagon has angles of %s, %s, %s and %s degrees and one unknown angle x. Step 1. The pentagon has 5 sides, so its angles add up to 2 × 5 − 4 = 6 right angles, which is 540 degrees.' % tuple(_n(v) for v in known), ink + labels + [W('sum = 6 × 90° = 540°', 960, 200, s=32, c=Y, k='center')]),
        ('Step 2. Add the angles that are known: %s + %s + %s + %s = %s degrees.' % (_n(known[0]), _n(known[1]), _n(known[2]), _n(known[3]), _n(sum(known))), [W('known = %s°' % _n(sum(known)), 960, 270, s=32, c=OR, k='center')]),
        ('Step 3. Subtract from the sum: x = 540 − %s = %s degrees.' % (_n(sum(known)), _n(x)), [W('x = 540° − %s° = %s°' % (_n(sum(known)), _n(x)), 960, 340, s=32, c=GR, k='center')]),
    ]))

# ================================================================== regular polygons with compasses
def square_board(cm, u=50):
    A = (440, 420); B_ = (440 + cm * u, 420); r1 = 100; P, Q = (A[0] - r1, 420), (A[0] + r1, 420); r2 = 150; R_ = cc(P, r2, Q, r2)[0]; Dp = (A[0], 420 - cm * u); Cp = (B_[0], Dp[1]); L = cm * u
    return autofit(seq('Square of side %s cm' % _n(cm), [
        ('We construct a square of side %s cm with a ruler and compasses. Step 1. Draw AB = %s cm with the ruler.' % (_n(cm), _n(cm)), [seg(A, B_), named('A', A, -6, 38), named('B', B_, 6, 38), lab('%s cm' % _n(cm), mid(A, B_), 0, 40, GR, 30)]),
        ('Step 2. Construct 90 degrees at A. Extend BA a little to the left. With the point on A cut the line at P and Q. From P and from Q draw wider equal arcs that cross at R. Join A to R.', [DASH(A, (A[0] - 150, 420), GY, 8), thru(A, r1, P, 12), thru(A, r1, Q, 12), thru(P, r2, R_, 18), thru(Q, r2, R_, 18), seg(A, (A[0], 420 - max(L + 40, 190)), WH), RIGHT(A[0], A[1], 24, PK, 1, -1)]),
        ('Step 3. Open the compasses to %s cm. With the point on A, cut the perpendicular at D.' % _n(cm), [thru(A, L, Dp, 8), named('D', Dp, -26, -8)]),
        ('Step 4. Keep %s cm. With the point on B draw an arc above B. With the point on D draw an arc that crosses it. Mark the crossing C.' % _n(cm), [thru(B_, L, Cp, 12), thru(Dp, L, Cp, 12), named('C', Cp, 26, -8)]),
        ('Step 5. Join D to C and B to C with the ruler.', [seg(Dp, Cp, OR, 4), seg(B_, Cp, OR, 4)]),
        ('All four sides are %s cm and all four angles are 90 degrees, so ABCD is a square.' % _n(cm), [tick(mid(A, B_), 0), tick(mid(B_, Cp), 90), tick(mid(Dp, Cp), 0), tick(mid(A, Dp), 90), RIGHT(B_[0], B_[1], 24, PK, -1, -1), RIGHT(Cp[0], Cp[1], 24, PK, -1, 1), RIGHT(Dp[0], Dp[1], 24, PK, 1, 1), W('4 sides of %s cm' % _n(cm), 1040, 200, s=32, c=Y, k='center'), W('4 angles of 90°', 1040, 260, s=32, c=PK, k='center')]),
    ]))

def equilateral_board(cm):
    return dict(C.triangle_sss(cm, cm, cm, 50), title='Equilateral triangle of side %s cm' % _n(cm))

def pentagon_circle(cm=3):
    O = (520, 300); u = 55; R_ = cm * u; pts = [pol(O, R_, 90 - 72 * i) for i in range(5)]; nm = 'ABCDE'; steps_ = []
    steps_.append(('We can draw a regular pentagon inside a circle. Step 1. Draw a circle of radius %s cm with centre O. Draw a radius OA.' % _n(cm), [CI(O[0], O[1], R_, WH), named('O', O, -24, 22), seg(O, pts[0], GR), named('A', pts[0], 0, -18)]))
    steps_.append(('Step 2. A pentagon has 5 equal angles at the centre, each 360 ÷ 5 = 72 degrees. Put the protractor on O with its 0 line on OA. Mark 72 degrees and draw the radius OB.', [seg(O, pts[1], GR), named('B', pts[1], 26, -6), arc(O, 34, 18, 90, PK), W('72°', *pol(O, 66, 54), s=26, c=PK, k='center'), W('360° ÷ 5 = 72°', 1040, 180, s=32, c=Y, k='center')], I.protractor(O, 90, 130, flip=True, mark=72)))
    steps_.append(('Step 3. Measure 72 degrees again from OB, from OC and from OD, and draw the radii. The circle is now cut into 5 equal slices at the points C, D and E.', [[seg(O, pts[i], GR), named(nm[i], pts[i], 26 if pts[i][0] > O[0] else -26, 24)] for i in range(2, 5)]))
    steps_.append(('Step 4. Join A to B, B to C, C to D, D to E and E to A with the ruler. All sides are equal and each angle is 108 degrees, so this is a regular pentagon.', [PG(pts, OR), W('each angle = 108°', 1040, 240, s=30, c=GR, k='center')]))
    return autofit(seq('Regular pentagon in a circle', steps_))

def hexagon_board(cm=3):
    import figboard
    return figboard.hexagon(cm)

def hexagon_pattern(cm=3):
    O = (560, 296); u = 58; r = cm * u; pts = [pol(O, r, 90 - 60 * i) for i in range(6)]
    petals = []
    for i in range(6):
        c = pts[i]; a = ang(c, O); petals.append(arc(c, r, a - 60, a + 60, PK if i % 2 else BL))
    return autofit(seq('A flower pattern from a hexagon', [
        ('Patterns come from the same steps. Step 1. Draw a circle of radius %s cm. Keep the same width and step round the circle to mark the six corners of a regular hexagon.' % _n(cm), [CI(O[0], O[1], r, WH)] + [dot(p, Y) for p in pts], needle(O, pts[1])),
        ('Step 2. Keep the same width. Put the compass point on each mark in turn and draw an arc inside the circle, from one side to the other. Each arc passes through the centre.', petals),
        ('Six petals appear. Join the six marks and you have a regular hexagon around the flower. Such patterns are used on tiles, cloth, windows and in beadwork. Try it and colour your own.', [PG(pts, GR), W('tiles, cloth, windows', 1050, 220, s=26, c=Y, k='center'), W('and beadwork', 1050, 268, s=26, c=Y, k='center')]),
    ]))

# ================================================================== irregular polygons with compasses
def parallelogram(a_, b_, u=55):
    A = (340, 420); Bp = (340 + a_ * u, 420); r = 110; X = (A[0] + r, 420); Y_ = pol(A, r, 60); Dp = pol(A, b_ * u, 60); Cp = (Dp[0] + a_ * u, Dp[1])
    return autofit(seq('Parallelogram %s cm by %s cm' % (_n(a_), _n(b_)), [
        ('We construct a parallelogram ABCD with AB = %s cm, AD = %s cm and angle A = 60 degrees. Step 1. Draw AB = %s cm with the ruler.' % (_n(a_), _n(b_), _n(a_)), [seg(A, Bp), named('A', A, -6, 38), named('B', Bp, 6, 38), lab('%s cm' % _n(a_), mid(A, Bp), 0, 40, GR, 30)]),
        ('Step 2. Construct 60 degrees at A. An arc from A cuts AB, and an arc of the same width from that point cuts the first arc. Draw a line from A through the crossing.', [arc(A, r, -3, 75), thru(X, r, Y_, 22), seg(A, pol(A, b_ * u + 40, 60), WH), arc(A, 44, 0, 60, PK), W('60°', A[0] + 80, A[1] - 26, s=28, c=PK, k='center')]),
        ('Step 3. Open the compasses to %s cm. With the point on A, cut the line at D.' % _n(b_), [thru(A, b_ * u, Dp, 8), named('D', Dp, -26, -8), lab('%s cm' % _n(b_), mid(A, Dp), -56, 0, GR, 30)]),
        ('Step 4. Opposite sides of a parallelogram are equal. With the point on B and the width at %s cm, draw an arc above B. With the point on D and the width at %s cm, cross it at C.' % (_n(b_), _n(a_)), [thru(Bp, b_ * u, Cp, 12), thru(Dp, a_ * u, Cp, 12), named('C', Cp, 26, -8)]),
        ('Step 5. Join D to C and B to C. ABCD is a parallelogram: AB is parallel to DC and AD is parallel to BC. Angle B is 180 − 60 = 120 degrees.', [seg(Dp, Cp, OR, 4), seg(Bp, Cp, OR, 4), chev(A, Bp, PK, 0.3), chev(Dp, Cp, PK, 0.3), W('sum of angles = 360°', 1050, 200, s=26, c=Y, k='center')]),
    ]))

def trapezium(a_, b_, c_, u=55):
    A = (280, 420); Bp = (280 + a_ * u, 420); r = 110; X = (A[0] + r, 420); Y_ = pol(A, r, 60); Dp = pol(A, b_ * u, 60); Cp = (Dp[0] + c_ * u, Dp[1])
    p0 = (A[0] + 30, 420); p1 = (A[0] + 30, Dp[1]); cb = D(Cp, Bp) / u; rul = lambda: I.ruler((p0[0], 462), (p0[0], 142), 8, 40, -1, 40, False)
    return autofit(seq('Trapezium with parallel sides %s cm and %s cm' % (_n(a_), _n(c_)), [
        ('We construct a trapezium ABCD. AB = %s cm and DC = %s cm are parallel, AD = %s cm and angle A = 60 degrees. Step 1. Draw AB = %s cm with the ruler.' % (_n(a_), _n(c_), _n(b_), _n(a_)), [seg(A, Bp), named('A', A, -6, 38), named('B', Bp, 6, 38), lab('%s cm' % _n(a_), mid(A, Bp), 0, 40, GR, 30)]),
        ('Step 2. Construct 60 degrees at A with the compasses and draw a line from A through the crossing. Open the compasses to %s cm and cut this line at D.' % _n(b_), [arc(A, r, -3, 75), thru(X, r, Y_, 22), seg(A, pol(A, b_ * u + 40, 60), WH), thru(A, b_ * u, Dp, 8), named('D', Dp, -26, -8), lab('%s cm' % _n(b_), mid(A, Dp), -56, 0, GR, 30)]),
        ('Step 3. Draw a line through D parallel to AB. Lay the set square on AB, hold a ruler against it and slide the set square up until its edge passes through D. Draw along the edge.', [seg(Dp, (Dp[0] + (c_ + 2) * u, Dp[1]), WH)], I.setsquare(p1, 0, 200) + rul()),
        ('Step 4. Open the compasses to %s cm. With the point on D, cut the parallel line at C.' % _n(c_), [thru(Dp, c_ * u, Cp, 8), named('C', Cp, 10, -18), lab('%s cm' % _n(c_), mid(Dp, Cp), 0, -18, GR, 30)]),
        ('Step 5. Join C to B. ABCD is a trapezium because AB is parallel to DC. Measure the last side: CB is about %.1f cm.' % cb, [seg(Cp, Bp, OR, 4), chev(A, Bp, PK, 0.68), chev(Dp, Cp, PK, 0.72), W('CB ≈ %.1f cm' % cb, 1090, 220, s=30, c=Y, k='center')]),
    ]))

# The irregular polygons of the boards and worked examples: (sides, angles at B, C, ...); closing() gives the side and angles to measure
QUAD = ([6, 4, 5], [100, 110]); PENT = ([5, 3, 4, 3], [110, 120, 100]); HEX = ([5, 3, 3, 4, 2.5], [120, 130, 110, 120])
GARDEN = ([7, 4, 5], [90, 110])
def quad_board(): return polygon_chain('Irregular quadrilateral', QUAD[0], QUAD[1], 'We construct a quadrilateral ABCD with AB = 6 cm, BC = 4 cm, CD = 5 cm, angle B = 100° and angle C = 110°.')
def garden_board(): return polygon_chain('A quadrilateral garden', GARDEN[0], GARDEN[1], 'We draw the garden ABCD with AB = 7 cm, BC = 4 cm, CD = 5 cm, angle B = 90° and angle C = 110°.')
def pent_board(): return polygon_chain('Irregular pentagon', PENT[0], PENT[1], 'We construct a pentagon ABCDE: AB = 5, BC = 3, CD = 4 and DE = 3 cm, angle B = 110°, angle C = 120°, angle D = 100°.')
def hex_board(): return polygon_chain('Irregular hexagon', HEX[0], HEX[1], 'We construct a hexagon ABCDEF from five sides and four angles, one corner at a time.')

# ================================================================== Grade 7: 105° and other multiples of 7.5°
# which pairs of lines to bisect, in order, to reach each angle (0 is the base line; 60 and 120 are stepped round the first arc)
RECIPES = {7.5: [(0, 60), (0, 30), (0, 15)], 15: [(0, 60), (0, 30)], 22.5: [(60, 120), (0, 90), (0, 45)], 37.5: [(60, 120), (0, 90), (0, 60), (30, 45)], 52.5: [(60, 120), (0, 90), (45, 60)], 67.5: [(60, 120), (60, 90), (60, 75)],
           75: [(60, 120), (60, 90)], 82.5: [(60, 120), (60, 90), (75, 90)], 97.5: [(60, 120), (90, 120), (90, 105)], 105: [(60, 120), (90, 120)], 112.5: [(60, 120), (90, 120), (105, 120)]}

def angle_by(target):
    """the angle `target` (a multiple of 7.5°) made only by stepping 60° round an arc and bisecting; every line is exactly where the bisection puts it"""
    plan = RECIPES[target]; wide = any(120 in p for p in plan); A = (520, 450) if wide else (150, 450); r = 200 if wide else 290; Bp = (A[0] + (520 if wide else 900), A[1]); pos = {0: pol(A, r, 0), 60: pol(A, r, 60), 120: pol(A, r, 120)}
    tag = lambda a, R_, col=GY: W('%s°' % _n(a), *pol(A, R_ + 30, a), s=26, c=col, k='center')
    letter = lambda a, t: [dot(pos[a], GR), lab(t, pol(A, r - 34, a + 8), 0, 12, GR, 30)]
    st = [('We construct an angle of %s degrees with a ruler and compasses only. Step 1. Draw a line AB and mark the point A.' % _n(target), [seg((A[0] - 170, A[1]) if wide else A, Bp), named('A', A, -8, 36), named('B', Bp, 4, 36)])]
    st.append(('Step 2. Put the compass point on A and draw a long arc that cuts AB at C and curves up over the top. Keep this width for the next step.', [arc(A, r, -3, 132 if wide else 72), dot(pos[0], GR), lab('C', pos[0], 0, 36, GR, 30)], needle(A, pos[0])))
    if wide: st.append(('Step 3. Keep the same width. Put the point on C and mark the arc at D, which is 60 degrees round. Move the point to D and mark the arc again at E, which is 120 degrees round.', [thru(pos[0], r, pos[60], 12), letter(60, 'D'), thru(pos[60], r, pos[120], 12), letter(120, 'E')], needle(pos[0], pos[60])))
    else: st.append(('Step 3. Keep the same width. Put the point on C and mark the arc at D. This point is 60 degrees round from AB.', [thru(pos[0], r, pos[60], 12), letter(60, 'D')], needle(pos[0], pos[60])))
    k = 4; shown = set()
    for j, (a1, a2) in enumerate(plan):
        P1, P2 = pos[a1], pos[a2]; c_ = D(P1, P2); r2 = max(0.68 * c_, 58); R_ = max(cc(P1, r2, P2, r2), key=lambda p: D(p, A)); new = (a1 + a2) / 2.0; pos[new] = pol(A, r, new); final = (j == len(plan) - 1); col = OR if final else GR
        ink = []
        for a in (a1, a2):
            if a in (60, 120) and a not in shown: shown.add(a); ink += [seg(A, pol(A, r + 66, a), GY, 2), tag(a, r + 66)]
        L = D(A, R_) + (64 if final else 24)
        ink += [thru(P1, r2, R_, 16, col), thru(P2, r2, R_, 16, col), seg(A, pol(A, L, new), col, 4 if final else 3), dot(pos[new], col, 6), tag(new, L, OR if final else GY)]
        between = ('the line AB and the %s° line' % _n(a2)) if not a1 else ('the %s° and %s° lines' % (_n(a1), _n(a2)))
        say = 'Step %d. Bisect the angle between %s. From the two points where these lines cut the first arc, draw equal arcs that cross. Join A to the crossing. This new line is at %s degrees.' % (k, between, _n(new))
        st.append((say, ink, I.compasses(P1, r2, ang(P1, R_), names=False))); k += 1
    how = {7.5: '60° ÷ 2 ÷ 2 ÷ 2 = 7.5°', 15: '60° ÷ 2 ÷ 2 = 15°', 22.5: '90° ÷ 2 ÷ 2 = 22.5°', 37.5: '30° + 7.5° = 37.5°', 52.5: '45° + 7.5° = 52.5°', 67.5: '60° + 7.5° = 67.5°', 75: '60° + 15° = 75°', 82.5: '75° + 7.5° = 82.5°', 97.5: '90° + 7.5° = 97.5°', 105: '90° + 15° = 105°', 112.5: '105° + 7.5° = 112.5°'}[target]
    mult = int(round(target / 7.5))
    last = [arc(A, 54, 0, target, PK), W(how, 1040 if wide else 960, 180, s=30, c=Y, k='center')]
    if target >= 60: last.append(W('%s°' % _n(target), *pol(A, 84, target * 0.42), s=26, c=PK, k='center'))
    st.append(('The angle between AB and the orange line is %s degrees, and %s. It is %d × 7.5 degrees. Check it with a protractor, but use the protractor only for checking.' % (_n(target), how.replace('°', '').replace(' = ', ' equals ').replace('÷', 'divided by').replace('×', 'times'), mult), last))
    return autofit(seq('Constructing %s°' % _n(target), st))

# ================================================================== which board goes with which worked example or topic (Grade 8, topic numbers of m8_4_1)
READ8 = {4: [('set square', parallel_setsquare), ('compasses only', parallel_rhombus), ('shortest', perp_from_point), ('apart', lambda: parallel_distance(4))],
         5: [('5 equal', lambda: divide_equal(10, 5)), ('3 equal', lambda: divide_compass(9, 3)), ('ratio 2 : 3', lambda: divide_ratio(10, 2, 3)), ('ratio 3 : 5', lambda: divide_ratio(8, 3, 5))],
         6: [('sum of the interior angles of a pentagon', lambda: angle_sum(5)), ('regular hexagon', lambda: angle_sum(6)), ('unknown', lambda: missing_angle((110, 120, 100, 90))), ('exterior', lambda: exterior(5))],
         7: [('square', lambda: square_board(5)), ('pentagon', lambda: regular_chain(5, 4)), ('hexagon', lambda: hexagon_board(3)), ('equilateral', lambda: equilateral_board(5))],
         8: [('trapezium', lambda: trapezium(7, 4, 3)), ('garden', garden_board), ('pentagon', pent_board), ('hexagon', hex_board)]}
def read8(t, q):
    low = q.lower()
    for key, f in READ8.get(t, []):
        if key in low: return f()
    return None

BOARDS = {
    4: [perp_at_point, perp_from_point, perp_setsquare, parallel_setsquare, parallel_rhombus, lambda: parallel_distance(3, 50), lambda: parallel_distance(5, 42)],
    5: [lambda: divide_equal(12, 4), lambda: divide_equal(7, 3), lambda: divide_ratio(12, 1, 2), lambda: divide_ratio(9, 2, 1), lambda: divide_compass(8, 4), lambda: divide_compass(10, 5)],
    6: [right_angle_table, lambda: angle_sum(4), lambda: exterior(6), lambda: missing_angle((90, 130, 100, 120))],
    7: [lambda: equilateral_board(4), lambda: square_board(4), lambda: regular_chain(5, 3), pentagon_circle, lambda: regular_chain(6, 2.5), hexagon_pattern],
    8: [quad_board, lambda: parallelogram(6, 4), lambda: parallelogram(5, 3), lambda: trapezium(8, 3, 4)],
}

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for k, fs in BOARDS.items():
        for i, f in enumerate(fs):
            bd = f(); nb = frames(bd, 'b%d_%d' % (k, i), out); print(k, i, bd['title'], len(nb))
    for k, fs in READ8.items():
        for i, (key, f) in enumerate(fs):
            bd = f(); nb = frames(bd, 'r%d_%d' % (k, i), out); print('read', k, key, bd['title'], len(nb))
    for t in sorted(RECIPES):
        bd = angle_by(t); nb = frames(bd, 'g7_%s' % _n(t).replace('.', 'p'), out); print('g7', bd['title'], len(nb))
    print('closing QUAD', closing(*QUAD), 'PENT', closing(*PENT), 'HEX', closing(*HEX), 'GARDEN', closing(*GARDEN))
