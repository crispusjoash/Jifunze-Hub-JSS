"""Worked-example board used by every subject (maths, science, agriculture, languages...): the line-by-line board for short numeric steps and, when the lines or answers are long
(model answers, sentences), a wrapped layout with one step per page so nothing runs off the board."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathspec import worked_board as _numeric_board, worked_rev, _say, _sup, B, W, BX, head, board, PK, Y, GR, COLS
import textwrap
def worked_board(name, exs):
    """numbers: the step-by-step board of the maths topics; text-heavy examples (long lines, model answers) use a wrapped layout, one step per page"""
    long_ = any(len(st if isinstance(st, str) else st[0]) > 44 for q, steps, a in exs for st in steps) or any(len(a) > 40 for q, steps, a in exs)
    if not long_: return _numeric_board(name, exs)
    beats = []
    for k, (q, steps, ans) in enumerate(exs):
        ql = textwrap.wrap(q, 52)[:6]
        beats.append(B(('Worked example %d. %s' % (k + 1, _say(q)))[:240], head('Worked example %d of %d' % (k + 1, len(exs)), PK), [W(l, 60, 160 + 48 * j, s=36, c=Y) for j, l in enumerate(ql)], clear=True))
        for i, st in enumerate(steps):
            line, why = (st, '') if isinstance(st, str) else st
            ll = textwrap.wrap(_sup(line), 46)[:5]; wl = textwrap.wrap(why, 64)[:3]
            ops = [W(l, 60, 160 + 48 * j, s=38, c=COLS[i % len(COLS)]) for j, l in enumerate(ll)] + [W(l, 60, 160 + 48 * len(ll) + 20 + 38 * j, s=28, c='grey') for j, l in enumerate(wl)]
            beats.append(B(('Step %d. %s. %s' % (i + 1, _say(line).rstrip('.'), why)).strip()[:240], head('Example %d: step %d of %d' % (k + 1, i + 1, len(steps)), PK), ops, clear=True))
        al = textwrap.wrap(_sup(ans), 50)[:5]
        beats.append(B(('So the answer is: %s' % _say(ans))[:240], head('Example %d: answer' % (k + 1), GR), [BX(40, 140, 1200, 48 * len(al) + 40, GR)] + [W(l, 70, 190 + 48 * j, s=36, c=GR) for j, l in enumerate(al)], clear=True))
    return board(name + ': worked examples', beats)
