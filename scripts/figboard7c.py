"""More step-by-step drawn worked examples for Grade 7 maths (see figboard7.py, which collects the readers): rounding number lines, prime grids, fraction bars,
decimal place-value and shifting boards, algebra tiles, balances, length/area/volume figures, time lines, temperature scales, money bars and the like.
Each reader gets (grade, module, topic, question, steps, answer) and returns a board or None."""
import re, math, sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
M_ = '−'
FILL = ['rgba(120,170,255,.45)', 'rgba(255,170,90,.45)', 'rgba(120,230,150,.45)', 'rgba(255,130,190,.45)']
COL = [BL, OR, GR, PK]

def fr(s):
    """Fraction -> board text (mixed numbers use \\f{a|b})"""
    s = Fraction(s)
    if s.denominator == 1: return '{:,}'.format(s.numerator).replace(',', ' ')
    w = s.numerator // s.denominator; r = s - w
    return ('%d ' % w if w else '') + '\\f{%d|%d}' % (r.numerator, r.denominator)
def dec(v):
    v = float(v)
    return ('%g' % round(v, 6))
def thou(v):
    v = int(round(v)); return '{:,}'.format(v).replace(',', ' ')
def fracs_in(q):
    """every number in the question as a Fraction: mixed numbers like '2 \\f{1|3}', fractions '\\f{3|4}' and plain numbers"""
    out = []
    for m in re.finditer(r'(?:(\d+)\s+)?\\f\{(\d+)\|(\d+)\}|(\d+(?:\.\d+)?)', q):
        if m.group(2): out.append(Fraction(int(m.group(1) or 0)) + Fraction(int(m.group(2)), int(m.group(3))))
        else: out.append(Fraction(m.group(4)))
    return out
def nums(q):
    q = q.replace(M_, '-')
    return [float(x.replace(' ', '')) for x in re.findall(r'-?\d[\d ]*\d(?:\.\d+)?|-?\d(?:\.\d+)?', q)]

