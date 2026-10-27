"""Common imports for the Creative Arts and Sports module files (scripts/arts/c_*.py): the module assembler, the board helpers, the notation / sports drawing helpers, the Try it page builders and the revision helpers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathmod import *
from artboard import *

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

def TWO(title, left, litems, right, ritems, lc=BL, rc=PK, s=36):
    """two columns of short lines under a heading"""
    return [head(title), W(left, 330, 200, s=50, c=Y, k='center'), steps(litems, 330, 280, dy=70, s=s, colors=[lc, GR, OR, Y], k='center'), W(right, 950, 200, s=50, c=Y, k='center'), steps(ritems, 950, 280, dy=70, s=s, colors=[rc, GR, OR, Y], k='center')]
def LST(title, items, x=260, y=230, dy=78, s=52, colors=None):
    """a heading and a list written line by line"""
    return [head(title), steps(items, x, y, dy=dy, s=s, colors=colors or [BL, GR, OR, PK, Y, RD])]
def TREBLE(): return ['E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F']      # note names from the bottom line up
def BASS(): return ['G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A']
def NOTES_ROW(x0, y, poss, labels, step=95, kind='crotchet', cols=None, up=True, lab=True):
    """a row of notes on a stave whose top line is y, at half-space positions poss, labelled underneath"""
    out = []
    for i, ps in enumerate(poss):
        x = x0 + i * step; c = (cols[i] if cols else WH)
        if ps <= -2: out.append(LEDGER(x, y, -2))
        if ps >= 10: out.append(LEDGER(x, y, 10))
        out += NOTE(x, y, kind, ps, c, up=ps < 6)
        if lab: out.append(W(labels[i], x, y + 4 * GAP + 62, s=34, c=c if cols else GY, k='center'))
    return out
