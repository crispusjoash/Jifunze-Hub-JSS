"""Common imports and science drawing helpers for the Integrated Science module files (scripts/sci/s_*.py).
Board drawings stay above y = 492; the Try it pages are the same builders as Creative Arts (SORT, MATCH, ORDER, SCEN, ACT)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathmod import *
from artboard import SORT, MATCH, ORDER, SCEN, ACT, GROUND, BARLINE

import re as _re
_B0 = B
def B(say, *ops, **kw):
    """like mathboard.B, but a explanation longer than the 3 lines of the board is cut at a sentence end for the board and kept whole in b['full'] (the Notes cards use the whole text)"""
    b = _B0(say, *ops, **kw)
    if len(say) > 240:
        out = ''
        for sen in _re.split(r'(?<=[.?!])\s+', say):
            if len(out) + len(sen) + 1 > 240: break
            out += (' ' if out else '') + sen
        b['say'] = out or say[:238].rsplit(' ', 1)[0] + '.'; b['full'] = say
    return b

def TWO(title, left, litems, right, ritems, lc=BL, rc=PK, s=36):
    """two columns of short lines under a heading"""
    return [head(title), W(left, 330, 200, s=50, c=Y, k='center'), steps(litems, 330, 280, dy=70, s=s, colors=[lc, GR, OR, Y], k='center'), W(right, 950, 200, s=50, c=Y, k='center'), steps(ritems, 950, 280, dy=70, s=s, colors=[rc, GR, OR, Y], k='center')]
def LST(title, items, x=260, y=230, dy=78, s=52, colors=None):
    """a heading and a list written line by line"""
    return [head(title), steps(items, x, y, dy=dy, s=s, colors=colors or [BL, GR, OR, PK, Y, RD])]

def ATOM(cx, cy, shells, label=None, nucleus='', r0=50, dr=42, ecol=BL, ncol=RD, dots=True):
    """a Bohr style atom: a nucleus with a label and rings of electrons; shells = electrons in each ring, e.g. [2, 8, 1]"""
    o = [CI(cx, cy, 28 if len(nucleus) < 6 else 34, ncol, fill=ncol)]
    if nucleus: o.append(W(nucleus, cx, cy + 9, s=24, c=WH, k='center'))
    for i, n in enumerate(shells):
        r = r0 + i * dr; o.append(CI(cx, cy, r, GY))
        for j in range(n):
            a = math.radians(-90 + 360 * j / n + 18 * i); o.append(DT(cx + r * math.cos(a), cy + r * math.sin(a), ecol, 7))
    return o

def SINE(x, y, w, amp, cycles=2, c=BL, width=5, phase=0, n=48):
    """a transverse wave drawn as one line from (x, y) across a width w"""
    pts = [(x + w * i / n, y - amp * math.sin(2 * math.pi * cycles * i / n + phase)) for i in range(n + 1)]
    return PG(pts, c, close=False)

def LONG(x, y, w, h, cycles=3, c=BL, lines=36):
    """a longitudinal wave: vertical lines that bunch up (compressions) and spread out (rarefactions)"""
    out = []
    for i in range(lines):
        t = i / (lines - 1); u = t + 0.035 * math.sin(2 * math.pi * cycles * t) * 3
        out.append(LN((x + u * w, y), (x + u * w, y + h), c, width=3))
    return out

def MIRROR(cx, cy, r, kind='concave', a=40, c=WH, width=6):
    """the arc of a curved mirror with its centre of curvature on the principal axis at (cx, cy); the mirror faces left when concave, right when convex"""
    if kind == 'concave': return ARC(cx, cy, r, math.radians(180 - a), math.radians(180 + a), c)
    return ARC(cx, cy, r, math.radians(-a), math.radians(a), c)

def RAY(a, b, c=OR, arrow=True): return AR(a, b, c) if arrow else LN(a, b, c, width=4)
def BEAKER(x, y, w, h, level=0.6, liquid='#2a8fe0', c=WH, label=None):
    """a beaker (open box shape) with liquid: bottom-left corner at (x, y + h)"""
    o = [LN((x, y), (x, y + h), c, width=4), LN((x, y + h), (x + w, y + h), c, width=4), LN((x + w, y + h), (x + w, y), c, width=4)]
    ly = y + h * (1 - level); o.append(PG([(x + 3, ly), (x + w - 3, ly), (x + w - 3, y + h - 3), (x + 3, y + h - 3)], WH, fill=liquid))
    if label: o.append(W(label, x + w / 2, y + h + 38, s=30, c=GY, k='center'))
    return o
def TUBE(x, y, w, h, level=0.6, liquid='#2a8fe0', c=WH, label=None):
    """a test tube standing upright with liquid: top-left at (x, y)"""
    o = [LN((x, y), (x, y + h - w / 2), c, width=4), LN((x + w, y), (x + w, y + h - w / 2), c, width=4), ARC(x + w / 2, y + h - w / 2, w / 2, 0, math.pi, c)]
    ly = y + h * (1 - level); o.append(PG([(x + 3, ly), (x + w - 3, ly), (x + w - 3, y + h - w / 2), (x + 3, y + h - w / 2)], WH, fill=liquid))
    if label: o.append(W(label, x + w / 2, y + h + 34, s=28, c=GY, k='center'))
    return o
def ARROWS(pairs, c=GR):
    """a food chain style row: a list of (x, y) points joined by arrows"""
    return [AR(pairs[i], pairs[i + 1], c) for i in range(len(pairs) - 1)]

def RAYDIA(u, h=50, f=110, Px=240, cy=330, kind='concave'):
    """a ray diagram for a curved mirror: the pole P is at (Px, cy) and the light comes from the right.  kind = 'concave' or 'convex'; u = object distance in pixels.
    Ray 1 runs parallel to the axis and reflects through F; ray 2 runs towards F and reflects parallel to the axis.  Returns the ops (axis, mirror, P, F, C, object, rays, image)."""
    cs = 1 if kind == 'concave' else -1; ff = cs * abs(f); Fx, Cx = Px + ff, Px + 2 * ff
    o = [LN((max(40, Cx - 140 if cs < 0 else 70), cy), (770, cy), GY, width=2), MIRROR(Cx, cy, 2 * abs(f), kind, 32 if kind == 'concave' else 30, WH)]
    for nm, xx, c in (('P', Px, WH), ('F', Fx, Y), ('C', Cx, OR)): o += [LN((xx, cy - 6), (xx, cy + 6), c, width=3), W(nm, xx, cy + 36, s=30, c=c, k='center')]
    xo = Px + u; tip = (xo, cy - h); o += [AR((xo, cy), tip, BL), W('object', xo, cy + 36, s=26, c=BL, k='center')]
    v = u * ff / (u - ff); hi = -h * v / u; xi = Px + v; imgy = cy - hi
    yb = h * (Px - Fx) / (xo - Fx); hitA = (Px, cy - h); hitB = (Px, cy - yb)
    o += [AR(tip, hitA, GR), AR(tip, hitB, OR)]
    if v > 0:
        o += [AR(hitA, (xi, imgy), GR), AR(hitB, (xi, imgy), OR), AR((xi, cy), (xi, imgy), RD), W('image', xi, cy + (62 if hi < 0 else 36), s=26, c=RD, k='center')]
    else:
        dx, dy = hitA[0] - xi, hitA[1] - imgy; k = 330 / max(1.0, abs(dx))
        o += [AR(hitA, (hitA[0] + dx * k, hitA[1] + dy * k), GR), AR(hitB, (hitB[0] + 330, hitB[1]), OR)] + DASH(hitA, (xi, imgy), GR, n=8) + DASH(hitB, (xi, imgy), OR, n=8)
        o += DASH((xi, cy), (xi, imgy), RD, n=6) + [W('virtual image', xi, cy + 62, s=26, c=RD, k='center')]
    return o

def HUB(centre, arms, y=300, rx=380, ry=135, cx=640, size=44, cs=46, cols=None):
    """a hub diagram: the centre words inside an oval, with arms to labelled corners (up to 4, or 6 with top and bottom); arms = list of labels"""
    cols = cols or [BL, GR, OR, PK, Y, RD]; chalf = len(centre) * cs * 0.235 + 22; out = [OV(cx, y, chalf, 44, Y), W(centre, cx, y + 14, s=cs, c=Y, k='center')]
    pos = [(-1, -1), (1, -1), (-1, 1), (1, 1), (0, -1), (0, 1)]
    for i, a in enumerate(arms):
        dx, dy = pos[i]; half = len(a) * size * 0.235
        if dx: px, py = cx + dx * rx, y + dy * ry + (6 if dy < 0 else 16); st = (cx + dx * chalf * 0.74, y + dy * 31); en = (px - dx * (half + 14), py - 14 + (4 if dy > 0 else 0))
        else: px, py = cx, y + dy * (ry + 20) + (6 if dy < 0 else 16); st = (cx, y + dy * 44); en = (px, py - 34 if dy < 0 else py - size * 0.8)
        out += [LN(st, en, cols[i % 6], width=4), W(a, px, py, s=size, c=cols[i % 6], k='center')]
    return out

