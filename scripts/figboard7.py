"""Step-by-step drawn worked examples for Grade 7 maths (see figboard.py). Readers return a board or None.
Some Grade 7 topics have the same pictures as Grade 8 and 9 (rounding, fractions, circles, speed, money, data), so those readers are used with the matching Grade 8 / 9 key;
the Grade 7 only pictures (angles, Pythagoras, protractor, factor trees, pie charts ...) are drawn here."""
import re, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
import instruments as I
M_ = '−'
SUPD = '²'

def _readers():
    """the Grade 8 / 9 readers that also fit Grade 7 topics: Grade 7 (module, topic) -> [(grade, module, topic) to try]"""
    import figboard3 as f3, figboard4 as f4, figboard5 as f5, figboard6 as f6
    return {
        ('1-1', 3): [(f6.read_round, 8, '1-3', 1)],
        ('1-3', 1): [(f6.read_order, 8, '1-2', 1)],
        ('1-3', 2): [(f5.read_fractions, 8, '1-2', 2), (f6.read_order, 8, '1-2', 2)],
        ('1-3', 3): [(f5.read_fractions, 8, '1-2', 3), (f6.read_order, 8, '1-2', 3)],
        ('1-3', 4): [(f6.read_recip, 8, '1-2', 4), (f5.read_fractions, 8, '1-2', 4)],
        ('1-3', 5): [(f5.read_fractions, 8, '1-2', 4)],
        ('1-4', 1): [(f6.read_fracdec, 8, '1-3', 1), (f6.read_round, 8, '1-3', 1)],
        ('1-4', 2): [(f6.read_order, 8, '1-3', 2)],
        ('1-4', 3): [(f6.read_order, 8, '1-3', 2)],
        ('1-5', 1): [(f5.read_powers, 8, '1-4', 1), (f6.read_squares, 8, '1-4', 1)],
        ('1-5', 2): [(f5.read_powers, 8, '1-4', 2), (f6.read_squares, 8, '1-4', 2)],
        ('1-5', 3): [(f6.read_squares, 8, '1-4', 3)],
        ('2-2', 2): [(f5.read_equations, 8, '2-2', 1)],
        ('2-3', 3): [(f5.read_inequalities, 9, '2-3', 3)],
        ('2-3', 4): [(f5.read_inequalities, 9, '2-3', 3)],
        ('3-2', 4): [(f3.read_circle, 8, '3-1', 1)],
        ('3-3', 3): [(f3.read_circle, 8, '3-2', 1)],
        ('3-4', 2): [(f4.read_solids, 9, '3-2', 1)],
        ('3-5', 2): [(f4.read_speed2, 9, '3-4', 1), (f3.read_speed, 9, '3-4', 1)],
        ('3-5', 4): [(f4.read_speed2, 9, '3-4', 1), (f3.read_speed, 9, '3-4', 1)],
        ('3-7', 1): [(f3.read_money, 8, '3-3', 1), (f6.read_money2, 8, '3-3', 1)],
        ('3-7', 2): [(f3.read_money, 8, '3-3', 1), (f6.read_money2, 8, '3-3', 1)],
        ('3-7', 3): [(f6.read_money2, 8, '3-3', 1)],
        ('5-1', 1): [(f6.read_freq_list, 8, '5-1', 1), (f6.read_tally, 8, '5-1', 1)],
        ('5-1', 3): [(f6.read_chart, 8, '5-1', 3), (f3.read_data, 8, '5-1', 3)],
        ('5-1', 4): [(f6.read_chart, 8, '5-1', 3)],
        ('5-1', 5): [(f6.read_chart, 8, '5-1', 3)],
    }

_REG = None
def read_shared(grade, mid, t, q, steps, ans):
    """a Grade 8 / 9 reader whose picture fits this Grade 7 example (the question is worded so that it matches)"""
    global _REG
    if grade != 7: return None
    if _REG is None: _REG = _readers()
    qq = re.sub(r'\bSh\b', 'Ksh', q)
    for rd, g2, m2, t2 in _REG.get((mid, t), []):
        try: bd = rd(g2, m2, t2, qq, steps, ans)
        except Exception: bd = None
        if bd: return bd
    return None

import figboard7b, figboard7c
READERS = figboard7b.READERS + figboard7c.READERS + [read_shared]      # the Grade 7 only pictures first, then the shared Grade 8 / 9 readers