def lab_sq(x, y, w, h, col, fill=None): return PG([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, fill)

def tape(x, y, w, h, N, k, col=BL, fill=FILL[0], names=None, start=0):
    """a bar cut in N equal parts with k of them shaded (from part `start`)"""
    ops = [lab_sq(x + w * i / N, y, w / N, h, WH) for i in range(N)] if N <= 36 else [BX(x, y, w, h, WH)]
    for i in range(start, start + k): ops.append(lab_sq(x + w * i / N, y, w / N, h, col, fill))
    return ops

# ====================================================================== whole numbers
PLACES = {'million': 1000000, 'hundred thousand': 100000, 'ten thousand': 10000, 'thousand': 1000, 'hundred': 100, 'ten': 10}
def round_lines(n, unit, y, pname, idx):
    lo = int(n // unit * unit); hi = lo + unit; X0, w = 160, 960; P = lambda v: X0 + w * (v - lo) / float(hi - lo); mid_ = lo + unit / 2.0
    back = pname
    r = hi if n - lo >= unit / 2.0 else lo
    base = [seg((X0, y), (X0 + w, y)), LN((P(lo), y - 12), (P(lo), y + 12), WH, width=3), LN((P(hi), y - 12), (P(hi), y + 12), WH, width=3), LN((P(mid_), y - 20), (P(mid_), y + 20), PK, width=3),
            W(thou(lo), P(lo), y + 52, s=28, c=BL, k='center'), W(thou(hi), P(hi), y + 52, s=28, c=BL, k='center'), W('halfway ' + thou(mid_), P(mid_), y - 34, s=24, c=PK, k='center')]
    mark = [dot((P(n), y), OR, 10), W(thou(n), P(n), y + 92 if abs(P(n) - P(lo)) < 150 or abs(P(n) - P(hi)) < 150 else y + 52, s=28, c=OR, k='center')]
    near = [AR((P(n), y - 62), (P(r), y - 62), GR, ctrl=((P(n) + P(r)) / 2, y - 110), width=4), W('nearer to ' + thou(r), (P(n) + P(r)) / 2, y - 112, s=26, c=GR, k='center')]
    return [('Step %d. To round to the nearest %s, find the two multiples of %s that %s lies between: %s and %s. Draw a number line from %s to %s and mark the halfway point %s.' % (idx, back, thou(unit), thou(n), thou(lo), thou(hi), thou(lo), thou(hi), thou(mid_)), base),
            ('Step %d. Mark %s on the line. It is %s the halfway point, so it is nearer to %s.' % (idx + 1, thou(n), 'after' if n >= mid_ else 'before', thou(r)), mark + near),
            ('Rounded to the nearest %s, %s becomes %s.' % (back, thou(n), thou(r)), [W('%s ≈ %s' % (thou(n), thou(r)), 640, y + 130, s=34, c=Y, k='center')])]
def round_board(n, places):
    st = []
    pl = len(places)
    for j, (pname, unit) in enumerate(places):
        y = 230 if pl == 1 else (190 + 150 * j)
        for k, (s_, o_) in enumerate(round_lines(n, unit, y, pname, 1 + 3 * j)):
            if j == 0 and k == 0: st.append((s_, o_))
            else: st.append((s_, o_))
    return autofit(seq('Rounding off on a number line', st))
def read_round7(q, ans):
    m = re.findall(r'nearest (hundred thousand|ten thousand|thousand|hundred|million|ten)\b', q)
    if not m: return None
    n = nums(q)
    if not n: return None
    num = None
    for tok in re.findall(r'\d[\d ]*\d', q):
        v = int(tok.replace(' ', ''))
        if v >= 100: num = v; break
    if not num: return None
    seen = []
    for p in m:
        if p not in seen: seen.append(p)
    return round_board(num, [(p, PLACES[p]) for p in seen[:2]])

def is_prime(n):
    if n < 2: return False
    return all(n % d for d in range(2, int(n ** .5) + 1))
def grid_board(lo, hi):
    cnt = hi - lo + 1; cols = 10 if cnt > 20 else 7; rows = (cnt + cols - 1) // cols; cw, ch = 90, 56; X0 = 640 - cols * cw / 2; Y0 = 160
    cell = lambda i: (X0 + (i % cols) * cw + cw / 2, Y0 + (i // cols) * ch)
    ns = list(range(lo, hi + 1))
    st = [('Step 1. Write the whole numbers from %d to %d in rows.' % (lo, hi), [W(str(v), cell(i)[0], cell(i)[1], s=32, c=WH, k='center') for i, v in enumerate(ns)])]
    ev = [i for i, v in enumerate(ns) if v % 2 == 0 and v != 2]
    st.append(('Step 2. Cross out the even numbers. They can be divided by 2, so they have more than two factors (2 itself is the only even prime).', [LN((cell(i)[0] - 22, cell(i)[1] - 10), (cell(i)[0] + 22, cell(i)[1] - 10 + 14), RD if False else GY, width=3) for i in ev]))
    od = [i for i, v in enumerate(ns) if v % 2 and v > 3 and not is_prime(v)]
    st.append(('Step 3. Cross out the odd numbers that divide by 3, 5 or 7, such as 9, 15, 21, 25, 27 and 35. They are composite.', [LN((cell(i)[0] - 22, cell(i)[1] - 10), (cell(i)[0] + 22, cell(i)[1] - 10 + 14), PK, width=3) for i in od]))
    pr = [v for v in ns if is_prime(v)]
    st.append(('Step 4. The numbers left are the primes: %s. Each has exactly two factors, 1 and itself.' % ', '.join(str(v) for v in pr), [OV(cell(i)[0], cell(i)[1] - 12, 30, 26, GR) for i, v in enumerate(ns) if is_prime(v)] + [W('primes: ' + ', '.join(str(v) for v in pr), 640, Y0 + rows * ch + 30, s=30, c=GR, k='center')]))
    return autofit(seq('Finding prime numbers in a grid', st))
def table_board(title, head, rows, cx, steps_txt, s=32, y0=170, dy=56, colors=None):
    """head: list of column titles, rows: list of lists; one step per row"""
    colors = colors or COL
    st = [(steps_txt[0], [W(h, cx[i], y0, s=s, c=Y, k='center') for i, h in enumerate(head)] + [seg((cx[0] - 90, y0 + 18), (cx[-1] + 140, y0 + 18))])]
    for r, row in enumerate(rows):
        st.append((steps_txt[min(r + 1, len(steps_txt) - 1)], [W(str(v), cx[i], y0 + 20 + dy * (r + 1), s=s, c=colors[i % 4], k='center') for i, v in enumerate(row)]))
    return autofit(seq(title, st))
def read_classify(q, ans):
    m = re.search(r'even, odd or prime:\s*([\d, ]+)', q)
    if m:
        ns = [int(x) for x in re.findall(r'\d+', m.group(1))]
        rows = []
        for v in ns:
            fac = [d for d in range(1, v + 1) if v % d == 0]
            rows.append([v, 'even' if v % 2 == 0 else 'odd', ' '.join(str(d) for d in fac) if len(fac) <= 6 else '%d factors' % len(fac), 'prime' if is_prime(v) else 'not prime'])
        return table_board('Even, odd and prime', ['number', 'even or odd', 'factors', 'prime?'], rows, [220, 480, 780, 1030],
                           ['Step 1. Make a table with a row for each number. Last digit 0, 2, 4, 6, 8 means even; 1, 3, 5, 7, 9 means odd. A prime has exactly two factors.'] + ['Step %d. %d: it ends in %d so it is %s. Its factors are %s, so it is %s.' % (i + 2, v, v % 10, r[1], r[2], r[3]) for i, (v, r) in enumerate(zip(ns, rows))], s=34)
    m = re.search(r'between (\d+) and (\d+)', q)
    if m and 'prime' in q.lower() and 'List' in q: return grid_board(int(m.group(1)) + 1, int(m.group(2)) - 1)
    m = re.search(r'Is (\d+) a prime', q)
    if m:
        v = int(m.group(1)); fs = [d for d in range(2, int(v ** .5) + 1) if v % d == 0]
        if not fs: return None
        a, b = fs[0], v // fs[0]
        dots = [DT(400 + j * 30, 270 + i * 26, COL[i % 4], 7) for i in range(a) for j in range(b)]
        return autofit(seq('Is it a prime number?', [
            ('Step 1. A prime number has only two factors. To test %d, try dividing it by small primes: 2, 3, 5, 7 ... until one divides exactly.' % v, [W('%d  ÷  2 ? 3 ? 5 ? 7 ?' % v, 640, 160, s=44, c=Y, k='center')]),
            ('Step 2. %d ÷ %d = %d with no remainder, so %d is a factor of %d.' % (v, a, b, a, v), [W('%d × %d = %d' % (a, b, v), 640, 220, s=44, c=PK, k='center')]),
            ('Step 3. Arrange %d dots in %d rows of %d. A number that can be arranged in a rectangle like this has more than two factors, so it is NOT prime.' % (v, a, b), dots + [W('%d rows of %d' % (a, b), 400 + b * 30 + 40, 270 + a * 13, s=30, c=OR, k='left')])]))
    m = re.search(r'whether (\d+) \+ (\d+) is odd or even, and whether (\d+) . (\d+)', q)
    if m:
        a, b, c, d = (int(m.group(i)) for i in (1, 2, 3, 4))
        return table_board('Odd and even results', ['sum / product', 'parts', 'rule', 'result'], [['%d + %d' % (a, b), '%s + %s' % ('odd' if a % 2 else 'even', 'odd' if b % 2 else 'even'), 'odd + even = odd', 'odd' if (a + b) % 2 else 'even'], ['%d × %d' % (c, d), '%s × %s' % ('odd' if c % 2 else 'even', 'odd' if d % 2 else 'even'), 'odd × odd = odd', 'odd' if (c * d) % 2 else 'even']], [220, 480, 780, 1030],
                           ['Step 1. Look only at whether each number is odd or even.', 'Step 2. Odd plus even always gives an odd number.', 'Step 3. Odd times odd always gives an odd number.'], s=32)
    return None

def seq_board(terms, nxt):
    d = terms[1] - terms[0]; rule = d != 0 and all(terms[i + 1] - terms[i] == d for i in range(len(terms) - 1))
    allt = terms + nxt; n = len(allt); X0, w = 100, 1080; P = lambda i: X0 + w * (i + .5) / n
    if rule: lab_ = ('+ %s' % dec(d)) if d > 0 else ('− %s' % dec(-d))
    else: return None
    st = [('Step 1. Write the terms of the sequence in boxes: %s.' % ', '.join(dec(t) for t in terms), [W(dec(t), P(i), 260, s=40, c=WH, k='center') for i, t in enumerate(terms)] + [BX(P(i) - 40, 215, 80, 60, GY) for i in range(len(terms))])]
    st.append(('Step 2. Find the difference between neighbouring terms. Each time we %s %s, so the rule is %s.' % ('add' if d > 0 else 'subtract', dec(abs(d)), lab_), [AR((P(i) + 38, 215), (P(i + 1) - 38, 215), GR, ctrl=((P(i) + P(i + 1)) / 2, 160), width=4) for i in range(len(terms) - 1)] + [W(lab_, (P(i) + P(i + 1)) / 2, 160, s=28, c=GR, k='center') for i in range(len(terms) - 1)]))
    st.append(('Step 3. Apply the rule to find the next terms: %s.' % ', '.join(dec(t) for t in nxt), [BX(P(len(terms) + i) - 40, 215, 80, 60, OR) for i in range(len(nxt))] + [W(dec(t), P(len(terms) + i), 260, s=40, c=OR, k='center') for i, t in enumerate(nxt)] +
               [AR((P(len(terms) + i - 1) + 38, 215), (P(len(terms) + i) - 38, 215), OR, ctrl=((P(len(terms) + i - 1) + P(len(terms) + i)) / 2, 160), width=4) for i in range(len(nxt))]))
    return autofit(seq('A number sequence and its rule', st))
def read_seqs(q, ans):
    m = re.search(r'sequence\s+((?:[\d.]+(?: \\f\{\d+\|\d+\})?|\\f\{\d+\|\d+\}),\s*)+', q)
    if not m: return None
    body = q[q.index('sequence') + 8:]; body = body.split('…')[0]
    items = [x.strip() for x in body.split(',') if x.strip()]
    ts = []
    for it in items:
        f = fracs_in(it)
        if len(f) != 1 and not (len(f) == 2 and '\\f' in it):
            f = [sum(f)] if f else []
        if f: ts.append(f[0] if '\\f' not in it else f[0])
    ts = [t for t in ts if t is not None]
    if len(ts) < 3: return None
    d = ts[1] - ts[0]
    if any(ts[i + 1] - ts[i] != d for i in range(len(ts) - 1)): return None
    nx = [ts[-1] + d, ts[-1] + 2 * d]
    return _seq_frac(ts, nx)
def _seq_frac(ts, nx):
    d = ts[1] - ts[0]; allt = ts + nx; n = len(allt); X0, w = 90, 1100; P = lambda i: X0 + w * (i + .5) / n
    lab_ = ('+ ' if d > 0 else '− ') + fr(abs(d)); bw = min(80, w / n - 14)
    st = [('Step 1. Write the terms of the sequence in boxes.', [BX(P(i) - bw / 2, 215, bw, 64, GY) for i in range(len(ts))] + [W(fr(t), P(i), 262, s=34, c=WH, k='center') for i, t in enumerate(ts)]),
          ('Step 2. Find the difference between neighbouring terms. It is the same each time, so the rule is %s.' % lab_.replace('\\f{', '').replace('|', '/').replace('}', ''), [AR((P(i) + bw / 2, 215), (P(i + 1) - bw / 2, 215), GR, ctrl=((P(i) + P(i + 1)) / 2, 160), width=4) for i in range(len(ts) - 1)] + [W(lab_, (P(i) + P(i + 1)) / 2, 160, s=26, c=GR, k='center') for i in range(len(ts) - 1)]),
          ('Step 3. Apply the rule twice to find the next two terms.', [BX(P(len(ts) + i) - bw / 2, 215, bw, 64, OR) for i in range(len(nx))] + [W(fr(t), P(len(ts) + i), 262, s=34, c=OR, k='center') for i, t in enumerate(nx)] + [AR((P(len(ts) + i - 1) + bw / 2, 215), (P(len(ts) + i) - bw / 2, 215), OR, ctrl=((P(len(ts) + i - 1) + P(len(ts) + i)) / 2, 160), width=4) for i in range(len(nx))])]
    return autofit(seq('A sequence and its rule', st))
def read_calc(q, ans):
    """order of operations expressions and the seats example"""
    import figboard6 as f6
    if re.search(r'rows of \d+ seats', q):
        m = re.search(r'(\d+) rows of (\d+) seats.*?(\d+) rows', q.replace('Three', '3'))
        r, s, rem = int(m.group(1)), int(m.group(2)), int(m.group(3)) if m else 3
        dots = [DT(380 + j * 60, 170 + i * 22, GR if i < r - rem else GY, 7) for i in range(r) for j in range(s)]
        return autofit(seq('Rows of seats', [('Step 1. The bus has %d rows of %d seats. Draw each seat as a dot: %d rows, %d seats in each row.' % (r, s, r, s), dots),
                                             ('Step 2. Three rows are removed. Rub out the last three rows (grey dots).', [LN((340, 170 + (r - rem) * 22 - 12), (380 + s * 60, 170 + (r - rem) * 22 - 12), RD if False else PK, width=3)]),
                                             ('Step 3. The seats left are %d rows of %d: %d × %d = %d seats.' % (r - rem, s, r - rem, s, (r - rem) * s), [W('%d × %d = %d seats' % (r - rem, s, (r - rem) * s), 1000, 330, s=36, c=Y, k='center')])]))
    try:
        bd = f6.read_order(8, '1-2', 1, q, [], ans)
    except Exception: bd = None
    return bd
def read_cartons(q, ans):
    m = re.search(r'sells (\d+) cartons.*?(\d+) packets.*?Sh (\d+)', q)
    if not m: return None
    a, b, c = (int(m.group(i)) for i in (1, 2, 3)); x = [150, 530, 910]
    return autofit(seq('Total sales step by step', [
        ('Step 1. %d cartons, each with %d packets. Draw a box for the cartons and an arrow to the packets.' % (a, b), [BX(x[0], 200, 200, 90, BL), W('%d cartons' % a, x[0] + 100, 255, s=32, c=BL, k='center'), AR((x[0] + 210, 245), (x[1] - 10, 245), WH), W('× %d' % b, (x[0] + x[1]) / 2 + 100, 225, s=30, c=OR, k='center'), BX(x[1], 200, 250, 90, OR), W('%s packets' % thou(a * b), x[1] + 125, 255, s=32, c=OR, k='center')]),
        ('Step 2. Each packet costs Sh %d. Multiply the number of packets by the price.' % c, [AR((x[1] + 260, 245), (x[2] - 10, 245), WH), W('× %d' % c, (x[1] + x[2]) / 2 + 130, 225, s=30, c=OR, k='center'), BX(x[2], 200, 260, 90, GR), W('Sh %s' % thou(a * b * c), x[2] + 130, 255, s=32, c=GR, k='center')]),
        ('So the total sales are %d × %d × %d = Sh %s.' % (a, b, c, thou(a * b * c)), [W('total = Sh %s' % thou(a * b * c), 640, 400, s=44, c=PK, k='center')])]))

# ====================================================================== divisibility, GCD, LCM
def read_divis(q, ans):
    m = re.search(r'(?:whether|Is) ([\d ]+\d) (?:is )?divisible', q) or re.search(r'show that ([\d ]+\d) is divisible by (\d+)', q)
    if not m: return None
    n = int(m.group(1).replace(' ', '')); s = str(n); ds = sum(int(c) for c in s)
    tests = [('2', 'last digit %s is even' % s[-1], n % 2 == 0), ('3', 'digit sum %d divides by 3' % ds, n % 3 == 0), ('4', 'last two digits %s' % s[-2:], n % 4 == 0), ('5', 'last digit is 0 or 5', n % 5 == 0),
             ('6', 'divisible by 2 and by 3', n % 6 == 0), ('8', 'last three digits %s' % s[-3:], n % 8 == 0), ('9', 'digit sum %d divides by 9' % ds, n % 9 == 0), ('11', 'alternate digit sums', n % 11 == 0)]
    asked = re.findall(r'\b(\d+)\b', q.split('divisible by')[1].split('.')[0].split('?')[0]) if 'divisible by' in q else ['2', '3', '6']
    asked = [a for a in asked if a in [t[0] for t in tests]] or ['2', '3']
    rows = [[t[0], t[1], 'yes' if t[2] else 'no'] for t in tests if t[0] in asked]
    digs = [W(c, 640 - len(s) * 30 + i * 60, 190, s=52, c=COL[i % 4], k='center') for i, c in enumerate(s)]
    st = [('Step 1. Write the number %s. We will use the divisibility tests, so no long division is needed.' % thou(n), digs)]
    st.append(('Step 2. Add the digits: %s = %d. This sum is used for the tests of 3 and 9.' % (' + '.join(s), ds), [W('digit sum = %d' % ds, 640, 260, s=36, c=Y, k='center')]))
    for i, r in enumerate(rows):
        st.append(('Step %d. Test for %s: %s. So %s %s divisible by %s.' % (i + 3, r[0], r[1], thou(n), 'is' if r[2] == 'yes' else 'is not', r[0]), [W('by %s: %s  →  %s' % (r[0], r[1], r[2]), 640, 320 + 42 * i, s=30, c=GR if r[2] == 'yes' else PK, k='center')]))
    return autofit(seq('Testing divisibility', st))
def read_missing_digit(q, ans):
    m = re.search(r'digit that can replace \* so that (\d+)\* is divisible by 3', q)
    if not m: return None
    p = m.group(1); s = sum(int(c) for c in p)
    return autofit(seq('Finding a missing digit', [('Step 1. Write the number with the missing digit as a star: %s*.' % p, [W(p + '*', 640, 220, s=64, c=WH, k='center')]),
        ('Step 2. A number divides by 3 when the sum of its digits divides by 3. The known digits add to %s = %d.' % (' + '.join(p), s), [W('%s + * = %d + *' % (' + '.join(p), s), 640, 320, s=40, c=Y, k='center')]),
        ('Step 3. The next multiple of 3 above %d is %d, so * = %d - %d = %d. The number is %s%d.' % (s, (s // 3 + 1) * 3, (s // 3 + 1) * 3, s, (s // 3 + 1) * 3 - s, p, (s // 3 + 1) * 3 - s), [W('smallest digit: %d' % ((s // 3 + 1) * 3 - s) if s % 3 else 'smallest digit: 0', 640, 410, s=44, c=GR, k='center')])]))
def multiples_board(a, b, unit='minutes'):
    L = a * b // math.gcd(a, b); N = L // 1
    rows = [(a, 220, BL), (b, 330, OR)]; X0, w = 140, 1000; P = lambda v: X0 + w * v / float(L + max(a, b) // 2)
    st = [('Step 1. Draw a time line from 0 to %d %s. We want the first time both events happen together, the lowest common multiple (LCM) of %d and %d.' % (L, unit, a, b), [seg((X0, 440), (P(L + max(a, b) // 2), 440))] + [LN((P(v), 430), (P(v), 450), WH, width=2) for v in range(0, L + 1, math.gcd(a, b))] + [W('0', P(0), 485, s=24, c=GY, k='center'), W(str(L), P(L), 485, s=24, c=GY, k='center')])]
    for k, (v, y, c) in enumerate(rows):
        st.append(('Step %d. Mark every multiple of %d: %s ...' % (k + 2, v, ', '.join(str(v * i) for i in range(1, min(L // v, 6) + 1))), [DT(P(v * i), y, c, 9) for i in range(0, L // v + 1)] + [W('every %d' % v, X0 - 20, y + 8, s=28, c=c, k='right') if False else W('every %d' % v, 60, y + 8, s=26, c=c)]))
    st.append(('Step 4. The first place where both rows have a dot is %d. So the LCM of %d and %d is %d.' % (L, a, b, L), [OV(P(L), 275, 30, 90, Y), W('LCM = %d' % L, P(L), 160, s=36, c=Y, k='center')]))
    return autofit(seq('Common multiples on a line', st))
def pieces_board(a, b, unit='m'):
    g = math.gcd(a, b); X0, w = 140, 1000; k = w / float(max(a, b))
    st = [('Step 1. Draw the two lengths as bars: %d %s and %d %s.' % (a, unit, b, unit), [lab_sq(X0, 190, a * k, 60, BL), W('%d %s' % (a, unit), X0 + a * k / 2, 227, s=30, c=BL, k='center'), lab_sq(X0, 290, b * k, 60, OR), W('%d %s' % (b, unit), X0 + b * k / 2, 327, s=30, c=OR, k='center')]),
          ('Step 2. Cut both into equal pieces with no waste. The piece length must divide both %d and %d, and we want it as large as possible: the greatest common divisor (GCD).' % (a, b), [LN((X0 + i * g * k, 180), (X0 + i * g * k, 260), PK, width=3) for i in range(1, a // g)] + [LN((X0 + i * g * k, 280), (X0 + i * g * k, 360), PK, width=3) for i in range(1, b // g)]),
          ('Step 3. Each piece is %d %s long: %d pieces from the first and %d from the second. The GCD of %d and %d is %d.' % (g, unit, a // g, b // g, a, b, g), [W('GCD = %d %s' % (g, unit), 640, 430, s=40, c=Y, k='center')])]
    return autofit(seq('Equal pieces and the GCD', st))
def read_gcd(q, ans):
    n = [int(x.replace(' ', '')) for x in re.findall(r'\d[\d ]*\d|\d', q.replace('4 536', 'x'))]
    nn = [v for v in n]
    qq = q
    if re.search(r'rope|cut into equal', qq) and len(nn) >= 2:
        return pieces_board(nn[0], nn[1])
    if re.search(r'bells|ring together', qq):
        m = re.findall(r'every (\d+) minutes', qq)
        if len(m) == 2: return multiples_board(int(m[0]), int(m[1]))
    if re.search(r'share equally among|sacks', qq):
        if 'sacks' in qq:
            m = re.findall(r'(\d+) kg', qq)
            if len(m) >= 2: return multiples_board(int(m[0]), int(m[1]), 'kg')
        m = re.search(r'(\d+) pencils and (\d+) erasers', qq)
        if m: return pieces_board(int(m.group(1)), int(m.group(2)), 'items')
    m = re.search(r'(GCD|LCM)[^.]* of (\d+) and (\d+)', qq)
    if m:
        import figboard7b as G
        return G.gcd_lcm_board(int(m.group(2)), int(m.group(3)))
    m = re.search(r'(GCD|LCM)[^.]* of (\d+), (\d+) and (\d+)', qq)
    if m:
        v = [int(m.group(i)) for i in (2, 3, 4)]; g = math.gcd(math.gcd(v[0], v[1]), v[2]); l = v[0] * v[1] // math.gcd(v[0], v[1]); l = l * v[2] // math.gcd(l, v[2])
        import figboard7b as G
        pf = G.pf
        cols = [pf(x) for x in v]
        rows = [['%d' % x, ' × '.join(str(p) for p in c)] for x, c in zip(v, cols)]
        return table_board('GCD and LCM of three numbers', ['number', 'prime factors'], rows, [330, 760],
                           ['Step 1. Write each number as a product of prime factors.'] + ['Step %d. %d = %s.' % (i + 2, x, r[1]) for i, (x, r) in enumerate(zip(v, rows))] + ['Step 5. GCD: multiply the primes common to all three, with the lowest powers. LCM: multiply all the primes with the highest powers.'], s=36) if False else _gl3(v, cols, g, l)
    return None
def _gl3(v, cols, g, l):
    rows = ['%d = %s' % (x, ' × '.join(str(p) for p in c)) for x, c in zip(v, cols)]
    st = [('Step 1. Write each number as a product of its prime factors.', [W(r, 200, 200 + 60 * i, s=40, c=COL[i], k='left') for i, r in enumerate(rows)]),
          ('Step 2. GCD: multiply the primes that are in all three numbers, each with its lowest power. LCM: multiply every prime that appears, with its highest power.', [W('GCD = %d' % g, 900, 230, s=44, c=GR, k='center'), W('LCM = %d' % l, 900, 330, s=44, c=PK, k='center')]),
          ('Check: the GCD divides every number and the LCM is divisible by every number.', [W('%d divides %s' % (g, ', '.join(str(x) for x in v)), 640, 440, s=30, c=Y, k='center')])]
    return autofit(seq('GCD and LCM of three numbers', st))

# ====================================================================== fractions
def unit_bar(x, y, w, h, N, units, shade, col, fill, label=None):
    """`units` whole bars side by side, each cut into N parts; `shade` parts shaded from the left"""
    ops = []; uw = w / float(units)
    for u in range(units):
        for i in range(N): ops.append(lab_sq(x + u * uw + uw * i / N, y, uw / N, h, WH))
        ops.append(BX(x + u * uw, y, uw, h, GY))
    for i in range(shade): ops.append(lab_sq(x + (w / float(units * N)) * i, y, w / float(units * N), h, col, fill))
    return ops
def lcm(a, b): return a * b // math.gcd(a, b)
def compare_board(fs, desc=False, between=False):
    N = 1
    for f in fs: N = lcm(N, f.denominator)
    units = int(math.ceil(max(fs))); X0, w = 180, 880 if units == 1 else 920; h = 44 if len(fs) > 2 else 56; y0 = 170; dy = 90 if len(fs) <= 3 else 70
    bars = []
    st = [('Step 1. Find a common denominator for the fractions: %d. Cut equal bars into %d equal parts.' % (N, N), [W('common denominator = %d' % N, 640, 128, s=34, c=Y, k='center')] + [o for i in range(len(fs)) for o in unit_bar(X0, y0 + dy * i, w, h, N, units, 0, COL[i], FILL[i])])]
    for i, f in enumerate(fs):
        k = int(f * N)
        st.append(('Step %d. %s = %d/%d, so shade %d of the %d parts.' % (i + 2, fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), k, N, k, N * units), unit_bar(X0, y0 + dy * i, w, h, N, units, k, COL[i], FILL[i]) + [W('%s' % fr(f), X0 - 70, y0 + dy * i + h * .7, s=28, c=COL[i], k='center'), W('%d/%d' % (k, N), X0 + w + 70, y0 + dy * i + h * .7, s=28, c=COL[i], k='center')]))
    order = sorted(fs, reverse=desc)
    say_ = 'The longest shaded bar is the largest fraction. In order from %s: %s.' % ('largest' if desc else 'smallest', ', '.join(fr(f).replace('\\f{', '').replace('|', '/').replace('}', '') for f in order))
    st.append((say_, [W((' > ' if desc else ' < ').join(fr(f) for f in order), 640, y0 + dy * len(fs) + 10, s=36, c=PK, k='center')]))
    return autofit(seq('Comparing fractions with bars', st))
def addsub_board(a, b, sub):
    r = a - b if sub else a + b; N = lcm(a.denominator, b.denominator); N = lcm(N, r.denominator); units = int(math.ceil(max(a, b, r))); X0, w, h = 180, 900 if units == 1 else 920, 50
    ka, kb, kr = int(a * N), int(b * N), int(r * N)
    sym = '−' if sub else '+'
    st = [('Step 1. Use the common denominator %d. Draw three bars, each cut into %d equal parts.' % (N, N), [W('common denominator = %d' % N, 640, 128, s=34, c=Y, k='center')] + [o for i in range(3) for o in unit_bar(X0, 170 + 85 * i, w, h, N, units, 0, COL[i], FILL[i])]),
          ('Step 2. First fraction: %s = %d/%d. Shade %d parts.' % (fr(a).replace('\\f{', '').replace('|', '/').replace('}', ''), ka, N, ka), unit_bar(X0, 170, w, h, N, units, ka, BL, FILL[0]) + [W(fr(a), X0 - 80, 205, s=28, c=BL, k='center')]),
          ('Step 3. Second fraction: %s = %d/%d. %s' % (fr(b).replace('\\f{', '').replace('|', '/').replace('}', ''), kb, N, 'Shade %d parts.' % kb), unit_bar(X0, 255, w, h, N, units, kb, OR, FILL[1]) + [W(fr(b), X0 - 80, 290, s=28, c=OR, k='center')]),
          ('Step 4. %s the parts: %d %s %d = %d parts out of %d, which is %s.' % ('Take away' if sub else 'Add', ka, '−' if sub else '+', kb, kr, N, fr(r).replace('\\f{', '').replace('|', '/').replace('}', '')), unit_bar(X0, 340, w, h, N, units, kr, GR, FILL[2]) + [W(fr(r), X0 - 80, 375, s=28, c=GR, k='center'), W('%s %s %s = %s' % (fr(a), sym, fr(b), fr(r)), 640, 460, s=38, c=PK, k='center')])]
    return autofit(seq('Adding and subtracting fractions', st) if not sub else seq('Subtracting fractions', st))
def fof_board(total, f, unit=''):
    num, den = f.numerator, f.denominator; part = Fraction(total) / den
    X0, w, y = 160, 960, 230
    sh = (lambda v: fr(v))
    st = [('Step 1. Draw a bar for the whole amount, %s%s, and cut it into %d equal parts (the denominator).' % (fr(total), (' ' + unit) if unit else '', den), [lab_sq(X0, y, w, 70, WH)] + [LN((X0 + w * i / den, y), (X0 + w * i / den, y + 70), WH, width=2) for i in range(1, den)] + [W(fr(total) + (' ' + unit if unit else ''), X0 + w / 2, y - 24, s=34, c=Y, k='center')]),
          ('Step 2. Each part is %s ÷ %d = %s%s.' % (fr(total), den, fr(part), (' ' + unit) if unit else ''), [W(fr(part), X0 + w * (i + .5) / den, y + 46, s=26 if den > 6 else 32, c=GY, k='center') for i in range(den)]),
          ('Step 3. Shade %d of the %d parts for the fraction %s.' % (num, den, fr(f).replace('\\f{', '').replace('|', '/').replace('}', '')), [lab_sq(X0 + w * i / den, y, w / den, 70, BL, FILL[0]) for i in range(num)]),
          ('Step 4. %d parts × %s = %s%s. So %s of %s is %s%s.' % (num, fr(part), fr(part * num), (' ' + unit) if unit else '', fr(f), fr(total), fr(part * num), (' ' + unit) if unit else ''), [BX(X0, y - 4, w * num / den, 78, GR), W('= %s%s' % (fr(part * num), (' ' + unit) if unit else ''), X0 + w * num / den / 2, y + 126, s=38, c=GR, k='center')])]
    return autofit(seq('A fraction of an amount', st))
def area_mul_board(a, b):
    X0, Y0, S = 400, 150, 300; cw, rh = S / a.denominator, S / b.denominator
    shade_a = [lab_sq(X0 + cw * i, Y0, cw, S, BL, FILL[0]) for i in range(a.numerator)]
    shade_b = [lab_sq(X0, Y0 + rh * j, S, rh, OR, FILL[1]) for j in range(b.numerator)]
    both = [lab_sq(X0 + cw * i, Y0 + rh * j, cw, rh, GR, FILL[2]) for i in range(a.numerator) for j in range(b.numerator)]
    p = a * b; t = lambda f: fr(f)
    st = [('Step 1. Draw a square to stand for 1 whole.', [lab_sq(X0, Y0, S, S, WH)]),
          ('Step 2. Cut it into %d equal columns and shade %d of them for the fraction %s.' % (a.denominator, a.numerator, t(a)), [LN((X0 + cw * i, Y0), (X0 + cw * i, Y0 + S), GY, width=2) for i in range(1, a.denominator)] + shade_a + [W(t(a), X0 + cw * a.numerator / 2, Y0 - 20, s=32, c=BL, k='center')]),
          ('Step 3. Cut it into %d equal rows and shade %d of them for %s.' % (b.denominator, b.numerator, t(b)), [LN((X0, Y0 + rh * j), (X0 + S, Y0 + rh * j), GY, width=2) for j in range(1, b.denominator)] + shade_b + [W(t(b), X0 - 60, Y0 + rh * b.numerator / 2 + 10, s=32, c=OR, k='center')]),
          ('Step 4. Where the shading overlaps is the product: %d small boxes out of %d. So %s × %s = %d/%d = %s.' % (a.numerator * b.numerator, a.denominator * b.denominator, t(a), t(b), a.numerator * b.numerator, a.denominator * b.denominator, t(p)), both + [W('%s × %s = %s' % (t(a), t(b), t(p)), 900, 330, s=38, c=PK, k='center')])]
    return autofit(seq('Multiplying two fractions with an area', st))
def batches_board(f, n):
    cups = int(math.ceil(n)); X0 = 640 - cups * 130; st = []
    box = lambda i, k: unit_bar(X0 + i * 260, 230, 240, 70, f.denominator, 1, f.numerator, BL, FILL[0])
    ops = [o for i in range(cups) for o in box(i, 0)]
    st.append(('Step 1. One batch needs %s cup. Draw a cup as a bar cut into %d parts and shade %d parts.' % (fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), f.denominator, f.numerator), box(0, 0) + [W('1 batch', X0 + 120, 205, s=26, c=Y, k='center')]))
    st.append(('Step 2. We need %s batches, so draw %s of these bars (the last one is only half used if there is a half).' % (fr(n), fr(n)), ops + [W('%s batches' % fr(n), 640, 180, s=34, c=Y, k='center')]))
    t = f * Fraction(n)
    st.append(('Step 3. Add up the shaded parts: %s × %s = %s cups.' % (fr(f), fr(Fraction(n)), fr(t)), [W('%s × %s = %s cups' % (fr(f), fr(Fraction(n)), fr(t)), 640, 380, s=42, c=PK, k='center')]))
    return autofit(seq('Repeated amounts of a fraction', st))
def left_board(f1, f2, n1='fare', n2='lunch'):
    N = lcm(f1.denominator, f2.denominator); X0, w = 160, 960; k1, k2 = int(f1 * N), int(f2 * N); rest = N - k1 - k2
    st = [('Step 1. Draw a bar for all his money (1 whole) and cut it into %d equal parts.' % N, tape(X0, 230, w, 80, N, 0)),
          ('Step 2. He spent %s on %s: shade %d parts.' % (fr(f1).replace('\\f{', '').replace('|', '/').replace('}', ''), n1, k1), tape(X0, 230, w, 80, N, k1, BL, FILL[0]) + [W(n1, X0 + w * k1 / N / 2, 200, s=28, c=BL, k='center')]),
          ('Step 3. He spent %s on %s: shade %d more parts.' % (fr(f2).replace('\\f{', '').replace('|', '/').replace('}', ''), n2, k2), tape(X0, 230, w, 80, N, k2, OR, FILL[1], start=k1) + [W(n2, X0 + w * (k1 + k2 / 2.0) / N, 200, s=28, c=OR, k='center')]),
          ('Step 4. The parts that are not shaded are what is left: %d out of %d, which is %s.' % (rest, N, fr(Fraction(rest, N)).replace('\\f{', '').replace('|', '/').replace('}', '')), [BX(X0 + w * (k1 + k2) / N, 226, w * rest / N, 88, GR), W('left: %s' % fr(Fraction(rest, N)), X0 + w * (k1 + k2 + rest / 2.0) / N, 360, s=34, c=GR, k='center')])]
    return autofit(seq('How much is left?', st))
def read_fractions(t, k, q, ans):
    fs = fracs_in(q)
    if t == 1:
        if 'between' in q and len(fs) >= 2:
            return compare_board([fs[0], Fraction(1, 2) if False else fs[1], Fraction(5, 12)] if False else [fs[0], fs[1]])
        if len(fs) >= 2: return compare_board(fs[:3], desc='descending' in q)
    if t == 2:
        m = re.search(r'(.+?)\s([+−-])\s(.+)', q.replace('Work out ', '').rstrip('.'))
        if m and len(fs) >= 2 and not re.search(r'ran|how far', q): return addsub_board(fs[0], fs[1], m.group(2) != '+')
        if len(fs) >= 2: return addsub_board(fs[0], fs[1], False)
    if t == 3:
        if re.search(r'of \d+\.?$', q.replace('Work out ', '')) and len(fs) >= 2: return fof_board(fs[1], fs[0])
        if re.search(r'hectare', q) and len(fs) >= 2: return fof_board(fs[0], fs[1], 'ha')
        if re.search(r'cup', q) and len(fs) >= 2: return batches_board(fs[0], fs[1])
        if '×' in q and len(fs) == 2 and all(x < 1 for x in fs): return area_mul_board(fs[0], fs[1])
        if '×' in q and len(fs) == 2: return fof_board(fs[0] if fs[0] >= 1 else fs[1], fs[1] if fs[0] >= 1 else fs[0])
    if t == 4:
        if re.search(r'bottles', q) and len(fs) >= 2:
            import figboard6 as f6
            return f6.how_many_board(fs[1], fs[0], 'juice', 'bottle')
        if '÷' in q and len(fs) == 2: return divfr_board(fs[0], fs[1])
    if t == 5:
        if 'sequence' in q: return read_seqs(q, ans)
        if re.search(r'tank', q) and len(fs) >= 2: return addsub_board(fs[0], fs[1], False)
        if re.search(r'fare', q) and len(fs) >= 2: return left_board(fs[0], fs[1])
        if re.search(r'rope', q) and len(fs) >= 3: return fof_board(Fraction(6), fs[1], 'm')
    return None
def divfr_board(a, b):
    N = lcm(a.denominator, b.denominator); units = int(math.ceil(a)); X0, w = 160, 960; ka, kb = int(a * N), int(b * N); cnt = a / b; h = 70
    st = [('Step 1. Draw a bar for %s and cut it into %d equal parts.' % (fr(a), N * units), unit_bar(X0, 220, w, h, N, units, ka, BL, FILL[0]) + [W(fr(a), 640, 190, s=34, c=Y, k='center')]),
          ('Step 2. Mark off pieces of size %s = %d parts each, one after another.' % (fr(b).replace('\\f{', '').replace('|', '/').replace('}', ''), kb), [LN((X0 + w * kb * i / float(N * units), 205), (X0 + w * kb * i / float(N * units), 310), OR, width=4) for i in range(0, int(ka // kb) + 1)] + [W(str(i + 1), X0 + w * kb * (i + .5) / float(N * units), 345, s=30, c=OR, k='center') for i in range(int(ka // kb))] + ([W('half', X0 + w * (kb * int(ka // kb) + (ka % kb) / 2.0) / float(N * units), 345, s=26, c=PK, k='center')] if ka % kb else [])),
          ('Step 3. The number of pieces is the answer: %s ÷ %s = %s.' % (fr(a), fr(b), fr(cnt)), [W('%s ÷ %s = %s' % (fr(a), fr(b), fr(cnt)), 640, 440, s=40, c=PK, k='center')])]
    return autofit(seq('Dividing fractions with a bar', st))

# ====================================================================== decimals
def decmul_board(a, b, unit=''):
    sa, sb = ('%g' % a), ('%g' % b)
    da = len(sa.split('.')[1]) if '.' in sa else 0; db = len(sb.split('.')[1]) if '.' in sb else 0
    ia, ib = int(round(a * 10 ** da)), int(round(b * 10 ** db)); p = ia * ib; r = a * b; places = da + db
    rs = ('%.' + str(places) + 'f') % r if places else str(int(round(r)))
    if '.' in rs: rs = rs.rstrip('0').rstrip('.') if False else rs
    st = [('Step 1. Write the multiplication: %s × %s. Count the decimal places: %s has %d and %s has %d, so the answer has %d decimal places.' % (sa, sb, sa, da, sb, db, places), [W('%s × %s' % (sa, sb), 640, 190, s=54, c=WH, k='center'), W('%d + %d = %d decimal places' % (da, db, places), 640, 270, s=34, c=Y, k='center')]),
          ('Step 2. Ignore the decimal points and multiply the whole numbers: %d × %d = %s.' % (ia, ib, thou(p)), [W('%d × %d = %s' % (ia, ib, thou(p)), 640, 350, s=46, c=OR, k='center'), AR((540, 205), (500, 330), GY, width=3), AR((740, 205), (780, 330), GY, width=3)]),
          ('Step 3. Put the decimal point back so that there are %d digits after it: %s.' % (places, rs), [W('%s × %s = %s%s' % (sa, sb, rs, (' ' + unit) if unit else ''), 640, 440, s=46, c=GR, k='center'), BX(300, 395, 680, 70, GR)])]
    return autofit(seq('Multiplying decimals', st))
def decdiv_board(a, b, unit=''):
    sa, sb = ('%g' % a), ('%g' % b)
    db = len(sb.split('.')[1]) if '.' in sb else 0; da = len(sa.split('.')[1]) if '.' in sa else 0
    k = max(da, db); f = 10 ** k; A, B = int(round(a * f)), int(round(b * f)); q_ = A / float(B); qs = dec(q_)
    st = [('Step 1. Write the division: %s ÷ %s.' % (sa, sb), [W('%s ÷ %s' % (sa, sb), 640, 190, s=54, c=WH, k='center')]),
          ('Step 2. Make the divisor a whole number. Multiply both numbers by %s: %s × %s = %d and %s × %s = %d. The answer does not change.' % (thou(f), sa, thou(f), A, sb, thou(f), B), [W('× %s' % thou(f), 640, 262, s=36, c=Y, k='center'), AR((470, 215), (470, 300), OR), AR((810, 215), (810, 300), OR), W('%d ÷ %d' % (A, B), 640, 350, s=50, c=OR, k='center')]),
          ('Step 3. Divide the whole numbers: %d ÷ %d = %s.' % (A, B, qs), [W('%d ÷ %d = %s%s' % (A, B, qs, (' ' + unit) if unit else ''), 640, 440, s=48, c=GR, k='center'), BX(300, 395, 680, 70, GR)])]
    return autofit(seq('Dividing decimals', st))
def read_decimals(t, k, q, ans):
    n = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', q.replace('Sh ', ''))]
    if t == 1:
        m = re.search(r'digit (\d) in (\d+\.\d+)', q)
        if m:
            d, num = m.group(1), m.group(2); ip, fp = num.split('.'); cols = ['hundreds', 'tens', 'ones', '.', 'tenths', 'hundredths', 'thousandths']
            digs = list(ip.rjust(3, ' ')) + ['.'] + list(fp.ljust(3, ' ')); names = ['hundreds', 'tens', 'ones', '', 'tenths', 'hundredths', 'thousandths']
            xs = [260 + i * 130 for i in range(7)]
            base = [W(names[i], xs[i], 190, s=26, c=Y, k='center') for i in range(7) if names[i]] + [seg((xs[i] - 65, 215), (xs[i] - 65, 340), GY) for i in range(7) if i != 3] + [seg((200, 215), (xs[-1] + 65, 215)), seg((200, 340), (xs[-1] + 65, 340))]
            digops = [W(digs[i], xs[i], 300, s=60, c=COL[i % 4], k='center') for i in range(7) if digs[i].strip()]
            idx = next(i for i in range(7) if digs[i] == d and i != 3)
            return autofit(seq('Place value after the decimal point', [('Step 1. Draw a place-value chart: hundreds, tens, ones, then the decimal point, then tenths, hundredths and thousandths.', base),
                                                                       ('Step 2. Write %s in the chart with the ones digit just before the point.' % num, digops),
                                                                       ('Step 3. The digit %s is in the %s column, so its place value is %s.' % (d, names[idx], ['100', '10', '1', '', '0.1', '0.01', '0.001'][idx]), [OV(xs[idx], 285, 52, 52, PK)]),
                                                                       ('Step 4. Total value = digit × place value = %s × %s = %s.' % (d, ['100', '10', '1', '', '0.1', '0.01', '0.001'][idx], dec(int(d) * [100, 10, 1, 0, .1, .01, .001][idx])), [W('total value = %s × %s = %s' % (d, ['100', '10', '1', '', '0.1', '0.01', '0.001'][idx], dec(int(d) * [100, 10, 1, 0, .1, .01, .001][idx])), 640, 430, s=40, c=GR, k='center')])]))
        if 'ascending' in q:
            vs = sorted(set(re.findall(r'0\.\d+', q)), key=float)
            if len(vs) >= 3: return dec_order_board(re.findall(r'0\.\d+', q.split('arrange')[1]) if 'arrange' in q else vs)
        m = re.search(r'Round ([\d.]+) to the nearest hundredth and to 1 decimal', q)
        if m:
            x = float(m.group(1)); return autofit(seq('Rounding decimals', _dec_round_steps(x)))
        m = re.search(r'(\\f\{\d+\|\d+\}) and ([\d.]+)', q)
        if m:
            import figboard6 as f6
            try: return f6.fracdec_board(3, 8)
            except Exception: return None
    if t == 2 and len(n) >= 2: return decmul_board(n[0] if 'cost' not in q and 'Petrol' not in q else n[0], n[1], 'Sh' if ('Sh' in q) else '') if not re.search(r'Sh', q) else decmul_board(n[0], n[1])
    if t == 3 and len(n) >= 2:
        if re.search(r'pieces', q): return dec_pieces(n[0], n[1])
        return decdiv_board(n[0], n[1])
    if t == 4:
        if re.search(r'bottles', q): return dec_pieces(n[0], n[1], 'litres')
        if re.search(r'pieces', q): return dec_pieces(n[0], n[1], 'm')
        if re.search(r'6 packets', q): return groups_board(6, 2.5, 'kg', 'packet')
        if re.search(r'Atieno', q): return bill_board([('meat', 2.5, 480), ('sugar', 1.5, 160)], 'kg')
    return None
def _dec_round_steps(x):
    xs = ('%g' % x); lo = math.floor(x * 100) / 100.0; hi = lo + .01; X0, w, y = 160, 960, 240; P = lambda v: X0 + w * (v - lo) / (hi - lo); mid_ = lo + .005
    r2 = hi if x - lo >= .005 else lo; r1 = round(x + 1e-9, 1)
    return [('Step 1. Rounding to the nearest hundredth: %s lies between %s and %s. Draw them on a number line with the halfway point %s.' % (xs, dec(lo), dec(hi), '%.3f' % mid_), [seg((X0, y), (X0 + w, y)), LN((P(lo), y - 12), (P(lo), y + 12), WH, width=3), LN((P(hi), y - 12), (P(hi), y + 12), WH, width=3), LN((P(mid_), y - 18), (P(mid_), y + 18), PK, width=3), W(dec(lo), P(lo), y + 50, s=28, c=BL, k='center'), W(dec(hi), P(hi), y + 50, s=28, c=BL, k='center'), W('halfway', P(mid_), y - 30, s=24, c=PK, k='center')]),
            ('Step 2. Mark %s. It is %s the halfway point, so it rounds to %s.' % (xs, 'past' if x >= mid_ else 'before', dec(r2)), [dot((P(x), y), OR, 10), W(xs, P(x), y + 90, s=28, c=OR, k='center'), W('≈ %s' % dec(r2), 640, 360, s=44, c=GR, k='center')]),
            ('Step 3. To 1 decimal place look at the second decimal digit: it is %s, so %s. The number rounds to %s.' % (xs.split('.')[1][1] if len(xs.split('.')[1]) > 1 else '0', 'round up' if int(xs.split('.')[1][1] if len(xs.split('.')[1]) > 1 else 0) >= 5 else 'keep', dec(r1)), [W('%s ≈ %s (1 d.p.)' % (xs, dec(r1)), 640, 440, s=40, c=Y, k='center')])]
def dec_order_board(vs):
    vs = list(dict.fromkeys(vs)); L = max(len(v.split('.')[1]) for v in vs); st = []
    xs = [300 + 150 * i for i in range(L + 2)]
    pad = lambda v: v.split('.')[1].ljust(L, '0')
    st.append(('Step 1. Write the numbers with the same number of decimal places by adding zeros on the right. This does not change their value.', [W('%s' % v, 200, 200 + 60 * i, s=40, c=WH, k='center') for i, v in enumerate(vs)]))
    st.append(('Step 2. Compare the digits column by column from the left: tenths first, then hundredths, then thousandths.', [W('0.' + pad(v), 560, 200 + 60 * i, s=44, c=COL[i % 4], k='center') for i, v in enumerate(vs)] + [AR((300, 200 + 60 * i), (480, 200 + 60 * i), GY) for i in range(len(vs))]))
    order = sorted(vs, key=float)
    st.append(('Step 3. In order from the smallest: %s.' % ', '.join(order), [W(' < '.join(order), 640, 200 + 60 * len(vs) + 30, s=44, c=GR, k='center')]))
    return autofit(seq('Ordering decimals', st))
def dec_pieces(total, piece, unit='m'):
    import figboard6 as f6
    return f6.how_many_board(Fraction(str(total)), Fraction(str(piece)), 'whole', 'piece')
def groups_board(n, each, unit, name):
    X0 = 640 - n * 85; st = [('Step 1. Draw %d boxes, one for each %s. Each holds %s %s.' % (n, name, dec(each), unit), [lab_sq(X0 + i * 170, 220, 160, 80, COL[i % 4], FILL[i % 4]) for i in range(n)] + [W('%s %s' % (dec(each), unit), X0 + i * 170 + 80, 270, s=26, c=COL[i % 4], k='center') for i in range(n)]),
                              ('Step 2. Add them all: %d groups of %s = %d × %s = %s %s.' % (n, dec(each), n, dec(each), dec(n * each), unit), [LN((X0, 330), (X0 + n * 170 - 10, 330), Y, width=4), W('total = %d × %s = %s %s' % (n, dec(each), dec(n * each), unit), 640, 390, s=42, c=GR, k='center')])]
    return autofit(seq('Equal groups', st))
def bill_board(rows, unit):
    x = [220, 520, 800]
    st = [('Step 1. Make a table with the item, the amount and the price per %s.' % unit, [W('item', x[0], 180, s=32, c=Y, k='center'), W('amount × price', x[1], 180, s=32, c=Y, k='center'), W('cost (Sh)', x[2] + 40, 180, s=32, c=Y, k='center'), seg((120, 196), (1000, 196))])]
    tot = 0
    for i, (nm, a, p) in enumerate(rows):
        tot += a * p
        st.append(('Step %d. %s: %s × %s = Sh %s.' % (i + 2, nm, dec(a), dec(p), thou(a * p)), [W(nm, x[0], 245 + 56 * i, s=32, c=BL, k='center'), W('%s × %s' % (dec(a), dec(p)), x[1], 245 + 56 * i, s=32, c=OR, k='center'), W(thou(a * p), x[2] + 40, 245 + 56 * i, s=32, c=GR, k='center')]))
    st.append(('Step %d. Add the costs: the total is Sh %s.' % (len(rows) + 2, thou(tot)), [seg((700, 245 + 56 * len(rows) - 20), (1000, 245 + 56 * len(rows) - 20)), W('TOTAL', x[0], 245 + 56 * len(rows) + 30, s=36, c=Y, k='center'), W(thou(tot), x[2] + 40, 245 + 56 * len(rows) + 30, s=36, c=PK, k='center')]))
    return autofit(seq('A bill', st))

# ====================================================================== squares and roots
def sqrt_pf_board(n):
    import figboard7b as G
    ps = G.pf(n)
    if not ps: return None
    from collections import Counter
    c = Counter(ps)
    if any(v % 2 for v in c.values()): return None
    root = 1
    for p, v in c.items(): root *= p ** (v // 2)
    X0 = 640 - len(ps) * 55
    row = lambda col: [W(str(p), X0 + 110 * i + 40, 230, s=50, c=col(i), k='center') for i, p in enumerate(ps)]
    pairs = []; used = []
    lst = list(ps)
    for p in sorted(c):
        for j in range(c[p] // 2): pairs.append(p)
    st = [('Step 1. Split %d into prime factors: %d = %s.' % (n, n, ' × '.join(str(p) for p in ps)), [W('%d = ' % n, X0 - 70, 230, s=50, c=WH, k='center')] + row(lambda i: COL[i % 4])),
          ('Step 2. Put the equal prime factors in pairs. Every prime appears an even number of times because %d is a perfect square.' % n, [OV(X0 + 110 * (2 * i + .5) + 40 + 0, 225, 95, 42, Y) for i in range(len(ps) // 2)] if sorted(ps) == ps else [W('pairs of equal factors', 640, 320, s=34, c=Y, k='center')]),
          ('Step 3. Take one number from each pair and multiply them. √%d = %s = %d.' % (n, ' × '.join(str(p) for p in pairs), root), [W('√%d = %s = %d' % (n, ' × '.join(str(p) for p in pairs), root), 640, 420, s=48, c=GR, k='center')])]
    return autofit(seq('Square root by prime factors', st))
def read_sqrt(t, k, q, ans):
    import figboard6 as f6
    if t == 1:
        m = re.search(r'area of a square plot of side (\d+) m', q)
        if m: return f6.square_board(side=int(m.group(1)), title='A square plot')
        fs = fracs_in(q)
        if re.search(r'\(0\.7\)', q): return square_vals(['0.7', '1.2'])
        if '\\f' in q: return square_fracs(q)
        return None
    if t == 2:
        m = re.search(r'√(\d[\d ]*)', q)
        if m and 'prime' in q:
            return sqrt_pf_board(int(m.group(1).replace(' ', '')))
        if m and 'division' in q: return sqrt_pf_board(int(m.group(1).replace(' ', '')))
        m = re.search(r'area (?:is|of) (\d+) (?:cm|m)', q)
        if m: return f6.square_board(area=int(m.group(1)), perim='fencing' in q, title='A square from its area')
        if '√(' in q and '\\f' in q: return None
    if t == 3:
        m = re.search(r'area of (\d+) m', q)
        if m: return f6.square_board(area=int(m.group(1)), perim=True, title='A square garden')
        if 'tile' in q: return tiles_board(0.3, 7.29)
        if 'sum of the squares' in q: return autofit(seq('Sum of squares', [('Step 1. 25 + 144 is the sum of the squares of two numbers: 5² and 12².', [W('5² + 12² = 25 + 144', 640, 230, s=48, c=WH, k='center')]), ('Step 2. Draw a square for each number: side 5 and side 12.', [lab_sq(300, 260, 100, 100, BL, FILL[0]), lab_sq(480, 260, 240, 240, OR, FILL[1]) if False else lab_sq(480, 260, 120, 120, OR, FILL[1]), W('5', 350, 250, s=30, c=BL, k='center'), W('12', 540, 250, s=30, c=OR, k='center')]), ('Step 3. The two numbers are 5 and 12, so their sum is 5 + 12 = 17.', [W('5 + 12 = 17', 640, 430, s=48, c=GR, k='center')])]))
    return None
def square_vals(vs):
    st = []
    for i, v in enumerate(vs):
        f = float(v); st.append(('Step %d. (%s)² means %s × %s. Draw a square with side %s: its area is %s × %s = %s.' % (i + 1, v, v, v, v, v, v, dec(f * f)), [lab_sq(250 + i * 420, 200, 200, 200, COL[i], FILL[i]), W(v, 350 + i * 420, 185, s=32, c=COL[i], k='center'), W(v, 235 + i * 420, 310, s=32, c=COL[i], k='right') if False else W(v, 225 + i * 420, 310, s=32, c=COL[i], k='center'), W('%s² = %s' % (v, dec(f * f)), 350 + i * 420, 450, s=36, c=Y, k='center')]))
    return autofit(seq('Squares of decimals', st))
def square_fracs(q):
    fs = fracs_in(q.replace('(', ' ').replace(')', ' '))
    fs = [f for f in fs if f != 2 or True][:2]
    st = []
    for i, f in enumerate(fs):
        if f.denominator == 1: continue
        st.append(('Step %d. The square of %s is %s × %s. Draw a unit square cut into %d by %d boxes; the shaded block is %s wide and %s tall.' % (i + 1, fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), f.denominator, f.denominator, fr(f).replace('\\f{', '').replace('|', '/').replace('}', ''), fr(f).replace('\\f{', '').replace('|', '/').replace('}', '')),
                   [lab_sq(150 + i * 560, 170, 240, 240, WH)] + [LN((150 + i * 560 + 240 * j / f.denominator, 170), (150 + i * 560 + 240 * j / f.denominator, 410), GY, width=1) for j in range(1, f.denominator)] + [LN((150 + i * 560, 170 + 240 * j / f.denominator), (150 + i * 560 + 240, 170 + 240 * j / f.denominator), GY, width=1) for j in range(1, f.denominator)] +
                   [lab_sq(150 + i * 560, 170, 240 * float(min(f, 1)), 240 * float(min(f, 1)), COL[i], FILL[i]), W('%s² = %s' % (fr(f), fr(f * f)), 270 + i * 560, 450, s=34, c=Y, k='center')]))
    return autofit(seq('Squares of fractions', st)) if st else None
def tiles_board(side, area):
    f = math.sqrt(area); n = f / side
    return autofit(seq('Tiles on a square floor', [('Step 1. The floor is a square of area %s m². Its side is √%s = %s m.' % (dec(area), dec(area), dec(f)), [lab_sq(420, 170, 240, 240, WH), W('%s m' % dec(f), 540, 150, s=30, c=Y, k='center'), W('area %s m²' % dec(area), 540, 300, s=30, c=BL, k='center')]),
        ('Step 2. A tile has a side of %s m. Along one side we need %s ÷ %s = %d tiles.' % (dec(side), dec(f), dec(side), n), [LN((420 + 240 * i / 9.0, 170), (420 + 240 * i / 9.0, 410), GY, width=1) for i in range(1, 9)] + [LN((420, 170 + 240 * i / 9.0), (660, 170 + 240 * i / 9.0), GY, width=1) for i in range(1, 9)] + [W('%d tiles' % n, 780, 290, s=34, c=OR, k='center')]),
        ('Step 3. The floor is %d rows of %d tiles, so %d × %d = %d tiles.' % (n, n, n, n, n * n), [W('%d × %d = %d tiles' % (n, n, n * n), 640, 460, s=44, c=GR, k='center')])]))

# ====================================================================== algebra
def terms_of(expr):
    """'3a + 5a − 2a' -> [(+3,'a'), ...] ; constants have letter ''"""
    e = expr.replace('−', '-').replace(' ', ''); out = []
    for m in re.finditer(r'([+-]?)(\d*)([a-z]?)', e):
        if not m.group(0): continue
        sgn = -1 if m.group(1) == '-' else 1
        if not m.group(2) and not m.group(3): continue
        c = int(m.group(2)) if m.group(2) else 1
        out.append((sgn * c, m.group(3)))
    return out
def tile_row(terms, x0, y, col_of=None, s=30):
    ops = []; x = x0
    for c, l in terms:
        if l:
            for i in range(abs(c)):
                ops += [lab_sq(x, y, 52, 52, BL if c > 0 else PK, FILL[0] if c > 0 else FILL[3]), W(('' if c > 0 else M_) + l, x + 26, y + 36, s=28, c=BL if c > 0 else PK, k='center')]; x += 60
        else:
            ops += [lab_sq(x, y + 8, 40, 40, GR if c > 0 else PK, FILL[2] if c > 0 else FILL[3]), W(('' if c > 0 else M_) + str(abs(c)), x + 20, y + 38, s=24, c=GR if c > 0 else PK, k='center')]; x += 50
        x += 24
    return ops, x
def collect_board(expr, result):
    ts = terms_of(expr); letters = []
    for c, l in ts:
        if l not in letters: letters.append(l)
    if len(ts) > 8 or sum(abs(c) for c, l in ts if l) > 14: return None
    ops, xe = tile_row(ts, 100, 190)
    if xe > 1180: return None
    st = [('Step 1. Write the expression %s. A tile stands for each term: a letter tile for each letter and a small square for each number.' % expr, [W(expr, 640, 140, s=34, c=Y, k='center')] + ops)]
    grp = []; y = 290
    for li, l in enumerate(letters):
        mem = [(c, ll) for c, ll in ts if ll == l]; tot = sum(c for c, ll in mem)
        o, xe2 = tile_row([(tot, l)], 100, y + 70 * li) if l else tile_row([(tot, '')], 100, y + 70 * li)
        grp.append((('Step %d. %s terms: %s = %s%s.' % (li + 2, 'Like' if l else 'Number', ' '.join(('+' if c > 0 else '−') + str(abs(c)) + l for c, ll in mem), (str(tot) if tot not in (1, -1) or not l else ('' if tot == 1 else M_)) + l, '')) , o if abs(tot) <= 10 else [W('%s%s' % (tot, l), 160, y + 70 * li + 38, s=36, c=BL, k='left')]))
    for s_, o_ in grp: st.append((s_, o_ + []))
    st.append(('Collect the like terms: the simplified expression is %s.' % result, [W('= %s' % result, 640, 460, s=44, c=GR, k='center')]))
    return autofit(seq('Collecting like terms', st))
def parse_lin(expr):
    d = {}
    for c, l in terms_of(expr): d[l] = d.get(l, 0) + c
    return d
def read_algebra(t, k, q, ans):
    a = ans.replace('Sh ', '').replace('(', '').replace(')', '')
    if t == 2:
        m = re.search(r'(?:Simplify|simplify) (.+?)\.$', q.rstrip())
        if m and k < 3 and '(' not in m.group(1): return collect_board(m.group(1), a.split(';')[0].strip())
        if 'Expand' in q:
            return expand_board(2, 'x', 3, '3x − 4')
        if 'triangular' in q: return triangle_sides_board(['2x + 3', 'x + 5', '3x − 1'], '(2x + 3) + (x + 5) + (3x − 1)', '6x + 7')
    if t == 1:
        return alg_form_board(k, q, ans)
    if t == 3:
        if 'rectangle' in q: return rect_perim_board('x + 5', 'x', '(x + 5) + x + (x + 5) + x', '4x + 10')
        if 'when a = 4' in q: return subst_board('3a + 2b − 5', {'a': 4, 'b': 3}, 13)
        if 'oranges' in q: return subst_board('5x + 20y', {'x': 10, 'y': 4}, 130)
    return None
def expand_board(c, v, k, rest):
    ops1 = [lab_sq(200 + 60 * i, 200, 52, 52, BL, FILL[0]) for i in range(1)]
    return autofit(seq('Expanding a bracket', [('Step 1. 2(x + 3) means 2 groups of (x + 3). Draw 2 groups, each with one x tile and 3 ones.', [W('x', 200 + 26 + 300 * g, 236, s=28, c=BL, k='center') for g in range(2)] + [lab_sq(200 + 300 * g, 200, 52, 52, BL, FILL[0]) for g in range(2)] + [lab_sq(270 + 300 * g + 40 * j, 208, 34, 34, GR, FILL[2]) for g in range(2) for j in range(3)]),
                                                 ('Step 2. Multiply every term in the bracket by 2: 2 × x = 2x and 2 × 3 = 6. So 2(x + 3) = 2x + 6.', [W('2(x + 3) = 2x + 6', 640, 340, s=44, c=OR, k='center')]),
                                                 ('Step 3. Now add 3x − 4: 2x + 6 + 3x − 4. Collect like terms: 2x + 3x = 5x and 6 − 4 = 2.', [W('2x + 6 + 3x − 4 = 5x + 2', 640, 430, s=44, c=GR, k='center')])]))
def triangle_sides_board(sides, formula, result):
    A, B, C = (300, 400), (900, 400), (560, 170)
    return autofit(seq('Perimeter of a triangle', [('Step 1. Draw the triangular plot and label its three sides: %s.' % ', '.join(sides), [PG([A, B, C], WH), W(sides[0] + ' m', 600, 440, s=30, c=BL, k='center'), W(sides[1] + ' m', 770, 270, s=30, c=OR, k='center'), W(sides[2] + ' m', 380, 270, s=30, c=GR, k='center')]),
                                                   ('Step 2. The perimeter is the sum of the three sides: %s.' % formula, [W(formula, 640, 130, s=34, c=Y, k='center')]),
                                                   ('Step 3. Collect the like terms: the x terms add to 6x and the numbers add to 3 + 5 − 1 = 7. The perimeter is %s m.' % result, [W('perimeter = %s m' % result, 1050, 300, s=34, c=PK, k='center')])]))
def rect_perim_board(l, w, formula, result):
    A, B, C, D_ = (360, 380), (860, 380), (860, 210), (360, 210)
    return autofit(seq('Perimeter of a rectangle with letters', [('Step 1. Draw the rectangle and label the sides: length (%s) cm and width %s cm. Opposite sides are equal.' % (l, w), [PG([A, B, C, D_], WH), W('(%s)' % l, 610, 420, s=30, c=BL, k='center'), W('(%s)' % l, 610, 195, s=30, c=BL, k='center'), W(w, 320, 300, s=30, c=OR, k='center'), W(w, 900, 300, s=30, c=OR, k='center')]),
                                                                  ('Step 2. Add all four sides: perimeter = %s.' % formula, [W(formula, 640, 140, s=32, c=Y, k='center')]),
                                                                  ('Step 3. Collect like terms: 4 letters x and 5 + 5 = 10. The perimeter is %s cm.' % result, [W('P = %s cm' % result, 640, 470, s=40, c=GR, k='center')])]))
def subst_board(expr, vals, res):
    sub = expr
    for k_, v in vals.items(): sub = re.sub(k_, '(%s)' % v, sub) if False else sub.replace(k_, '×%s' % v if False else '(%d)' % v)
    st = [('Step 1. Write the expression %s and the values: %s.' % (expr, ' and '.join('%s = %d' % kv for kv in vals.items())), [W(expr, 640, 190, s=52, c=WH, k='center')] + [W('%s = %d' % kv, 400 + 240 * i, 120, s=34, c=COL[i], k='center') for i, kv in enumerate(vals.items())]),
          ('Step 2. Replace each letter by its number, keeping the signs. A number written next to a letter means multiply.', [W(sub, 640, 290, s=48, c=OR, k='center'), AR((640, 205), (640, 250), GY)]),
          ('Step 3. Work it out following the order of operations: multiplication first, then addition and subtraction.', [W('= %s' % thou(res), 640, 390, s=52, c=GR, k='center'), BX(480, 345, 320, 70, GR)])]
    return autofit(seq('Substituting values', st))
def alg_form_board(k, q, ans):
    a = ans.replace('Sh ', '').replace('(', '').replace(')', '')
    if 'pencil' in q:
        return bars_expr('6 pencils at Sh x and a ruler Sh 20', 6, 'x', 20)
    if 'taxi' in q: return bars_expr('Taxi fare: Sh 100 plus Sh 30 per km', 'k', '30', 100, tag='k × 30')
    if 'notebooks' in q: return bars_expr('3 notebooks at Sh n each and a pen at Sh 25', 3, 'n', 25)
    if 'Wanjiru' in q:
        return autofit(seq('Ages with letters', [('Step 1. Wanjiru is x years old. Draw a bar of one part for her age.', [lab_sq(300, 200, 120, 50, BL, FILL[0]), W('x', 360, 238, s=30, c=BL, k='center'), W('Wanjiru', 200, 238, s=28, c=BL, k='right') if False else W('Wanjiru', 170, 238, s=26, c=BL, k='center')]),
                                                   ('Step 2. Her brother is 4 years older: one bar x plus a small block of 4.', [lab_sq(300, 280, 120, 50, OR, FILL[1]), W('x', 360, 318, s=30, c=OR, k='center'), lab_sq(420, 280, 40, 50, GR, FILL[2]), W('4', 440, 318, s=28, c=GR, k='center'), W('brother', 170, 318, s=26, c=OR, k='center')]),
                                                   ('Step 3. Her mother is 3 times her age: three bars of x.', [lab_sq(300 + 120 * i, 360, 120, 50, PK, FILL[3]) for i in range(3)] + [W('x', 360 + 120 * i, 398, s=30, c=PK, k='center') for i in range(3)] + [W('mother', 170, 398, s=26, c=PK, k='center')]),
                                                   ('Step 4. Add all the ages: x + (x + 4) + 3x = 5x + 4.', [W('sum = x + (x + 4) + 3x = 5x + 4', 900, 300, s=32, c=Y, k='center')])]))
    if len(ans) and 'n + 5' in a:
        return autofit(seq('Forming expressions', [('Step 1. (a) 5 more than n: draw a bar n and a block of 5 next to it.', [lab_sq(200, 190, 150, 50, BL, FILL[0]), W('n', 275, 228, s=30, c=BL, k='center'), lab_sq(350, 190, 60, 50, GR, FILL[2]), W('5', 380, 228, s=28, c=GR, k='center'), W('n + 5', 540, 228, s=34, c=Y, k='left')]),
                                                    ('Step 2. (b) 3 times y: three bars of y.', [lab_sq(200 + 100 * i, 290, 100, 50, OR, FILL[1]) for i in range(3)] + [W('y', 250 + 100 * i, 328, s=28, c=OR, k='center') for i in range(3)] + [W('3y', 540, 328, s=34, c=Y, k='left')]),
                                                    ('Step 3. (c) 4 times m, less 2: four bars of m with a piece of 2 taken away.', [lab_sq(200 + 100 * i, 390, 100, 50, PK, FILL[3]) for i in range(4)] + [W('m', 250 + 100 * i, 428, s=28, c=PK, k='center') for i in range(4)] + [LN((560, 380), (560, 450), BL, width=4), W('4m − 2', 640, 428, s=34, c=Y, k='left')])]))
    return None
def bars_expr(title, n, letter, const, tag=None):
    n_ = n if isinstance(n, int) else 3
    st = [('Step 1. %s. Draw %s bar%s for %s.' % (title, n, 's' if n_ > 1 else '', letter), [lab_sq(150 + 110 * i, 220, 110, 56, BL, FILL[0]) for i in range(n_)] + [W(letter, 205 + 110 * i, 258, s=30, c=BL, k='center') for i in range(n_)]),
          ('Step 2. Add a block of %s for the fixed part.' % const, [lab_sq(150 + 110 * n_ + 14, 220, 110, 56, GR, FILL[2]), W(str(const), 150 + 110 * n_ + 69, 258, s=30, c=GR, k='center')]),
          ('Step 3. Write the total as an expression: the repeated bars give %s%s and the block gives %s.' % ('' if n == 1 else str(n), letter, const), [W('%s%s + %s' % ('' if n == 1 else str(n), letter, const), 640, 400, s=52, c=PK, k='center')])]
    return autofit(seq('Forming an algebraic expression', st))

def eq_lines(steps):
    out = []
    for st in steps:
        line = st if isinstance(st, str) else st[0]
        if line.count('=') == 1 and len(line) < 40 and not re.search(r'[a-z]{3,}', line.replace('\\f', '')): out.append(line.strip())
    return out
def balance_ops(l, r, cx=640, cy=330, col=(BL, OR), tilt=0):
    pans = [(cx - 260, cy + 40 + tilt), (cx + 260, cy + 40 - tilt)]
    ops = [LN((cx, cy + 20), (cx, cy + 140), WH, width=6), LN((cx - 110, cy + 140), (cx + 110, cy + 140), WH, width=8), LN((cx - 300, cy - tilt), (cx + 300, cy + tilt), WH, width=6), dot((cx, cy), Y, 10)]
    for (px, py), txt, c, sg in ((pans[0], l, col[0], -1), (pans[1], r, col[1], 1)):
        ops += [LN((px, py - 60), (px - 70, py), c if False else WH, width=3), LN((px, py - 60), (px + 70, py), WH, width=3), BX(px - 120, py, 240, 64, c), W(txt, px, py + 46, s=34 if len(txt) < 12 else 26, c=c, k='center')]
    return ops
def read_equations(t, k, q, steps, ans):
    el = eq_lines(steps)
    if t == 1:
        eq = ans.replace('Sh', '').strip()
        if '=' not in eq: return None
        l, r = eq.split('=')
        return autofit(seq('Forming an equation', [('Step 1. Read the story and call the unknown number a letter.', [W(q[:70] + ('...' if len(q) > 70 else ''), 640, 150, s=26, c=GY, k='center')]),
                                                   ('Step 2. Both sides of an equation must be equal, like a balance. Write the left side in one pan and the right side in the other.', balance_ops(l.strip(), r.strip())),
                                                   ('The equation is %s.' % eq, [W(eq, 640, 160, s=44, c=GR, k='center')])]))
    if t in (2, 3) and len(el) >= 2:
        el = el[:5]; st = []
        for i, e in enumerate(el):
            l, r = [x.strip() for x in e.split('=')]
            st.append(('Step %d. %s' % (i + 1, ('The balance shows the equation %s. Both pans are equal.' % e) if i == 0 else 'Do the same to both pans. Now it reads %s and the balance stays level.' % e), balance_ops(l, r) if True else []))
        st[0] = (st[0][0], st[0][1]);
        out = autofit(seq('Solving by keeping the balance', st))
        # each step replaces the pans: mark the beats so the old pans are wiped
        for b in out['beats'][1:]: b['clear'] = True
        return out
    return None
def ineq_note(q, ans):
    return None

# ====================================================================== lengths, areas, volumes
def read_lengths(t, k, q, steps, ans):
    if t == 1:
        m = re.search(r'Express (\d+) m (\d+) cm', q)
        if m:
            a, b = int(m.group(1)), int(m.group(2)); X0, w = 150, 1000
            return autofit(seq('Mixed units of length', [('Step 1. %d m %d cm: draw a bar for the metres (%d m) and a short bar for the centimetres (%d cm).' % (a, b, a, b), [lab_sq(X0, 220, 700, 70, BL, FILL[0]), W('%d m' % a, X0 + 350, 265, s=32, c=BL, k='center'), lab_sq(X0 + 700, 220, 350 * b / 100.0, 70, OR, FILL[1]), W('%d cm' % b, X0 + 700 + 175 * b / 100.0, 265, s=28, c=OR, k='center')]),
                                                          ('Step 2. Change the metres to centimetres: %d m × 100 = %d cm.' % (a, a * 100), [W('%d m = %d cm' % (a, a * 100), 640, 350, s=40, c=BL, k='center')]),
                                                          ('Step 3. Add the centimetres: %d + %d = %d cm. Then to millimetres: %d × 10 = %s mm.' % (a * 100, b, a * 100 + b, a * 100 + b, thou((a * 100 + b) * 10)), [W('%d cm = %s mm' % (a * 100 + b, thou((a * 100 + b) * 10)), 640, 440, s=40, c=GR, k='center')])]))
        m = re.search(r'Express ([\d ]+) m in kilometres', q)
        if m:
            v = int(m.group(1).replace(' ', '')); km = v // 1000; kw = min(300, 950 // (km + 1))
            return autofit(seq('Metres to kilometres', [('Step 1. 1 km = 1 000 m. Draw a bar of 1 000 m for each kilometre.', [lab_sq(150 + i * kw, 230, kw - 10, 70, BL, FILL[0]) for i in range(km)] + [W('1 000 m', 150 + i * kw + (kw - 10) / 2, 275, s=24, c=BL, k='center') for i in range(km)]),
                                                         ('Step 2. %s m has %d full kilometres and %d m left over.' % (thou(v), km, v - km * 1000), [lab_sq(150 + km * kw, 230, (kw - 10) * (v - km * 1000) / 1000.0, 70, OR, FILL[1]), W('%d m' % (v - km * 1000), 150 + km * kw + (kw - 10) * (v - km * 1000) / 2000.0, 275, s=24, c=OR, k='center')]),
                                                         ('Step 3. Divide by 1 000 for decimal kilometres: %s ÷ 1 000 = %s km, which is %d km %d m.' % (thou(v), dec(v / 1000.0), km, v - km * 1000), [W('%s m = %s km' % (thou(v), dec(v / 1000.0)), 640, 400, s=44, c=GR, k='center')])]))
        return None
    if t == 2:
        return len_cols(q)
    if t == 3:
        if 'trapezium' in q: return shape_perim([('10', 'top'), ('5', 'slant'), ('6', 'bottom'), ('5', 'slant')], 'trap')
        m = re.search(r'perimeter of a square is (\d+) cm', q)
        if m: return square_perim_rev(int(m.group(1)))
        if 'fenced' in q or 'rectangle' in q:
            n = [int(x) for x in re.findall(r'\d+', q)]
            return fence_board(n[0], n[1], 'Sh %d per metre' % n[2] if len(n) > 2 and 'fenced' in q else None, n[2] if len(n) > 2 and 'fenced' in q else None)
    return None
def len_cols(q):
    m = re.findall(r'(\d+) (km|m|cm) (?:(\d+) (m|cm))?', q)
    if 'dress' in q or 'pieces' in q or len(m) < 2:
        n = re.findall(r'(\d+) (m) (\d+) (cm)', q)
        if not n: return None
        a, b = int(n[0][0]), int(n[0][2]); mult = re.search(r'(\d+) (?:dresses|equal pieces)', q)
        if not mult: return None
        k = int(mult.group(1)); div = 'pieces' in q; tot = (a * 100 + b)
        res = tot // k if div else tot * k;
        st = [('Step 1. Change %d m %d cm to centimetres: %d × 100 + %d = %d cm.' % (a, b, a, b, tot), [W('%d m %d cm = %d cm' % (a, b, tot), 640, 200, s=44, c=WH, k='center'), lab_sq(200, 250, 760, 56, BL, FILL[0])]),
              ('Step 2. %s %d: %d %s %d = %d cm.' % ('Divide by' if div else 'Multiply by', k, tot, '÷' if div else '×', k, res), ([LN((200 + 760 * i / float(k), 244), (200 + 760 * i / float(k), 312), PK, width=3) for i in range(1, k)] if div else [lab_sq(200 + 0, 330 + 0, 760 / float(k), 40, OR, FILL[1])]) + [W('%d %s %d = %d cm' % (tot, '÷' if div else '×', k, res), 640, 400, s=44, c=OR, k='center')]),
              ('Step 3. Change back: %d cm = %d m %d cm.' % (res, res // 100, res % 100), [W('= %d m %d cm' % (res // 100, res % 100), 640, 460, s=44, c=GR, k='center')])]
        return autofit(seq('Operations with lengths', st))
    n = re.findall(r'(\d+) (km|m) (\d+) (m|cm)', q)
    if len(n) >= 2:
        (a, u1, b, u2), (c, _, d, _) = n[0], n[1]; a, b, c, d = int(a), int(b), int(c), int(d); f = 100 if u2 == 'cm' else 1000
        sub = '−' in q or 'Work out' in q and '−' in q
        sub = bool(re.search(r'\d [m|km]+ \d+ [cm]+ − ', q)) or ' − ' in q
        v1, v2 = a * f + b, c * f + d; r = v1 - v2 if sub else v1 + v2
        st = [('Step 1. Write the two lengths one under the other, with the %s in one column and the %s in the other.' % (u1, u2), [W('%s' % u1, 420, 150, s=30, c=Y, k='center'), W('%s' % u2, 640, 150, s=30, c=Y, k='center'), W(str(a), 420, 220, s=44, c=BL, k='center'), W(str(b), 640, 220, s=44, c=BL, k='center'), W('−' if sub else '+', 300, 290, s=44, c=WH, k='center'), W(str(c), 420, 290, s=44, c=OR, k='center'), W(str(d), 640, 290, s=44, c=OR, k='center'), seg((300, 320), (760, 320))]),
              ('Step 2. Work out the %s column first: %d %s %d = %d %s%s.' % (u2, b, '−' if sub else '+', d, b - d if sub else b + d, u2, (', so we regroup 1 %s as %d %s' % (u1, f, u2)) if (sub and b < d) or (not sub and b + d >= f) else ''), [W(str(r % f), 640, 365, s=44, c=GR, k='center')]),
              ('Step 3. Then the %s column: %d %s %d%s = %d %s.' % (u1, a, '−' if sub else '+', c, ' (after regrouping)' if (sub and b < d) or (not sub and b + d >= f) else '', r // f, u1), [W(str(r // f), 420, 365, s=44, c=GR, k='center')]),
              ('The answer is %d %s %d %s.' % (r // f, u1, r % f, u2), [W('= %d %s %d %s' % (r // f, u1, r % f, u2), 640, 440, s=44, c=PK, k='center')])]
        return autofit(seq('Adding and subtracting lengths', st))
    return None
def fence_board(l, w, price_txt, price):
    A, B, C, D_ = (340, 390), (860, 390), (860, 200), (340, 200)
    cost = 2 * (l + w) * price if price else None
    st = [('Step 1. Draw the rectangle %d by %d. The perimeter is the distance round the edge.' % (l, w), [PG([A, B, C, D_], WH), W('%d' % l, 600, 430, s=30, c=BL, k='center'), W('%d' % w, 305, 300, s=30, c=OR, k='center')]),
          ('Step 2. Label the other two sides. Opposite sides are equal.', [W('%d' % l, 600, 185, s=30, c=BL, k='center'), W('%d' % w, 895, 300, s=30, c=OR, k='center')]),
          ('Step 3. Add the four sides: %d + %d + %d + %d = %d.' % (l, w, l, w, 2 * (l + w)), [W('P = 2 × (%d + %d) = %d' % (l, w, 2 * (l + w)), 1080, 300, s=30, c=Y, k='center')])]
    if price: st.append(('Step 4. Cost = perimeter × price = %d × %d = Sh %s.' % (2 * (l + w), price, thou(cost)), [W('cost = Sh %s' % thou(cost), 640, 470, s=40, c=GR, k='center')]))
    return autofit(seq('Perimeter of a rectangle', st))
def shape_perim(sides, kind):
    P1, P2, P3, P4 = (340, 400), (780, 400), (700, 200), (420, 200)
    st = [('Step 1. Draw the trapezium with its two parallel sides and the two slanting sides.', [PG([P1, P2, P3, P4], WH)]),
          ('Step 2. Label every side: top 6 cm, bottom 10 cm, slanting sides 5 cm and 5 cm.', [W('6 cm', 560, 180, s=30, c=BL, k='center'), W('10 cm', 560, 440, s=30, c=OR, k='center'), W('5 cm', 335, 300, s=30, c=GR, k='center'), W('5 cm', 770, 300, s=30, c=GR, k='center')]),
          ('Step 3. Add all four sides: 10 + 5 + 6 + 5 = 26 cm.', [W('P = 10 + 5 + 6 + 5 = 26 cm', 1000, 300, s=30, c=Y, k='center')])]
    return autofit(seq('Perimeter of a trapezium', st))
def square_perim_rev(p):
    s = p // 4; A, B, C, D_ = (460, 400), (700, 400), (700, 160), (460, 160)
    return autofit(seq('Side of a square from its perimeter', [('Step 1. A square has four equal sides. Its perimeter is %d cm.' % p, [PG([A, B, C, D_], WH), W('?', 580, 440, s=36, c=OR, k='center'), W('?', 430, 290, s=36, c=OR, k='center'), W('P = %d cm' % p, 900, 290, s=36, c=Y, k='center')]),
                                                                  ('Step 2. Four equal sides add up to %d cm, so one side is %d ÷ 4 = %d cm.' % (p, p, s), [W('%d cm' % s, 580, 440, s=36, c=GR, k='center'), W('%d cm' % s, 430, 290, s=36, c=GR, k='center'), W('%d ÷ 4 = %d cm' % (p, s), 900, 380, s=36, c=GR, k='center')])]))

def unit_area_board(v, a, b):
    z = {('m2', 'cm2'): (100, 'm', 'cm'), ('ha', 'm2'): (100, '100 m', 'm')}
    return None
def read_area(t, k, q, steps, ans):
    n = [float(x.replace(' ', '')) for x in re.findall(r'\d[\d ]*\d(?:\.\d+)?|\d(?:\.\d+)?', q)]
    if t == 1:
        if 'cm²' in q or 'cm2' in q.replace('²', '2'):
            return area_units_board('m', 'cm', 100, 'm²', 'cm²')
        return area_units_board('100 m', 'm', 100, 'hectare', 'm²', ha=True)
    if t == 2:
        if 'rhombus' in q: return rhombus_board(n[0], n[1])
        if 'parallelogram' in q: return para_area_board(n[0], n[1])
        if 'trapezium' in q: return trap_area_board(n[0], n[1], n[2])
        if 'tiles' in q: return tiles_floor(n[0], n[1], n[2])
        if 'rectangle' in q: return rect_area_board(n[0], n[1])
    if t == 3:
        return circle_area_board(n, q)
    if t == 4:
        if 'path 2 m wide' in q or ('path' in q and 'lawn' in q): return path_board(20, 15, 2)
        if 'hole' in q: return hole_board(8, 5, 3, 2)
        if 'semicircle' in q: return rect_semi_board(10, 6)
        if 'circular pond' in q: return ring_board(7, 1)
    return None
def area_units_board(big, small, f, bigsq, smallsq, ha=False):
    X0, Y0, S = 250, 150, 260
    cells = f if f <= 10 else 10
    st = [('Step 1. Draw a square with sides of 1 %s. Its area is 1 %s.' % (big, bigsq), [lab_sq(X0, Y0, S, S, WH), W('1 %s' % big, X0 + S / 2, Y0 - 16, s=30, c=BL, k='center'), W('1 %s' % big, X0 - 66, Y0 + S / 2 + 8, s=30, c=BL, k='center'), W('area = 1 %s' % bigsq, X0 + S / 2, Y0 + S / 2 + 10, s=30, c=Y, k='center')]),
          ('Step 2. Measure each side in %s instead: 1 %s = %d %s. Divide the square into %d rows and %d columns.' % (small, big, f, small, cells, cells), [LN((X0 + S * i / cells, Y0), (X0 + S * i / cells, Y0 + S), GY, width=1) for i in range(1, cells)] + [LN((X0, Y0 + S * i / cells), (X0 + S, Y0 + S * i / cells), GY, width=1) for i in range(1, cells)] + [W('%d %s' % (f, small), X0 + S + 60, Y0 + 20, s=26, c=OR, k='left')]),
          ('Step 3. The square holds %d × %d = %s small squares of 1 %s. So 1 %s = %s %s.' % (f, f, thou(f * f), smallsq, bigsq, thou(f * f), smallsq), [W('1 %s = %s %s' % (bigsq, thou(f * f), smallsq), 900, 330, s=40, c=GR, k='center'), W('× %s to go down, ÷ %s to go up' % (thou(f * f), thou(f * f)), 900, 400, s=26, c=PK, k='center')])]
    return autofit(seq('Units of area', st))
def rect_area_board(l, w):
    L, W_ = (l, w); sc = min(500 / l, 300 / w); a, b = l * sc, w * sc; X0, Y0 = 640 - a / 2, 230 - b / 2 + 40
    return autofit(seq('Area of a rectangle', [('Step 1. Draw the rectangle %s m by %s m and label its length and width.' % (dec(l), dec(w)), [lab_sq(X0, Y0, a, b, WH), W('%s m' % dec(l), X0 + a / 2, Y0 - 16, s=30, c=BL, k='center'), W('%s m' % dec(w), X0 - 56, Y0 + b / 2 + 8, s=30, c=OR, k='center')]),
                                               ('Step 2. Area is the number of unit squares that cover the shape: %s rows of %s squares.' % (dec(w), dec(l)), [LN((X0 + a * i / l, Y0), (X0 + a * i / l, Y0 + b), GY, width=1) for i in range(1, int(l))] + [LN((X0, Y0 + b * i / w), (X0 + a, Y0 + b * i / w), GY, width=1) for i in range(1, int(w))]),
                                               ('Step 3. Area = length × width = %s × %s = %s m².' % (dec(l), dec(w), dec(l * w)), [W('A = %s × %s = %s m²' % (dec(l), dec(w), dec(l * w)), 640, 470, s=40, c=GR, k='center')])]))
def para_area_board(b, h):
    A, B, C, D_ = (320, 400), (320 + 480, 400), (320 + 480 + 120, 220), (320 + 120, 220); F = (440, 400)
    return autofit(seq('Area of a parallelogram', [('Step 1. Draw the parallelogram with base %s cm.' % dec(b), [PG([A, B, C, D_], WH), W('base %s cm' % dec(b), 560, 440, s=30, c=BL, k='center')]),
                                                  ('Step 2. Draw the perpendicular height from the top side to the base, with a right angle. The height is %s cm.' % dec(h), [DASH(D_, F, OR, n=10), RIGHT(F[0], F[1], 20, OR, 1, -1), W('h = %s cm' % dec(h), 380, 320, s=30, c=OR, k='center')]),
                                                  ('Step 3. Area = base × perpendicular height = %s × %s = %s cm².' % (dec(b), dec(h), dec(b * h)), [W('A = %s × %s = %s cm²' % (dec(b), dec(h), dec(b * h)), 1000, 330, s=32, c=GR, k='center')])]))
def rhombus_board(b, h):
    A, B, C, D_ = (320, 400), (600, 400), (720, 220), (440, 220); F = (440, 400)
    return autofit(seq('Area of a rhombus', [('Step 1. A rhombus has four equal sides. Draw it with base %s cm.' % dec(b), [PG([A, B, C, D_], WH), W('%s cm' % dec(b), 460, 440, s=30, c=BL, k='center'), tick(mid(A, B), 90), tick(mid(B, C), 0), tick(mid(C, D_), 90), tick(mid(D_, A), 0)]),
                                              ('Step 2. Draw the perpendicular height, %s cm, from the top side to the base.' % dec(h), [DASH(D_, F, OR, n=10), RIGHT(F[0], F[1], 20, OR, 1, -1), W('h = %s cm' % dec(h), 400, 320, s=30, c=OR, k='center')]),
                                              ('Step 3. A rhombus is a parallelogram, so area = base × height = %s × %s = %s cm².' % (dec(b), dec(h), dec(b * h)), [W('A = %s cm²' % dec(b * h), 1000, 330, s=36, c=GR, k='center')])]))
def trap_area_board(a, b, h):
    if a < b: a, b = b, a
    P1, P2, P3, P4 = (300, 420), (300 + 480, 420), (300 + 480 - 80, 220), (300 + 80 + 100, 220)
    return autofit(seq('Area of a trapezium', [('Step 1. Draw the trapezium with parallel sides %s m and %s m, and mark the distance between them, %s m.' % (dec(a), dec(b), dec(h)), [PG([P1, P2, P3, P4], WH), W('%s m' % dec(b), 520, 200, s=30, c=BL, k='center'), W('%s m' % dec(a), 540, 460, s=30, c=OR, k='center'), DASH((P4[0], 220), (P4[0], 420), GR, n=8), W('%s m' % dec(h), P4[0] - 56, 330, s=28, c=GR, k='center')]),
                                               ('Step 2. Area = ½ × (sum of the parallel sides) × height = ½ × (%s + %s) × %s.' % (dec(a), dec(b), dec(h)), [W('A = ½ × (%s + %s) × %s' % (dec(a), dec(b), dec(h)), 1010, 290, s=28, c=Y, k='center')]),
                                               ('Step 3. ½ × %s × %s = %s m².' % (dec(a + b), dec(h), dec((a + b) * h / 2.0)), [W('A = %s m²' % dec((a + b) * h / 2.0), 1010, 360, s=36, c=GR, k='center')])]))
def tiles_floor(l, w, s):
    nl, nw = int(l / s), int(w / s); sc = 360 / max(l, w); a, b = l * sc, w * sc; X0, Y0 = 640 - a / 2, 140
    return autofit(seq('Tiling a floor', [('Step 1. Draw the floor %s m by %s m.' % (dec(l), dec(w)), [lab_sq(X0, Y0, a, b, WH), W('%s m' % dec(l), X0 + a / 2, Y0 - 14, s=28, c=BL, k='center'), W('%s m' % dec(w), X0 - 56, Y0 + b / 2 + 8, s=28, c=OR, k='center')]),
                                          ('Step 2. A tile has a side of %s m. Along the length we need %s ÷ %s = %d tiles.' % (dec(s), dec(l), dec(s), nl), [LN((X0 + a * i / nl, Y0), (X0 + a * i / nl, Y0 + b), GY, width=1) for i in range(1, nl)] + [W('%d tiles' % nl, X0 + a / 2, Y0 + b + 34, s=28, c=BL, k='center')]),
                                          ('Step 3. Along the width we need %s ÷ %s = %d tiles.' % (dec(w), dec(s), nw), [LN((X0, Y0 + b * i / nw), (X0 + a, Y0 + b * i / nw), GY, width=1) for i in range(1, nw)] + [W('%d tiles' % nw, X0 + a + 110, Y0 + b / 2, s=28, c=OR, k='center')]),
                                          ('Step 4. The number of tiles is %d × %d = %d.' % (nl, nw, nl * nw), [W('%d × %d = %d tiles' % (nl, nw, nl * nw), 1010, 330, s=34, c=GR, k='center')])]))
def circle_area_board(n, q):
    r = None; pi = '22/7' if '22/7' in q else '3.14'
    if 'diameter' in q: d = n[0]; r = d / 2.0
    else: r = n[0]
    pv = 22 / 7.0 if pi == '22/7' else 3.14; area = pv * r * r
    cx, cy, R = 560, 300, 130
    return autofit(seq('Area of a circle', [('Step 1. Draw the circle and mark the radius %s. %s' % (dec(r), ('The diameter is %s, so the radius is half of it: %s.' % (dec(2 * r), dec(r))) if 'diameter' in q else ''), [CI(cx, cy, R, WH), LN((cx, cy), (cx + R, cy), OR, width=4), dot((cx, cy), Y, 8), W('r = %s' % dec(r), cx + R / 2, cy - 14, s=30, c=OR, k='center')] + ([LN((cx - R, cy + 60), (cx + R, cy + 60), GR, width=2)] if False else [])),
                                          ('Step 2. Area of a circle = π × r × r, using π = %s.' % pi, [W('A = π r²', 900, 250, s=40, c=Y, k='center'), W('= %s × %s × %s' % (pi, dec(r), dec(r)), 900, 310, s=34, c=BL, k='center')]),
                                          ('Step 3. Work it out: the area is %s square units.' % dec(round(area, 2)), [W('A = %s' % dec(round(area, 2)), 900, 390, s=40, c=GR, k='center')])]))
def path_board(l, w, p):
    sc = 12; X0, Y0 = 640 - (l + 2 * p) * sc / 2, 160
    return autofit(seq('Area of a path', [('Step 1. Draw the lawn %d m by %d m.' % (l, w), [lab_sq(X0 + p * sc, Y0 + p * sc, l * sc, w * sc, GR, FILL[2]), W('lawn %d × %d' % (l, w), 640, Y0 + (w + 2 * p) * sc / 2 + 12, s=28, c=GR, k='center')]),
                                          ('Step 2. Draw the path %d m wide all round the lawn. The big rectangle is %d + %d + %d = %d m long and %d m wide.' % (p, p, l, p, l + 2 * p, w + 2 * p), [lab_sq(X0, Y0, (l + 2 * p) * sc, (w + 2 * p) * sc, OR), W('%d m' % (l + 2 * p), 640, Y0 - 14, s=28, c=OR, k='center'), W('%d m' % (w + 2 * p), X0 - 56, Y0 + (w + 2 * p) * sc / 2, s=28, c=OR, k='center')]),
                                          ('Step 3. Area of the path = big rectangle − lawn = %d × %d − %d × %d = %d − %d = %d m².' % (l + 2 * p, w + 2 * p, l, w, (l + 2 * p) * (w + 2 * p), l * w, (l + 2 * p) * (w + 2 * p) - l * w), [W('path = %d m²' % ((l + 2 * p) * (w + 2 * p) - l * w), 1050, 330, s=34, c=PK, k='center')])]))
def hole_board(L, Wd, hl, hw):
    sc = 40; X0, Y0 = 400, 170
    return autofit(seq('Area of a shape with a hole', [('Step 1. Draw the %d cm by %d cm rectangle.' % (L, Wd), [lab_sq(X0, Y0, L * sc, Wd * sc, WH), W('%d cm' % L, X0 + L * sc / 2, Y0 - 14, s=28, c=BL, k='center'), W('%d cm' % Wd, X0 - 56, Y0 + Wd * sc / 2, s=28, c=OR, k='center')]),
                                                   ('Step 2. Cut out the hole %d cm by %d cm.' % (hl, hw), [lab_sq(X0 + 120, Y0 + 60, hl * sc, hw * sc, PK, FILL[3]), W('hole', X0 + 120 + hl * sc / 2, Y0 + 60 + hw * sc / 2 + 10, s=26, c=PK, k='center')]),
                                                   ('Step 3. Remaining area = whole − hole = %d × %d − %d × %d = %d − %d = %d cm².' % (L, Wd, hl, hw, L * Wd, hl * hw, L * Wd - hl * hw), [W('%d cm²' % (L * Wd - hl * hw), 1000, 330, s=36, c=GR, k='center')])]))
def rect_semi_board(L, d):
    sc = 30; X0, Y0 = 380, 220
    return autofit(seq('A rectangle and a semicircle', [('Step 1. Draw the rectangle %d cm by %d cm.' % (L, d), [lab_sq(X0, Y0, L * sc, d * sc, WH), W('%d cm' % L, X0 + L * sc / 2, Y0 - 14 - 0, s=26, c=BL, k='center') if False else W('%d cm' % L, X0 + L * sc / 2, Y0 + d * sc + 34, s=28, c=BL, k='center'), W('%d cm' % d, X0 - 56, Y0 + d * sc / 2, s=28, c=OR, k='center')]),
                                                         ('Step 2. On one 6 cm side draw a semicircle of diameter 6 cm.', [ARC(X0 + L * sc, Y0 + d * sc / 2, d * sc / 2, -math.pi / 2, math.pi / 2, PK), W('semicircle', X0 + L * sc + 90, Y0 + d * sc / 2, s=26, c=PK, k='left')]),
                                                         ('Step 3. Area = rectangle + semicircle = 10 × 6 + ½ × 3.14 × 3 × 3 = 60 + 14.13 = 74.13 cm².', [W('60 + 14.13 = 74.13 cm²', 640, 470, s=40, c=GR, k='center')])]))
def ring_board(r, p):
    cx, cy = 560, 310
    return autofit(seq('Area of a circular path', [('Step 1. Draw the pond with radius %d m.' % r, [CI(cx, cy, 120, BL), LN((cx, cy), (cx + 120, cy), BL, width=3), W('r = %d' % r, cx + 60, cy - 12, s=26, c=BL, k='center')]),
                                                   ('Step 2. The path is %d m wide all round, so the big circle has radius %d + %d = %d m.' % (p, r, p, r + p), [CI(cx, cy, 140, OR), LN((cx, cy), (cx - 140, cy), OR, width=3), W('R = %d' % (r + p), cx - 80, cy - 12, s=26, c=OR, k='center')]),
                                                   ('Step 3. Area of the path = π × %d² − π × %d² = 3.14 × (%d − %d) = 3.14 × %d = %s m².' % (r + p, r, (r + p) ** 2, r * r, (r + p) ** 2 - r * r, dec(3.14 * ((r + p) ** 2 - r * r))), [W('path = %s m²' % dec(3.14 * ((r + p) ** 2 - r * r)), 960, 330, s=34, c=GR, k='center')])]))

def cuboid_board(l, w, h, unit='cm'):
    l, w, h = float(l), float(w), float(h); sc = min(40, 260 / max(l, h)); dx, dy = min(110, 40 * w * sc / 40.0 + 40), -min(70, 25 * w * sc / 40.0 + 25); X0, Y0 = 300, 230
    A = (X0, Y0 + h * sc); B = (X0 + l * sc, A[1]); C = (B[0], Y0); D_ = (X0, Y0); off = lambda p: (p[0] + dx, p[1] + dy)
    front = [A, B, C, D_]
    st = [('Step 1. Draw the front face of the cuboid: a rectangle %s %s long and %s %s high.' % (dec(l), unit, dec(h), unit), [PG(front, WH), W('%s %s' % (dec(l), unit), (A[0] + B[0]) / 2, A[1] + 36, s=28, c=BL, k='center'), W('%s %s' % (dec(h), unit), A[0] - 52, (A[1] + D_[1]) / 2 + 8, s=28, c=OR, k='center')]),
          ('Step 2. Draw the depth, %s %s, as slanting lines at the back, and join them to make the top and the right side.' % (dec(w), unit), [LN(D_, off(D_), WH), LN(C, off(C), WH), LN(B, off(B), WH), LN(off(D_), off(C), WH), LN(off(C), off(B), WH), DASH(A, off(A), GY, n=8), DASH(off(A), off(B), GY, n=8), DASH(off(A), off(D_), GY, n=8), W('%s %s' % (dec(w), unit), C[0] + 80, C[1] - 14, s=28, c=GR, k='center')]),
          ('Step 3. Volume = length × width × height = %s × %s × %s = %s %s³.' % (dec(l), dec(w), dec(h), dec(l * w * h), unit), [W('V = %s × %s × %s' % (dec(l), dec(w), dec(h)), 1000, 280, s=34, c=Y, k='center'), W('= %s %s³' % (dec(l * w * h), unit), 1000, 340, s=40, c=GR, k='center')])]
    return autofit(seq('Volume of a cuboid', st))
def cyl_board(r, h, unit='cm', pi='22/7'):
    cx, y0 = 480, 170; hh = 200; R = 90
    v = (22 / 7.0 if pi == '22/7' else 3.14) * r * r * h
    return autofit(seq('Volume of a cylinder', [('Step 1. Draw the circular base with radius %s %s and the circular top.' % (r, unit), [OV(cx, y0, R, 34, WH), OV(cx, y0 + hh, R, 34, WH), LN((cx, y0), (cx + R, y0), OR, width=3), W('r = %s' % r, cx + R / 2, y0 - 12, s=26, c=OR, k='center')]),
                                              ('Step 2. Join the sides and mark the height %s %s.' % (h, unit), [LN((cx - R, y0), (cx - R, y0 + hh), WH), LN((cx + R, y0), (cx + R, y0 + hh), WH), LN((cx + R + 40, y0), (cx + R + 40, y0 + hh), GR, width=3), W('h = %s %s' % (h, unit), cx + R + 120, y0 + hh / 2, s=28, c=GR, k='center')]),
                                              ('Step 3. Volume = π × r² × h = %s × %s × %s × %s = %s %s³.' % (pi, r, r, h, dec(round(v, 2)), unit), [W('V = π r² h', 960, 290, s=36, c=Y, k='center'), W('= %s %s³' % (dec(round(v, 2)), unit), 960, 350, s=36, c=GR, k='center')])]))
def litre_board():
    return autofit(seq('Volume and capacity', [('Step 1. A cube with sides of 10 cm has volume 10 × 10 × 10 = 1 000 cm³.', [lab_sq(300, 200, 200, 200, WH), W('10 cm', 400, 185, s=28, c=BL, k='center'), W('10 cm', 240, 310, s=28, c=BL, k='center'), W('1 000 cm³', 400, 310, s=30, c=OR, k='center')]),
                                                  ('Step 2. This cube holds exactly 1 litre of water. So 1 litre = 1 000 cm³.', [W('1 litre', 800, 260, s=44, c=Y, k='center'), W('= 1 000 cm³', 800, 330, s=44, c=GR, k='center')]),
                                                  ('Step 3. Change between them: litres × 1 000 = cm³, and cm³ ÷ 1 000 = litres.', [AR((620, 440), (900, 440), PK, width=4), W('× 1 000', 760, 420, s=26, c=PK, k='center')])]))
def vol_unit_board(frm, to, f):
    return autofit(seq('Cubic units', [('Step 1. Draw a cube with edges of 1 %s. Its volume is 1 %s³.' % (frm, frm), [lab_sq(320, 220, 200, 200, WH), W('1 %s' % frm, 420, 205, s=28, c=BL, k='center'), W('1 %s³' % frm, 420, 330, s=30, c=OR, k='center')]),
                                         ('Step 2. Each edge is also %d %s. The cube has %d layers of %d × %d small cubes.' % (f, to, f, f, f), [LN((320 + 200 * i / 5.0, 220), (320 + 200 * i / 5.0, 420), GY, width=1) for i in range(1, 5)] + [LN((320, 220 + 200 * i / 5.0), (520, 220 + 200 * i / 5.0), GY, width=1) for i in range(1, 5)] + [W('%d %s' % (f, to), 620, 320, s=28, c=PK, k='left')]),
                                         ('Step 3. The number of small cubes is %d × %d × %d = %s. So 1 %s³ = %s %s³.' % (f, f, f, thou(f ** 3), frm, thou(f ** 3), to), [W('1 %s³ = %s %s³' % (frm, thou(f ** 3), to), 900, 330, s=40, c=GR, k='center')])]))
def read_volume(t, k, q, steps, ans):
    n = [float(x.replace(' ', '')) for x in re.findall(r'\d[\d ]*\d(?:\.\d+)?|\d(?:\.\d+)?', q)]
    if t == 1:
        if 'mm³' in q or 'mm3' in q: return vol_unit_board('cm', 'mm', 10)
        return vol_unit_board('m', 'cm', 100)
    if t == 2:
        if 'cylinder' in q: return cyl_board(int(n[0]), int(n[1]))
        if 'cube' in q: return cuboid_board(int(n[0]), int(n[0]), int(n[0]))
        if 'cuboid' in q and 'volume of 240' in q: return None
        if 'cuboid' in q: return cuboid_board(int(n[0]), int(n[1]), int(n[2]))
    if t == 3:
        if 'tank measures' in q: return cuboid_board(int(n[0]), int(n[1]), int(n[2]))
        return litre_board()
    if t == 4:
        if 'rectangular tank' in q: return cuboid_board(n[0], n[1], n[2], 'm')
        if 'pond' in q: return cuboid_board(n[0], n[1], n[2], 'm')
        if 'tin' in q and 'cylindrical' in q: return cyl_board(int(n[0]), int(n[1]))
        if 'water tank' in q and 'cylindrical' in q: return cyl_board(int(n[0]), int(n[1]), 'm', '3.14')
        if 'cups' in q: return cups_board(250, 5)
        if 'tap' in q: return rate_fill(4500, 30)
    return None
def cups_board(cup, litres):
    n = litres * 1000 // cup; X0 = 150
    return autofit(seq('Cups from a jug', [('Step 1. The jug holds %d litres = %d ml. Draw it as a tall box.' % (litres, litres * 1000), [lab_sq(200, 170, 140, 250, BL, FILL[0]), W('%d litres' % litres, 270, 450, s=28, c=BL, k='center'), W('= %s ml' % thou(litres * 1000), 270, 300, s=26, c=Y, k='center')]),
                                           ('Step 2. Each cup holds %d ml. Draw the cups: each one takes %d ml out of the jug.' % (cup, cup), [lab_sq(480 + (i % 10) * 70, 220 + (i // 10) * 90, 56, 70, OR, FILL[1]) for i in range(n)]),
                                           ('Step 3. Number of cups = %s ÷ %d = %d cups.' % (thou(litres * 1000), cup, n), [W('%s ÷ %d = %d cups' % (thou(litres * 1000), cup, n), 800, 450, s=36, c=GR, k='center')])]))
def rate_fill(total, rate):
    mins = total // rate
    return autofit(seq('Filling a tank', [('Step 1. The tank holds %s litres. Draw it as a box.' % thou(total), [lab_sq(250, 170, 300, 250, BL, FILL[0]), W('%s litres' % thou(total), 400, 300, s=34, c=Y, k='center')]),
                                          ('Step 2. The tap adds %d litres every minute. Every minute fills a layer of %d litres.' % (rate, rate), [LN((250, 170 + 250 * i / 10.0), (550, 170 + 250 * i / 10.0), GY, width=1) for i in range(1, 10)] + [W('%d litres per minute' % rate, 800, 280, s=30, c=OR, k='center')]),
                                          ('Step 3. Time = %s ÷ %d = %d minutes = %d hours %d minutes.' % (thou(total), rate, mins, mins // 60, mins % 60), [W('%d min = %d h %d min' % (mins, mins // 60, mins % 60), 800, 380, s=38, c=GR, k='center')])]))

# ====================================================================== time, speed, temperature
def t24(h, m): return '%02d:%02d' % (h, m)
def time_line(start_min, end_min, title, labs=None, unit_h=True):
    X0, w = 140, 1000; lo, hi = start_min - 30, end_min + 30; P = lambda v: X0 + w * (v - lo) / float(hi - lo)
    return P, lo, hi
def read_time(t, k, q, steps, ans):
    if t == 1:
        m = re.search(r'from (\d+):(\d+) to (\d+):(\d+)', q)
        if m:
            h1, m1, h2, m2 = (int(m.group(i)) for i in (1, 2, 3, 4)); a, b = h1 * 60 + m1, h2 * 60 + m2
            return timeline_board(a, b, [(a, (h2 * 60 - h2 * 60 + (60 - m1) if False else (60 * (h1 + 1) - a))), ], True)
        m = re.search(r'starts at (\d+):(\d+) p\.m\..*?(\d+) hour (\d+) minutes', q)
        if m:
            h1, m1, dh, dm = (int(m.group(i)) for i in (1, 2, 3, 4)); a = (h1 + 12) * 60 + m1; b = a + dh * 60 + dm
            return timeline_board(a, b, None, False, dur=(dh, dm))
        if '2 h 45 min' in q: return minutes_board(2, 45)
        if '3 600 seconds' in q: return None
    if t == 2 or t == 4:
        return speed_read(q, k)
    if t == 3:
        n = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', q)]
        if 'm/s' in q and 'km/h' in q and 'and' in q: return None
        m = re.search(r'(\d+(?:\.\d+)?) km/h to m/s', q)
        if m: return speedconv_board(float(m.group(1)), True)
        m = re.search(r'(\d+(?:\.\d+)?) m/s to km/h', q) or re.search(r'at (\d+(?:\.\d+)?) m/s', q)
        if m: return speedconv_board(float(m.group(1)), False)
        m = re.search(r'(\d+) km/h to m/s, and (\d+) m/s', q)
        if m: return speedconv_board(float(m.group(1)), True)
    return None
def minutes_board(h, mn):
    return autofit(seq('Hours and minutes', [('Step 1. 2 h 45 min: draw a bar for the 2 hours and a short bar for the 45 minutes.', [lab_sq(150, 220, 600, 70, BL, FILL[0]), W('2 h', 450, 265, s=34, c=BL, k='center'), LN((450, 220), (450, 290), GY, width=2), lab_sq(750, 220, 300, 70, OR, FILL[1]), W('45 min', 900, 265, s=30, c=OR, k='center')]),
                                              ('Step 2. 1 hour = 60 minutes, so 2 hours = 2 × 60 = 120 minutes. Add 45: 120 + 45 = 165 minutes.', [W('2 h = 120 min', 400, 350, s=34, c=BL, k='center'), W('120 + 45 = 165 min', 800, 350, s=34, c=GR, k='center')]),
                                              ('Step 3. For 3:25 p.m. in the 24-hour clock add 12 to the hour: 3 + 12 = 15, so it is 15:25.', [W('3:25 p.m. = 15:25', 640, 440, s=44, c=PK, k='center')])]))
def timeline_board(a, b, parts, hm, dur=None):
    X0, w = 140, 1000; lo = (a // 60) * 60; hi = (b // 60 + 1) * 60; P = lambda v: X0 + w * (v - lo) / float(hi - lo); y = 300
    f = lambda v: '%d:%02d' % (v // 60 if v // 60 <= 12 else v // 60 - 12, v % 60) if False else '%02d:%02d' % (v // 60, v % 60)
    base = [seg((X0, y), (X0 + w, y))] + [LN((P(h * 60), y - 12), (P(h * 60), y + 12), WH, width=3) for h in range(lo // 60, hi // 60 + 1)] + [W('%02d:00' % h, P(h * 60), y + 48, s=26, c=GY, k='center') for h in range(lo // 60, hi // 60 + 1)]
    st = [('Step 1. Draw a time line marked in hours.', base),
          ('Step 2. Mark the start, %s.' % f(a), [dot((P(a), y), PK, 10), W(f(a), P(a), y - 34, s=30, c=PK, k='center')])]
    if dur:
        h1 = ((a // 60) + dur[0]) * 60 + a % 60
        st.append(('Step 3. Add the hours first: %s + %d h = %s.' % (f(a), dur[0], f(h1)), [AR((P(a), y - 70), (P(h1), y - 70), BL, ctrl=((P(a) + P(h1)) / 2, y - 130), width=4), W('+ %d h' % dur[0], (P(a) + P(h1)) / 2, y - 120, s=28, c=BL, k='center'), dot((P(h1), y), BL, 9)]))
        st.append(('Step 4. Then add the minutes: %s + %d min = %s. The film ends at %s.' % (f(h1), dur[1], f(b), f(b)), [AR((P(h1), y + 70), (P(b), y + 70), OR, ctrl=((P(h1) + P(b)) / 2, y + 120), width=4), W('+ %d min' % dur[1], (P(h1) + P(b)) / 2, y + 140, s=28, c=OR, k='center'), dot((P(b), y), GR, 11), W(f(b), P(b), y - 34, s=30, c=GR, k='center')]))
    else:
        nh = (a // 60 + 1) * 60
        st.append(('Step 3. Mark the end, %s. Count in steps: from %s to %s is %d min.' % (f(b), f(a), f(nh), nh - a), [dot((P(b), y), GR, 10), W(f(b), P(b), y - 34, s=30, c=GR, k='center'), AR((P(a), y + 70), (P(nh), y + 70), OR, ctrl=((P(a) + P(nh)) / 2, y + 110), width=4), W('%d min' % (nh - a), (P(a) + P(nh)) / 2, y + 120, s=26, c=OR, k='center')]))
        st.append(('Step 4. Then whole hours to %02d:00, and the rest. Total = %d h %d min.' % (b // 60, (b - a) // 60, (b - a) % 60), [AR((P(nh), y + 70), (P(b // 60 * 60), y + 70), BL, ctrl=((P(nh) + P(b // 60 * 60)) / 2, y + 110), width=4), AR((P(b // 60 * 60), y + 70), (P(b), y + 70), PK, ctrl=((P(b // 60 * 60) + P(b)) / 2, y + 110), width=4), W('= %d h %d min' % ((b - a) // 60, (b - a) % 60), 640, 460, s=38, c=GR, k='center')]))
    return autofit(seq('Time on a time line', st))
def speed_read(q, k):
    import figboard4
    n = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', q.replace(',', ''))]
    S = 'speed'
    if re.search(r'Find its speed|Find the speed|speed in m/s|Find his speed|Find her speed', q) and len(n) >= 2 or re.search(r'Find its speed', q):
        d, tt = n[0], n[1]; u = 'm' if 'm/s' in q or 'runner' in q else 'km'; tu = 'seconds' if u == 'm' else 'hours'
        return sdt_board('speed', d, tt, u, tu)
    if 'How far' in q and 'at' in q and 'km/h' in q and 'speed' not in q.lower().split('how far')[0][-5:]:
        sp, tt = n[0], n[1]; return sdt_board('distance', sp * tt, tt, 'km', 'hours', sp)
    if 'How long' in q: return sdt_board('time', n[1], n[1] / n[0], 'km', 'hours', n[0])
    if 'At what time' in q: return sdt_board('time', n[2], n[2] / n[3], 'km', 'hours', n[3]) if len(n) >= 4 else None
    if 'average speed for the whole' in q: return avg_board()
    if 'How far is the school' in q: return sdt_board('distance', 2, 0.5, 'km', 'hours', 4)
    if 'lorry covers' in q: return sdt_board('speed', 45, 0.75, 'km', 'hours')
    if 'train leaves' in q: return sdt_board('speed', 460, 5.75, 'km', 'hours')
    return None
def sdt_board(find, d, tm, du, tu, sp=None):
    sp = sp if sp is not None else d / float(tm)
    cx, cy = 320, 270
    tri = [PG([(cx, 140), (cx - 150, 400), (cx + 150, 400)], WH), seg((cx - 75, 270), (cx + 75, 270)), seg((cx, 270), (cx, 400))]
    labs = [W('D', cx, 235, s=46, c=BL, k='center'), W('S', cx - 60, 360, s=46, c=OR, k='center'), W('T', cx + 60, 360, s=46, c=GR, k='center')]
    cover = {'speed': ('S', (cx - 60, 340), 'speed = distance ÷ time', 'S = D ÷ T'), 'distance': ('D', (cx, 215), 'distance = speed × time', 'D = S × T'), 'time': ('T', (cx + 60, 340), 'time = distance ÷ speed', 'T = D ÷ S')}[find]
    X0, w = 620, 560
    j = [lab_sq(X0, 190, w, 60, BL, FILL[0]), W('distance %s %s' % (dec(d), du), X0 + w / 2, 235, s=28, c=BL, k='center'), AR((X0, 300), (X0 + w, 300), OR, width=4), W('time %s %s' % (dec(tm), tu), X0 + w / 2, 340, s=28, c=OR, k='center')]
    res = {'speed': '%s %s/%s' % (dec(sp), du, 'h' if tu == 'hours' else 's'), 'distance': '%s %s' % (dec(d), du), 'time': '%s %s' % (dec(tm), tu)}[find]
    st = [('Step 1. Draw the journey: the distance travelled and the time taken.', j),
          ('Step 2. Draw the speed triangle with D on top, S and T below. Cover the quantity you want to find.', tri + labs),
          ('Step 3. Cover %s: %s.' % (cover[0], cover[2]), [OV(cover[1][0], cover[1][1] - 12, 42, 36, Y), W(cover[3], 900, 420, s=40, c=Y, k='center')]),
          ('Step 4. Put the numbers in: the answer is %s.' % res, [W('= %s' % res, 900, 470, s=40, c=GR, k='center')])]
    return autofit(seq('Speed, distance and time', st))
def avg_board():
    return autofit(seq('Average speed', [('Step 1. Draw both parts of the journey: 120 km in 2 hours, then 180 km in 3 hours.', [lab_sq(150, 220, 400, 60, BL, FILL[0]), W('120 km, 2 h', 350, 262, s=28, c=BL, k='center'), lab_sq(550, 220, 600, 60, OR, FILL[1]), W('180 km, 3 h', 850, 262, s=28, c=OR, k='center')]),
                                         ('Step 2. Average speed = total distance ÷ total time. Total distance = 120 + 180 = 300 km. Total time = 2 + 3 = 5 hours.', [seg((150, 330), (1150, 330), PK), W('300 km in 5 h', 650, 380, s=36, c=PK, k='center')]),
                                         ('Step 3. 300 ÷ 5 = 60 km/h.', [W('average speed = 60 km/h', 640, 450, s=44, c=GR, k='center')])]))
def speedconv_board(v, kmh_to_ms):
    a, b = ('km/h', 'm/s') if kmh_to_ms else ('m/s', 'km/h'); r = v * 5 / 18.0 if kmh_to_ms else v * 18 / 5.0
    if kmh_to_ms:
        st = [('Step 1. %s km/h means %s km in 1 hour. Change the distance: 1 km = 1 000 m, so %s km = %s m.' % (dec(v), dec(v), dec(v), thou(v * 1000)), [lab_sq(150, 200, 400, 60, BL, FILL[0]), W('%s km' % dec(v), 350, 242, s=30, c=BL, k='center'), AR((570, 230), (700, 230), WH), W('× 1 000', 635, 205, s=24, c=Y, k='center'), lab_sq(720, 200, 400, 60, OR, FILL[1]), W('%s m' % thou(v * 1000), 920, 242, s=30, c=OR, k='center')]),
              ('Step 2. Change the time: 1 hour = 3 600 seconds.', [lab_sq(150, 300, 400, 60, BL, FILL[0]), W('1 hour', 350, 342, s=30, c=BL, k='center'), AR((570, 330), (700, 330), WH), W('× 3 600', 635, 305, s=24, c=Y, k='center'), lab_sq(720, 300, 400, 60, OR, FILL[1]), W('3 600 s', 920, 342, s=30, c=OR, k='center')]),
              ('Step 3. Divide: %s m ÷ 3 600 s = %s m/s. A shortcut is to multiply km/h by 5/18.' % (thou(v * 1000), dec(r)), [W('%s km/h × 5/18 = %s m/s' % (dec(v), dec(r)), 640, 450, s=42, c=GR, k='center')])]
    else:
        st = [('Step 1. %s m/s means %s m in 1 second. In 1 hour (3 600 s) the distance is %s × 3 600 = %s m.' % (dec(v), dec(v), dec(v), thou(v * 3600)), [lab_sq(150, 200, 400, 60, BL, FILL[0]), W('%s m in 1 s' % dec(v), 350, 242, s=28, c=BL, k='center'), AR((570, 230), (700, 230), WH), W('× 3 600', 635, 205, s=24, c=Y, k='center'), lab_sq(720, 200, 400, 60, OR, FILL[1]), W('%s m in 1 h' % thou(v * 3600), 920, 242, s=28, c=OR, k='center')]),
              ('Step 2. Change metres to kilometres: ÷ 1 000.', [AR((920, 280), (920, 340), WH), W('÷ 1 000', 1020, 315, s=24, c=Y, k='center'), lab_sq(720, 350, 400, 60, GR, FILL[2]), W('%s km in 1 h' % dec(r), 920, 392, s=28, c=GR, k='center')]),
              ('Step 3. So %s m/s = %s km/h. A shortcut is to multiply m/s by 3.6.' % (dec(v), dec(r)), [W('%s m/s × 3.6 = %s km/h' % (dec(v), dec(r)), 400, 450, s=40, c=GR, k='center')])]
    return autofit(seq('Changing the unit of speed', st))
def thermo_ops(x, lo, hi, marks, y0=470, y1=140, step=10, side=1):
    P = lambda v: y0 - (y0 - y1) * (v - lo) / float(hi - lo)
    ops = [LN((x, y1 - 10), (x, y0), WH, width=6), LN((x + 36, y1 - 10), (x + 36, y0), WH, width=6), CI(x + 18, y0 + 8, 34, WH)]
    v = lo
    while v <= hi: ops += [LN((x - 16, P(v)), (x, P(v)), WH, width=2), W(str(v).replace('-', M_), x - 26, P(v) + 8, s=22, c=GY, k='right') if False else W(str(v).replace('-', M_), x - 54, P(v) + 8, s=22, c=GY, k='center')]; v += step
    return P, ops
def read_temp(t, k, q, steps, ans):
    n = [float(x.replace('−', '-')) for x in re.findall(r'[−-]?\d+(?:\.\d+)?', q)]
    if t == 1:
        if 'week' in q: return week_temp(n)
        if '°C' in q and len(n) >= 2 and 'degrees colder' not in q or 'colder' in q or 'hotter' in q:
            a, b = n[0], n[1]; return diff_thermo(a, b, q)
    if t == 2:
        if 'laboratory' in q: return lab_therm()
        if '38.4' in q: return clinical()
        return None
    if t == 3:
        m = re.search(r'(\d+) °C to kelvin', q)
        if m: return twoscale(float(m.group(1)), True)
        m = re.search(r'(\d+) K to degrees', q)
        if m: return twoscale(float(m.group(1)) - 273, False)
        if 'freezing point' in q: return twoscale(0, True, boil=True)
    if t == 4:
        if '6:00 a.m.' in q: return rise_board(-3, 9)
        if 'air conditioner' in q: return fall_board(22, 7)
        if '3:00 p.m.' in q: return avg2(26, 14)
    return None
def diff_thermo(a, b, q):
    lo = int(min(a, b, 0) // 5 * 5 - 5); hi = int(max(a, b, 0) // 5 * 5 + 10); P, base = thermo_ops(300, lo, hi, [], step=5 if hi - lo <= 50 else 10)
    hot, cold = max(a, b), min(a, b)
    return autofit(seq('Comparing temperatures', [('Step 1. Draw a thermometer scale from %d to %d °C. Warmer is higher up the scale.' % (lo, hi), base),
                                                  ('Step 2. Mark the two temperatures: %s °C and %s °C.' % (dec(hot), dec(cold)), [dot((318, P(hot)), PK, 9), W('%s °C' % dec(hot).replace('-', M_), 520, P(hot) + 8, s=30, c=PK, k='center'), dot((318, P(cold)), BL, 9), W('%s °C' % dec(cold).replace('-', M_), 520, P(cold) + 8, s=30, c=BL, k='center')]),
                                                  ('Step 3. The difference is the distance between the marks: %s − (%s) = %s degrees.' % (dec(hot), dec(cold), dec(hot - cold)), [AR((620, P(cold)), (620, P(hot)), GR, width=4), W('%s degrees' % dec(hot - cold), 760, (P(hot) + P(cold)) / 2 + 8, s=34, c=GR, k='center')])]))
def week_temp(n):
    vals = n[-7:] if len(n) >= 7 else n; lo = min(vals); hi = max(vals); X0, w = 160, 900; Y0, Y1 = 440, 180; P = lambda i, v: (X0 + w * i / 6.0, Y0 - (Y0 - Y1) * (v - (lo - 2)) / float(hi - lo + 4))
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    return autofit(seq('A week of temperatures', [('Step 1. Mark the days along the bottom and the temperatures up the side.', [seg((X0 - 20, Y0), (X0 + w + 20, Y0)), seg((X0 - 20, Y0), (X0 - 20, Y1 - 20))] + [W(days[i], P(i, lo)[0], Y0 + 36, s=26, c=GY, k='center') for i in range(7)]),
                                                 ('Step 2. Plot each day’s temperature as a dot.', [dot(P(i, v), BL, 8) for i, v in enumerate(vals)] + [W(dec(v), P(i, v)[0], P(i, v)[1] - 20, s=22, c=BL, k='center') for i, v in enumerate(vals)]),
                                                 ('Step 3. The highest is %s °C and the lowest is %s °C. Range = highest − lowest = %s − %s = %s °C.' % (dec(hi), dec(lo), dec(hi), dec(lo), dec(hi - lo)), [LN((X0 - 20, P(0, hi)[1]), (X0 + w, P(0, hi)[1]), PK, width=2), LN((X0 - 20, P(0, lo)[1]), (X0 + w, P(0, lo)[1]), OR, width=2), W('range = %s °C' % dec(hi - lo), 1100, 300, s=30, c=GR, k='center')])]))
def lab_therm():
    P, base = thermo_ops(300, 0, 40, [], step=10)
    ops = []
    for v in range(0, 41, 2): ops.append(LN((336, P(v)), (350, P(v)), GY, width=1))
    return autofit(seq('Reading a laboratory thermometer', [('Step 1. Each division on the scale is worth 2 °C. The big marks are 20, 30 and 40.', base + ops),
                                                            ('Step 2. Start at the 20 °C mark and count 4 divisions up: 22, 24, 26, 28.', [dot((318, P(20)), BL, 8)] + [dot((318, P(20 + 2 * i)), OR, 6) for i in range(1, 5)]),
                                                            ('Step 3. 4 divisions × 2 °C = 8 °C above 20 °C. The reading is 28 °C.', [dot((318, P(28)), PK, 11), W('28 °C', 520, P(28) + 8, s=40, c=PK, k='center')])]))
def clinical():
    P, base = thermo_ops(300, 34, 42, [], step=1, y0=470, y1=150)
    return autofit(seq('A clinical thermometer', [('Step 1. A clinical thermometer measures body temperature. Its scale runs from about 35 to 42 °C. Normal is about 37 °C.', base + [dot((318, P(37)), GR, 9), W('normal 37 °C', 540, P(37) + 8, s=28, c=GR, k='center')]),
                                                  ('Step 2. The reading is 38.4 °C. Mark it.', [dot((318, P(38.4)), PK, 10), W('38.4 °C', 540, P(38.4) + 8, s=32, c=PK, k='center')]),
                                                  ('Step 3. The reading is 38.4 − 37 = 1.4 °C above normal: the child has a fever.', [AR((700, P(37)), (700, P(38.4)), OR, width=4), W('1.4 °C above normal', 880, (P(37) + P(38.4)) / 2 + 8, s=28, c=OR, k='center')])]))
def twoscale(c, to_k, boil=False):
    if boil:
        return autofit(seq('Two scales for water', [('Step 1. Draw two scales side by side: degrees Celsius (°C) and kelvin (K).', [seg((400, 160), (400, 450)), seg((800, 160), (800, 450)), W('°C', 400, 140, s=32, c=BL, k='center'), W('K', 800, 140, s=32, c=OR, k='center')]),
                                                     ('Step 2. Freezing point of water: 0 °C. Add 273: 0 + 273 = 273 K.', [dot((400, 420), BL, 9), W('0 °C', 340, 428, s=28, c=BL, k='center'), dot((800, 420), OR, 9), W('273 K', 870, 428, s=28, c=OR, k='center'), AR((420, 420), (780, 420), GY)]),
                                                     ('Step 3. Boiling point: 100 °C + 273 = 373 K. And 0 K is the lowest temperature: 0 − 273 = −273 °C.', [dot((400, 200), BL, 9), W('100 °C', 330, 208, s=28, c=BL, k='center'), dot((800, 200), OR, 9), W('373 K', 870, 208, s=28, c=OR, k='center'), AR((420, 200), (780, 200), GY)])]))
    k = c + 273
    return autofit(seq('Celsius and kelvin', [('Step 1. Draw the Celsius scale (°C) and the kelvin scale (K) side by side. They have the same size of degree; kelvin starts 273 lower down.', [seg((400, 160), (400, 450)), seg((800, 160), (800, 450)), W('°C', 400, 140, s=32, c=BL, k='center'), W('K', 800, 140, s=32, c=OR, k='center')]),
                                              ('Step 2. Mark %s °C on the Celsius scale.' % dec(c), [dot((400, 300), BL, 9), W('%s °C' % dec(c), 330, 308, s=30, c=BL, k='center')]),
                                              ('Step 3. %s: K = °C + 273 = %s + 273 = %s K.' % ('Add 273' if to_k else 'Subtract 273 from kelvin to get °C', dec(c), dec(k)), [AR((420, 300), (780, 300), GY), W('+ 273', 600, 280, s=28, c=Y, k='center'), dot((800, 300), OR, 9), W('%s K' % dec(k), 870, 308, s=30, c=OR, k='center')])]))
def rise_board(a, b):
    lo, hi = a - 5, b + 5; P, base = thermo_ops(300, lo, hi, [], step=5)
    return autofit(seq('A temperature rise', [('Step 1. Draw the scale and mark the temperature at 6:00 a.m.: %d °C.' % a, base + [dot((318, P(a)), BL, 9), W('%d °C at 6 a.m.' % a, 560, P(a) + 8, s=26, c=BL, k='center')]),
                                              ('Step 2. Mark the temperature at noon: %d °C.' % b, [dot((318, P(b)), OR, 9), W('%d °C at noon' % b, 560, P(b) + 8, s=26, c=OR, k='center')]),
                                              ('Step 3. The rise is 9 − (−3) = 12 degrees: 3 degrees up to zero, then 9 more.', [AR((700, P(a)), (700, P(b)), GR, width=4), W('rise = %d °C' % (b - a), 860, (P(a) + P(b)) / 2 + 8, s=34, c=GR, k='center')])]))
def fall_board(a, d):
    lo, hi = a - d - 5, a + 5; P, base = thermo_ops(300, lo, hi, [], step=5)
    return autofit(seq('A temperature fall', [('Step 1. The room is at %d °C. Mark it on the scale.' % a, base + [dot((318, P(a)), BL, 9), W('%d °C' % a, 540, P(a) + 8, s=28, c=BL, k='center')]),
                                              ('Step 2. It falls by %d °C: move %d degrees down the scale to %d °C.' % (d, d, a - d), [AR((680, P(a)), (680, P(a - d)), OR, width=4), dot((318, P(a - d)), PK, 10), W('%d °C' % (a - d), 540, P(a - d) + 8, s=30, c=PK, k='center')]),
                                              ('Step 3. In kelvin: %d + 273 = %d K.' % (a - d, a - d + 273), [W('%d °C = %d K' % (a - d, a - d + 273), 900, 330, s=36, c=GR, k='center')])]))
def avg2(a, b):
    lo, hi = b - 4, a + 4; P, base = thermo_ops(300, lo, hi, [], step=2)
    m = (a + b) / 2.0
    return autofit(seq('The average of two readings', [('Step 1. Mark the two readings: %d °C at 3 p.m. and %d °C at midnight.' % (a, b), base + [dot((318, P(a)), PK, 9), W('%d °C' % a, 520, P(a) + 8, s=28, c=PK, k='center'), dot((318, P(b)), BL, 9), W('%d °C' % b, 520, P(b) + 8, s=28, c=BL, k='center')]),
                                                       ('Step 2. The average is the value halfway between them: (%d + %d) ÷ 2 = %d.' % (a, b, m), [dot((318, P(m)), GR, 11), W('%d °C' % m, 520, P(m) + 8, s=34, c=GR, k='center'), LN((340, P(m)), (480, P(m)), GR, width=2)])]))

# ====================================================================== money
def money_bar(title, whole_lab, whole_v, part_lab, part_v, rest_lab, tot_note, extra=None, col=(BL, OR, GR)):
    X0, w = 140, 1000; pw = w * part_v / float(whole_v) if whole_v else 0
    return None
def read_money(t, k, q, steps, ans):
    n = [float(x.replace(' ', '')) for x in re.findall(r'\d[\d ]*\d(?:\.\d+)?|\d(?:\.\d+)?', q.replace('Sh ', ''))]
    if t == 1:
        if 'at what price' in q.lower() or 'make a 25% profit' in q: return pl_target(1200, 25)
        if 'heaps' in q: return pl_bars(1800, 72 * 30, 'tomatoes')
        if len(n) >= 2:
            return pl_bars(n[0], n[1], 'item')
    if t == 2:
        if 'marked at' in q and 'discount of 20%' in q: return disc_bars(1500, 20)
        if 'sold for' in q: return disc_bars(2400, None, 1920)
        if 'discount of Sh 150' in q: return disc_bars(1200, None, 1050)
        if '15% discount' in q: return disc_bars(3200, 15)
    if t == 3:
        if 'basic salary' in q: return commission_pay(15000, 4, 300000)
        if '5% commission' in q: return commission_bar(240000, 5)
        if '8 000 commission' in q: return commission_bar(160000, None, 8000)
    if t == 4:
        if 'VAT' in q: return vat_board(2000, 16)
        if 'electricity' in q: return fixed_unit('electricity', 20, 150, 500, 'unit')
        if 'water bill' in q: return fixed_unit('water', 80, 18, 260, 'm³')
        if 'post office' in q: return post_board()
        if 'Prepare a bill' in q: return None
    if t == 5:
        return flow_money(q, n)
    return None
def pl_bars(cost, sell, what):
    cost, sell = float(cost), float(sell); X0, w = 160, 900; sc = w / max(cost, sell)
    profit = sell > cost; d = abs(sell - cost); pct = d / cost * 100
    st = [('Step 1. Draw a bar for the buying price (cost): Sh %s.' % thou(cost), [lab_sq(X0, 200, cost * sc, 64, BL, FILL[0]), W('cost Sh %s' % thou(cost), X0 + cost * sc / 2, 245, s=30, c=BL, k='center')]),
          ('Step 2. Draw a bar for the selling price: Sh %s.' % thou(sell), [lab_sq(X0, 300, sell * sc, 64, OR, FILL[1]), W('sold for Sh %s' % thou(sell), X0 + sell * sc / 2, 345, s=30, c=OR, k='center')]),
          ('Step 3. The extra part is the %s: Sh %s − Sh %s = Sh %s.' % ('profit' if profit else 'loss', thou(max(sell, cost)), thou(min(sell, cost)), thou(d)), [lab_sq(X0 + min(sell, cost) * sc, 300 if profit else 200, d * sc, 64, GR if profit else PK, FILL[2] if profit else FILL[3]), W(('profit' if profit else 'loss') + ' Sh %s' % thou(d), X0 + (min(sell, cost) + d / 2) * sc, (300 if profit else 200) - 14, s=26, c=GR if profit else PK, k='center'), DASH((X0 + min(sell, cost) * sc, 190), (X0 + min(sell, cost) * sc, 380), WH, n=10)]),
          ('Step 4. Percentage %s = %s ÷ cost × 100 = %s ÷ %s × 100 = %s%%.' % ('profit' if profit else 'loss', 'profit' if profit else 'loss', thou(d), thou(cost), dec(round(pct, 2))), [W('%s ÷ %s × 100 = %s%%' % (thou(d), thou(cost), dec(round(pct, 2))), 640, 440, s=40, c=Y, k='center')])]
    return autofit(seq('Profit and loss with bars', st))
def pl_target(cost, p):
    X0, w = 160, 900; r = cost * (1 + p / 100.0)
    return autofit(seq('Selling price for a profit', [('Step 1. Draw the cost as a bar of 100%%: Sh %s.' % thou(cost), [lab_sq(X0, 220, w * .8, 64, BL, FILL[0]), W('cost Sh %s = 100%%' % thou(cost), X0 + w * .4, 265, s=30, c=BL, k='center')]),
                                                       ('Step 2. A %d%% profit adds %d%% of the cost: %d%% of %s = Sh %s. Draw this as an extra block.' % (p, p, p, thou(cost), thou(cost * p / 100.0)), [lab_sq(X0 + w * .8, 220, w * .2, 64, GR, FILL[2]), W('+%d%%' % p, X0 + w * .9, 265, s=28, c=GR, k='center'), W('Sh %s' % thou(cost * p / 100.0), X0 + w * .9, 205, s=24, c=GR, k='center')]),
                                                       ('Step 3. Selling price = cost + profit = %s + %s = Sh %s. (Or %s × 1.25.)' % (thou(cost), thou(cost * p / 100.0), thou(r), thou(cost)), [W('selling price = Sh %s' % thou(r), 640, 400, s=44, c=GR, k='center'), BX(300, 355, 680, 70, GR)])]))
def disc_bars(marked, pct, paid=None):
    X0, w = 160, 900
    disc = marked * pct / 100.0 if pct else marked - paid; paid = paid if paid else marked - disc; pct = pct if pct else disc / marked * 100
    pw = w * paid / marked
    return autofit(seq('Discount with a bar', [('Step 1. Draw a bar for the marked price: Sh %s.' % thou(marked), [lab_sq(X0, 220, w, 70, BL, FILL[0]), W('marked Sh %s' % thou(marked), X0 + w / 2, 265, s=30, c=BL, k='center')]),
                                                ('Step 2. The discount is %s%% of the marked price: Sh %s. Shade that part.' % (dec(pct), thou(disc)), [lab_sq(X0 + pw, 220, w - pw, 70, PK, FILL[3]), W('discount Sh %s' % thou(disc), X0 + pw + (w - pw) / 2, 195, s=26, c=PK, k='center')]),
                                                ('Step 3. The part that is left is what you pay: Sh %s − Sh %s = Sh %s.' % (thou(marked), thou(disc), thou(paid)), [BX(X0, 216, pw, 78, GR), W('pay Sh %s' % thou(paid), X0 + pw / 2, 330, s=30, c=GR, k='center')]),
                                                ('Step 4. Percentage discount = discount ÷ marked price × 100 = %s ÷ %s × 100 = %s%%.' % (thou(disc), thou(marked), dec(round(pct, 2))), [W('%s ÷ %s × 100 = %s%%' % (thou(disc), thou(marked), dec(round(pct, 2))), 640, 440, s=36, c=Y, k='center')])]))
def commission_bar(sales, pct, comm=None):
    X0, w = 160, 900; comm = comm if comm else sales * pct / 100.0; pct = pct if pct else comm / sales * 100; pw = max(w * pct / 100.0, 14)
    return autofit(seq('Commission with a bar', [('Step 1. Draw a bar for the total sales: Sh %s (100%%).' % thou(sales), [lab_sq(X0, 220, w, 70, BL, FILL[0]), W('sales Sh %s' % thou(sales), X0 + w / 2, 265, s=30, c=BL, k='center')]),
                                                  ('Step 2. Commission is %s%% of the sales. Shade %s%% of the bar.' % (dec(pct), dec(pct)), [lab_sq(X0, 220, pw, 70, OR, FILL[1]), W('%s%%' % dec(pct), X0 + pw / 2, 195, s=26, c=OR, k='center')]),
                                                  ('Step 3. %s' % ('Commission = %s%% of %s = %s ÷ 100 × %s = Sh %s.' % (dec(pct), thou(sales), dec(pct), thou(sales), thou(comm)) if True else ''), [W('commission = Sh %s' % thou(comm), 640, 400, s=44, c=GR, k='center')])]))
def commission_pay(base, pct, sales):
    X0, w = 160, 900; comm = sales * pct / 100.0
    return autofit(seq('Salary plus commission', [('Step 1. Draw a block for the basic salary: Sh %s.' % thou(base), [lab_sq(X0, 220, w * base / (base + comm), 70, BL, FILL[0]), W('salary Sh %s' % thou(base), X0 + w * base / (base + comm) / 2, 265, s=30, c=BL, k='center')]),
                                                  ('Step 2. Commission = %d%% of Sh %s = Sh %s. Add a block for it.' % (pct, thou(sales), thou(comm)), [lab_sq(X0 + w * base / (base + comm), 220, w * comm / (base + comm), 70, OR, FILL[1]), W('commission Sh %s' % thou(comm), X0 + w * (base + comm / 2) / (base + comm), 265, s=26, c=OR, k='center')]),
                                                  ('Step 3. Total pay = salary + commission = %s + %s = Sh %s.' % (thou(base), thou(comm), thou(base + comm)), [W('pay = Sh %s' % thou(base + comm), 640, 400, s=44, c=GR, k='center')])]))
def vat_board(amt, p):
    X0, w = 160, 800; v = amt * p / 100.0
    return autofit(seq('Adding VAT', [('Step 1. Draw a bar for the bill before tax: Sh %s.' % thou(amt), [lab_sq(X0, 220, w, 70, BL, FILL[0]), W('Sh %s' % thou(amt), X0 + w / 2, 265, s=30, c=BL, k='center')]),
                                      ('Step 2. VAT is %d%% of Sh %s = Sh %s. Add it as an extra block.' % (p, thou(amt), thou(v)), [lab_sq(X0 + w, 220, w * p / 100.0, 70, OR, FILL[1]), W('VAT Sh %s' % thou(v), X0 + w + w * p / 200.0, 195, s=24, c=OR, k='center')]),
                                      ('Step 3. Total to pay = Sh %s + Sh %s = Sh %s.' % (thou(amt), thou(v), thou(amt + v)), [W('total = Sh %s' % thou(amt + v), 640, 400, s=44, c=GR, k='center')])]))
def fixed_unit(name, rate, units, fixed, unit):
    return autofit(seq('A bill with a fixed charge', [('Step 1. Draw a box for the %d %ss. Each costs Sh %d.' % (units, unit, rate), [lab_sq(160, 220, 600, 70, BL, FILL[0]), W('%d %ss × Sh %d' % (units, unit, rate), 460, 265, s=30, c=BL, k='center')]),
                                                      ('Step 2. Cost of the %ss = %d × %d = Sh %s.' % (unit, units, rate, thou(units * rate)), [W('= Sh %s' % thou(units * rate), 460, 330, s=34, c=BL, k='center')]),
                                                      ('Step 3. Add a box for the fixed charge, Sh %d.' % fixed, [lab_sq(770, 220, 200, 70, OR, FILL[1]), W('fixed Sh %d' % fixed, 870, 265, s=26, c=OR, k='center')]),
                                                      ('Step 4. Bill = %s + %d = Sh %s.' % (thou(units * rate), fixed, thou(units * rate + fixed)), [W('bill = Sh %s' % thou(units * rate + fixed), 640, 430, s=44, c=GR, k='center')])]))
def post_board():
    return autofit(seq('Post office charge', [('Step 1. Draw the parcel of 90 g as blocks of 20 g. The first block (20 g) costs Sh 50.', [lab_sq(160 + 150 * i, 220, 140, 70, BL if i == 0 else OR, FILL[0] if i == 0 else FILL[1]) for i in range(5)] + [W('20 g', 230 + 150 * i, 265, s=26, c=BL if i == 0 else OR, k='center') for i in range(5)] + [W('Sh 50', 230, 200, s=26, c=BL, k='center')]),
                                              ('Step 2. 90 g is 4 blocks of 20 g (80 g) and 10 g more, which counts as a part, so there are 4 additional blocks.', [W('Sh 20 each', 160 + 150 * (i + 1) + 70, 200, s=22, c=OR, k='center') for i in range(4)]),
                                              ('Step 3. Charge = 50 + 4 × 20 = 50 + 80 = Sh 130.', [W('charge = Sh 130', 640, 400, s=44, c=GR, k='center')])]))
def flow_money(q, n):
    if 'airtime' in q:
        return flow_boxes('Mobile money', [('Start', 'Sh 4 000'), ('Airtime', '− 250'), ('Bill', '− 1 850'), ('Charge', '− 11'), ('Balance', 'Sh 1 889')], 'balance = 4 000 − 250 − 1 850 − 11 = Sh 1 889')
    if 'withdraw' in q:
        return flow_boxes('Mobile money', [('Start', 'Sh 20 000'), ('Withdraw', '− 3 000'), ('Charge', '− 50'), ('Left', 'Sh 16 950')], 'left = 20 000 − 3 000 − 50 = Sh 16 950')
    if 'sends' in q or 'mother' in q:
        return flow_boxes('Mobile money', [('Start', 'Sh 12 400'), ('Sent', '− 5 000'), ('Charge', '− 60'), ('Balance', 'Sh 7 340')], 'balance = 12 400 − 5 000 − 60 = Sh 7 340')
    return None
def flow_boxes(title, items, final):
    n = len(items); bw = min(190, (1100 - 40 * (n - 1)) // n); X0 = 640 - (n * bw + 40 * (n - 1)) / 2; st = []
    ops = []
    for i, (a, b) in enumerate(items):
        x = X0 + i * (bw + 40); c = COL[i % 4]
        st.append(('Step %d. %s: %s.' % (i + 1, a, b), [BX(x, 220, bw, 100, c), W(a, x + bw / 2, 255, s=26, c=Y, k='center'), W(b, x + bw / 2, 300, s=30, c=c, k='center')] + ([AR((x - 38, 270), (x - 4, 270), WH)] if i else [])))
    st.append(('So %s.' % final, [W(final, 640, 430, s=34, c=GR, k='center')]))
    return autofit(seq(title, st))
def read_inequalities(t, k, q, ans):
    import figboard5 as f5
    m = re.search(r'([a-z]) ([≤≥<>]) (\d+)', ans.replace('Sh', ''))
    if not m: return None
    txt = '%s %s %s' % m.groups()
    if t in (1, 2, 5):
        try: return f5.ineq_board(txt)
        except Exception: return None
    return None

# ====================================================================== geometry
def read_tri(t, k, q, ans):
    import figboard7b as G
    if t == 1:
        m = re.search(r'right angle (?:is )?at ([A-Z])', q)
        if m:
            letters = re.findall(r'[Tt]riangle ([A-Z]{3})', q)
            tri = letters[0] if letters else 'ABC'
            return names_board(tri, m.group(1))
        m = re.search(r'sides (\d+) cm, (\d+) cm and (\d+) cm', q)
        if m: return G.pyth_board(3, 4, 5, check=True)
    return None
def names_board(tri, right):
    pts = {'a': (300, 400)}
    others = [c for c in tri if c != right]
    V = {right: (360, 400), others[0]: (360, 190), others[1]: (860, 400)}
    hyp = '%s%s' % (others[0], others[1])
    P = V
    leg1 = '%s%s' % (right, others[0]); leg2 = '%s%s' % (right, others[1])
    return autofit(seq('Sides of a right-angled triangle', [('Step 1. Draw triangle %s with the right angle at %s. Mark the right angle with a small square.' % (tri, right), [PG([P[right], P[others[0]], P[others[1]]], WH), RIGHT(P[right][0], P[right][1], 26, OR, 1, -1)] + [lab(c, P[c], -30 if P[c][0] < 500 else 30, 10 if P[c][1] > 300 else -10, Y, 34) for c in tri]),
                                                          ('Step 2. The side opposite the right angle, the longest side, is the hypotenuse: %s.' % hyp, [LN(P[others[0]], P[others[1]], PK, width=6), W('hypotenuse %s' % hyp, 660, 270, s=30, c=PK, k='center')]),
                                                          ('Step 3. The other two sides, %s and %s, meet at the right angle. They are the shorter sides.' % (leg1, leg2), [LN(P[right], P[others[0]], BL, width=5), LN(P[right], P[others[1]], GR, width=5), W(leg1, 310, 300, s=28, c=BL, k='center'), W(leg2, 610, 440, s=28, c=GR, k='center')])]))
def read_geom(t, k, q, ans, mid):
    return None
def read_stats(t, k, q, steps, ans):
    if t == 1:
        m = re.search(r'are: ([\d, ]+)\.', q)
        if m:
            ns = [int(x) for x in m.group(1).split(',')]; vals = sorted(set(ns)); return tally_board(ns, vals)
        m = re.search(r'asked how they come to school: (.*?)\.', q)
        if m:
            items = [x.strip() for x in m.group(1).split(',')]; vals = list(dict.fromkeys(items)); return tally_board(items, vals)
    return None
def tally_mark(x, y, k, col):
    ops = []; g = k // 5; r = k % 5
    for j in range(g):
        for i in range(4): ops.append(LN((x + j * 56 + i * 10, y - 22), (x + j * 56 + i * 10, y + 8), col, width=3))
        ops.append(LN((x + j * 56 - 4, y + 4), (x + j * 56 + 40, y - 18), col, width=3))
    for i in range(r): ops.append(LN((x + g * 56 + i * 10, y - 22), (x + g * 56 + i * 10, y + 8), col, width=3))
    return ops
def tally_board(data, vals):
    n = len(vals); y0 = 200; dy = min(56, 280 // max(n, 1)); xs = [260, 520, 780]
    cnt = {v: data.count(v) for v in vals}
    st = [('Step 1. Make a table with three columns: the value, a tally, and the frequency (how many).', [W('value', xs[0], 150, s=30, c=Y, k='center'), W('tally', xs[1], 150, s=30, c=Y, k='center'), W('frequency', xs[2] + 20, 150, s=30, c=Y, k='center'), seg((160, 168), (950, 168))] + [W(str(v), xs[0], y0 + dy * i, s=30, c=BL, k='center') for i, v in enumerate(vals)]),
          ('Step 2. Go through the data one item at a time and make a tally stroke in the matching row. Every fifth stroke is drawn across the four before it.', [o for i, v in enumerate(vals) for o in tally_mark(xs[1] - 70, y0 + dy * i - 6, cnt[v], OR)]),
          ('Step 3. Count the strokes in each row and write the frequency. The frequencies add up to %d, the number of items.' % len(data), [W(str(cnt[v]), xs[2] + 20, y0 + dy * i, s=30, c=GR, k='center') for i, v in enumerate(vals)] + [seg((660, y0 + dy * n - 30), (950, y0 + dy * n - 30)), W('total %d' % len(data), xs[2] + 20, y0 + dy * n + 14, s=30, c=PK, k='center')])]
    return autofit(seq('A tally and frequency table', st))

def steps_flow(q, steps, ans):
    """last resort: the working of the example as a chain of boxes joined by arrows, so that the example still has a step picture"""
    lines = []
    for st in steps:
        l = st if isinstance(st, str) else st[0]
        l = re.sub(r'\s+', ' ', l).strip()
        if l: lines.append(l)
    lines = lines[:5]
    if len(lines) < 2: return None
    n = len(lines); bh = min(60, 300 // n); gap = min(30, (330 - n * bh) // max(1, n - 1)) if n > 1 else 0
    y0 = 150; st_ = []
    for i, l in enumerate(lines):
        txt = l if len(l) <= 46 else l[:44].rsplit(' ', 1)[0] + ' …'
        y = y0 + i * (bh + gap)
        st_.append(('Step %d. %s' % (i + 1, l[:200]), [BX(260, y, 760, bh, COL[i % 4]), W(txt, 640, y + bh * 0.68, s=30 if len(txt) < 40 else 26, c=COL[i % 4], k='center')] + ([AR((640, y - gap), (640, y), WH, width=3)] if i and gap > 8 else [])))
    st_.append(('So the answer is %s.' % ans[:150], [W('answer: ' + (ans if len(ans) < 40 else ans[:38] + '…'), 640, y0 + n * (bh + gap) + 30, s=34, c=GR, k='center')]))
    return autofit(seq('The working step by step', st_))

def read_all(grade, mid, t, q, steps, ans):
    """the entry point used by figboard7.py"""
    if grade != 7: return None
    bd = _read_all(grade, mid, t, q, steps, ans) or steps_flow(q, steps, ans)
    if bd:
        for b in bd['beats']:
            b['say'] = re.sub(r'(\d+) \f\{(\d+)\|(\d+)\}', r' and /', b['say']); b['say'] = re.sub(r'\f\{(\d+)\|(\d+)\}', r'/', b['say'])
    return bd
def _read_all(grade, mid, t, q, steps, ans):
    qq = q
    key = (mid, t)
    try:
        if mid == '1-1':
            if t == 3: return read_round7(qq, ans)
            if t == 4: return read_classify(qq, ans)
            if t == 5:
                if 'sequence' in qq:
                    m = re.search(r'sequence ([\d, ]+)', qq)
                    if m:
                        ts = [int(x) for x in re.findall(r'\d+', m.group(1))]; d = ts[1] - ts[0]
                        return seq_board(ts, [ts[-1] + d, ts[-1] + 2 * d])
                if 'cartons' in qq: return read_cartons(qq, ans)
                return read_calc(qq, ans)
        if mid == '1-2':
            if t == 1:
                return read_divis(qq, ans) or read_missing_digit(qq, ans)
            if t in (3, 4): return read_gcd(qq, ans)
        if mid == '1-3':
            m = None
            ks = re.search(r'\bk\b', '')
            return read_fractions(t, 0, qq, ans)
        if mid == '1-4': return read_decimals(t, 0, qq, ans)
        if mid == '1-5': return read_sqrt(t, 0, qq, ans)
        if mid == '2-1': return read_algebra(t, 0, qq, ans)
        if mid == '2-2': return read_equations(t, 0, qq, steps, ans)
        if mid == '2-3': return read_inequalities(t, 0, qq, ans)
        if mid == '3-1': return read_tri(t, 0, qq, ans)
        if mid == '3-2': return read_lengths(t, 0, qq, steps, ans)
        if mid == '3-3': return read_area(t, 0, qq, steps, ans)
        if mid == '3-4': return read_volume(t, 0, qq, steps, ans)
        if mid == '3-5': return read_time(t, 0, qq, steps, ans)
        if mid == '3-6': return read_temp(t, 0, qq, steps, ans)
        if mid == '3-7': return read_money(t, 0, qq, steps, ans)
        if mid == '5-1': return read_stats(t, 0, qq, steps, ans)
    except Exception as e:
        if os.environ.get('FB7C_DEBUG'): import traceback; traceback.print_exc()
        return None
    return None

READERS = [read_all]
