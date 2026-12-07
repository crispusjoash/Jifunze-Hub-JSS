"""Grade 7 Mathematics: generic pictures (number line, fraction bars, bar model, balance, clock) used for the topics that have no figure of their own."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *

FIL = ['rgba(120,170,255,.35)', 'rgba(255,170,90,.35)', 'rgba(120,230,150,.35)']

def _nl(lo, hi, step=1, y=300, x0=140, w=1000):
    P = lambda v: x0 + w * (v - lo) / float(hi - lo)
    ops = [seg((x0 - 20, y), (x0 + w + 20, y), WH, 4)]
    v = lo
    while v <= hi + 1e-9:
        ops += [LN((P(v), y - 10), (P(v), y + 10), WH, width=2), W(('%g' % v).replace('-', '−'), P(v), y + 40, s=24, c=GY, k='center')]; v += step
    return P, ops

def nl_board(title, lo, hi, step, items, intro, outro):
    """items = [(value, label, colour, say)]: each is marked on a number line in its own step"""
    P, base = _nl(lo, hi, step)
    st = [(intro, base)]
    for v, lb, c, say in items: st.append((say, [dot((P(v), 300), c, 10), lab(lb, (P(v), 300), 0, -34, c, 30)]))
    st.append((outro, [W(outro[:60], 640, 440, s=26, c=Y, k='center')]))
    return autofit(seq(title, st))

def frac_bars(title, rows, intro, outro):
    """rows = [(numerator, denominator, colour, say)]: a bar cut into equal parts with the first parts shaded"""
    st = [(intro, [])]
    for i, (a, b, c, say) in enumerate(rows):
        y = 160 + 90 * i; w = 800.0 / b; ops = [W('%d/%d' % (a, b), 120, y + 44, s=36, c=c, k='center')]
        for j in range(b): ops.append(PG([(220 + j * w, y), (220 + (j + 1) * w, y), (220 + (j + 1) * w, y + 60), (220 + j * w, y + 60)], c, FIL[i % 3] if j < a else None))
        st.append((say, ops))
    st.append((outro, [W(outro[:60], 640, 160 + 90 * len(rows) + 40, s=26, c=Y, k='center')]))
    st[0] = (intro, [W('equal parts', 640, 130, s=28, c=GY, k='center')])
    return autofit(seq(title, st))

def bar_model(title, parts, total_label, intro, outro, unit=''):
    """parts = [(label, value, colour)]: one bar split into the parts, drawn to scale, under the total"""
    tot = float(sum(v for _, v, _ in parts)); x = 160; W_ = 900.0
    st = [(intro, [W(total_label, 640, 150, s=34, c=Y, k='center'), LN((160, 180), (160 + W_, 180), Y, width=3)])]
    for i, (lb, v, c) in enumerate(parts):
        w = W_ * v / tot
        caption = ('Mark %s has a frequency of %g.' % (lb.split(':')[0], v)) if title == 'A frequency table as a bar' else '%s: %s%s.' % (lb, '%g' % v, unit)
        st.append((caption, [PG([(x, 220), (x + w, 220), (x + w, 300), (x, 300)], c, FIL[i % 3]), W(lb if len(parts) < 5 else '%g' % v, x + w / 2, 270, s=26, c=c, k='center')])); x += w
    st.append((outro, [W(outro, 640, 380, s=26, c=Y, k='center')]))
    return autofit(seq(title, st))

def balance(title, left, right, steps_):
    """an equation as a balance: steps_ = [(say, new left, new right)]"""
    base = [LN((640, 220), (640, 400), WH, width=5), LN((520, 400), (760, 400), WH, width=5), LN((380, 220), (900, 220), WH, width=5)]
    st = [('Draw a balance. The left pan holds %s and the right pan holds %s. The two sides are equal, so the beam is level.' % (left, right), base + [W(left, 380, 190, s=34, c=BL, k='center'), W(right, 900, 190, s=34, c=OR, k='center')])]
    for say, l_, r_ in steps_: st.append((say, [W('%s = %s' % (l_, r_), 640, 120 + 50 * len(st), s=34, c=GR, k='center')]))
    return autofit(seq(title, st))

def clock_board(h, m, title='Reading a clock'):
    O = (640, 310); R = 150; ha = (h % 12 + m / 60.0) * 30; ma = m * 6
    p = lambda ang, r: (O[0] + r * math.sin(math.radians(ang)), O[1] - r * math.cos(math.radians(ang)))
    face = [CI(O[0], O[1], R, WH)] + [LN(p(i * 30, R - 14), p(i * 30, R), WH, width=3) for i in range(12)] + [W(str(i or 12), p(i * 30, R - 36)[0], p(i * 30, R - 36)[1] + 8, s=26, c=GY, k='center') for i in range(12)]
    return autofit(seq(title, [
        ('Draw the clock face with the numbers 1 to 12. Each number is 5 minutes apart: a full turn is 60 minutes, so each minute mark is 6 degrees.', face),
        ('The short hand shows the hour. At %d:%02d it points %s.' % (h, m, 'at %d' % h if m == 0 else 'just past %d' % h), [LN(O, p(ha, 90), BL, width=6)]),
        ('The long hand shows the minutes. It points at %d, which is %d minutes past the hour.' % (m // 5, m), [LN(O, p(ma, 125), OR, width=4), dot(O, WH, 6)]),
        ('So the time is %d:%02d. After 12 noon the 24-hour clock adds 12 to the hour: %d:%02d p.m. is %d:%02d.' % (h, m, h, m, h + 12, m), [W('%d:%02d  =  %d:%02d (24-hour)' % (h, m, h + 12, m), 640, 130, s=34, c=Y, k='center')])]))
