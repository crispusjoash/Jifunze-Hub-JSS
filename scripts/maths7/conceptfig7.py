"""Grade 7 Mathematics: a drawn figure on the right of each explanation ('Watch and learn') beat.
FIG[(module, topic, beat)] -> a function returning the ops of the figure; mathspec.build puts the text lines on the left and these ops on the right.
The figure sits in the box x 690..1240, y 135..475 of the 1280 x 640 board."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from mathboard import *
X0, Y0, WD, HT = 700, 140, 530, 330
FL = ['rgba(120,170,255,.45)', 'rgba(255,170,90,.45)', 'rgba(120,230,150,.45)', 'rgba(255,130,190,.45)']
CS = [BL, OR, GR, PK, Y]
def rc(x, y, w, h, c=WH, f=None): return PG([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c, f)
def tx(t, x, y, s=28, c=WH): return W(t, x, y, s=s, c=c, k='center')
def dot(x, y, c=Y, r=8): return DT(x, y, c, r)

def numline(lo, hi, step=1, pts=(), arcs=(), y=310, x0=X0 + 20, w=WD - 40, lab=None):
    P = lambda v: x0 + w * (v - lo) / float(hi - lo); o = [LN((x0 - 10, y), (x0 + w + 10, y), WH, width=3)]
    v = lo
    while v <= hi + 1e-9:
        o += [LN((P(v), y - 8), (P(v), y + 8), WH, width=2), tx(('%g' % v).replace('-', '−'), P(v), y + 38, 24, GY)]; v += step
    for i, (v, l, c) in enumerate(pts): o += [dot(P(v), y, c, 9), tx(l, P(v), y - 34 - (i % 2) * 28, 26, c)]
    for a, b, l, c in arcs: o += [AR((P(a), y - 18), (P(b), y - 18), c, ctrl=((P(a) + P(b)) / 2, y - 80), width=4), tx(l, (P(a) + P(b)) / 2, y - 76, 26, c)]
    return o
def fbars(rows, y=190, dy=80, x0=X0 + 40, w=WD - 90, h=44):
    o = []
    for i, (N, k, l, c) in enumerate(rows):
        yy = y + dy * i
        o += [rc(x0 + w * j / N, yy, w / N, h, WH) for j in range(N)] + [rc(x0 + w * j / N, yy, w / N, h, c, FL[CS.index(c) % 4]) for j in range(k)] + [tx(l, x0 - 28, yy + 32, 24, c)]
    return o
def rect(w, h, wl, hl, grid=None, c=BL, x=None, y=None, sc=None, name=None):
    sc = sc or min(300.0 / w, 220.0 / h); a, b = w * sc, h * sc; x = x if x is not None else X0 + WD / 2 - a / 2; y = y if y is not None else Y0 + 60
    o = [rc(x, y, a, b, c, FL[0])]
    if grid:
        for i in range(1, grid[0]): o.append(LN((x + a * i / grid[0], y), (x + a * i / grid[0], y + b), GY, width=1))
        for j in range(1, grid[1]): o.append(LN((x, y + b * j / grid[1]), (x + a, y + b * j / grid[1]), GY, width=1))
    o += [tx(wl, x + a / 2, y - 12, 26, c), tx(hl, x - 40, y + b / 2 + 8, 26, OR)]
    if name: o.append(tx(name, x + a / 2, y + b / 2 + 8, 28, Y))
    return o
def pv(num, names=None, y=190):
    ds = [ch for ch in num if ch.isdigit()]; n = len(ds); cw = min(70, 520 // max(n, 1)); x = X0 + WD / 2 - cw * n / 2
    nm = names or ['HM', 'TM', 'M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'][9 - n:]
    o = []
    for i, d in enumerate(ds): o += [rc(x + i * cw, y, cw, 90, WH, FL[(((n - i - 1) // 3) % 2) * 1]), tx(d, x + i * cw + cw / 2, y + 62, 40, CS[i % 4]), tx(nm[i], x + i * cw + cw / 2, y - 12, 22, GY)]
    return o
def flow(items, vertical=True, y=150, c=None):
    n = len(items); o = []
    if vertical:
        bh = min(62, 330 // n - 12); gap = (330 - n * bh) / max(1, n - 1) if n > 1 else 0
        for i, t in enumerate(items):
            yy = y + i * (bh + gap); col = (c or CS)[i % len(c or CS)]
            o += [rc(X0 + 30, yy, WD - 60, bh, col), tx(t, X0 + WD / 2, yy + bh * 0.68, 26 if len(t) < 28 else 22, col)]
            if i: o.append(AR((X0 + WD / 2, yy - gap), (X0 + WD / 2, yy), WH, width=3))
    else:
        bw = (WD - 20 * (n - 1)) / n
        for i, t in enumerate(items):
            xx = X0 + i * (bw + 20); col = CS[i % 5]
            o += [rc(xx, 260, bw, 80, col), tx(t, xx + bw / 2, 310, 22 if len(t) > 8 else 26, col)]
            if i: o.append(AR((xx - 20, 300), (xx, 300), WH, width=3))
    return o
def table(head, rows, y=170, colw=None):
    n = len(head); colw = colw or [WD / n] * n; xs = [X0 + sum(colw[:i]) for i in range(n)]; o = []
    for i, h in enumerate(head): o += [rc(xs[i], y, colw[i], 46, WH, FL[0]), tx(h, xs[i] + colw[i] / 2, y + 32, 24, Y)]
    for r, row in enumerate(rows):
        for i, v in enumerate(row): o += [rc(xs[i], y + 46 + r * 46, colw[i], 46, GY), tx(str(v), xs[i] + colw[i] / 2, y + 46 + r * 46 + 32, 24, CS[i % 4])]
    return o
def tape(parts, y=250, total=None, h=60):
    """parts: [(value, label, colour)] drawn to scale across the box; total is bracketed above"""
    s = float(sum(p[0] for p in parts)); x = X0 + 20; w = WD - 40; o = []
    for v, l, c in parts:
        a = w * v / s; o += [rc(x, y, a, h, c, FL[CS.index(c) % 4]), tx(l, x + a / 2, y + h * 0.65, 24, c)]; x += a
    if total: o += [LN((X0 + 20, y - 24), (X0 + WD - 20, y - 24), Y, width=3), tx(total, X0 + WD / 2, y - 36, 28, Y)]
    return o
def rtri(la, lb, lc, y=150, sq=False):
    A, B, C = (X0 + 100, y + 280), (X0 + 420, y + 280), (X0 + 100, y + 60)
    o = [PG([A, B, C], WH), RIGHT(A[0], A[1], 24, OR, 1, -1), tx(la, A[0] - 36, (A[1] + C[1]) / 2 + 8, 28, BL), tx(lb, (A[0] + B[0]) / 2, A[1] + 34, 28, GR), tx(lc, (B[0] + C[0]) / 2 + 40, (B[1] + C[1]) / 2 - 6, 28, PK)]
    return o
def circle(parts=('r', 'd'), cx=X0 + WD / 2, cy=300, R=120):
    o = [CI(cx, cy, R, WH), dot(cx, cy, Y, 7)]
    if 'r' in parts: o += [LN((cx, cy), (cx + R * .7, cy - R * .7), OR, width=4), tx('radius', cx + R * .55, cy - R * .78, 24, OR)]
    if 'd' in parts: o += [LN((cx - R, cy), (cx + R, cy), BL, width=4), tx('diameter', cx - 40, cy + 34, 24, BL)]
    if 'c' in parts: o += [LN((cx - R * .8, cy - R * .6), (cx + R * .8, cy - R * .6), GR, width=4), tx('chord', cx, cy - R * .6 - 12, 24, GR)]
    if 'C' in parts: o += [tx('circumference', cx, cy + R + 36, 26, PK)]
    if 's' in parts: o += [PG([(cx, cy), (cx + R, cy), (cx + R * math.cos(1.0), cy - R * math.sin(1.0))], PK, FL[3]), tx('sector', cx + R * .5, cy - 18, 20, PK)]
    return o
def angle(deg, x=X0 + 140, y=400, r=240, c=PK, lab=None, extra=None):
    a = math.radians(deg); p = (x + r * math.cos(a), y - r * math.sin(a))
    o = [LN((x, y), (x + r, y), WH, width=4), LN((x, y), p, WH, width=4), ARC(x, y, 70, -a, 0, c), tx(lab or '%d°' % deg, x + 100 * math.cos(a / 2) + 18, y - 100 * math.sin(a / 2) + 4, 30, c)]
    return o + (extra or [])
def strline(a, y=380, c1=OR, c2=GR):
    cx = X0 + WD / 2; r = 230; t = math.radians(a)
    return [LN((cx - 260, y), (cx + 260, y), WH, width=4), LN((cx, y), (cx + r * math.cos(t), y - r * math.sin(t)), WH, width=4), ARC(cx, y, 60, -t, 0, c1), ARC(cx, y, 90, -math.pi, -t, c2),
            tx('%d°' % a, cx + 100 * math.cos(t / 2) + 10, y - 70 * math.sin(t / 2), 28, c1), tx('x', cx - 120 * math.cos((math.pi - t) / 2) - 20 if False else cx - 100, y - 50, 30, c2), tx('a + x = 180°', cx, y + 56, 28, Y)]
def around(x=X0 + WD / 2, y=300):
    o = []
    for i, an in enumerate((10, 110, 210)): o.append(LN((x, y), (x + 170 * math.cos(math.radians(an)), y - 170 * math.sin(math.radians(an))), WH, width=3))
    cols = (BL, OR, GR)
    for k, (a0, a1) in enumerate(((10, 110), (110, 210), (210, 370))): o += [ARC(x, y, 50 + 14 * k, -math.radians(a1), -math.radians(a0), cols[k]), tx('abc'[k], x + (90 + 14 * k) * math.cos(math.radians((a0 + a1) / 2)), y - (90 + 14 * k) * math.sin(math.radians((a0 + a1) / 2)) + 8, 28, cols[k])]
    return o + [tx('a + b + c = 360°', x, y + 190, 28, Y)]
def cross(x=X0 + WD / 2, y=290):
    o = []
    for an in (28, 152): o.append(LN((x - 200 * math.cos(math.radians(an)), y + 200 * math.sin(math.radians(an))), (x + 200 * math.cos(math.radians(an)), y - 200 * math.sin(math.radians(an))), WH, width=4))
    return o + [tx('a', x + 110, y + 8, 30, BL), tx('a', x - 110, y + 8, 30, BL), tx('b', x, y - 70, 30, OR), tx('b', x, y + 90, 30, OR), tx('opposite angles are equal', x, y + 190, 26, Y)]
def paral(lab=True):
    x = X0 + WD / 2; o = [LN((X0 + 20, 220), (X0 + WD - 20, 220), BL, width=4), LN((X0 + 20, 390), (X0 + WD - 20, 390), BL, width=4), LN((x - 110, 450), (x + 110, 160), WH, width=4), tx('>>', X0 + WD - 40, 205, 22, BL), tx('>>', X0 + WD - 40, 375, 22, BL)]
    if lab: o += [tx('a', x + 38, 210, 30, OR), tx('a', x - 38, 380, 30, OR), tx('b', x - 38, 250, 30, GR), tx('b', x + 38, 345, 30, GR)]
    return o + [tx('corresponding, alternate: equal', x, 470, 24, Y)]
def cuboid(l, w, h, lb=('l', 'w', 'h'), x=X0 + 130, y=190):
    sc = 20; a, b, d = l * sc, h * sc, w * sc * .7; A = (x, y + b); B = (x + a, y + b); C = (x + a, y); D_ = (x, y); o_ = (d, -d * .6)
    off = lambda p: (p[0] + o_[0], p[1] + o_[1])
    return [PG([A, B, C, D_], WH), LN(D_, off(D_), WH), LN(C, off(C), WH), LN(B, off(B), WH), LN(off(D_), off(C), WH), LN(off(C), off(B), WH), DASH(A, off(A), GY, n=8), tx(lb[0], (A[0] + B[0]) / 2, A[1] + 30, 26, BL), tx(lb[2], A[0] - 24, (A[1] + D_[1]) / 2 + 8, 26, OR), tx(lb[1], C[0] + o_[0] / 2 + 20, C[1] + o_[1] / 2 - 10, 26, GR)]
def cylinder(x=X0 + 200, y=170, R=80, H=190):
    return [OV(x, y, R, 28, WH), OV(x, y + H, R, 28, WH), LN((x - R, y), (x - R, y + H), WH, width=3), LN((x + R, y), (x + R, y + H), WH, width=3), LN((x, y), (x + R, y), OR, width=3), tx('r', x + R / 2, y - 8, 26, OR), LN((x + R + 36, y), (x + R + 36, y + H), GR, width=3), tx('h', x + R + 66, y + H / 2, 26, GR), tx('V = πr²h', x + R + 190, y + H / 2 - 40, 28, Y)]
def thermo(marks, lo=-10, hi=50, step=10, x=X0 + 160):
    y0, y1 = 420, 150; P = lambda v: y0 - (y0 - y1) * (v - lo) / float(hi - lo)
    o = [LN((x, y1 - 10), (x, y0), WH, width=5), LN((x + 30, y1 - 10), (x + 30, y0), WH, width=5), CI(x + 15, y0 + 6, 26, WH)]
    v = lo
    while v <= hi: o += [LN((x - 14, P(v)), (x, P(v)), WH, width=2), tx(('%g' % v).replace('-', '−'), x - 44, P(v) + 8, 20, GY)]; v += step
    for i, (v, l, c) in enumerate(marks): o += [dot(x + 15, P(v), c, 8), LN((x + 36, P(v)), (x + 90, P(v)), c, width=2), W(l, x + 98, P(v) + 8, s=24, c=c)]
    return o
def clock(h, m, cx=X0 + WD / 2, cy=300, R=130):
    o = [CI(cx, cy, R, WH)] + [LN((cx + R * .88 * math.sin(math.radians(30 * i)), cy - R * .88 * math.cos(math.radians(30 * i))), (cx + R * math.sin(math.radians(30 * i)), cy - R * math.cos(math.radians(30 * i))), WH, width=3) for i in range(12)]
    o += [tx(str(n), cx + R * .72 * math.sin(math.radians(30 * n)), cy - R * .72 * math.cos(math.radians(30 * n)) + 8, 22, GY) for n in (12, 3, 6, 9)]
    ah = math.radians(30 * (h % 12) + m / 2.0); am = math.radians(6 * m)
    return o + [LN((cx, cy), (cx + R * .5 * math.sin(ah), cy - R * .5 * math.cos(ah)), OR, width=6), LN((cx, cy), (cx + R * .8 * math.sin(am), cy - R * .8 * math.cos(am)), BL, width=4), dot(cx, cy, Y, 6)]
def bars(vals, labels, y=440, h=250, x=X0 + 50, w=450, c=BL, unit=None):
    mx = max(vals); n = len(vals); bw = w / n * 0.6; o = [LN((x - 10, y), (x + w, y), WH, width=3), LN((x - 10, y), (x - 10, y - h - 10), WH, width=3)]
    for i, v in enumerate(vals):
        bx = x + w / n * i + w / n * 0.2; bh = h * v / float(mx)
        o += [rc(bx, y - bh, bw, bh, CS[i % 4], FL[i % 4]), tx(str(v), bx + bw / 2, y - bh - 8, 22, CS[i % 4]), tx(labels[i], bx + bw / 2, y + 28, 22, GY)]
    return o
def pie(vals, labels, cx=X0 + WD / 2 - 60, cy=300, R=130):
    tot = float(sum(vals)); a = 90.0; o = [CI(cx, cy, R, WH)]
    for i, v in enumerate(vals):
        sw = 360 * v / tot; a1 = a - sw
        pts = [(cx, cy)] + [(cx + R * math.cos(math.radians(a - sw * k / 12.0)), cy - R * math.sin(math.radians(a - sw * k / 12.0))) for k in range(13)]
        m = math.radians(a - sw / 2); o += [PG(pts, CS[i % 4], FL[i % 4]), tx('%d°' % round(sw), cx + R * .6 * math.cos(m), cy - R * .6 * math.sin(m) + 8, 22, WH)]
        o += [rc(cx + R + 40, 200 + 44 * i, 24, 24, CS[i % 4], FL[i % 4]), W(labels[i], cx + R + 74, 222 + 44 * i, s=24, c=CS[i % 4])]
        a = a1
    return o
def balance(l, r, y=330):
    cx = X0 + WD / 2; o = [LN((cx, y), (cx, y + 120), WH, width=6), LN((cx - 90, y + 120), (cx + 90, y + 120), WH, width=8), LN((cx - 220, y - 12), (cx + 220, y - 12), WH, width=5), dot(cx, y - 12, Y, 9)]
    for px, t, c in ((cx - 200, l, BL), (cx + 200, r, OR)): o += [LN((px, y - 12), (px - 60, y + 40), WH, width=2), LN((px, y - 12), (px + 60, y + 40), WH, width=2), rc(px - 90, y + 40, 180, 54, c), tx(t, px, y + 78, 26, c)]
    return o
def polygon(n, x=X0 + WD / 2, y=300, R=140, diag=False, ext=False):
    pts = [(x + R * math.sin(2 * math.pi * i / n), y - R * math.cos(2 * math.pi * i / n)) for i in range(n)]; o = [PG(pts, WH)]
    if diag: o += [LN(pts[0], pts[k], OR, width=3) for k in range(2, n - 1)] + [tx('%d triangles' % (n - 2), x, y + R + 40, 28, Y)]
    if ext: o += [AR(pts[1], (pts[1][0] + (pts[1][0] - pts[0][0]) * .6, pts[1][1] + (pts[1][1] - pts[0][1]) * .6), PK, width=3), tx('exterior', pts[1][0] + 70, pts[1][1] + 10, 24, PK), tx('interior', x, y + 8, 26, BL)]
    return o
def tree(n, a, b, ka, kb):
    o = [tx(str(n), X0 + WD / 2, 190, 40, Y), LN((X0 + WD / 2 - 14, 200), (X0 + WD / 2 - 90, 260), WH, width=3), LN((X0 + WD / 2 + 14, 200), (X0 + WD / 2 + 90, 260), WH, width=3), tx(str(a), X0 + WD / 2 - 100, 290, 36, BL), tx(str(b), X0 + WD / 2 + 100, 290, 36, OR)]
    for base, v, kids in ((X0 + WD / 2 - 100, a, ka), (X0 + WD / 2 + 100, b, kb)):
        if kids: o += [LN((base - 10, 300), (base - 55, 355), WH, width=3), LN((base + 10, 300), (base + 55, 355), WH, width=3), tx(str(kids[0]), base - 62, 385, 34, GR), tx(str(kids[1]), base + 62, 385, 34, GR)]
    return o
def sieve(lo, hi, cols=10):
    ns = list(range(lo, hi + 1)); o = []
    pr = lambda v: v > 1 and all(v % d for d in range(2, int(v ** .5) + 1))
    for i, v in enumerate(ns): cx = X0 + 30 + (i % cols) * 50; cy = 170 + (i // cols) * 52; o += [tx(str(v), cx, cy, 24, GR if pr(v) else GY)] + ([OV(cx, cy - 8, 24, 20, GR)] if pr(v) else [])
    return o
def graph(pts, xl, yl, xmax, ymax, y=450, x=X0 + 50, w=440, h=290, col=BL):
    o = [AR((x, y), (x + w + 20, y), WH, width=3), AR((x, y), (x, y - h - 20), WH, width=3), tx(xl, x + w / 2, y + 40, 24, GY), tx(yl, x + 4, y - h - 34, 24, GY)]
    P = lambda a, b: (x + w * a / float(xmax), y - h * b / float(ymax))
    for i in range(len(pts) - 1): o.append(LN(P(*pts[i]), P(*pts[i + 1]), col, width=4))
    return o + [dot(*P(*p), Y, 7) for p in pts]
def sdt():
    cx = X0 + WD / 2; return [PG([(cx, 160), (cx - 150, 410), (cx + 150, 410)], WH), LN((cx - 75, 285), (cx + 75, 285), WH, width=3), LN((cx, 285), (cx, 410), WH, width=3), tx('D', cx, 255, 44, BL), tx('S', cx - 60, 372, 44, OR), tx('T', cx + 60, 372, 44, GR), tx('cover what you want', cx, 455, 24, Y)]
def bisect():
    x, y = X0 + 100, 420; o = [LN((x, y), (x + 380, y), WH, width=4), LN((x, y), (x + 330, y - 190), WH, width=4), ARC(x, y, 100, -math.radians(30), 0, OR), LN((x, y), (x + 360, y - 105), GR, width=3), tx('equal angles', x + 280, y - 20, 24, GR)]
    return o + [ARC(x, y, 180, -math.radians(30), 0, PK), dot(x + 180, y, PK, 5), dot(x + 156, y - 90, PK, 5)]
def compass_tri():
    A, B = (X0 + 80, 430), (X0 + 380, 430); C = (X0 + 250, 230)
    return [LN(A, B, WH, width=4), ARC(A[0], A[1], 230, -math.radians(52), -math.radians(30), OR), ARC(B[0], B[1], 190, -math.radians(180 - 62), -math.radians(180 - 30), GR), LN(A, C, BL, width=3), LN(B, C, BL, width=3), dot(*C, Y, 8), tx('A', A[0] - 20, A[1] + 8, 26, Y), tx('B', B[0] + 22, B[1] + 8, 26, Y), tx('C', C[0], C[1] - 14, 26, Y)]
def protractor(deg=70):
    cx, cy, R = X0 + WD / 2, 430, 220; o = [ARC(cx, cy, R, -math.pi, 0, WH), LN((cx - R - 20, cy), (cx + R + 20, cy), WH, width=3), dot(cx, cy, Y, 7)]
    for d in range(0, 181, 10): a = math.radians(d); o.append(LN((cx + R * math.cos(a), cy - R * math.sin(a)), (cx + (R - 16) * math.cos(a), cy - (R - 16) * math.sin(a)), WH, width=2))
    for d in (0, 90, 180): a = math.radians(d); o.append(tx(str(d), cx + (R - 40) * math.cos(a), cy - (R - 40) * math.sin(a) + 6, 20, GY))
    a = math.radians(deg); return o + [LN((cx, cy), (cx + (R + 30) * math.cos(a), cy - (R + 30) * math.sin(a)), PK, width=4), tx('%d°' % deg, cx + 60, cy - 50, 28, PK)]
def pictograph(rows, key):
    o = [tx(key, X0 + WD / 2, 160, 24, Y)]
    for i, (nm, k) in enumerate(rows): o += [W(nm, X0 + 20, 222 + 56 * i, s=24, c=GY)] + [CI(X0 + 170 + 44 * j, 214 + 56 * i, 16, CS[i % 4], FL[i % 4]) for j in range(k)]
    return o
def venn(a, b, only_a, only_b, both):
    return [CI(X0 + 200, 300, 120, BL), CI(X0 + 330, 300, 120, OR), tx(only_a, X0 + 140, 300, 24, BL), tx(only_b, X0 + 390, 300, 24, OR), tx(both, X0 + 265, 300, 24, GR), tx(a, X0 + 150, 160, 26, BL), tx(b, X0 + 380, 160, 26, OR)]
def sprd():
    return []
def moneyflow(items): return flow(items, vertical=True)
def elems(lines, y=190, s=26):
    return [W(l, X0 + 10, y + 52 * i, s=s, c=CS[i % 5]) for i, l in enumerate(lines)]

C_ = BL; O_ = OR; G_ = GR; P_ = PK
FIG = {}
def reg(mid, t, j, f): FIG[(mid, t, j)] = f
R = reg
# ---------------------------------------------------------------- 1.1
R('1-1', 1, 1, lambda: pv('4592360')); R('1-1', 1, 2, lambda: pv('4592360') + [tx('9 × 10 000 = 90 000', X0 + WD / 2, 380, 30, GR), AR((X0 + 265, 300), (X0 + 265, 350), GR)])
R('1-1', 1, 3, lambda: numline(0, 10, 1, [(4.58, '4 582 000', BL), (4.57, '', OR)] if False else [(3, 'smaller', OR), (7, 'bigger', BL)], [(3, 7, '<  >', Y)])); R('1-1', 1, 4, lambda: tape([(3, '3 000 000', BL), (2, '400 000', OR), (1, '5 000', GR), (1, '70', PK)], 260, '3 405 070'))
R('1-1', 2, 1, lambda: table(['group', 'name'], [['3', 'million'], ['450', 'thousand'], ['207', 'ones']], 190)); R('1-1', 2, 2, lambda: [rc(X0 + 20, 190, WD - 40, 190, WH), tx('PAY  twenty-four thousand', X0 + WD / 2, 245, 24, BL), tx('five hundred shillings only', X0 + WD / 2, 285, 24, BL), tx('Sh 24 500', X0 + WD - 90, 345, 30, GR), LN((X0 + 40, 360), (X0 + 300, 360), GY, width=2)])
R('1-1', 2, 3, lambda: pv('125600')[:0] + table(['figures', 'groups of 3'], [['125 600', '125 | 600'], ['Sh', 'words']], 200))
R('1-1', 3, 1, lambda: numline(6400, 6600, 50, [(6482, '6 482', OR)], [(6482, 6500, 'nearer', GR)])); R('1-1', 3, 2, lambda: numline(3457000, 3459000, 1000, [(3457891, '3 457 891', OR)], [(3457891, 3458000, '→ 3 458 000', GR)]) if False else numline(3456, 3459, 1, [(3457.891, '3 457 891', OR)], [(3457.891, 3458, '3 458 000', GR)], lab=None))
R('1-1', 3, 3, lambda: flow(['4 872 → 5 000', '3 129 → 3 000', 'estimate 8 000', 'exact 8 001'], c=[BL, OR, GR, PK]))
R('1-1', 4, 1, lambda: sieve(1, 30, 6)); R('1-1', 4, 2, lambda: sieve(1, 40, 8)); R('1-1', 4, 3, lambda: venn('natural', 'whole', '1, 2, 3 …', '0', 'primes inside'))
R('1-1', 5, 1, lambda: flow(['brackets ( )', '× and ÷', '+ and −', 'left to right'], c=[BL, OR, GR, PK])); R('1-1', 5, 2, lambda: [rc(X0 + 20 + 100 * i, 250, 80, 60, CS[i % 4]) for i in range(4)] + [tx(v, X0 + 60 + 100 * i, 290, 28, CS[i % 4]) for i, v in enumerate(['4', '9', '14', '19'])] + [tx('+5', X0 + 120 + 100 * i, 230, 26, GR) for i in range(3)])
R('1-1', 5, 3, lambda: [rc(X0 + 20 + 100 * i, 250, 80, 60, CS[i % 4]) for i in range(4)] + [tx(v, X0 + 60 + 100 * i, 290, 28, CS[i % 4]) for i, v in enumerate(['5', '9', '13', '17'])] + [tx('+4', X0 + 120 + 100 * i, 230, 26, GR) for i in range(3)] + [tx('nth term = 4n + 1', X0 + WD / 2, 380, 30, Y)])
R('1-1', 5, 4, lambda: flow(['B  brackets', 'O  of', 'D M  divide, multiply', 'A S  add, subtract'], c=[BL, OR, GR, PK]))
# ---------------------------------------------------------------- 1.2
R('1-2', 1, 1, lambda: table(['test', 'rule'], [['2', 'last digit even'], ['5', 'ends 0 or 5'], ['3', 'digit sum ÷ 3'], ['9', 'digit sum ÷ 9']], 160, [130, 400])); R('1-2', 1, 2, lambda: table(['test', 'rule'], [['4', 'last 2 digits'], ['8', 'last 3 digits'], ['6', '2 and 3'], ['11', 'alternate sums']], 160, [130, 400]))
R('1-2', 1, 3, lambda: [tx('1 3 8 6', X0 + WD / 2, 220, 56, WH), tx('1 + 3 + 8 + 6 = 18', X0 + WD / 2, 300, 34, BL), tx('18 ÷ 9 = 2', X0 + WD / 2, 360, 34, GR), tx('so 1 386 divides by 9', X0 + WD / 2, 420, 28, Y)])
R('1-2', 2, 1, lambda: table(['÷', 'result'], [['60 ÷ 2', '30'], ['30 ÷ 2', '15'], ['15 ÷ 3', '5'], ['5 ÷ 5', '1']], 170, [260, 270])); R('1-2', 2, 2, lambda: tree(84, 4, 21, (2, 2), (3, 7))); R('1-2', 2, 3, lambda: tree(60, 6, 10, (2, 3), (2, 5)))
R('1-2', 3, 1, lambda: venn('24 = 2³ × 3', '36 = 2² × 3²', '2', '3', '2 × 2 × 3')); R('1-2', 3, 2, lambda: venn('24', '36', '2', '3', '2 · 2 · 3')); R('1-2', 3, 3, lambda: table(['÷', '12', '18'], [['2', '6', '9'], ['2', '3', '9'], ['3', '1', '3'], ['3', '1', '1']], 170, [130, 200, 200]))
R('1-2', 4, 1, lambda: tape([(2, '2 pencils', BL), (3, '3 erasers', OR)], 240, 'one pack') + [tx('12 packs', X0 + WD / 2, 380, 32, GR)]); R('1-2', 4, 2, lambda: numline(0, 72, 12, [(36, 'together', GR)], []) + [dot(X0 + 20 + (WD - 40) * 12 / 72.0 * i, 220, BL, 6) for i in range(7)] + [dot(X0 + 20 + (WD - 40) * 18 / 72.0 * i, 180, OR, 6) for i in range(5)])
# ---------------------------------------------------------------- 1.3
R('1-3', 1, 1, lambda: fbars([(12, 8, '2/3', BL), (12, 9, '3/4', OR)])); R('1-3', 1, 2, lambda: fbars([(10, 5, '1/2', BL), (10, 6, '3/5', OR), (10, 7, '7/10', GR)], dy=70)); R('1-3', 1, 3, lambda: fbars([(2, 1, '1/2', BL), (4, 2, '2/4', OR), (6, 3, '3/6', GR)], dy=70))
R('1-3', 2, 1, lambda: fbars([(12, 4, '1/3', BL), (12, 3, '1/4', OR), (12, 7, '7/12', GR)], dy=70)); R('1-3', 2, 2, lambda: fbars([(8, 8, '2', BL), (8, 4, '1/2', OR)], dy=70) + [tx('2 1/2 + 1 3/4 = 4 1/4', X0 + WD / 2, 400, 26, Y)]); R('1-3', 2, 3, lambda: fbars([(12, 9, '2 9/12', BL), (12, 10, '1 10/12', OR)], dy=70) + [tx('= 4 7/12', X0 + WD / 2, 380, 30, GR)])
R('1-3', 3, 1, lambda: [rc(X0 + 130, 150, 270, 270, WH)] + [LN((X0 + 130 + 270 * i / 4, 150), (X0 + 130 + 270 * i / 4, 420), GY, width=1) for i in range(1, 4)] + [LN((X0 + 130, 150 + 270 * j / 3), (X0 + 400, 150 + 270 * j / 3), GY, width=1) for j in range(1, 3)] + [rc(X0 + 130, 150, 270 * .75, 270 * 2 / 3, GR, FL[2]), tx('3/4 × 2/3 = 1/2', X0 + 265, 455, 28, Y)])
R('1-3', 3, 2, lambda: fbars([(2, 1, '1 1/2', BL), (3, 2, '2 2/3', OR)], dy=80) + [tx('3/2 × 8/3 = 4', X0 + WD / 2, 380, 30, GR)]); R('1-3', 3, 3, lambda: fbars([(5, 3, '3/5 of 250', BL)], y=230) + [tx('250 ÷ 5 = 50 each', X0 + WD / 2, 330, 28, Y), tx('50 × 3 = 150', X0 + WD / 2, 380, 30, GR)])
R('1-3', 4, 1, lambda: flow(['3/4', 'flip  →  4/3', '3/4 × 4/3 = 1'], c=[BL, OR, GR])); R('1-3', 4, 2, lambda: [tx('3/4 ÷ 2/5', X0 + WD / 2, 200, 40, WH), AR((X0 + WD / 2, 215), (X0 + WD / 2, 265), OR), tx('3/4 × 5/2', X0 + WD / 2, 310, 40, OR), AR((X0 + WD / 2, 325), (X0 + WD / 2, 375), GR), tx('= 15/8 = 1 7/8', X0 + WD / 2, 420, 36, GR)])
R('1-3', 4, 3, lambda: flow(['1/2 + 1/3 × 3/4', '× first: 1/3 × 3/4 = 1/4', '1/2 + 1/4', '= 3/4'], c=[BL, OR, GR, PK])); R('1-3', 5, 1, lambda: numline(0, 3, .5, [(0.5, '1/2', BL), (1, '1', OR), (1.5, '1 1/2', GR), (2, '2', PK)], [(0.5, 1, '+1/2', GR), (1, 1.5, '+1/2', GR), (1.5, 2, '+1/2', GR)]))
R('1-3', 5, 2, lambda: fbars([(12, 4, 'maize 1/3', BL), (12, 3, 'beans 1/4', OR)], dy=70) + [tx('left: 5/12', X0 + WD / 2, 380, 30, GR)])
# ---------------------------------------------------------------- 1.4
R('1-4', 1, 1, lambda: table(['6', '.', '3', '8', '4'], [['ones', '', '1/10', '1/100', '1/1000']], 200, [100, 50, 120, 130, 130])); R('1-4', 1, 2, lambda: tape([(6, '6', BL), (3, '0.3', OR), (.8, '0.08', GR), (.4, '0.004', PK)], 250, '6.384'))
R('1-4', 1, 3, lambda: table(['number', 'compare'], [['0.35 = 0.350', '>'], ['0.305', ''], ['3/8 = 0.375', '÷']], 190, [320, 210]))
R('1-4', 2, 1, lambda: flow(['2.4 × 3', '24 × 3 = 72', '1 decimal place', '= 7.2'], c=[BL, OR, GR, PK])); R('1-4', 2, 2, lambda: flow(['1.5 × 0.4', '15 × 4 = 60', '1 + 1 = 2 decimal places', '= 0.60 = 0.6'], c=[BL, OR, GR, PK]))
R('1-4', 2, 3, lambda: table(['× 10', '× 100', '× 1 000'], [['36.2', '362', '3 620'], ['point right 1', 'right 2', 'right 3']], 190, [170, 170, 190])); R('1-4', 3, 1, lambda: flow(['7.5 ÷ 5', '75 ÷ 5 = 15', 'point stays above', '= 1.5'], c=[BL, OR, GR, PK]))
R('1-4', 3, 2, lambda: flow(['2.4 ÷ 0.06', '× 100 both', '240 ÷ 6', '= 40'], c=[BL, OR, GR, PK])); R('1-4', 3, 3, lambda: table(['÷ 10', '÷ 100', '÷ 1 000'], [['4.56', '0.456', '0.0456'], ['point left 1', 'left 2', 'left 3']], 190, [170, 170, 190]))
R('1-4', 4, 1, lambda: tape([(1, '1 kg', BL), (1, '1 kg', BL), (.5, '½ kg', OR)], 240, '2.5 kg') + [tx('2.5 × 130 = Sh 325', X0 + WD / 2, 380, 30, GR)]); R('1-4', 4, 2, lambda: tape([(1.2, '1.2', BL), (1.2, '1.2', BL), (1.2, '1.2', BL), (1.2, '1.2', BL), (2.4, '2.4 left', GR)], 250, '7.2 m'))
R('1-4', 4, 3, lambda: flow(['2.5 + 1.5 × 2 − 0.5', '= 2.5 + 3 − 0.5', '= 5'], c=[BL, OR, GR]))
# ---------------------------------------------------------------- 1.5
R('1-5', 1, 1, lambda: rect(9, 9, '9', '9', (9, 9), name='81')); R('1-5', 1, 2, lambda: [rc(X0 + 120, 160, 270, 270, WH)] + [LN((X0 + 120 + 270 * 20 / 23.0, 160), (X0 + 120 + 270 * 20 / 23.0, 430), BL, width=3), LN((X0 + 120, 160 + 270 * 20 / 23.0), (X0 + 390, 160 + 270 * 20 / 23.0), BL, width=3), tx('20 × 20 = 400', X0 + 235, 300, 24, BL), tx('20 × 3', X0 + 440, 270, 22, OR), tx('3 × 3', X0 + 440, 420, 22, GR), tx('23² = 529', X0 + 265, 465, 28, Y)])
R('1-5', 1, 3, lambda: [rc(X0 + 30 + 80 * i - (0), 400 - (i + 1) * 40, (i + 1) * 40 * 0 + 60, (i + 1) * 40, CS[i % 4], FL[i % 4]) for i in range(6)] + [tx(str((i + 1) ** 2), X0 + 60 + 80 * i, 385 - (i + 1) * 40, 24, CS[i % 4]) for i in range(6)])
R('1-5', 2, 1, lambda: tree(144, 12, 12, (3, 4), (3, 4))); R('1-5', 2, 2, lambda: rect(4, 4, '4/5', '4/5', (5, 5), name='16/25')); R('1-5', 2, 3, lambda: flow(['prime factors', 'division method', 'calculator √'], c=[BL, OR, GR])); R('1-5', 2, 4, lambda: numline(3, 6, 1, [(4.47, '√20', OR)], [(4, 5, '4 < √20 < 5', GR)]))
R('1-5', 3, 1, lambda: rect(14, 14, '14 m', '14 m', None, name='196 m²')); R('1-5', 3, 2, lambda: rect(20, 20, '20', '20', (10, 10), name='400')); R('1-5', 3, 3, lambda: rect(12, 12, '12 m', '12 m', None, name='144 m²'))
# ---------------------------------------------------------------- 2.1
R('2-1', 1, 1, lambda: tape([(1, 'b', BL)] * 5, 250, '5b')); R('2-1', 1, 2, lambda: flow(['3n + 2', 'm − 4', 'y ÷ 2', '200x + 100y'], c=[BL, OR, GR, PK]))
R('2-1', 1, 3, lambda: table(['word', 'in 3x + 5'], [['variable', 'x'], ['coefficient', '3'], ['constant', '5'], ['terms', '3x, 5']], 170, [260, 270]))
R('2-1', 2, 1, lambda: [rc(X0 + 30 + 62 * i, 190, 52, 52, BL, FL[0]) for i in range(3)] + [rc(X0 + 30 + 62 * i, 260, 52, 52, OR, FL[1]) for i in range(5)] + [tx('x', X0 + 56 + 62 * i, 224, 26, BL) for i in range(3)] + [tx('x', X0 + 56 + 62 * i, 294, 26, OR) for i in range(5)] + [tx('3x + 5x = 8x', X0 + WD / 2, 390, 32, GR)])
R('2-1', 2, 2, lambda: flow(['5a + 3b − 2a + 4b', 'group a: 5a − 2a = 3a', 'group b: 3b + 4b = 7b', '= 3a + 7b'], c=[BL, OR, GR, PK])); R('2-1', 2, 3, lambda: rect(5, 3, 'x + 2', '3', None, name='3x + 6') + [LN((X0 + WD / 2 - 75, 200), (X0 + WD / 2 - 75, 300), WH, width=2)])
R('2-1', 3, 1, lambda: flow(['fare = 100 + 50k', 'k = 8', '100 + 50 × 8', '= Sh 500'], c=[BL, OR, GR, PK])); R('2-1', 3, 2, lambda: rect(9, 4, 'l = 9', 'w = 4', None, name='P = 2l + 2w')); R('2-1', 3, 3, lambda: flow(['P = 2(l + w)', 'l = 8, w = 5', 'P = 2 × 13', 'P = 26'], c=[BL, OR, GR, PK]))
# ---------------------------------------------------------------- 2.2
R('2-2', 1, 1, lambda: balance('x + 5', '12')); R('2-2', 1, 2, lambda: balance('3n + 4', '19')); R('2-2', 2, 1, lambda: balance('x + 5', '12') + [tx('− 5 both sides', X0 + WD / 2, 480, 26, Y)]); R('2-2', 2, 2, lambda: balance('2x + 3', '15'))
R('2-2', 2, 3, lambda: balance('3(x − 2)', '12')); R('2-2', 2, 4, lambda: balance('x', '7') + [tx('same to both sides', X0 + WD / 2, 480, 26, Y)]); R('2-2', 3, 1, lambda: balance('100 − 3b', '25')); R('2-2', 3, 2, lambda: tape([(1, 'x', BL), (1, 'x + 4', OR)], 250, '28'))
# ---------------------------------------------------------------- 2.3
R('2-3', 1, 1, lambda: table(['symbol', 'meaning'], [['<', 'less than'], ['>', 'greater than'], ['≤', 'at most'], ['≥', 'at least']], 160, [150, 380])); R('2-3', 1, 2, lambda: numline(-4, 8, 1, [(-3, '−3', BL), (1, '1', BL), (2, '2', OR), (7, '7', OR)], [(2, 7, '7 > 2', GR)]))
R('2-3', 2, 1, lambda: numline(0, 10, 1, [(6, 'x > 6', BL)], [(6, 9, 'x > 6', BL)]) if False else numline(4, 12, 1, [(6, 'x > 6', BL)], [(6, 11, '', BL)])); R('2-3', 2, 2, lambda: numline(0, 10, 1, [(5, '', OR)], [(5, 10, 'x > 5', GR)])); R('2-3', 2, 3, lambda: numline(0, 10, 1, [(4, '', OR)], [(4, 9, 'x > 4', GR)]))
R('2-3', 3, 1, lambda: numline(0, 6, 1, [(3, 'x > 3', BL)], [(3, 6, '', BL)]) + [CI(X0 + 20 + (WD - 40) / 2, 310, 10, BL)]); R('2-3', 3, 2, lambda: numline(-3, 6, 1, [(-1, 'x ≥ −1', GR)], [(-1, 6, '', GR)]))
R('2-3', 4, 1, lambda: numline(0, 9, 1, [(2, '2', OR), (7, '7', OR)], [(2, 7, '2 < x ≤ 7', GR)])); R('2-3', 4, 2, lambda: numline(0, 9, 1, [(2, 'open', OR), (7, 'closed', GR)], [(2, 7, 'between', GR)]))
R('2-3', 5, 1, lambda: numline(0, 12, 2, [(10, 'p ≤ 10', BL)], [(0, 10, 'lift', BL)])); R('2-3', 5, 2, lambda: numline(0, 16, 2, [(13, 'n ≤ 13', GR)], [(0, 13, '', GR)]))
# ---------------------------------------------------------------- 3.1
R('3-1', 1, 1, lambda: rtri('side', 'side', 'hypotenuse')); R('3-1', 1, 2, lambda: rtri('5', '12', '13 (hyp.)')); R('3-1', 2, 1, lambda: rtri('3', '4', '5') + [tx('9 + 16 = 25', X0 + 380, 190, 28, Y)]); R('3-1', 2, 2, lambda: rtri('a', 'b', 'c') + [tx('c² = a² + b²', X0 + 380, 190, 30, Y)])
R('3-1', 3, 1, lambda: rtri('6', '8', 'c = ?')); R('3-1', 3, 2, lambda: rtri('h = ?', '5 m', '13 m (ladder)')); R('3-1', 3, 3, lambda: table(['a', 'b', 'c'], [[3, 4, 5], [5, 12, 13], [8, 15, 17]], 190, [175, 175, 180]))
# ---------------------------------------------------------------- 3.2
R('3-2', 1, 1, lambda: flow(['km', 'm  × 1 000', 'cm  × 100', 'mm  × 10'], c=[BL, OR, GR, PK])); R('3-2', 1, 2, lambda: table(['change', 'rule'], [['m → cm', '× 100'], ['m → km', '÷ 1 000'], ['hm → m', '× 100']], 190, [260, 270])); R('3-2', 1, 3, lambda: flow(['ruler', 'tape measure', 'trundle wheel'], c=[BL, OR, GR]))
R('3-2', 2, 1, lambda: tape([(2.4, '2 m 40 cm', BL), (1.85, '1 m 85 cm', OR)], 250, '4 m 25 cm')); R('3-2', 2, 2, lambda: tape([(1.25, '1.25 m', BL)] * 3, 250, '3.75 m'))
R('3-2', 3, 1, lambda: rect(12, 5, '12 cm', '5 cm', None, name='P = 34 cm')); R('3-2', 3, 2, lambda: [PG([(X0 + 60, 400), (X0 + 440, 400), (X0 + 300, 180)], WH), tx('7', X0 + 160, 320, 28, BL), tx('9', X0 + 250, 430, 28, OR), tx('11', X0 + 420, 280, 28, GR), tx('7 + 9 + 11 = 27', X0 + 260, 470, 26, Y)])
R('3-2', 3, 3, lambda: [PG([(X0 + 60, 180), (X0 + 330, 180), (X0 + 330, 300), (X0 + 440, 300), (X0 + 440, 420), (X0 + 60, 420)], WH), tx('add the outside edges', X0 + 250, 470, 26, Y)])
R('3-2', 4, 1, lambda: circle(('d', 'C')) + [tx('C = πd', X0 + WD / 2, 470, 28, Y)]); R('3-2', 4, 2, lambda: circle(('r', 'd')) + [tx('C = πd = 2πr', X0 + WD / 2, 470, 28, Y)]); R('3-2', 4, 3, lambda: circle(('d', 'C')) + [tx('C ÷ d ≈ 3.14', X0 + 90, 190, 26, Y)])
# ---------------------------------------------------------------- 3.3
R('3-3', 1, 1, lambda: rect(10, 10, '100 cm', '100 cm', (10, 10), name='1 m² = 10 000 cm²')); R('3-3', 1, 2, lambda: rect(10, 10, '100 m', '100 m', None, name='1 ha = 10 000 m²'))
R('3-3', 2, 1, lambda: rect(12, 7, '12 m', '7 m', (12, 7), name='84 m²')); R('3-3', 2, 2, lambda: [PG([(X0 + 60, 400), (X0 + 460, 400), (X0 + 380, 200), (X0 + 160, 200)], WH), tx('b = 12', X0 + 260, 440, 24, BL), tx('a = 8', X0 + 270, 190, 24, OR), DASH((X0 + 160, 200), (X0 + 160, 400), GR, n=8), tx('h = 5', X0 + 120, 310, 24, GR)])
R('3-3', 2, 3, lambda: [PG([(X0 + 60, 400), (X0 + 400, 400), (X0 + 180, 200)], WH), DASH((X0 + 180, 200), (X0 + 180, 400), OR, n=8), tx('b = 10', X0 + 230, 440, 24, BL), tx('h = 6', X0 + 150, 310, 24, OR), tx('A = ½ × b × h', X0 + 420, 250, 26, Y)])
R('3-3', 3, 1, lambda: circle(('r', 's')) + [tx('A = πr²', X0 + WD / 2, 470, 28, Y)]); R('3-3', 3, 2, lambda: circle(('r',)) + [tx('A = πr² = 154 cm²', X0 + WD / 2, 470, 28, Y)])
R('3-3', 4, 1, lambda: [rc(X0 + 60, 170, 360, 240, OR), rc(X0 + 120, 220, 240, 140, BL, FL[0]), tx('inner', X0 + 240, 300, 26, BL), tx('border', X0 + 240, 205, 24, OR)]); R('3-3', 4, 2, lambda: [rc(X0 + 60, 260, 300, 150, BL, FL[0]), PG([(X0 + 60, 260), (X0 + 360, 260), (X0 + 210, 150)], OR, FL[1]), tx('rectangle', X0 + 210, 345, 24, BL), tx('triangle', X0 + 210, 225, 22, OR)])
# ---------------------------------------------------------------- 3.4
R('3-4', 1, 1, lambda: cuboid(5, 5, 5, ('1 m', '1 m', '1 m')) + [tx('1 m³', X0 + WD / 2, 400, 30, Y)]); R('3-4', 1, 2, lambda: flow(['m³', '× 1 000 000', 'cm³'], vertical=False))
R('3-4', 2, 1, lambda: cuboid(8, 5, 5, ('l', 'w', 'h')) + [tx('V = l × w × h', X0 + WD / 2, 410, 28, Y)]); R('3-4', 2, 2, lambda: cylinder()); R('3-4', 2, 3, lambda: cuboid(8, 5, 6, ('4', '3', '2')) + [tx('4 × 3 × 2 = 24 cubes', X0 + WD / 2, 410, 26, Y)])
R('3-4', 3, 1, lambda: cuboid(7, 7, 7, ('10 cm', '10 cm', '10 cm')) + [tx('1 litre = 1 000 cm³', X0 + WD / 2, 410, 28, Y)]); R('3-4', 3, 2, lambda: flow(['litres', '× 1 000', 'cm³'], vertical=False)); R('3-4', 3, 3, lambda: table(['1 l', '1 ml', '1 m³'], [['1 000 ml', '1 cm³', '1 000 l']], 220, [170, 170, 190]))
R('3-4', 4, 1, lambda: cuboid(10, 7, 6, ('50', '40', '30')) + [tx('60 000 cm³ = 60 l', X0 + WD / 2, 420, 28, GR)]); R('3-4', 4, 2, lambda: tape([(12, '12 l', BL), (12, '12 l', BL), (12, '12 l', BL), (12, '…', GR)], 250, '600 l in 50 min'))
# ---------------------------------------------------------------- 3.5
R('3-5', 1, 1, lambda: flow(['1 h = 60 min', '1 min = 60 s', '2 h = 120 min'], c=[BL, OR, GR])); R('3-5', 1, 2, lambda: clock(3, 30)); R('3-5', 1, 3, lambda: clock(15, 25) + [tx('15:25', X0 + WD / 2, 470, 28, Y)])
R('3-5', 2, 1, lambda: sdt()); R('3-5', 2, 2, lambda: sdt()); R('3-5', 2, 3, lambda: sdt())
R('3-5', 3, 1, lambda: flow(['km/h', '× 5/18', 'm/s'], vertical=False)); R('3-5', 3, 2, lambda: flow(['m/s', '× 18/5', 'km/h'], vertical=False))
R('3-5', 4, 1, lambda: numline(8, 14, 1, [(8, '08:00', PK), (14, '14:00', GR)], [(8, 14, '6 h', OR)])); R('3-5', 4, 2, lambda: tape([(2, '60 km, 2 h', BL), (2, '120 km, 2 h', OR)], 250, 'average ≠ mean of speeds')); R('3-5', 4, 3, lambda: tape([(1, '60 km, 1 h', BL), (3, '120 km, 3 h', OR)], 250, '180 km in 4 h = 45 km/h'))
# ---------------------------------------------------------------- 3.6
R('3-6', 1, 1, lambda: thermo([(-5, 'cold', BL), (15, 'cool', GR), (25, 'warm', OR), (40, 'hot', PK)])); R('3-6', 1, 2, lambda: thermo([(-5, 'Mt Kenya', BL), (18, 'Nakuru', GR), (24, 'Nairobi', OR), (31, 'Mombasa', PK)]))
R('3-6', 1, 3, lambda: numline(-12, 6, 2, [(-12, '−12', BL), (-5, '−5', OR), (5, '5', GR)], [(-12, -5, '<', Y)])); R('3-6', 2, 1, lambda: thermo([(0, 'water freezes', BL), (37, 'body', GR), (100, 'water boils', PK)], lo=-10, hi=110, step=20))
R('3-6', 2, 2, lambda: thermo([(37, 'clinical', GR)], lo=34, hi=42, step=1)); R('3-6', 2, 3, lambda: thermo([(20, '20', BL), (28, 'reading 28', PK)], lo=-10, hi=110, step=10)); R('3-6', 3, 1, lambda: flow(['25 °C', '+ 273', '298 K'], vertical=False)); R('3-6', 3, 2, lambda: flow(['300 K', '− 273', '27 °C'], vertical=False))
R('3-6', 4, 1, lambda: thermo([(37, 'normal', GR), (38.5, 'fever', PK)], lo=35, hi=42, step=1)); R('3-6', 4, 2, lambda: thermo([(14, 'lowest 14', BL), (28, 'highest 28', PK)], lo=10, hi=30, step=5)); R('3-6', 4, 3, lambda: thermo([(14, 'start 14', BL), (26, 'end 26', PK)], lo=10, hi=30, step=5))
# ---------------------------------------------------------------- 3.7
R('3-7', 1, 1, lambda: tape([(2000, 'BP 2 000', BL), (400, 'profit 400', GR)], 250, 'SP 2 400')); R('3-7', 1, 2, lambda: tape([(80, '100% = BP', BL), (20, '20%', GR)], 250, 'profit 400 ÷ 2 000 × 100 = 20%')); R('3-7', 1, 3, lambda: tape([(100, 'BP 1 200', BL), (25, '25% = 300', GR)], 250, 'SP 1 500'))
R('3-7', 2, 1, lambda: tape([(700, 'selling 700', BL), (100, 'discount', PK)], 250, 'marked 800')); R('3-7', 2, 2, lambda: tape([(85, '85% = 17 000', BL), (15, '15% = 3 000', PK)], 250, 'marked 20 000'))
R('3-7', 3, 1, lambda: tape([(95, 'sales', BL), (5, '5%', GR)], 250, 'sales Sh 80 000')); R('3-7', 3, 2, lambda: tape([(15, 'basic 15 000', BL), (4, '4 000', GR)], 250, 'pay 19 000'))
R('3-7', 4, 1, lambda: table(['item', 'Sh'], [['sugar', '450'], ['tea', '160'], ['loaf', '60'], ['TOTAL', '670']], 160, [320, 210])); R('3-7', 4, 2, lambda: tape([(20, '20 g Sh 50', BL), (20, '20 g Sh 20', OR), (15, '15 g Sh 20', OR)], 250, 'Sh 50 + 2 × 20 = Sh 90')); R('3-7', 4, 3, lambda: tape([(100, 'Sh 2 000', BL), (16, 'VAT 320', OR)], 250, 'total 2 320'))
R('3-7', 5, 1, lambda: flow(['enter number', 'amount', 'PIN', 'confirm name'], c=[BL, OR, GR, PK])); R('3-7', 5, 2, lambda: flow(['balance 5 000', '− sent 1 500', '− fee 22', '= 3 478'], c=[BL, OR, GR, PK]))
# ---------------------------------------------------------------- 4.1
R('4-1', 1, 1, lambda: strline(65)); R('4-1', 1, 2, lambda: strline(60)); R('4-1', 1, 3, lambda: table(['angle', 'size'], [['acute', '< 90°'], ['right', '90°'], ['obtuse', '90°–180°'], ['reflex', '> 180°']], 160, [250, 280])); R('4-1', 1, 4, lambda: strline(35) + [tx('35° + 55° = 90°', X0 + WD / 2, 470, 24, GR)])
R('4-1', 2, 1, lambda: paral()); R('4-1', 2, 2, lambda: paral()); R('4-1', 2, 3, lambda: paral())
R('4-1', 3, 1, lambda: [PG([(X0 + 60, 410), (X0 + 380, 410), (X0 + 470, 200), (X0 + 150, 200)], WH), tx('65°', X0 + 120, 390, 24, BL), tx('115°', X0 + 340, 390, 24, OR), tx('65°', X0 + 410, 230, 24, BL), tx('115°', X0 + 190, 230, 24, OR)]); R('4-1', 3, 2, lambda: [PG([(X0 + 60, 410), (X0 + 380, 410), (X0 + 470, 200), (X0 + 150, 200)], WH), LN((X0 + 60, 410), (X0 + 470, 200), OR, width=3), tx('x = 40°', X0 + 280, 460, 26, Y)])
R('4-1', 3, 3, lambda: [PG([(X0 + 80, 400), (X0 + 440, 400), (X0 + 440, 180), (X0 + 80, 180)], WH), tx('rectangle: 4 × 90°', X0 + 260, 300, 26, Y)])
R('4-1', 4, 1, lambda: polygon(6, diag=True)); R('4-1', 4, 2, lambda: polygon(5, ext=True))
# ---------------------------------------------------------------- 4.2
R('4-2', 1, 1, lambda: protractor(70)); R('4-2', 1, 2, lambda: protractor(70)); R('4-2', 1, 3, lambda: protractor(110))
R('4-2', 2, 1, lambda: bisect()); R('4-2', 2, 2, lambda: flow(['60°', 'bisect → 30°', '90°', 'bisect → 45°'], c=[BL, OR, GR, PK])); R('4-2', 3, 1, lambda: flow(['60° + 60° = 120°', 'bisect 60°, 120° → 90°', 'bisect 90°, 120° → 105°'], c=[BL, OR, GR])); R('4-2', 3, 2, lambda: flow(['60°', '÷ 2 → 30°', '÷ 2 → 15°', '÷ 2 → 7.5°'], c=[BL, OR, GR, PK])); R('4-2', 3, 3, lambda: table(['angle', 'bisect between'], [['37.5°', '30° and 45°'], ['52.5°', '45° and 60°'], ['67.5°', '60° and 75°'], ['97.5°', '90° and 105°']], 160, [190, 320]))
R('4-2', 4, 1, lambda: compass_tri()); R('4-2', 4, 2, lambda: compass_tri())
R('4-2', 5, 1, lambda: circle(('r', 'd'))); R('4-2', 5, 2, lambda: circle(('r', 'c'))); R('4-2', 5, 3, lambda: circle(('r', 'd', 'c', 's', 'C')))
# ---------------------------------------------------------------- 5.1
R('5-1', 1, 1, lambda: table(['item', 'tally'], [['football', '||||'], ['netball', '||||'], ['running', '||||']], 180, [260, 270])); R('5-1', 1, 2, lambda: table(['sport', 'frequency'], [['football', 9], ['netball', 5], ['running', 4], ['swimming', 2]], 160, [300, 230])); R('5-1', 1, 3, lambda: table(['item', 'tally', 'f'], [['A', '||||', 5], ['B', '|||', 3]], 190, [180, 200, 150]))
R('5-1', 2, 1, lambda: pictograph([('Mon', 2), ('Tue', 4), ('Wed', 3)], 'key: ● = 10 learners')); R('5-1', 2, 2, lambda: pictograph([('A', 2), ('B', 3), ('C', 5)], 'key: ● = 50'))
R('5-1', 3, 1, lambda: bars([9, 5, 4], ['football', 'netball', 'running'])); R('5-1', 3, 2, lambda: bars([9, 5, 4], ['football', 'netball', 'running'])); R('5-1', 3, 3, lambda: bars([12, 8, 15, 5], ['mango', 'banana', 'orange', 'apple']))
R('5-1', 4, 1, lambda: pie([9, 9, 9, 9], ['A', 'B', 'C', 'D'])); R('5-1', 4, 2, lambda: pie([12000, 9000, 6000, 9000], ['Food', 'Rent', 'Fees', 'Other']))
R('5-1', 5, 1, lambda: graph([(0, 18), (3, 22), (6, 27), (9, 25)], 'time (h)', '°C', 9, 30, col=OR)); R('5-1', 5, 2, lambda: graph([(0, 0), (1, 20), (1.5, 20), (2.5, 40)], 'time (h)', 'km', 3, 40)); R('5-1', 5, 3, lambda: graph([(0, 0), (1, 30), (2, 30), (3, 60)], 'time (h)', 'km', 3, 60))

def figure(mid, t, j):
    f = FIG.get((mid, t, j))
    if not f: return None
    try: return f()
    except Exception as e:
        print('conceptfig7: dropped', mid, t, j, e); return None
