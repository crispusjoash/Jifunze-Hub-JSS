"""Spec-driven builder for Grade 8 Mathematics modules (same output shape as mathmod.assemble).
A module file gives ID, TITLE, KIQ, OUT, GLOSS, T (list of topic dicts), GAME and calls build().
Topic dict:
  name   topic title (used for the board pages and the quiz)
  beats  [(say, head, [lines], ops)]  two or three boards; lines are written down the middle of the board; ops (optional) are extra drawings
  prac   [(question, answer, hint, [working lines])]
  rev    ('ul', question, [items])  or  ('tb', question, [columns], [[row], ...])   (list of such tuples allowed via revs=[...])
  ex     (question, answer)
  quiz   [('m', question, right, [wrong, wrong, wrong]) | ('t', statement, True/False)]"""
import sys, os, re as _re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathmod import *
from revision import FIG

COLS = [BL, OR, GR, PK, Y, BL]
GRADE = 8      # build-math7.py sets this to 7 before the module specs are imported

SUP = {'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'}
def _sup(t):
    out = ''; prev = False
    for ch in t:
        if ch in SUP:
            if not prev: out += '^'
            out += SUP[ch]; prev = True
        else: out += ch; prev = False
    return out

def _flat(x):
    out = []
    for o in x:
        if isinstance(o, list): out.extend(_flat(o))
        elif o: out.append(o)
    return out

def _lines(lines, has_ops):
    lines = [_sup(l) for l in lines]
    mx = max(len(l.replace(chr(92) + 'f', '')) for l in lines)
    s = 52 if mx <= 20 else 46 if mx <= 28 else 40 if mx <= 36 else 34
    y0 = 180; n = len(lines); dy = min(int(s * 1.3), int((440 - y0) / max(1, n - 1))) if n > 1 else 0
    if has_ops:
        so = 36 if GRADE != 7 else (36 if mx <= 22 else 30 if mx <= 27 else 26 if mx <= 32 else 22 if mx <= 38 else 19)
        return steps(lines, 60 if GRADE == 7 else 90, 165, dy=44 if GRADE != 7 else 50, s=so, colors=COLS)
    return steps(lines, 640, y0, dy=dy, s=s, colors=COLS, k='center')

PLOT_MODS = ('4-2',)      # Grade 8 module whose worked examples are drawn on a Cartesian plane (Grade 9: 2-2 and 4-1, see mathmod.add_worked)
def worked_board(name, exs, plot=False, figs=None):
    """exs = [(question, [step, ...], answer)] where a step is a line of working or (line, explanation). Every example is its own run of beats:
    the question, then one beat per step with its line written on the board, then the answer. At least three examples are expected for each case."""
    beats = [B('Now let us solve problems. Here are %d worked problems about this topic. We start with an easy one and move to trickier real-life ones. Every step is written on the board, so follow each line and try it in your book.' % len(exs), head('Now let us solve problems', PK),
              [W('%d worked problems' % len(exs), 640, 230, s=48, c=Y, k='center'), W('easy first, trickier later', 640, 310, s=40, c=GR, k='center'), W('every step is shown', 640, 380, s=40, c=BL, k='center')], clear=True)]
    for k, (q, steps, ans) in enumerate(exs):
        import textwrap as _tw
        spec = None
        if plot:
            import plotspec
            spec = plotspec.parse(q, steps, ans, loose=True)
        fig = (figs[k] if figs and k < len(figs) else None) if not spec else None
        side = bool(spec or fig)       # a picture or graph is shown on the right of the board
        qs = _tw.wrap(q, 44 if side else 62)[:4 if side else 3]
        qo = [W(l, 60, 135 + 34 * j, s=30, c=Y) for j, l in enumerate(qs)]
        base = 135 + 34 * len(qs) + 30
        say = ('Worked example %d. %s' % (k + 1, _say(q)))[:240]
        reveal = None
        if spec:      # the graph is drawn on the right of the board and grows with the working: each point and line appears in the step that talks about it
            setup, reveal = plotspec.board_ops(spec, 850, 150, 370, 290)
            qo = qo + setup
        if fig: qo = qo + [IM(fig, 850, 150, 380, 290)]
        beats.append(B(say, head('Worked example %d of %d' % (k + 1, len(exs)), PK), qo, clear=True))
        dy = min(50, int((432 - base) / max(1, len(steps))))
        for i, st in enumerate(steps):
            line, why = (st, '') if isinstance(st, str) else st
            ex = ('Step %d. %s. %s' % (i + 1, _say(line).rstrip('.'), why)).strip()
            line = _sup(line); sz = (30 if len(line) <= 40 else 26) if side else (34 if len(line) <= 46 else 28)
            beats.append(B(ex[:240], W(line, 90, base + i * dy + 30, s=sz, c=COLS[i % len(COLS)]), (reveal(line) if reveal else [])))
        arest = reveal(None) if reveal else []
        asz = (30 if len(ans) <= 40 else 24) if side else 36
        beats.append(B(('So the answer is: %s' % _say(ans))[:240], BX(70, base + len(steps) * dy - 4, 1000 if not side else 740, 54, GR), W('Answer: ' + _sup(ans), 90, base + len(steps) * dy + 36, s=asz, c=GR), arest))
    return board(name + ': worked examples', beats)

