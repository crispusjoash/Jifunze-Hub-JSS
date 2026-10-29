"""Step-by-step drawn worked examples for the remaining drawing topics (see figboard.py): probability (dice, bags, coins, tree diagrams, probability scale), money
(profit, loss, discount, percentages, bills, interest, growth), indices (repeated multiplication), nets of solids, data (mean, median, mode, bar charts), circles
and distance-time graphs.  Each reader returns a board (mathdraw.seq) or None.  They are added to figboard.READERS."""
import re, math, sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathdraw import *
import instruments as I
M_ = '\u2212'
SUP = {'\u2070': '0', '\u00b9': '1', '\u00b2': '2', '\u00b3': '3', '\u2074': '4', '\u2075': '5', '\u2076': '6', '\u2077': '7', '\u2078': '8', '\u2079': '9', '\u207b': '-'}
def norm(t):
    t = (t or '').replace(M_, '-').replace('\u00a0', ' ').replace('\u202f', '').replace(chr(215), 'x').replace(chr(247), '/')
    t = re.sub('[' + ''.join(SUP) + ']+', lambda m: '^' + ''.join(SUP[c] for c in m.group(0)), t)
    return re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
def _n(x):
    r = round(x, 3)
    if abs(r) >= 1e5 or r == int(r): return str(int(r)) if r == int(r) else ('%.3f' % r).rstrip('0').rstrip('.')
    return '%g' % r
def frac(a, b): f = Fraction(int(a), int(b)); return '%d/%d' % (f.numerator, f.denominator) if f.denominator != 1 else '%d' % f.numerator
def F_(a, b): return '\\f{%d|%d}' % (Fraction(int(a), int(b)).numerator, Fraction(int(a), int(b)).denominator)
COL = {'red': 'red', 'blue': 'blue', 'green': 'green', 'white': 'white', 'yellow': 'yellow', 'black': 'grey', 'orange': 'orange', 'pink': 'pink', 'purple': 'purple'}

# ------------------------------------------------------------------ probability
def die_event(txt):
    t = txt.lower()
    m = re.search(r'p\((\d)(?: or (\d))?\)', t) or re.search(r'(?:a|the) number (\d)\b', t) or re.search(r'a (\d) appears', t)
    if m:
        a = [int(x) for x in m.groups() if x]; return 'the number%s %s' % ('s' if len(a) > 1 else '', ' or '.join(map(str, a))), [x for x in a if 1 <= x <= 6]
    if 'even' in t: return 'an even number', [2, 4, 6]
    if 'odd' in t: return 'an odd number', [1, 3, 5]
    if 'prime' in t: return 'a prime number', [2, 3, 5]
    m = re.search(r'less than (\d)', t)
    if m: v = int(m.group(1)); return 'a number less than %d' % v, [x for x in range(1, 7) if x < v]
    m = re.search(r'greater than (\d)|more than (\d)', t)
    if m: v = int(m.group(1) or m.group(2)); return 'a number greater than %d' % v, [x for x in range(1, 7) if x > v]
    return None
def die_board(q):
    evs = []
    for m in re.finditer(r'P\((\d(?: or \d)?|an? [a-z ]+?|[a-z ]+? number|[a-z]+)\)', q):
        e = die_event('P(' + m.group(1) + ')') or die_event(m.group(1))
        if e: evs.append(e)
    if not evs:
        e = die_event(q)
        if e: evs.append(e)
    if not evs: return None
    X0, Y0, s = 190, 150, 120
    faces = [BX(X0 + i * (s + 24), Y0, s, s, WH) for i in range(6)] + [W(str(i + 1), X0 + i * (s + 24) + s / 2, Y0 + s * 0.72, s=64, c=WH, k='center') for i in range(6)]
    steps = [('Step 1. A fair die has six faces, numbered 1 to 6. Each face is equally likely to land on top, so there are 6 equally likely outcomes.', [faces, W('6 equally likely outcomes', 640, 190, s=36, c=Y, k='center')])]
    for j, (name, fav) in enumerate(evs[:2]):
        col = [GR, PK][j]
        steps.append(('Step %d. The event is %s. Mark the faces that match: %s. These are the favourable outcomes: %d of them.' % (2 + 2 * j, name, ', '.join(map(str, fav)) if fav else 'none', len(fav)), [[BX(X0 + (v - 1) * (s + 24) - 8, Y0 - 8, s + 16, s + 16, col) for v in fav], [W('%d favourable' % len(fav), 640, Y0 + s + 52 + 42 * j, s=30, c=col, k='center')]]))
        steps.append(('Step %d. Probability = favourable outcomes ÷ all outcomes = %d ÷ 6 = %s = %s as a decimal.' % (3 + 2 * j, len(fav), frac(len(fav), 6), _n(len(fav) / 6.0)), [W('P(%s) = %d/6 = %s' % (name, len(fav), frac(len(fav), 6)), 640, 400 + 46 * j, s=34, c=col, k='center')]))
    return autofit(seq('A die: favourable outcomes', steps))

