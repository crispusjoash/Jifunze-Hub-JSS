"""Common imports and science drawing helpers for the Integrated Science module files (scripts/sci/s_*.py).
Board drawings stay above y = 492; the Try it pages are the same builders as Creative Arts (SORT, MATCH, ORDER, SCEN, ACT)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathmod import *
from artboard import SORT, MATCH, ORDER, SCEN, ACT, GROUND, BARLINE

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