def _plain(t):
    t = _re.sub(r'\f\{([^|]*)\|([^}]*)\}', r'\1/\2', t)
    t = _re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', t); return _re.sub(r'\^(-?\d+)', r'<sup>\1</sup>', t)

def _say(t): return _plain(t).replace('<sup>', ' to the power ').replace('</sup>', '').replace('&nbsp;', ' ')

def worked_rev(exs):
    """one clear block per example: title, the question on separate lines, numbered steps with their reason on the next line, the answer on its own line (engine18 'wk' block)"""
    import mathcard
    blocks = []
    for k, (q, steps, ans) in enumerate(exs):
        blocks.append({'k': 'wk', 'n': k + 1, 'q': [mathcard._esc(_plain(x)) for x in mathcard._qparts(q)],
                       'steps': [[mathcard._esc(_plain(st if isinstance(st, str) else st[0])), '' if isinstance(st, str) else mathcard._esc(_plain(st[1]))] for st in steps], 'a': mathcard._esc(_plain(ans))})
    return Q('Worked examples', *blocks)

def build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani'):
    assert len(OUT) == len(T), (ID, len(OUT), len(T))
    NT, PR, RV, EX, QZ = {}, {}, {}, {}, {}
    try:
        WK = __import__('worked%d' % GRADE).WORKED
    except ImportError: WK = {}
    for i, t in enumerate(T):
        k = 't%d' % (i + 1)
        if not t.get('worked') and (ID, i + 1) in WK: t['worked'] = WK[(ID, i + 1)]
        bs = []
        for j, bt in enumerate(t['beats']):
            say, hd, lines = bt[0], bt[1], bt[2]; ops = bt[3] if len(bt) > 3 else None
            if ops is None and GRADE == 7:      # Grade 7: a drawn figure beside the text (maths7/conceptfig7.py)
                try: ops = __import__('conceptfig7').figure(ID, i + 1, j + 1)
                except ImportError: ops = None
            short = say
            if len(say) > 240:
                sents = _re.split(r'(?<=[.?!])\s+', say); short = ''
                for x in sents:
                    if len((short + ' ' + x).strip()) <= 240: short = (short + ' ' + x).strip()
                    else: break
                if not short: short = say[:238].rsplit(' ', 1)[0] + '.'
            bb = B(short, head(hd), _lines(lines, bool(ops)), _flat(ops or []), clear=True)
            if short != say: bb['full'] = say
            bs.append(bb)
        NT[k] = [board(t['name'], bs)]
        if t.get('worked'): wb = worked_board(t['name'], t['worked'], plot=(GRADE == 8 and ID in PLOT_MODS), figs=example_figs(GRADE, ID, i + 1, t['name'], t['worked'])); WKREG[id(wb)] = t['worked']; NT[k].append(wb); NT[k] += drawn_boards(GRADE, ID, i + 1, t['worked'])
        PR[k] = solve(t['name'], [P_(q, a, h, w) for q, a, h, w in t['prac']])
        revs = t['revs'] if 'revs' in t else [t['rev']]
        sec = []
        for r in revs:
            kiq = r[-1] if isinstance(r[-1], bool) else False
            if r[0] == 'ul': sec.append(Q(r[1], UL(*r[2]), kiq=kiq))
            elif r[0] == 'ol': sec.append(Q(r[1], OL(*r[2]), kiq=kiq))
            else: sec.append(Q(r[1], TB(r[2], *r[3]), kiq=kiq))
        if t.get('worked'): sec = sec + [worked_rev(t['worked'])]
        RV[k] = sec
        EX[k] = [t['ex']] if isinstance(t['ex'], tuple) else t['ex']
        qs = []
        for q in t['quiz']:
            if q[0] == 'm': qs.append(mcq(t['name'], q[1], q[2], q[3]))
            else: qs.append(tf(t['name'], q[1], q[2]))
        QZ[k] = qs
    try:
        drawreg = __import__('drawreg7' if GRADE == 7 else 'drawreg')
        from mathdraw import frames
        cut = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art', 'web', 'cut')
        for ti, fs in drawreg.REG.get(ID, {}).items():
            for bi, f in enumerate(fs):
                bd = f(); NT['t%d' % ti].append(bd)
                fr = frames(bd, 'g%dm_%s_t%d_%d' % (GRADE, ID.replace('-', '_'), ti, bi), cut)
                FRAMES[bd['title']] = [n_ for n_, _, _ in fr]
                imgs = []
                for n_, short, say in fr:
                    m_ = _re.search(r'Step (\d+)', say); imgs.append((n_, ('Step %s' % m_.group(1)) if m_ else 'Result', say))
                RV['t%d' % ti] = RV['t%d' % ti] + [Q('How it is drawn, step by step: ' + bd['title'], *[dict(FIG('Steps %d–%d' % (j + 1, min(j + 2, len(imgs))), *imgs[j:j + 2]), big=True) for j in range(0, len(imgs), 2)])]
    except ImportError: pass
    mod = assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EX, QZ, GAME, hero, grade=GRADE)
    mod['id'] = 'g%d-math-%s' % (GRADE, ID)
    from assessment_helpers import repair_assessment_links
    repair_assessment_links(mod)
    return mod