def bag_board(q, pnot=False):
    t = norm(q)
    balls = [(int(n), c) for n, c in re.findall(r'(\d+)\s+(red|blue|green|white|black|yellow|orange|pink|purple)\b', t)]
    if len(balls) < 2: return None
    tot = sum(n for n, c in balls); m = re.search(r'P\((not )?([a-z]+)(?: or ([a-z]+))?\)', t)
    if not m: return None
    neg, c1, c2 = m.group(1), m.group(2), m.group(3); cols = [c1] + ([c2] if c2 else [])
    fav = sum(n for n, c in balls if (c in cols) != bool(neg))
    # draw the bag: balls in rows
    X0, Y0 = 330, 190; per = 8; r = 26; pos = []
    allballs = [c for n, c in balls for _ in range(n)]
    for i, c in enumerate(allballs): pos.append((X0 + (i % per) * 62 + 31, Y0 + (i // per) * 62 + 31, c))
    rows = (len(allballs) + per - 1) // per
    bag = BX(X0 - 20, Y0 - 16, per * 62 + 40, rows * 62 + 40, Y)
    drawn = [CI(x, y, r, COL.get(c, 'white'), COL.get(c, 'white')) for x, y, c in pos]
    inv = [CI(x, y, r + 7, GR) for x, y, c in pos if (c in cols) != bool(neg)]
    cnt = ', '.join('%d %s' % (n, c) for n, c in balls)
    steps = [('Step 1. The bag holds %s. We draw one ball without looking, so every ball is equally likely.' % cnt, [bag, drawn]),
             ('Step 2. Count all the balls: %s = %d. That is the number of equally likely outcomes.' % (' + '.join(str(n) for n, c in balls), tot), [W('total = %d balls' % tot, 640, 440, s=36, c=Y, k='center')]),
             ('Step 3. The event is %s. Ring the favourable balls: there are %d of them.' % (('NOT ' if neg else '') + ' or '.join(cols), fav), [inv, W('%d favourable' % fav, 640, 480, s=34, c=GR, k='center')]),
             ('Step 4. Probability = %d ÷ %d = %s = %s = %s%%.' % (fav, tot, frac(fav, tot), _n(fav / float(tot)), _n(100.0 * fav / tot)), [W('P(%s%s) = %d/%d = %s' % ('not ' if neg else '', ' or '.join(cols), fav, tot, frac(fav, tot)), 640, 160, s=36, c=PK, k='center')])]
    return autofit(seq('A bag of balls: probability', steps))

def coin_board(q):
    t = norm(q).lower()
    if 'tossed twice' in t or 'two tosses' in t or 'twice' in t:
        outs = ['HH', 'HT', 'TH', 'TT']; ev = None
        if 'two heads' in t or 'p(hh)' in t: ev = ('two heads', ['HH'])
        elif 'at least one head' in t: ev = ('at least one head', ['HH', 'HT', 'TH'])
        elif 'one head' in t: ev = ('exactly one head', ['HT', 'TH'])
        x0 = 250; steps = [('Step 1. Toss a coin twice. The first toss can be H (head) or T (tail), and so can the second. List all the outcomes in order: HH, HT, TH and TT. There are 4 equally likely outcomes.', [[BX(x0 + i * 200, 250, 150, 90, WH) for i in range(4)], [W(o, x0 + i * 200 + 75, 312, s=48, c=WH, k='center') for i, o in enumerate(outs)], W('4 equally likely outcomes', 640, 200, s=36, c=Y, k='center')])]
        if ev:
            steps.append(('Step 2. The event is %s. The favourable outcomes are: %s, so %d out of 4.' % (ev[0], ', '.join(ev[1]), len(ev[1])), [[BX(x0 + i * 200 - 8, 242, 166, 106, GR) for i, o in enumerate(outs) if o in ev[1]]]))
            steps.append(('Step 3. Probability = %d ÷ 4 = %s.' % (len(ev[1]), frac(len(ev[1]), 4)), [W('P(%s) = %d/4 = %s' % (ev[0], len(ev[1]), frac(len(ev[1]), 4)), 640, 420, s=40, c=PK, k='center')]))
        else: steps.append(('Count the outcomes you need and divide by 4 to find the probability.', []))
        return autofit(seq('A coin tossed twice', steps))
    m = re.search(r'coin is tossed and a die is rolled', t)
    if m:
        mm = re.search(r'p\((head|tail)(?: and (?:a )?(\d))?\)', t)
        x0, y0 = 300, 210; cw, ch = 120, 70
        cells = [BX(x0 + (j + 1) * cw, y0 + (i + 1) * ch, cw, ch, WH) for i in range(2) for j in range(6)]
        heads = [W(h, x0 + cw / 2, y0 + (i + 1) * ch + 46, s=40, c=Y, k='center') for i, h in enumerate('HT')] + [W(str(j + 1), x0 + (j + 1) * cw + cw / 2, y0 + 48, s=40, c=Y, k='center') for j in range(6)]
        steps = [('Step 1. Make a table of all the outcomes. Rows: the coin, H or T. Columns: the die, 1 to 6. There are 2 × 6 = 12 equally likely outcomes.', [cells, heads, W('12 outcomes', 640, 170, s=34, c=Y, k='center')])]
        if mm and mm.group(2):
            i = 0 if mm.group(1) == 'head' else 1; j = int(mm.group(2)) - 1
            steps.append(('Step 2. The event is a %s and a %s. Only one cell matches, so there is 1 favourable outcome.' % (mm.group(1), mm.group(2)), [BX(x0 + (j + 1) * cw - 6, y0 + (i + 1) * ch - 6, cw + 12, ch + 12, GR)]))
            steps.append(('Step 3. Probability = 1 ÷ 12. Another way: P(%s) × P(%s) = 1/2 × 1/6 = 1/12.' % (mm.group(1), mm.group(2)), [W('P = 1/12', 640, 440, s=40, c=PK, k='center')]))
        return autofit(seq('A coin and a die: all outcomes', steps))
    return None

def tree_board(q):
    t = norm(q)
    m = re.search(r'(\d+) red and (\d+) blue', t)
    if m and re.search(r'replaced', t, re.I):
        r_, b_ = int(m.group(1)), int(m.group(2)); n = r_ + b_; a, b = ('R', 'B'); pa, pb = (r_, n), (b_, n)
    elif re.search(r'two tosses|tossed twice|coin', t, re.I):
        a, b = 'H', 'T'; pa = pb = (1, 2); n = 2
    else: return None
    X0, Y1, Y2 = 200, 330, 330
    root = (X0, 270); L1 = [(520, 190), (520, 350)]; L2 = [(900, 150), (900, 230), (900, 310), (900, 390)]
    lab1 = [(a, pa), (b, pb)]; names = [x + y for x in (a, b) for y in (a, b)]
    prob1 = [lab1[0][1], lab1[1][1]]; probs = [Fraction(*prob1[i // 2]) * Fraction(*prob1[i % 2]) for i in range(4)]
    s1 = [seg(root, L1[0], WH), seg(root, L1[1], WH), lab(a + '  ' + frac(*pa), ((root[0] + L1[0][0]) / 2, (root[1] + L1[0][1]) / 2), -38, -12, Y, 30), lab(b + '  ' + frac(*pb), ((root[0] + L1[1][0]) / 2, (root[1] + L1[1][1]) / 2), -38, 34, Y, 30), dot(root)]
    s2 = []
    for i in range(2):
        for j in range(2):
            e = L2[2 * i + j]; s2 += [seg(L1[i], e, WH), lab((a, b)[j] + '  ' + frac(*prob1[j]), ((L1[i][0] + e[0]) / 2, (L1[i][1] + e[1]) / 2), 0, -14 if j == 0 else 34, Y, 28), lab(names[2 * i + j] + ' = ' + frac(probs[2 * i + j].numerator, probs[2 * i + j].denominator), e, 80, 10, GR, 30)]
    steps = [('Step 1. Start at a point. The first %s has two branches: %s with probability %s and %s with probability %s. Write the probability on each branch.' % ('toss' if a == 'H' else 'draw', a, frac(*pa), b, frac(*pb)), s1),
             ('Step 2. From each branch draw the second %s. Because the ball is put back (or a coin has no memory) the probabilities are the same: %s and %s.' % ('toss' if a == 'H' else 'draw', frac(*pa), frac(*pb)), s2),
             ('Step 3. To find the probability of a path, MULTIPLY along its branches. For example %s: %s × %s = %s.' % (names[0], frac(*pa), frac(*pa), frac(probs[0].numerator, probs[0].denominator)), [W('multiply along the branches', 640, 440, s=30, c=GR, k='center')])]
    ev = re.search(r'P\(([A-Z]{2})\)', q) or re.search(r'P\(one of each\)', q)
    mm = re.findall(r'P\(([RBHT]{2})\)', q)
    if mm: steps.append(('Step 4. %s. To add alternative paths we ADD their probabilities.' % ', '.join('P(%s) = %s' % (x, frac(probs[names.index(x)].numerator, probs[names.index(x)].denominator)) for x in mm if x in names), [W('P(%s) = %s' % (mm[0], frac(probs[names.index(mm[0])].numerator, probs[names.index(mm[0])].denominator)) if mm[0] in names else '', 640, 478, s=34, c=PK, k='center')]))
    if re.search(r'one of each', q): steps.append(('Step 5. One of each can happen two ways: RB or BR. Add: %s + %s = %s.' % (frac(probs[1].numerator, probs[1].denominator), frac(probs[2].numerator, probs[2].denominator), frac((probs[1] + probs[2]).numerator, (probs[1] + probs[2]).denominator)), [W('P(one of each) = %s' % frac((probs[1] + probs[2]).numerator, (probs[1] + probs[2]).denominator), 640, 478, s=34, c=PK, k='center')]))
    return autofit(seq('A tree diagram', steps))

def freq_board(q):
    t = norm(q)
    m = re.search(r'(\d+) times (?:and )?(?:gives?|with|a \d appears|\w+ appears)?\D{0,12}?(\d+) (?:heads|times|tails|\w+)', t)
    m = re.search(r'tossed (\d+) times (?:and gives|with) (\d+) heads', t) or re.search(r'rolled (\d+) times and a (\d) appears (\d+) times', t)
    if not m: return None
    if len(m.groups()) == 2: tot, k, name = int(m.group(1)), int(m.group(2)), 'heads'
    else: tot, k, name = int(m.group(1)), int(m.group(3)), 'a %s' % m.group(2)
    X0, Y0, w, h = 250, 250, 700, 70
    steps = [('Step 1. Draw a bar to show all %d trials, from 0 to %d.' % (tot, tot), [BX(X0, Y0, w, h, WH), W('0', X0, Y0 + h + 34, s=28, c=GY, k='center'), W(str(tot), X0 + w, Y0 + h + 34, s=28, c=GY, k='center'), W('all %d trials' % tot, X0 + w / 2, Y0 - 22, s=30, c=Y, k='center')]),
             ('Step 2. Shade the part where %s came up: %d of the %d trials.' % (name, k, tot), [BX(X0, Y0, w * k / float(tot), h, GR), BX(X0 + 2, Y0 + 2, w * k / float(tot) - 4, h - 4, GR), W('%d' % k, X0 + w * k / float(tot) / 2, Y0 + 50, s=36, c=GR, k='center')]),
             ('Step 3. Relative frequency = number of successes ÷ number of trials = %d ÷ %d = %s = %s.' % (k, tot, frac(k, tot), _n(k / float(tot))), [W('relative frequency of %s = %d/%d = %s' % (name, k, tot, _n(k / float(tot))), 640, 440, s=36, c=PK, k='center')])]
    return autofit(seq('Relative frequency', steps))

def scale_board(q):
    t = norm(q); vals = [float(x) for x in re.findall(r'P\s*=\s*(\d*\.?\d+)', t)] or [float(x) / 100 for x in re.findall(r'(\d+)%', t)[:1]]
    if not vals and not re.search(r'certain|likely|unlikely|impossible', t, re.I): return None
    X0, X1, Y0 = 160, 1120, 300; P = lambda p: X0 + p * (X1 - X0)
    base = [seg((X0, Y0), (X1, Y0), WH), [LN((P(p), Y0 - 16), (P(p), Y0 + 16), WH, width=3) for p in (0, .25, .5, .75, 1)], [W(s_, P(p), Y0 + 52, s=30, c=Y, k='center') for p, s_ in ((0, '0'), (.5, '0.5'), (1, '1'))],
            [W(s_, P(p), Y0 - 40, s=22, c=GY, k='center') for p, s_ in ((0.04, 'impossible'), (0.25, 'unlikely'), (0.5, 'even chance'), (0.75, 'likely'), (0.96, 'certain'))]]
    steps = [('Step 1. Draw a line from 0 to 1. 0 means impossible, 1 means certain, and 0.5 means an even chance. Mark 0, 0.5 and 1.', base)]
    if vals:
        steps.append(('Step 2. Mark each probability on the line: %s. Numbers closer to 1 are more likely.' % ', '.join(_n(v) for v in vals), [[dot((P(v), Y0), PK, 9), lab(_n(v), (P(v), Y0), 0, 100 + 40 * (i % 2), PK, 32)] for i, v in enumerate(vals)]))
        if len(vals) == 1: steps.append(('The chance of the event NOT happening is 1 − %s = %s. The two chances always add up to 1.' % (_n(vals[0]), _n(1 - vals[0])), [W('P(not) = 1 − %s = %s' % (_n(vals[0]), _n(1 - vals[0])), 640, 450, s=36, c=GR, k='center')]))
        else: steps.append(('Read from left to right: from least likely (%s) to most likely (%s).' % (_n(min(vals)), _n(max(vals))), [W('least likely → most likely: ' + ', '.join(_n(v) for v in sorted(vals)), 640, 450, s=32, c=GR, k='center')]))
    return autofit(seq('The probability scale', steps))

def expected_board(q):
    t = norm(q); m = re.search(r'probability[^.]*?(?:is|=)\s*(\d*\.?\d+)[^.]*?(\d[\d ]*)\s*(?:pupils|people|learners|students|tickets)', t) or re.search(r'(\d+) pupils[^.]*?(\d*\.\d+)', t)
    m2 = re.search(r'P\(win\) = \\f\{(\d+)\|(\d+)\}.*?(\d+) games', q)
    if m2: p = int(m2.group(1)) / float(m2.group(2)); n = int(m2.group(3)); what = 'wins'
    elif m: p = float(m.group(1)); n = int(m.group(2).replace(' ', '')); what = 'expected'
    else: return None
    X0, Y0, w, h = 250, 250, 700, 70
    steps = [('Step 1. Draw a bar for all %d trials.' % n, [BX(X0, Y0, w, h, WH), W('%d in all' % n, X0 + w / 2, Y0 - 22, s=32, c=Y, k='center')]),
             ('Step 2. The probability is %s, which is %s%%. Shade %s%% of the bar.' % (_n(p), _n(p * 100), _n(p * 100)), [BX(X0, Y0, w * p, h, GR), BX(X0 + 2, Y0 + 2, w * p - 4, h - 4, GR)]),
             ('Step 3. Expected number = probability × number of trials = %s × %d = %s.' % (_n(p), n, _n(p * n)), [W('%s × %d = %s expected' % (_n(p), n, _n(p * n)), 640, 440, s=38, c=PK, k='center')])]
    return autofit(seq('Expected number from a probability', steps))

def read_prob(grade, mid, t, q, steps, ans):
    if mid != '5-2' or (grade, mid) not in ((8, '5-2'), (9, '5-2')): return None
    qq = norm(q)
    for fn in (tree_board, bag_board, coin_board, freq_board, expected_board, scale_board):
        try: bd = fn(q)
        except Exception: bd = None
        if bd: return bd
    if re.search(r'\bdie\b|dice', qq, re.I): return die_board(q)
    return None

# ------------------------------------------------------------------ money
def amount_bar(whole, parts, title, unit='Ksh', say1=None):
    """a bar for the whole amount cut into labelled parts [(label, value, colour)]"""
    X0, Y0, w, h = 190, 250, 900, 78; k = w / float(whole)
    steps = [(say1 or 'Step 1. Draw a bar for the whole amount, %s %s.' % (unit, _n(whole)), [BX(X0, Y0, w, h, WH), W('%s %s' % (unit, _n(whole)), X0 + w / 2, Y0 - 22, s=36, c=Y, k='center')])]
    x = X0
    for lbl, v, col in parts:
        steps.append(('Step %d. %s: %s %s, which is %s%% of the whole. Shade that part.' % (len(steps) + 1, lbl, unit, _n(v), _n(100.0 * v / whole)), [BX(x, Y0, v * k, h, col), BX(x + 2, Y0 + 2, v * k - 4, h - 4, col), W(lbl, x + v * k / 2, Y0 + h + 40, s=28, c=col, k='center'), W('%s' % _n(v), x + v * k / 2, Y0 + 50, s=28, c=col, k='center')])); x += v * k
    return steps
def read_money(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '3-3'), (9, '3-5')): return None
    tt = norm(q); nums = [float(x.replace(' ', '')) for x in re.findall(r'(\d[\d ]*(?:\.\d+)?)', tt.replace('Ksh', ' ')) if x.strip()]
    m = re.search(r'(?:buys?|bought)[^.]*?Ksh\s*(\d[\d ]*)[^.]*?(?:sells?|sold)[^.]*?Ksh\s*(\d[\d ]*)', tt) or re.search(r'bought at Ksh\s*(\d[\d ]*) (?:is )?sold at Ksh\s*(\d[\d ]*)', tt) or re.search(r'buys[^.]*?for Ksh\s*(\d[\d ]*)[^.]*?sells[^.]*?for Ksh\s*(\d[\d ]*)', tt)
    if m and re.search(r'profit|loss', tt, re.I):
        cp, sp = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', '')); diff = abs(sp - cp); kind = 'profit' if sp >= cp else 'loss'; top = max(cp, sp)
        X0, w = 250, 760; k = w / top; Y1, Y2 = 210, 330
        st = [('Step 1. Draw a bar for the cost price (what was paid): Ksh %s.' % _n(cp), [BX(X0, Y1, cp * k, 60, BL), BX(X0 + 2, Y1 + 2, cp * k - 4, 56, BL), W('cost price Ksh %s' % _n(cp), X0 + cp * k / 2, Y1 + 42, s=30, c=WH, k='center')]),
              ('Step 2. Draw a bar for the selling price (what it was sold for): Ksh %s, drawn to the same scale.' % _n(sp), [BX(X0, Y2, sp * k, 60, OR), BX(X0 + 2, Y2 + 2, sp * k - 4, 56, OR), W('selling price Ksh %s' % _n(sp), X0 + sp * k / 2, Y2 + 42, s=30, c=WH, k='center')]),
              ('Step 3. The difference between the bars is the %s: %s − %s = Ksh %s.' % (kind, _n(top), _n(min(cp, sp)), _n(diff)), [BX(X0 + min(cp, sp) * k, Y1 if cp > sp else Y2, diff * k, 60, GR), BX(X0 + min(cp, sp) * k + 2, (Y1 if cp > sp else Y2) + 2, diff * k - 4, 56, GR), W('%s Ksh %s' % (kind, _n(diff)), X0 + (min(cp, sp) + diff / 2) * k, 440, s=34, c=GR, k='center')])]
        if re.search(r'percentage|%', tt): st.append(('Step 4. Percentage %s = %s ÷ cost price × 100 = %s ÷ %s × 100 = %s%%.' % (kind, kind, _n(diff), _n(cp), _n(100.0 * diff / cp)), [W('%s%% %s' % (_n(100.0 * diff / cp), kind), 640, 140, s=36, c=PK, k='center')]))
        return autofit(seq('Profit and loss as bars', st))
    m = re.search(r'marked (?:at )?Ksh\s*(\d[\d ]*)[^.]*?(\d+(?:\.\d+)?)% discount', tt) or re.search(r'marked Ksh\s*(\d[\d ]*) has a (\d+(?:\.\d+)?)% discount', tt)
    if m:
        mk, d = float(m.group(1).replace(' ', '')), float(m.group(2)); disc = mk * d / 100
        st = amount_bar(mk, [('discount %s%%' % _n(d), disc, PK), ('you pay', mk - disc, GR)], 'Discount', say1='Step 1. The marked price Ksh %s is the whole bar, 100%%.' % _n(mk))
        st.append(('So the discount is %s%% of %s = Ksh %s and the selling price is %s − %s = Ksh %s.' % (_n(d), _n(mk), _n(disc), _n(mk), _n(disc), _n(mk - disc)), [W('selling price = Ksh %s' % _n(mk - disc), 640, 440, s=38, c=Y, k='center')]))
        return autofit(seq('Discount as part of a bar', st))
    m = re.search(r'marked Ksh\s*(\d[\d ]*) is sold at Ksh\s*(\d[\d ]*)', tt)
    if m:
        mk, sp = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', '')); disc = mk - sp
        st = amount_bar(mk, [('discount', disc, PK), ('you pay', sp, GR)], 'Discount', say1='Step 1. The marked price Ksh %s is the whole bar.' % _n(mk))
        st.append(('Percentage discount = %s ÷ %s × 100 = %s%%.' % (_n(disc), _n(mk), _n(100.0 * disc / mk)), [W('discount = %s%%' % _n(100.0 * disc / mk), 640, 440, s=38, c=Y, k='center')]))
        return autofit(seq('Discount as part of a bar', st))
    m = re.search(r'(\d+(?:\.\d+)?)%[^.]*?(?:commission|duty|VAT|charged|interest)[^.]*?Ksh\s*(\d[\d ]*)', tt) or re.search(r'(?:commission|duty|VAT)[^.]*?(\d+(?:\.\d+)?)%[^.]*?(?:Ksh\s*(\d[\d ]*))', tt) or re.search(r'earns (\d+(?:\.\d+)?)% commission on sales of Ksh\s*(\d[\d ]*)', tt) or re.search(r'(\d+(?:\.\d+)?)% of the price[^.]*', tt)
    m = re.search(r'earns (\d+(?:\.\d+)?)% commission on sales of Ksh\s*(\d[\d ]*)', tt) or re.search(r'duty of (\d+(?:\.\d+)?)% is charged on goods worth Ksh\s*(\d[\d ]*)', tt) or re.search(r'costs Ksh\s*(\d[\d ]*) before VAT\. VAT is (\d+(?:\.\d+)?)%', tt)
    if m:
        if 'before VAT' in tt: whole, pc = float(m.group(1).replace(' ', '')), float(m.group(2)); nm = 'VAT'
        else: pc, whole = float(m.group(1)), float(m.group(2).replace(' ', '')); nm = 'commission' if 'commission' in tt else 'duty'
        part = whole * pc / 100
        st = amount_bar(whole, [(nm + ' %s%%' % _n(pc), part, PK), ('the rest', whole - part, BL)], nm, say1='Step 1. The whole amount is Ksh %s: the whole bar, 100%%.' % _n(whole))
        st.append(('%s = %s%% of Ksh %s = %s ÷ 100 × %s = Ksh %s.%s' % (nm, _n(pc), _n(whole), _n(pc), _n(whole), _n(part), (' With VAT the price is Ksh %s.' % _n(whole + part)) if nm == 'VAT' else ''), [W('%s = Ksh %s' % (nm, _n(part)), 640, 440, s=38, c=Y, k='center')]))
        return autofit(seq('Percentage of an amount', st))
    m = re.search(r'(\d+) units[^.]*?Ksh\s*(\d[\d ]*) per unit', tt) or re.search(r'fixed charge of Ksh\s*(\d+) and (\d+) units at Ksh\s*(\d+) each', tt)
    if m:
        if 'fixed charge' in tt: fx, n, pr = int(m.group(1)), int(m.group(2)), int(m.group(3))
        else: fx, n, pr = 0, int(m.group(1)), int(m.group(2).replace(' ', ''))
        per = min(10, n); X0, Y0 = 200, 200; size = 52
        blocks = [BX(X0 + (i % per) * 64, Y0 + (i // per) * 64, size, size, BL) for i in range(min(n, 40))]
        st = [('Step 1. Each unit costs Ksh %d. Draw one small box for each unit: %d boxes%s.' % (pr, n, ' (the picture shows the first 40)' if n > 40 else ''), [blocks, W('1 box = Ksh %d' % pr, 1040, 240, s=32, c=Y, k='center')]),
              ('Step 2. Add the cost of all the boxes: %d × %d = Ksh %d.' % (n, pr, n * pr), [W('%d × %d = %d' % (n, pr, n * pr), 1040, 320, s=34, c=GR, k='center')])]
        if fx: st.append(('Step 3. Add the fixed charge Ksh %d: %d + %d = Ksh %d.' % (fx, fx, n * pr, fx + n * pr), [W('+ fixed %d = %d' % (fx, fx + n * pr), 1040, 400, s=34, c=PK, k='center')]))
        return autofit(seq('A bill: units × price', st))
    m = re.search(r'(\d+) US dollars? to Kenya shillings at 1 USD = Ksh\s*(\d+)', tt) or re.search(r'Ksh 1 = (\d+(?:\.\d+)?) Tanzanian shillings.*?Ksh\s*(\d[\d ]*)', tt)
    if m:
        if 'US dollars' in tt: usd, rate = float(m.group(1)), float(m.group(2)); a_, b_, ua, ub, s1 = usd, usd * rate, 'USD', 'Ksh', 'Multiply by the rate'
        else: rate, ksh = float(m.group(1)), float(m.group(2).replace(' ', '')); a_, b_, ua, ub, s1 = ksh, ksh * rate, 'Ksh', 'TZS', 'Multiply by the rate'
        X0 = 200; w = 800
        st = [('Step 1. The rate: 1 %s = %s %s. Draw two number lines side by side: money in %s above, money in %s below.' % (ua if ua == 'USD' else ua, _n(rate), ub, ua, ub), [seg((X0, 230), (X0 + w, 230), BL), seg((X0, 380), (X0 + w, 380), GR), W(ua, X0 - 70, 240, s=32, c=BL, k='center'), W(ub, X0 - 70, 390, s=32, c=GR, k='center'), W('0', X0, 280, s=26, c=GY, k='center'), W('0', X0, 430, s=26, c=GY, k='center')]),
              ('Step 2. Mark %s %s on the top line. The same amount of money on the bottom line is %s × %s = %s %s.' % (_n(a_), ua, _n(a_), _n(rate), _n(b_), ub), [dot((X0 + w * 0.6, 230), BL, 9), lab('%s %s' % (_n(a_), ua), (X0 + w * 0.6, 230), 0, -24, BL, 30), dot((X0 + w * 0.6, 380), GR, 9), lab('%s %s' % (_n(b_), ub), (X0 + w * 0.6, 380), 0, 54, GR, 30), DASH((X0 + w * 0.6, 230), (X0 + w * 0.6, 380), GY, n=10)])]
        return autofit(seq('Changing money', st))
    m = re.search(r'simple interest on Ksh\s*(\d[\d ]*) at (\d+(?:\.\d+)?)% per year for (\d+) years', tt)
    if m:
        P_, r_, n = float(m.group(1).replace(' ', '')), float(m.group(2)), int(m.group(3)); yr = P_ * r_ / 100
        X0 = 180; w = 220
        st = [('Step 1. Draw the money invested, Ksh %s, as one block.' % _n(P_), [BX(X0, 300, w, 70, BL), W('Ksh %s' % _n(P_), X0 + w / 2, 345, s=30, c=BL, k='center')])]
        st.append(('Step 2. Each year earns %s%% of Ksh %s = Ksh %s. Draw one box of interest for each of the %d years.' % (_n(r_), _n(P_), _n(yr), n), [[BX(X0 + w + 30 + i * 150, 300, 130, 70, GR) for i in range(n)], [W('year %d: %s' % (i + 1, _n(yr)), X0 + w + 30 + i * 150 + 65, 345, s=24, c=GR, k='center') for i in range(n)]]))
        st.append(('Step 3. Total interest = %d × %s = Ksh %s. (I = P × R × T ÷ 100 = %s × %s × %d ÷ 100.)' % (n, _n(yr), _n(yr * n), _n(P_), _n(r_), n), [W('interest = Ksh %s' % _n(yr * n), 640, 440, s=38, c=PK, k='center')]))
        return autofit(seq('Simple interest year by year', st))
    m = re.search(r'worth Ksh\s*(\d[\d ]*) appreciates by (\d+(?:\.\d+)?)% each year[^.]*?after (\d+) years', tt)
    if m:
        P_, r_, n = float(m.group(1).replace(' ', '')), float(m.group(2)), int(m.group(3)); vals = [P_ * (1 + r_ / 100) ** i for i in range(n + 1)]; X0, Y0, hh, bw = 250, 440, 240, 150; k = hh / vals[-1]
        st = []
        for i, v in enumerate(vals):
            st.append(('Step %d. %s the value is Ksh %s%s.' % (i + 1, 'Now' if i == 0 else 'After year %d' % i, _n(v), '' if i == 0 else ' (that is %s × %s)' % (_n(vals[i - 1]), _n(1 + r_ / 100))), [BX(X0 + i * (bw + 60), Y0 - v * k, bw, v * k, [BL, GR, OR, PK][i % 4]), W('Ksh %s' % _n(v), X0 + i * (bw + 60) + bw / 2, Y0 - v * k - 14, s=26, c=Y, k='center'), W('year %d' % i, X0 + i * (bw + 60) + bw / 2, Y0 + 36, s=26, c=WH, k='center')]))
        return autofit(seq('Growing value (appreciation)', st))
    m = re.search(r'earns Ksh\s*(\d[\d ]*)\. She spends (\d+)% on rent, (\d+)% on food and (\d+)% on transport', tt)
    if m:
        whole = float(m.group(1).replace(' ', '')); ps = [('rent', float(m.group(2)), BL), ('food', float(m.group(3)), OR), ('transport', float(m.group(4)), GR)]; save = 100 - sum(p for _, p, _ in ps)
        st = amount_bar(whole, [(n_, whole * p / 100, c) for n_, p, c in ps] + [('savings', whole * save / 100, PK)], 'Budget', say1='Step 1. Njeri earns Ksh %s: the whole bar.' % _n(whole))
        return autofit(seq('A budget as parts of a bar', st))
    return None

# ------------------------------------------------------------------ indices
def read_indices(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '1-3') or t > 3: return None
    tt = norm(q); X0, Y0 = 120, 230
    def row(a, n, y, col, x0=X0):
        return [[BX(x0 + i * 76, y, 66, 66, col), W(str(a), x0 + i * 76 + 33, y + 48, s=40, c=col, k='center')] for i in range(n)]
    m = re.search(r'show that (\d+)\^(\d+) x \1\^(\d+) = \1\^(\d+)', tt, re.I) or re.search(r'(\d+)\^(\d+) x (\d+)\^(\d+)', tt)
    if m and (m.group(1) == m.group(3) or not m.group(3)):
        a, p, r = int(m.group(1)), int(m.group(2)), int(m.group(3)) if m.group(1) == m.group(3) and len(m.groups()) == 4 and m.group(3) else None
    mm = re.search(r'(\d+)\^(\d+)\s*x\s*(\d+)\^(\d+)', tt)
    if mm and mm.group(1) == mm.group(3) and not re.search(r'/|\(', tt):
        a, p, r = int(mm.group(1)), int(mm.group(2)), int(mm.group(4))
        st = [('Step 1. %d^%d means %d multiplied by itself %d times. Write it as %d boxes, each holding the base %d.' % (a, p, a, p, p, a), [row(a, p, Y0, BL), W('%d^%d' % (a, p), X0 + p * 76 + 50, Y0 + 44, s=40, c=BL, k='center')]),
              ('Step 2. %d^%d is %d boxes of %d. Put them next to the first group.' % (a, r, r, a), [row(a, r, Y0 + 100, OR), W('%d^%d' % (a, r), X0 + r * 76 + 50, Y0 + 144, s=40, c=OR, k='center')]),
              ('Step 3. Together there are %d + %d = %d boxes, all holding %d. So %d^%d × %d^%d = %d^%d. When we multiply powers of the same base we ADD the indices.' % (p, r, p + r, a, a, p, a, r, a, p + r), [W('%d^%d × %d^%d = %d^%d' % (a, p, a, r, a, p + r), 640, 460, s=40, c=PK, k='center')])]
        return autofit(seq('Multiplying powers: add the indices', st))
    m = re.search(r'(\d+)\^(\d+)\s*/\s*(\d+)\^(\d+)', tt)
    if m and m.group(1) == m.group(3) and int(m.group(2)) >= int(m.group(4)):
        a, p, r = int(m.group(1)), int(m.group(2)), int(m.group(4)); cross = [LN((X0 + i * 76 + 6, Y0 + 6), (X0 + i * 76 + 60, Y0 + 60), RD, width=5) for i in range(r)] + [LN((X0 + i * 76 + 60, Y0 + 6), (X0 + i * 76 + 6, Y0 + 60), RD, width=5) for i in range(r)]
        st = [('Step 1. %d^%d is %d boxes of %d. Dividing by %d^%d means taking away %d of those boxes.' % (a, p, p, a, a, r, r), [row(a, p, Y0, BL), W('%d^%d ÷ %d^%d' % (a, p, a, r), 640, 180, s=40, c=BL, k='center')]),
              ('Step 2. Cross out %d boxes (the ones we divide by). %d are left.' % (r, p - r), [cross, W('%d left' % (p - r), 640, 380, s=38, c=GR, k='center')]),
              ('Step 3. So %d^%d ÷ %d^%d = %d^%d. When we divide powers of the same base we SUBTRACT the indices: %d − %d = %d.' % (a, p, a, r, a, p - r, p, r, p - r), [W('%d^%d ÷ %d^%d = %d^%d = %d' % (a, p, a, r, a, p - r, a ** (p - r)), 640, 460, s=40, c=PK, k='center')])]
        return autofit(seq('Dividing powers: subtract the indices', st))
    m = re.search(r'\((\d+)\^(\d+)\)\^(\d+)', tt)
    if m:
        a, p, r = int(m.group(1)), int(m.group(2)), int(m.group(3))
        st = [('Step 1. (%d^%d)^%d means the power %d^%d taken %d times. First draw %d^%d: %d boxes of %d.' % (a, p, r, a, p, r, a, p, p, a), [row(a, p, Y0, BL)]),
              ('Step 2. Now draw this group %d times, one group under another.' % r, [row(a, p, Y0 + 90 * i, [BL, OR, GR, PK][i % 4]) for i in range(1, r)]),
              ('Step 3. Count the boxes: %d rows × %d boxes = %d boxes of %d. So (%d^%d)^%d = %d^%d. When we raise a power to a power we MULTIPLY the indices: %d × %d = %d.' % (r, p, p * r, a, a, p, r, a, p * r, p, r, p * r), [W('(%d^%d)^%d = %d^%d' % (a, p, r, a, p * r), 640, 480, s=36, c=PK, k='center')])]
        return autofit(seq('Power of a power: multiply the indices', st))
    m = re.findall(r'(\d+)(?: x (\d+))?', tt)
    mm = re.search(r'write ((?:\d+ x )+\d+) in index form', tt, re.I)
    if mm:
        fs = [int(x) for x in mm.group(1).split(' x ')]; groups = []
        for f_ in fs:
            if groups and groups[-1][0] == f_: groups[-1][1] += 1
            else: groups.append([f_, 1])
        cols = [BL, OR, GR, PK]; ops = []; x = X0
        for gi, (b_, e_) in enumerate(groups):
            ops += [[BX(x + i * 76, Y0, 66, 66, cols[gi % 4]), W(str(b_), x + i * 76 + 33, Y0 + 48, s=40, c=cols[gi % 4], k='center')] for i in range(e_)] + [W('%d^%d' % (b_, e_), x + e_ * 76 / 2 - 6, Y0 + 130, s=38, c=cols[gi % 4], k='center')]; x += e_ * 76 + 44
        val = 1
        for f_ in fs: val *= f_
        st = [('Step 1. Write each factor in a box: %s.' % ' × '.join(map(str, fs)), [[BX(X0 + i * 76, Y0, 66, 66, WH) for i in range(len(fs))], [W(str(f_), X0 + i * 76 + 33, Y0 + 48, s=40, c=WH, k='center') for i, f_ in enumerate(fs)]]),
              ('Step 2. Group the boxes that hold the same number. Count each group: that count is the index.', [ops]),
              ('Step 3. In index form: %s. Its value is %d.' % (' × '.join('%d^%d' % (b_, e_) for b_, e_ in groups), val), [W(' × '.join('%d^%d' % (b_, e_) for b_, e_ in groups) + ' = %d' % val, 640, 470, s=40, c=Y, k='center')])]
        return autofit(seq('Index form: grouping equal factors', st))
    mm = re.search(r'write (\d+) and (\d+) in index form', tt, re.I)
    if mm:
        ops_all = []; sts = []
        for n in (int(mm.group(1)), int(mm.group(2))):
            best = None
            for b_ in range(2, 10):
                e_ = round(math.log(n, b_)) if n > 1 else 0
                if b_ ** e_ == n and e_ >= 2: best = (b_, e_); break
            if best: sts.append((n, best))
        if len(sts) == 2:
            st = []
            for j, (n, (b_, e_)) in enumerate(sts):
                y = 210 + j * 150
                st.append(('Step %d. %d = %s = %d^%d. Divide %d by %d again and again: it takes %d steps to reach 1, so the index is %d.' % (j + 1, n, ' × '.join([str(b_)] * e_), b_, e_, n, b_, e_, e_), [[[BX(X0 + i * 76, y, 66, 66, [BL, OR][j]), W(str(b_), X0 + i * 76 + 33, y + 48, s=40, c=[BL, OR][j], k='center')] for i in range(e_)], W('%d = %d^%d' % (n, b_, e_), 1050, y + 50, s=40, c=Y, k='center')]))
            return autofit(seq('Writing numbers in index form', st))
    return None

# ------------------------------------------------------------------ nets of solids
def read_nets(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '4-4') or t not in (3, 4): return None
    tt = norm(q)
    m = re.search(r'cube[^.]*?(?:side|edge) (?:of )?(\d+(?:\.\d+)?) cm', tt)
    if m:
        a = float(m.group(1)); u = min(70, 280 / (3 * 1.0)); X0, Y0 = 380, 140
        sq = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)]
        def cell(c, r, col, fill=None): return PG([(X0 + c * u, Y0 + r * u), (X0 + (c + 1) * u, Y0 + r * u), (X0 + (c + 1) * u, Y0 + (r + 1) * u), (X0 + c * u, Y0 + (r + 1) * u)], col, fill)
        st = [('Step 1. A cube has 6 square faces, each %s cm by %s cm. Draw a row of three squares with the ruler.' % (_n(a), _n(a)), [[cell(c, r, WH) for c, r in sq[1:4]], W('%s cm' % _n(a), X0 + 0.5 * u, Y0 + 1 * u - 12, s=26, c=Y, k='center')], I.ruler((X0, Y0 + 2 * u + 12), (X0 + 3 * u, Y0 + 2 * u + 12), 3, u, 1, 30, label=False)),
              ('Step 2. Add one square above and one square below the middle square, and one more below that.', [[cell(c, r, WH) for c, r in (sq[0], sq[4], sq[5])]]),
              ('Step 3. This cross-shaped net folds up into a cube. Each face is %s × %s = %s cm², so the card needed is 6 × %s = %s cm².' % (_n(a), _n(a), _n(a * a), _n(a * a), _n(6 * a * a)), [W('card = 6 × %s = %s cm²' % (_n(a * a), _n(6 * a * a)), 900, 300, s=34, c=GR, k='center')])]
        if re.search(r'flaps', tt): st.append(('Step 4. Flaps for gluing go on the edges that will meet: a cube net needs 7 flaps. Draw each flap as a small trapezium on an edge.', [W('7 flaps', 900, 380, s=36, c=PK, k='center')]))
        return autofit(seq('The net of a cube', st))
    m = re.search(r'(?:cylinder|tin)[^.]*?radius (?:of )?(\d+(?:\.\d+)?) cm[^.]*?height (?:of )?(\d+(?:\.\d+)?) cm', tt)
    if m:
        r, h = float(m.group(1)), float(m.group(2)); pi = 22 / 7.0 if '22/7' in tt else 3.14; circ = 2 * pi * r
        u = min(26.0, 520 / circ); X0, Y0 = 120, 200; W_, H_ = circ * u, h * u
        st = [('Step 1. A cylinder has a curved side and two circular ends. The curved side opens out into a rectangle. Its height is the height of the cylinder: %s cm.' % _n(h), [BX(X0, Y0, W_, H_, BL), W('h = %s cm' % _n(h), X0 - 4, Y0 + H_ / 2, s=28, c=Y, k='right') if False else W('h = %s' % _n(h), X0 + 50, Y0 + H_ / 2 + 8, s=28, c=Y, k='center')]),
              ('Step 2. Its length is the distance round the circle: 2 × π × r = 2 × %s × %s = %s cm.' % (_n(pi) if pi == 3.14 else '22/7', _n(r), _n(circ)), [W('length = %s cm' % _n(circ), X0 + W_ / 2, Y0 + H_ / 2 - 20, s=30, c=GR, k='center')]),
              ('Step 3. Draw the two circular ends with the compasses, radius %s cm, touching the rectangle.' % _n(r), [CI(X0 + W_ * 0.3, Y0 - r * u - 8, r * u, OR), CI(X0 + W_ * 0.7, Y0 + H_ + r * u + 8, r * u, OR)], I.compasses((X0 + W_ * 0.3, Y0 - r * u - 16), r * u, 40, names=False)),
              ('Step 4. Card needed = rectangle + 2 circles = %s × %s + 2 × π × %s² = %s cm².' % (_n(circ), _n(h), _n(r), _n(circ * h + 2 * pi * r * r)), [W('area of card = %s cm²' % _n(circ * h + 2 * pi * r * r), 1000, 300, s=32, c=PK, k='center')])]
        return autofit(seq('The net of a cylinder', st))
    return None

# ------------------------------------------------------------------ data: mean, median, mode
def data_list(q):
    t = norm(q); head = re.split(r'\. ', t)[0]
    nums = [float(x) for x in re.findall(r'(?<![\w.])(\d+(?:\.\d+)?)(?![\w.%])', head)]
    return nums
def read_data(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '5-1'), (9, '5-1')): return None
    tt = norm(q)
    if re.search(r'\bmean\b', tt, re.I) and not re.search(r'class|f =', tt):
        v = data_list(q)
        if len(v) >= 3 and not re.search(r'fourth|four numbers', tt):
            mean = sum(v) / len(v); X0, Y0, hh = 200, 400, 220; k = hh / max(v); bw = min(90, 760 / len(v) - 20)
            bars = [[BX(X0 + i * (bw + 22), Y0 - x * k, bw, x * k, BL), W(_n(x), X0 + i * (bw + 22) + bw / 2, Y0 - x * k - 12, s=26, c=Y, k='center')] for i, x in enumerate(v)]
            st = [('Step 1. Draw a bar for each value: %s.' % ', '.join(_n(x) for x in v), [seg((X0 - 10, Y0), (X0 + len(v) * (bw + 22), Y0), WH), bars]),
                  ('Step 2. Add all the values: %s = %s.' % (' + '.join(_n(x) for x in v), _n(sum(v))), [W('total = %s' % _n(sum(v)), 1060, 220, s=34, c=GR, k='center')]),
                  ('Step 3. Share the total equally among the %d values: mean = %s ÷ %d = %s.' % (len(v), _n(sum(v)), len(v), _n(mean)), [W('mean = %s' % _n(mean), 1060, 290, s=36, c=PK, k='center')]),
                  ('Step 4. The mean is the level of the bars if they were all made equal. Draw it as a dotted line at %s.' % _n(mean), [DASH((X0 - 10, Y0 - mean * k), (X0 + len(v) * (bw + 22), Y0 - mean * k), PK, n=24)])]
            return autofit(seq('The mean of a list', st))
    if re.search(r'median|mode', tt, re.I) and not re.search(r'class', tt, re.I):
        v = data_list(q)
        if len(v) >= 3:
            s_ = sorted(v); n = len(s_); X0 = 150; step = min(120, 980 / n)
            boxes = lambda xs, col, y: [[BX(X0 + i * step, y, step - 10, 64, col), W(_n(x), X0 + i * step + (step - 10) / 2, y + 46, s=34, c=col, k='center')] for i, x in enumerate(xs)]
            med = s_[n // 2] if n % 2 else (s_[n // 2 - 1] + s_[n // 2]) / 2
            from collections import Counter
            cnt = Counter(v); top = max(cnt.values()); modes = sorted(x for x, c_ in cnt.items() if c_ == top)
            st = [('Step 1. Write the values in a row as they are given.', [boxes(v, WH, 180)]),
                  ('Step 2. Arrange them in order from smallest to largest.', [boxes(s_, BL, 290)])]
            if re.search(r'median', tt, re.I):
                if n % 2: st.append(('Step 3. There are %d values (odd), so the median is the middle one: number %d, which is %s.' % (n, n // 2 + 1, _n(med)), [BX(X0 + (n // 2) * step - 6, 284, step + 2, 76, GR), W('median = %s' % _n(med), 640, 440, s=38, c=GR, k='center')]))
                else: st.append(('Step 3. There are %d values (even), so the median is halfway between the two middle ones, %s and %s: (%s + %s) ÷ 2 = %s.' % (n, _n(s_[n // 2 - 1]), _n(s_[n // 2]), _n(s_[n // 2 - 1]), _n(s_[n // 2]), _n(med)), [BX(X0 + (n // 2 - 1) * step - 6, 284, 2 * step + 2, 76, GR), W('median = %s' % _n(med), 640, 440, s=38, c=GR, k='center')]))
            if re.search(r'mode', tt, re.I):
                st.append(('Step %d. The mode is the value that appears most often: %s appears %d times.' % (len(st) + 1, ' and '.join(_n(m_) for m_ in modes), top), [[BX(X0 + i * step - 6, 284, step + 2, 76, PK) for i, x in enumerate(s_) if x in modes], W('mode = %s' % ' and '.join(_n(m_) for m_ in modes), 640, 490, s=36, c=PK, k='center')]))
            return autofit(seq('Median and mode from a list', st))
    from_pairs = re.findall(r'([A-Za-z]+)\s+(\d+)', tt)
    if re.search(r'frequency table shows|bars show|survey', tt, re.I) and len(from_pairs) >= 3:
        pr = [(a, int(b)) for a, b in from_pairs if a.lower() not in ('find', 'is', 'and', 'the', 'of', 'than')]
        if len(pr) >= 3:
            X0, Y0, hh = 220, 420, 230; k = hh / max(v for _, v in pr); bw = min(110, 700 / len(pr) - 20)
            st = [('Step 1. Draw the axes. Write the items along the bottom and the numbers up the side.', [seg((X0, Y0), (X0 + len(pr) * (bw + 28) + 20, Y0), WH), seg((X0, Y0), (X0, Y0 - hh - 30), WH), [W(a, X0 + 14 + i * (bw + 28) + bw / 2, Y0 + 34, s=24, c=GY, k='center') for i, (a, v) in enumerate(pr)]])]
            for i, (a, v) in enumerate(pr): st.append(('Step %d. %s: draw a bar %d units high.' % (i + 2, a, v), [BX(X0 + 14 + i * (bw + 28), Y0 - v * k, bw, v * k, [BL, OR, GR, PK][i % 4]), W(str(v), X0 + 14 + i * (bw + 28) + bw / 2, Y0 - v * k - 12, s=28, c=Y, k='center')]))
            st.append(('The tallest bar is %s with %d. The total is %s = %d.' % (max(pr, key=lambda x: x[1])[0], max(v for _, v in pr), ' + '.join(str(v) for _, v in pr), sum(v for _, v in pr)), [W('total = %d' % sum(v for _, v in pr), 640, 480, s=34, c=PK, k='center')]))
            return autofit(seq('A bar chart from a frequency table', st))
    return None

# ------------------------------------------------------------------ circles
def read_circle(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '3-1'), (8, '3-2')) or not re.search(r'circle|wheel|semicircle|diameter|radius', q, re.I): return None
    tt = norm(q); mr = re.search(r'radius (?:of )?(\d+(?:\.\d+)?) ?(cm|m)', tt) or re.search(r'r = (\d+(?:\.\d+)?) ?(cm|m)', tt); md = re.search(r'diameter (?:of )?(\d+(?:\.\d+)?) ?(cm|m)', tt)
    if mr: r = float(mr.group(1)); un = mr.group(2)
    elif md: r = float(md.group(1)) / 2; un = md.group(2)
    else: return None
    pi = 22 / 7.0 if '22/7' in tt else 3.14; u = min(100.0, 160.0 / r); R = r * u; O = (400, 300)
    area = bool(re.search(r'area', tt, re.I)); semi = bool(re.search(r'semicircle', tt, re.I))
    st = [('Step 1. Set the compasses to the radius %s %s using a ruler, put the needle at the centre O and draw the circle.' % (_n(r), un), [dot(O), CI(O[0], O[1], R, OR)], I.compasses(O, R, 35, names=False)),
          ('Step 2. Draw the radius r = %s %s from O to the circle, and the diameter d = 2r = %s %s through O.' % (_n(r), un, _n(2 * r), un), [seg(O, (O[0] + R, O[1]), GR), seg((O[0] - R, O[1]), (O[0] + R, O[1]), BL), W('r = %s %s' % (_n(r), un), O[0] + R / 2, O[1] - 12, s=28, c=GR, k='center'), W('d = %s %s' % (_n(2 * r), un), O[0], O[1] + R + 38, s=28, c=BL, k='center')], I.ruler(O, (O[0] + R, O[1]), max(2, int(R / 40)), R / max(2, int(R / 40)), 1, 30, label=False))]
    if area: st.append(('Step 3. Area of a circle = π × r × r = %s × %s × %s = %s %s².%s' % (_n(pi) if pi == 3.14 else '22/7', _n(r), _n(r), _n(pi * r * r), un, ' A semicircle is half of this: %s %s².' % (_n(pi * r * r / 2), un) if semi else ''), [W('A = πr² = %s %s²' % (_n(pi * r * r), un), 920, 220, s=34, c=PK, k='center')]))
    else:
        L = 2 * pi * r; X1 = 640
        st.append(('Step 3. Imagine unrolling the edge of the circle into a straight line. Its length is the circumference C = π × d = %s × %s = %s %s.' % (_n(pi) if pi == 3.14 else '22/7', _n(2 * r), _n(L), un), [LN((O[0] - R, O[1] + R + 90), (O[0] - R + min(L * u, 760), O[1] + R + 90), PK, width=6), W('C = %s %s' % (_n(L), un), O[0] - R + min(L * u, 760) / 2, O[1] + R + 140, s=30, c=PK, k='center')]))
    return autofit(seq('Circle: radius, diameter and %s' % ('area' if area else 'circumference'), st))

# ------------------------------------------------------------------ distance-time graphs, drawn point by point
def read_speed(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-4'): return None
    sys.path.insert(0, os.path.join(HERE, 'maths')); import carddia, plotspec
    sp = carddia._dt_spec(q)
    if not sp or len(sp['points']) < 2: return None
    pts = sp['points']; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    sx, sy = plotspec.nice(max(xs), 8), plotspec.nice(max(ys), 8); x1 = math.ceil(max(xs) / sx) * sx + sx; y1 = math.ceil(max(ys) / sy) * sy + sy
    px, py, w, h = 190, 130, 780, 320; P = lambda x, y: (px + x / float(x1) * w, py + h - y / float(y1) * h)
    ax = AX(px, py, w, h, 0, x1, 0, y1, step=1, grid=False); ax['nolab'] = True
    tick = []
    v = 0
    while v <= x1 + 1e-9: tick += [W(_n(v), P(v, 0)[0], py + h + 30, s=22, c=GY, k='center'), LN(P(v, 0), P(v, y1), GY, width=1)]; v += sx
    v = 0
    while v <= y1 + 1e-9: tick += [W(_n(v), px - 12, P(0, v)[1] + 8, s=22, c=GY, k='right'), LN(P(0, v), P(x1, v), GY, width=1)]; v += sy
    st = [('Step 1. Draw the axes. Time goes along the bottom (%s), %s goes up the side (%s). Choose an even scale on each axis.' % (sp['xl'].split('(')[1].rstrip(')'), 'distance' if 'distance' in sp['yl'] else 'speed', sp['yl'].split('(')[1].rstrip(')')), [tick, ax, W(sp['xl'], px + w - 40, py + h + 64, s=26, c=Y, k='right'), W(sp['yl'], px + 10, py - 14, s=26, c=Y, k='left')])]
    for i, (a, b) in enumerate(pts):
        ops = [dot(P(a, b), PK, 8), lab('(%s, %s)' % (_n(a), _n(b)), P(a, b), 14, -14, PK, 22)]
        if i: ops.append(seg(P(*pts[i - 1]), P(a, b), BL, 5))
        st.append(('Step %d. Plot the point (%s, %s)%s.' % (i + 2, _n(a), _n(b), ' and join it to the last point with a ruler' if i else ''), ops, I.ruler(P(*pts[i - 1]), P(a, b), max(2, int(D(P(*pts[i - 1]), P(a, b)) / 40)), D(P(*pts[i - 1]), P(a, b)) / max(2, int(D(P(*pts[i - 1]), P(a, b)) / 40)), 1, 26, label=False) if i and D(P(*pts[i - 1]), P(a, b)) > 90 else []))
    a0, b0 = pts[0]; a1, b1 = pts[-1]
    if a1 > a0: st.append(('The gradient of the line is the speed (or the acceleration on a speed-time graph): change in the up-axis ÷ change in time = (%s − %s) ÷ (%s − %s) = %s.' % (_n(b1), _n(b0), _n(a1), _n(a0), _n((b1 - b0) / (a1 - a0))), [W('gradient = %s' % _n((b1 - b0) / (a1 - a0)), 1060, 200, s=30, c=GR, k='center')]))
    return autofit(seq('A graph drawn point by point', st))

READERS = [read_prob, read_money, read_indices, read_nets, read_data, read_circle, read_speed]

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.'); sys.path.insert(0, os.path.join(HERE, 'maths')); sys.path.insert(0, os.path.join(HERE, 'maths8')); import worked9, worked8
    tot = {}
    for g, W_ in ((9, worked9.WORKED), (8, worked8.WORKED)):
        for (mid, t), exs in sorted(W_.items()):
            for k, (q, st, a) in enumerate(exs):
                key = (g, mid); n = tot.setdefault(key, [0, 0]); bd = None
                if not any(mid == m_ for m_ in ('5-2', '3-3', '3-5', '1-3', '4-4', '5-1', '3-1', '3-2', '3-4')): continue
                n[1] += 1
                for r in READERS:
                    try: bd = r(g, mid, t, q, st, a)
                    except Exception as e: print('EXC', g, mid, t, k, repr(e)[:100]); bd = None
                    if bd: break
                if bd: n[0] += 1; render(bd, os.path.join(out, 'g3_%d_%s_%d_%d' % (g, mid.replace('-', ''), t, k)))
    for key, (a, b) in sorted(tot.items()):
        if b: print(key, a, '/', b)
