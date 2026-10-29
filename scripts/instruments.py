"""Maths instruments drawn on the board: ruler, protractor, pair of compasses, set square.
Every function returns a list of ops marked tmp=True: the instrument is visible during its own beat only (engine28 skips tmp ops when it redraws earlier beats),
so the ink it drew stays on the board but the tool lifts away.  Board units: 1280 x 640, 1 cm = u pixels.
    ruler(a, b, cm, u)                    ruler laid along a -> b with its 0 at a (cm marks, half-cm ticks, mm explained by the caller)
    protractor(c, base, r, flip)          semicircle centred at c; its baseline points along paper angle `base`; flip=True puts the dome on the other side
    compasses(needle, r, ang)             compasses: needle on `needle`, pencil r pixels away at paper angle `ang`
    setsquare(p, ang, size)               set square with its right angle at p, one side along paper angle `ang`
    tools_board()                         the 'Your maths tools' lesson: how to read a ruler, measure and draw angles, set compasses and use a set square"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathboard import *

FILL = 'rgba(255,236,170,.16)'; FILLP = 'rgba(140,200,255,.14)'
def _t(ops):
    for o in ops: o['tmp'] = True
    return ops
def _pol(c, r, a): return (c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a)))
def _ang(c, p): return math.degrees(math.atan2(-(p[1] - c[1]), p[0] - c[0]))

def ruler(a, b, cm=10, u=40, side=1, width=52, label=True, tmp=True):
    """the ruler lies along a -> b on the `side` (+1: the right-hand side of the direction of travel, -1: the left); 0 cm at a"""
    ang = _ang(a, b); d = (math.cos(math.radians(ang)), -math.sin(math.radians(ang))); nrm = (-d[1] * side, d[0] * side)      # side=+1: below a left-to-right line, -1: above
    L = cm * u; p0 = (a[0] - d[0] * 26, a[1] - d[1] * 26); p1 = (a[0] + d[0] * (L + 26), a[1] + d[1] * (L + 26))
    q0 = (p0[0] + nrm[0] * width, p0[1] + nrm[1] * width); q1 = (p1[0] + nrm[0] * width, p1[1] + nrm[1] * width)
    ops = [PG([p0, p1, q1, q0], WH, FILL), LN(a, (a[0] + d[0] * L, a[1] + d[1] * L), GY, width=1)]
    for i in range(int(cm * 2) + 1):
        x = i / 2.0; pt = (a[0] + d[0] * x * u, a[1] + d[1] * x * u); long_ = (i % 2 == 0)
        ln_ = 24 if long_ else 13
        ops.append(LN(pt, (pt[0] + nrm[0] * ln_, pt[1] + nrm[1] * ln_), WH, width=2))
        if long_ and label: ops.append(W(str(int(x)), pt[0] + nrm[0] * (ln_ + 14) , pt[1] + nrm[1] * (ln_ + 14) + 7, s=17, c=WH, k='center'))
    if label: ops.append(W('cm', a[0] + d[0] * (L + 14) + nrm[0] * 34, a[1] + d[1] * (L + 14) + nrm[1] * 34 + 7, s=18, c=Y, k='center'))
    return _t(ops) if tmp else ops

def protractor(c, base=0, r=150, flip=False, mark=None, tmp=True):
    """semicircle on the paper; `base` is the paper angle of its 0 degree line.  flip=False: the dome is on the anticlockwise side of the baseline.
    Marks every 10 degrees (long) and 5 degrees; numbers every 30 degrees.  mark = degrees: a pink arm from the centre through that reading."""
    sgn = 1 if not flip else -1; ops = []
    pts = [_pol(c, r, base + sgn * i) for i in range(0, 181, 6)]
    ops.append(PG(pts + [_pol(c, r * 0.0, base)], WH, FILLP))
    ops.append(LN(_pol(c, r + 10, base), _pol(c, r + 10, base + 180), WH, width=2))
    for deg in range(0, 181, 5):
        a = base + sgn * deg; ln_ = 16 if deg % 10 == 0 else 8
        ops.append(LN(_pol(c, r, a), _pol(c, r - ln_, a), WH, width=2))
        if deg % 30 == 0:
            ops.append(W(str(deg), *_pol(c, r - 38, a), s=17, c=Y, k='center'))
            if r >= 150: ops.append(W(str(180 - deg), *_pol(c, r - 64, a), s=14, c=GY, k='center'))
    ops.append(LN((c[0] - 8, c[1]), (c[0] + 8, c[1]), RD, width=3)); ops.append(LN((c[0], c[1] - 8), (c[0], c[1] + 8), RD, width=3))
    if mark is not None:
        a = base + sgn * mark; ops.append(LN(c, _pol(c, r + 24, a), PK, width=3)); ops.append(DT(*_pol(c, r - 1, a), PK, 6))
    return _t(ops) if tmp else ops

def compasses(needle, r, ang=40, leg=None, tmp=True, names=True):
    """two legs from a hinge: the needle (sharp point) on `needle`, the pencil on the circle of radius r at paper angle `ang`"""
    n = needle; p = _pol(n, r, ang); m = ((n[0] + p[0]) / 2, (n[1] + p[1]) / 2)
    chord = math.hypot(p[0] - n[0], p[1] - n[1]); h = max(96, min(150, chord * 0.7 + 60)); dx, dy = (p[0] - n[0]) / chord, (p[1] - n[1]) / chord
    nx, ny = dy, -dx
    if ny > 0: nx, ny = -nx, -ny                     # the hinge is on the upper side
    H = (m[0] + nx * h, m[1] + ny * h)
    ops = [LN(n, H, GY, width=5), LN(p, H, GY, width=5), CI(H[0], H[1], 8, WH, WH), LN(H, (H[0] + nx * 26, H[1] + ny * 26), WH, width=5),
           DT(n[0], n[1], RD, 5), DT(p[0], p[1], OR, 6)]
    if names: ops += [W('needle', n[0] - 4, n[1] + 34, s=18, c=GY, k='center'), W('pencil', p[0] + 4, p[1] + 34, s=18, c=OR, k='center')]
    return _t(ops) if tmp else ops

def setsquare(p, ang=0, size=170, tmp=True):
    """a 45 degree set square: right angle at p, one short side along paper angle ang, the other 90 degrees anticlockwise from it"""
    a = _pol(p, size, ang); b = _pol(p, size, ang + 90)
    ops = [PG([p, a, b], WH, FILL), LN(p, (p[0] + 14 * math.cos(math.radians(ang)), p[1] - 14 * math.sin(math.radians(ang))), GY, width=1)]
    q1 = _pol(p, 16, ang); q2 = _pol(p, 16, ang + 90); q3 = (q1[0] + q2[0] - p[0], q1[1] + q2[1] - p[1])
    ops += [LN(q1, q3, Y, width=2), LN(q2, q3, Y, width=2)]
    ops.append(W('90°', *_pol(p, 34, ang + 45), s=18, c=Y, k='center'))
    return _t(ops) if tmp else ops

# ------------------------------------------------------------------ the tools lesson
def tools_board():
    u = 52
    A, Bp = (330, 300), (330 + 6 * u, 300)
    beats = []
    def add(say, *ops, clear=False): beats.append(B(say, *ops, clear=clear))
    # 1 the four tools
    t1 = [head('Your maths tools', Y)]
    r0 = (150, 190); t1 += ruler(r0, (r0[0] + 8 * 30, r0[1]), 8, 30, 1, 40, tmp=False) + [W('Ruler', 270, 150, s=34, c=Y, k='center')]
    t1 += protractor((690, 250), 0, 95, tmp=False) + [W('Protractor', 690, 150, s=34, c=Y, k='center')]
    t1 += compasses((1000, 330), 90, 35, tmp=False) + [W('Pair of compasses', 1020, 150, s=34, c=Y, k='center')]
    t1 += setsquare((230, 440), 0, 130, tmp=False) + [W('Set square', 420, 400, s=34, c=Y, k='center')]
    add('These are the four tools for every drawing in mathematics: a ruler for lengths and straight lines, a protractor for angles, a pair of compasses for arcs and circles, and a set square for right angles. Learn to use each one carefully.', *t1, clear=True)
    # 2 ruler: measuring
    add('The ruler. Here is a line AB. To measure it, put the zero mark of the ruler exactly on A. Do not start from the edge of the ruler. Keep the ruler straight along the line.',
        head('The ruler: measuring a line', Y), seg_(A, Bp), dot_(A, 'A', -26), dot_(Bp, 'B', 26), ruler(A, Bp, 8, u, 1, 52), clear=True)
    add('Now look straight down at B. B is on the 6 mark. So the line AB is 6 centimetres long. Each long mark is 1 centimetre. The short mark between two numbers is half a centimetre, and the tiny marks are millimetres: 10 millimetres make 1 centimetre.',
        ruler(A, Bp, 8, u, 1, 52), W('AB = 6 cm', (A[0] + Bp[0]) / 2, 250, s=40, c=GR, k='center'), W('B is on 6', Bp[0], 420, s=30, c=PK, k='center'), LN((Bp[0], 392), (Bp[0], 360), PK, width=3))
    # 3 ruler: drawing
    add('To draw a line of 5 centimetres: draw a small dot for the start and call it P. Put the zero of the ruler on P. Find 5 on the ruler and make a dot there. Call it Q. Join P and Q with a sharp pencil along the edge of the ruler.',
        head('The ruler: drawing a 5 cm line', Y), dot_((330, 300), 'P', -26), ruler((330, 300), (330 + 5 * u, 300), 7, u, 1, 52), dot_((330 + 5 * u, 300), 'Q', 26), seg_((330, 300), (330 + 5 * u, 300)), W('PQ = 5 cm', 330 + 2.5 * u, 250, s=40, c=GR, k='center'), clear=True)
    # 4 protractor: measuring
    C = (560, 420); armA = _pol(C, 330, 50); armB = _pol(C, 330, 0)
    add('The protractor, measuring an angle. Here is an angle ABC. Put the centre mark of the protractor on the corner B. Turn the protractor until its zero line lies exactly along the arm BC.',
        head('The protractor: measuring an angle', Y), seg_(C, armA), seg_(C, armB), dot_(C, 'B', 0, 38), W('A', armA[0] - 10, armA[1] - 16, s=36, c=Y, k='center'), W('C', armB[0] + 24, armB[1] + 8, s=36, c=Y, k='center'), protractor(C, 0, 200), clear=True)
    add('Count from 0 on the arm that lies on the zero line, and follow that same scale round. The other arm BA crosses the scale at 50. So angle ABC is 50 degrees. Always use the scale that starts at 0 on your arm.',
        protractor(C, 0, 200, mark=50), arc_(C, 70, 0, 50, PK), W('50°', *_pol(C, 108, 25), s=34, c=PK, k='center'))
    # 5 protractor: drawing
    C2 = (400, 430)
    add('Drawing an angle of 70 degrees. Draw a line BC. Put the protractor centre on B and its zero line on BC. Find 70 on the scale and make a small dot there.',
        head('The protractor: drawing an angle of 70°', Y), seg_(C2, (C2[0] + 420, C2[1])), dot_(C2, 'B', 0, 38), dot_((C2[0] + 420, C2[1]), 'C', 24, 8), protractor(C2, 0, 190, mark=70)[:], DT(*_pol(C2, 189, 70), Y, 7), clear=True)
    add('Take the protractor away. Use the ruler to join B to the dot. Label the dot A. Angle ABC is 70 degrees.',
        seg_(C2, _pol(C2, 270, 70), YC()), dot_(_pol(C2, 270, 70), 'A', -20, -14), arc_(C2, 80, 0, 70, PK), W('70°', *_pol(C2, 118, 35), s=34, c=PK, k='center'))
    # 6 compasses
    O = (330, 360)
    add('The pair of compasses. First set the opening: put the needle on 0 of the ruler and open the legs until the pencil is on 3. The compasses are now set to 3 centimetres. Do not change this opening while you draw.',
        head('Compasses: setting the opening to 3 cm', Y), ruler(O, (O[0] + 5 * u, O[1]), 6, u, 1, 52), compasses(O, 3 * u, 0), clear=True)
    P0 = (700, 330)
    add('Now draw. Put the needle on the centre P, press gently, and turn the compasses with one hand at the top, so the pencil draws an arc. Every point on the arc is 3 centimetres from P. Turn all the way round to make a circle.',
        head('Compasses: drawing an arc and a circle', Y), dot_(P0, 'P', 0, 38), compasses(P0, 3 * u, 40, names=False), CI(P0[0], P0[1], 3 * u, OR), W('radius = 3 cm', P0[0] + 3 * u + 70, P0[1] + 8, s=30, c=GR, k='center'), clear=True)
    # 7 set square
    S = (400, 430)
    add('The set square has a perfect right angle, 90 degrees. To draw a line at 90 degrees to AB, slide the set square until one short side lies along AB and the right angle touches the point P. Draw along the other short side.',
        head('The set square: a right angle', Y), seg_((250, 430), (700, 430)), dot_(S, 'P', 0, 38), setsquare(S, 0, 190), clear=True)
    add('The new line is at a right angle to AB. We write a small square at the corner, which means 90 degrees. Lines at 90 degrees to each other are perpendicular.',
        seg_(S, (S[0], S[1] - 190), OR), LN((S[0] + 22, S[1]), (S[0] + 22, S[1] - 22), Y, width=3), LN((S[0] + 22, S[1] - 22), (S[0], S[1] - 22), Y, width=3), W('90°', S[0] + 56, S[1] - 40, s=30, c=Y, k='center'))
    add('Remember: ruler for straight lines and lengths, protractor for angles, compasses for arcs and circles, set square for right angles. Always use a sharp pencil, keep the tools still, and check your drawing by measuring it.',
        head('Choosing the right tool', Y), W('length or straight line  →  ruler', 140, 190, s=42, c=BL), W('measure or draw an angle  →  protractor', 140, 270, s=42, c=OR),
        W('arc or circle  →  compasses', 140, 350, s=42, c=GR), W('right angle  →  set square', 140, 430, s=42, c=PK), clear=True)
    return board('Your maths tools', beats)

# little drawing helpers local to this file
def seg_(a, b, col=WH): return LN(a, b, col, width=4)
def YC(): return Y
def dot_(p, name, dx=0, dy=-14, col=Y): return [DT(p[0], p[1], col, 7), W(name, p[0] + dx, p[1] + dy, s=34, c=col, k='center')]
def arc_(c, r, a0, a1, col=PK): return ANG(c[0], c[1], r, a0, a1, col)

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import mathdraw
    out = os.environ.get('RENDER_DIR', '.'); bd = tools_board(); print(mathdraw.render(bd, os.path.join(out, 'tools')))
