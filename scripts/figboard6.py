"""Step-by-step drawn worked examples, part 6 (see figboard.py): order of operations, reciprocals and 'how many fit', fraction <-> decimal work,
rounding on a number line, standard form, squares with side and area, rates, ratios, proportion and percentage change, more money boards,
rounding errors and grouped data.  Every reader checks its own answer against the worked answer and returns None when they disagree."""
import re, math, sys, os
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
from figboard3 import norm, _n, frac, F_, amount_bar
M_ = '\u2212'
SUPD = {'0': '\u2070', '1': '\u00b9', '2': '\u00b2', '3': '\u00b3', '4': '\u2074', '5': '\u2075', '6': '\u2076', '7': '\u2077', '8': '\u2078', '9': '\u2079', '-': '\u207b'}
def sup(n): return ''.join(SUPD[c] for c in str(n))
def fx(q):
    """question text with \\f{a|b} written a/b"""
    return re.sub(r'\\f\{(\d+)\|(\d+)\}', r'\1/\2', q or '')
def nums_in(t):
    """every number in a text as floats: integers, decimals, a/b and mixed w a/b"""
    t = fx(t).replace(M_, '-').replace('\u00a0', ' '); t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t); out = set()
    for m in re.finditer(r'(-?\d+)\s+(\d+)/(\d+)', t): out.add(int(m.group(1)) + (1 if int(m.group(1)) >= 0 else -1) * int(m.group(2)) / float(m.group(3)))
    for m in re.finditer(r'(-?\d+)/(\d+)', t): out.add(int(m.group(1)) / float(m.group(2)))
    for m in re.finditer(r'-?\d+(?:\.\d+)?', t): out.add(float(m.group(0)))
    return out
def has(ans, v, tol=0.0051):
    v = float(v)
    return any(abs(x - v) <= max(tol, abs(v) * 1e-6) for x in nums_in(ans))
def say(s, n=240):
    if len(s) <= n: return s
    s = s[:n - 1].rsplit(' ', 1)[0]
    return s.rstrip(',;:') + '.'
def fm(v, dec=False):
    """a number as board text: stacked fraction or decimal"""
    if dec or isinstance(v, float): return _n(float(v)).replace('-', M_)
    v = Fraction(v)
    if v.denominator == 1: return str(v.numerator).replace('-', M_)
    return ('%s' % F_(abs(v.numerator), v.denominator)) if v > 0 else M_ + F_(abs(v.numerator), v.denominator)

# ------------------------------------------------------------------ order of operations
def tokenize(e, dec):
    e = e.replace(M_, '-').replace('\u00d7', '*').replace('\u00f7', ':').replace('x', '*')
    tk = []
    for m in re.finditer(r'\d+(?:\.\d+)?/\d+|\d+(?:\.\d+)?|[()+\-*:]', e):
        s = m.group(0)
        if s[0].isdigit():
            if '/' in s: a, b = s.split('/'); tk.append(Fraction(int(a), int(b)))
            else: tk.append(Fraction(s))
        else: tk.append(s)
    out = []
    for i, x in enumerate(tk):          # unary minus
        if x == '-' and (i == 0 or tk[i - 1] in ('(', '+', '-', '*', ':')) and i + 1 < len(tk) and isinstance(tk[i + 1], Fraction):
            tk[i + 1] = -tk[i + 1]; continue
        out.append(x)
    return out
def show(tk, dec):
    s = []
    for x in tk:
        if isinstance(x, Fraction): s.append(('(%s)' % fm(x, dec)) if False else fm(x, dec))
        else: s.append({'*': '\u00d7', ':': '\u00f7', '-': M_}.get(x, x))
    return ' '.join(s).replace('( ', '(').replace(' )', ')')
def ap(a, op, b):
    return {'+': a + b, '-': a - b, '*': a * b, ':': a / b if b else None}[op]
def eval_steps(tk):
    """one operation per step: [(new tokens, reason, worked piece)]"""
    steps = []; cur = list(tk)
    for _ in range(12):
        if len(cur) == 1: break
        # innermost bracket
        lo = None
        for i, x in enumerate(cur):
            if x == '(': lo = i
            if x == ')' and lo is not None:
                inner = cur[lo + 1:i]
                if len(inner) == 1: cur = cur[:lo] + inner + cur[i + 1:]; break
                j = pick(inner)
                if j is None: return None
                r = ap(inner[j - 1], inner[j], inner[j + 1])
                if r is None: return None
                piece = '%s %s %s = %s' % (fm(inner[j - 1]), inner[j], fm(inner[j + 1]), fm(r)); piece = piece.replace('*', '\u00d7').replace(':', '\u00f7').replace('-', M_) if False else piece
                inner = inner[:j - 1] + [r] + inner[j + 2:]
                cur = cur[:lo + 1] + inner + cur[i:]
                steps.append((list(cur), 'brackets first', (tk, j))); break
        else:
            j = pick(cur)
            if j is None: return None
            r = ap(cur[j - 1], cur[j], cur[j + 1])
            if r is None: return None
            why = 'multiplication and division before addition and subtraction' if cur[j] in '*:' and any(x in ('+', '-') for x in cur if isinstance(x, str)) else ('work from left to right' if cur[j] in '*:' else ('work from left to right' if any(x in ('+', '-') for x in cur[:j] if isinstance(x, str)) else 'add and subtract from left to right'))
            cur = cur[:j - 1] + [r] + cur[j + 2:]
            steps.append((list(cur), why, None))
            continue
        steps.append((list(cur), 'remove the bracket', None))
    return steps
def pick(L):
    for i, x in enumerate(L):
        if x in ('*', ':'): return i
    for i, x in enumerate(L):
        if x in ('+', '-'): return i
    return None
def expr_in(q):
    t = fx(q).replace(M_, '-')
    t = re.sub(r'(\d)\s*[xX]\s*(?=[\d(])', r'\1*', t)
    best = None
    for m in re.finditer(r'[-(\d][\d\s.()+\-\u00d7\u00f7*:/]*[\d)]', t):
        s = m.group(0)
        if len(re.findall(r'[+\-*:\u00d7\u00f7]', s[1:])) >= 2 or (re.search(r'[+\-*:\u00d7\u00f7]', s[1:]) and '(' in s):
            if best is None or len(s) > len(best): best = s
    return best
def read_order(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '1-1'), (8, '1-2'), (8, '1-3')): return None
    if re.search(r'number line|table|calculator', q): return None
    e = expr_in(q)
    if not e: return None
    dec = '.' in e
    tk = tokenize(e, dec)
    if sum(1 for x in tk if isinstance(x, str) and x not in '()') < 2 or sum(1 for x in tk if isinstance(x, str) and x not in '()') > 5: return None
    if dec and any(isinstance(x, Fraction) and x.denominator not in (1, 2, 4, 5, 8, 10, 20, 25, 50, 100, 125, 200, 250, 500, 1000) for x in tk): return None
    sts = eval_steps(tk)
    if not sts or len(sts) > 6: return None
    final = sts[-1][0][0]
    if not has(ans, float(final)) and not has(' '.join(s if isinstance(s, str) else s[0] for s in steps), float(final)): return None
    ysp = 52; y0 = 165
    first = [W(show(tk, dec), 640, y0, s=36, c=WH, k='center')]
    st = [('Step 1. Write the expression. The order is brackets first, then of, division and multiplication, and last addition and subtraction.', first)]
    for i, (cur, why, _) in enumerate(sts):
        y = y0 + (i + 1) * ysp
        st.append(('Step %d. %s%s: rewrite the expression with that part worked out.' % (i + 2, why[0].upper(), why[1:]), [W('=  ' + show(cur, dec), 640, y, s=36, c=GR if i == len(sts) - 1 else WH, k='center')]))
    st.append(('The answer is %s.' % fm(final, dec).replace('\\f{', '').replace('|', '/').replace('}', ''), [W('answer = ' + fm(final, dec), 640, y0 + (len(sts) + 1) * ysp + 14, s=38, c=PK, k='center')]))
    return autofit(seq('Order of operations', [(say(a), o) for a, o in st]))

# ------------------------------------------------------------------ fractions: reciprocal, how many fit
def parse_q(s):
    """a quantity in the text: mixed, fraction or whole number -> Fraction"""
    m = re.fullmatch(r'\s*(\d+)\s+(\d+)/(\d+)\s*', s)
    if m: return int(m.group(1)) + Fraction(int(m.group(2)), int(m.group(3)))
    m = re.fullmatch(r'\s*(\d+)/(\d+)\s*', s)
    if m: return Fraction(int(m.group(1)), int(m.group(2)))
    m = re.fullmatch(r'\s*(\d+)\s*', s)
    return Fraction(int(m.group(1))) if m else None
QTY = r'(\d+\s+\d+/\d+|\d+/\d+|\d+)'
def txt(v):
    v = Fraction(v)
    if v.denominator == 1: return str(v.numerator)
    if v > 1: return '%d %d/%d' % (v.numerator // v.denominator, v.numerator % v.denominator, v.denominator)
    return '%d/%d' % (v.numerator, v.denominator)
def ftxt(v):
    v = Fraction(v)
    if v.denominator == 1: return str(v.numerator)
    if v > 1: return '%d %s' % (v.numerator // v.denominator, F_(v.numerator % v.denominator, v.denominator))
    return F_(v.numerator, v.denominator)
def reciprocal_board(x):
    imp = Fraction(x); w = int(imp)
    st = []
    if imp.denominator == 1: st.append(('Step 1. A whole number is a fraction over 1: %d = %d/1.' % (imp, imp), [W('%d  =  %s' % (imp, F_(imp.numerator, 1)), 640, 220, s=56, c=WH, k='center')]))
    elif imp > 1 and w >= 1: st.append(('Step 1. Write the mixed number as an improper fraction: %s = %d/%d.' % (txt(imp), imp.numerator, imp.denominator), [W('%s  =  %s' % (ftxt(imp), F_(imp.numerator, imp.denominator)), 640, 220, s=56, c=WH, k='center')]))
    else: st.append(('Step 1. Write the fraction %d/%d.' % (imp.numerator, imp.denominator), [W(F_(imp.numerator, imp.denominator), 640, 220, s=64, c=WH, k='center')]))
    a, b = imp.numerator, imp.denominator
    st.append(('Step 2. Turn it upside down: the numerator %d goes to the bottom and the denominator %d goes to the top. This is the reciprocal.' % (a, b), [AR((760, 240), (900, 240), OR, width=5), W('flip', 830, 205, s=30, c=OR, k='center'), W(F_(b, a) if a != 1 else str(b), 1010, 240, s=64, c=GR, k='center')]))
    st.append(('Step 3. Check: a number times its reciprocal is 1. %d/%d × %d/%d = %d/%d = 1.' % (a, b, b, a, a * b, a * b), [W('%s \u00d7 %s = 1' % (F_(a, b), F_(b, a) if a != 1 else str(b)), 640, 360, s=48, c=PK, k='center')]))
    return autofit(seq('The reciprocal of a fraction', st))
def how_many_board(total, piece, tword='whole', pword='piece'):
    n = total / piece
    if n.denominator != 1 or n > 24 or n < 1: return None
    n = int(n); X0, W0, Y0 = 130, 1020, 230; k = W0 / float(total)
    st = [('Step 1. Draw a bar for the whole amount, %s. Mark each whole unit.' % txt(total), [BX(X0, Y0, W0, 70, WH), [LN((X0 + i * k, Y0), (X0 + i * k, Y0 + 70), WH, width=3) for i in range(1, int(math.ceil(total)))], W('total = %s' % ftxt(total), X0 + W0 / 2, Y0 - 24, s=36, c=Y, k='center')]),
          ('Step 2. Cut the bar into pieces of size %s. Mark them one after another.' % txt(piece), [[LN((X0 + i * float(piece) * k, Y0 - 12), (X0 + i * float(piece) * k, Y0 + 82), OR, width=3) for i in range(1, n)], [W(str(i + 1), X0 + (i + .5) * float(piece) * k, Y0 + 46, s=28 if n > 12 else 34, c=OR, k='center') for i in range(n)]]),
          ('Step 3. Count the pieces: %d. So %s \u00f7 %s = %s \u00d7 %s = %d.' % (n, txt(total), txt(piece), txt(total), txt(Fraction(1) / piece), n), [W('%s \u00f7 %s = %d' % (ftxt(total), ftxt(piece), n), 640, 400, s=44, c=PK, k='center')])]
    return autofit(seq('How many pieces fit', st))
def read_recip(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-2'): return None
    tt = fx(q)
    if re.search(r'reciprocal', tt, re.I):
        m = re.search(r'reciprocal of ' + QTY, tt)
        if not m: return None
        x = parse_q(m.group(1))
        if x is None or x == 0 or x.numerator > 40 or x.denominator > 40: return None
        return reciprocal_board(x)
    m = re.search(r'[Ww]ork out ' + QTY + r' \u00f7 ' + QTY + r'\s*\.?$', tt.strip())
    if m:
        a, b = parse_q(m.group(1)), parse_q(m.group(2))
        if a is None or b is None or b == 0: return None
        r = a / b
        if not has(ans, float(r)) or r.denominator != 1: return None
        bd = how_many_board(a, b)
        if bd: return bd
    if re.search(r'how many|how long|how many minutes', tt, re.I):
        qs = [parse_q(x) for x in re.findall(QTY + r'(?=[ -]*(?:litre|kg|m\b|metre|bag|hectare|l\b|of|bucket|cup))', tt)]
        qs = [x for x in qs if x]
        cand = re.findall(QTY, tt)
        qs = [parse_q(c) for c in cand if parse_q(c)]
        if len(qs) >= 2:
            a, b = qs[0], qs[1]
            for tot, pc in ((a, b), (b, a)):
                if pc and tot / pc >= 2 and (tot / pc).denominator == 1 and has(ans, float(tot / pc)): return how_many_board(tot, pc)
        if len(qs) == 1 and re.search(r'reciprocal|whole bucket|1 litre', tt):
            return reciprocal_board(qs[0])
    return None

# ------------------------------------------------------------------ decimals and fractions
def long_div(a, b, whole=0):
    """digits of a/b: (digits, remainders, start index of the repeat or None)"""
    r = a % b; digs = []; rems = [r]; seen = {r: 0}; rep = None
    if r == 0: return digs, rems, None
    for i in range(7):
        r *= 10; digs.append(r // b); r = r % b
        if r == 0: rems.append(0); return digs, rems, None
        if r in seen: rems.append(r); rep = seen[r]; return digs, rems, rep
        seen[r] = i + 1; rems.append(r)
    return digs, rems, None
def fracdec_board(a, b, whole=0, kind=None):
    """kind None: show the long division of a by b"""
    digs, rems, rep = long_div(a, b)
    if not digs and a % b == 0: return None
    X0 = 330; sp = 52; y0 = 170; ysp = 52
    left = '%d%s' % (whole, '.') if whole else '0.'
    st = [('Step 1. To change %d/%d to a decimal divide %d by %d. Write %d as %d.000… so that you can keep dividing.' % (a, b, a, b, a, a), [W('%d \u00f7 %d' % (a, b), 190, y0 - 6, s=40, c=Y, k='center'), W('quotient:', 190, y0 + 52, s=28, c=GY, k='center'), W(left, X0, y0 + 52, s=40, c=WH, k='center')])]
    q = ''
    for i, d in enumerate(digs):
        r_prev = rems[i]; cur = r_prev * 10
        q += str(d)
        text = '%d \u00f7 %d = %d remainder %d' % (cur, b, d, rems[i + 1])
        st.append(('Step %d. Bring down a zero: %d \u00f7 %d = %d remainder %d. Write %d in the answer.' % (i + 2, cur, b, d, rems[i + 1], d), [W(str(d), X0 + 36 + i * sp, y0 + 52, s=40, c=GR, k='center'), W(text, 760, y0 + 105 + i * 44, s=30, c=GY, k='center')]))
        if len(st) >= 7: break
    if rep is not None:
        i0 = rep
        ops = [W('\u02d9', X0 + 36 + i0 * sp, y0 + 22, s=40, c=PK, k='center'), W('\u02d9', X0 + 36 + (len(digs) - 1) * sp, y0 + 22, s=40, c=PK, k='center')]
        st.append(('The remainder %d came back, so the digits repeat for ever. Put a dot above the first and last digit of the repeating group.' % rems[-1], ops))
    else:
        st.append(('The remainder is 0, so the division stops: the decimal terminates.', [W('= %s%s' % (left, q), 760, 462, s=40, c=PK, k='center')]))
    return autofit(seq('Fraction to decimal by division', st))
def read_fracdec(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-3') or t not in (1, 2): return None
    tt = fx(q)
    fr = re.findall(r'(?:(\d+)\s+)?(\d+)/(\d+)', tt)
    if len(set(fr)) != 1: return None
    w, a, b = fr[0]; w = int(w or 0); a = int(a); b = int(b)
    if b == 0 or a >= b * 5: return None
    if re.search(r'denominator 100|denominator.*(?:10|100)', tt) and 100 % b == 0 and not w:
        k = 100 // b; v = a * k
        st = [('Step 1. To make the denominator 100, find what to multiply %d by: 100 \u00f7 %d = %d.' % (b, b, k), [W(F_(a, b), 420, 250, s=60, c=WH, k='center'), W('\u00d7 %d' % k, 640, 200, s=34, c=OR, k='center'), AR((500, 250), (780, 250), OR, width=5)]),
              ('Step 2. Multiply the top and the bottom by %d: %d \u00d7 %d = %d and %d \u00d7 %d = 100.' % (k, a, k, v, b, k), [W(F_(v, 100), 860, 250, s=60, c=GR, k='center')]),
              ('Step 3. %d hundredths is the decimal 0.%02d.' % (v, v), [W('= 0.%02d' % v, 640, 400, s=50, c=PK, k='center')])]
        return autofit(seq('Equivalent fraction with denominator 100', st))
    if not has(ans, float(Fraction(a, b)) + w, 0.0051) and not re.search(r'recur|repeat|[0-9]\.[0-9]*\u02d9|\u0307', ans or '') : return None
    dv, rm, rep = long_div(a, b)
    if not dv: return None
    return fracdec_board(a, b, w)
def rec_parts(s):
    """digits after the point -> (pre, repeat) or None"""
    for p in (1, 2, 3):
        for k in (3, 2):
            if len(s) >= p * k and s[-p:] * k == s[-p * k:] and (p == 1 or s[-p:] != s[-p] * p):
                pre = s[:len(s) - p * k]
                while pre.endswith(s[-p:]): pre = pre[:-p]
                return pre, s[-p:]
    return None
def read_recur_frac(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-3') or t != 3: return None
    m = re.search(r'0\.(\d+)(?:\.\.\.|\u2026)', q.replace(' ', ''))
    if not m: return None
    r = rec_parts(m.group(1))
    if not r: return None
    pre, rp = r; n0 = len(pre); p = len(rp)
    val = Fraction(int(pre + rp) - (int(pre) if pre else 0), (10 ** p - 1) * 10 ** n0)
    if not (has(ans, float(val)) or ('%d/%d' % (val.numerator, val.denominator)) in fx(ans)): return None
    dec = lambda sh: ('%s.%s%s' % ((pre + rp)[:sh] if sh <= n0 + p else (pre + rp), '', ''))
    def shifted(k):
        digits = pre + rp * 6; ip = digits[:k] or '0'; return '%s.%s\u2026' % (ip, digits[k:k + 5])
    A, B = 10 ** n0, 10 ** (n0 + p)
    numA, numB = int(pre + rp) if True else 0, 0
    # r * B - r * A: integer = int(pre+rp) - int(pre or 0)
    diff = int(pre + rp) - (int(pre) if pre else 0); coef = B - A
    y0 = 180; ys = 56
    st = [('Step 1. Call the number r: write the recurring decimal with the repeating digits shown.', [W('r = 0.%s\u2026' % (pre + rp * 4)[:6], 640, y0, s=42, c=WH, k='center')])]
    ops = []; row = 1
    if n0:
        st.append(('Step 2. Multiply by %d so that the repeating digits start straight after the point.' % A, [W('%d r = %s' % (A, shifted(n0)), 640, y0 + ys, s=42, c=WH, k='center')])); row += 1
    else: st[0][1].append(W('', 0, 0)) if False else None
    nm = '%d r' % A if n0 else 'r'
    st.append(('Step %d. Multiply by %d so that one whole repeat moves before the point. The tails after the point are now the same.' % (len(st) + 1, B), [W('%d r = %s' % (B, shifted(n0 + p)), 640, y0 + ys * row, s=42, c=WH, k='center')])); row += 1
    st.append(('Step %d. Subtract the smaller line from the bigger line. The recurring tails cancel: %d r %s = %d.' % (len(st) + 1, coef, '' if True else '', diff), [LN((340, y0 + ys * row - 38), (940, y0 + ys * row - 38), OR, width=3), W('%d r = %d' % (coef, diff), 640, y0 + ys * row + 6, s=42, c=OR, k='center')])); row += 1
    st.append(('Step %d. Divide both sides by %d and simplify: r = %d/%d = %s.' % (len(st) + 1, coef, diff, coef, frac(val.numerator, val.denominator)), [W('r = %s' % (F_(diff, coef) if Fraction(diff, coef).denominator == coef else '%s = %s' % (F_(diff, coef), F_(val.numerator, val.denominator))), 640, y0 + ys * row + 12, s=46, c=PK, k='center')]))
    return autofit(seq('Recurring decimal to fraction', [(say(a), o) for a, o in st]))

UNITS = {'whole': 1, 'tenth': Decimal('0.1'), 'hundredth': Decimal('0.01'), 'thousandth': Decimal('0.001'), 'ten': 10, 'hundred': 100, 'thousand': 1000, 'million': 1000000, 'kilometre': 1000, 'kilometer': 1000, 'unit': 1}
def rnd_unit(x, how, n):
    if how == 'dp': return Decimal(1).scaleb(-n), 'decimal places'
    if how == 'sf':
        e = x.copy_abs().adjusted() - n + 1; return Decimal(1).scaleb(e), 'significant figures'
    return Decimal(UNITS[n]), 'nearest ' + n
def fmt_dec(v, u):
    e = -(u.as_tuple().exponent) if u < 1 else 0
    return ('{:.%df}' % max(e, 0)).format(v).replace('-', M_)
def rounding_board(xs, how, n):
    x = Decimal(xs.replace(' ', '').replace(',', ''))
    u, label = rnd_unit(x, how, n)
    lo = (x / u).to_integral_value(rounding='ROUND_FLOOR') * u; hi = lo + u; mid_ = lo + u / 2
    res = x.quantize(u, rounding=ROUND_HALF_UP) if u >= 1 else x.quantize(u, rounding=ROUND_HALF_UP)
    if u >= 1: res = (x / u).quantize(Decimal(1), rounding=ROUND_HALF_UP) * u
    f = lambda v: fmt_dec(v, u)
    fmid = (lambda v: fmt_dec(v, u / 10)) if u < 1 else (lambda v: _n(float(v)))
    X0, X1, Y0 = 220, 1060, 300; P = lambda v: X0 + (X1 - X0) * float((v - lo) / (hi - lo))
    near = hi if res == hi else lo
    why = 'the digit after the cut-off is %s' % ('5 or more, so round UP' if res == hi else 'less than 5, so round DOWN')
    st = [('Step 1. We round %s to %s%s. Find the two neighbours with that accuracy: %s and %s.' % (xs.strip(), ('%s ' % n) if how != 'near' else '', label, f(lo), f(hi)), [seg((X0, Y0), (X1, Y0)), LN((X0, Y0 - 14), (X0, Y0 + 14), WH, width=4), LN((X1, Y0 - 14), (X1, Y0 + 14), WH, width=4), W(f(lo), X0, Y0 + 52, s=34, c=Y, k='center'), W(f(hi), X1, Y0 + 52, s=34, c=Y, k='center')]),
          ('Step 2. Mark the halfway point %s. Anything at or above it is nearer to %s.' % (fmid(mid_), f(hi)), [LN((P(mid_), Y0 - 22), (P(mid_), Y0 + 22), OR, width=4), W(fmid(mid_), P(mid_), Y0 + 52, s=30, c=OR, k='center'), W('halfway', P(mid_), Y0 - 44, s=26, c=OR, k='center')]),
          ('Step 3. Mark %s on the line.' % xs.strip(), [dot((P(x), Y0), PK, 11), W(xs.strip(), P(x), Y0 - 96, s=34, c=PK, k='center')]),
          ('Step 4. %s. So %s rounds to %s.' % (why[0].upper() + why[1:], xs.strip(), f(res)), [AR((P(x), Y0 + 110), (P(near), Y0 + 110), GR, width=5), W('round %s' % ('up' if res == hi else 'down'), (P(x) + P(near)) / 2, Y0 + 90, s=28, c=GR, k='center'), W('= %s' % f(res), 640, 460, s=46, c=GR, k='center')])]
    return autofit(seq('Rounding on a number line', [(say(a), o) for a, o in st])), f(res)
def read_round(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '1-3'), (9, '3-6')): return None
    tt = norm(q).replace('\u2212', '-')
    m = re.search(r'[Rr]ound\s+(-?\d[\d ]*(?:\.\d+)?)\s+to\s+(?:the\s+)?(?:(\d+)\s+(decimal place|decimal places|significant figure|significant figures|d\.p\.|s\.f\.)|nearest\s+(\w+))', tt)
    if not m: return None
    xs = m.group(1).strip()
    if m.group(2):
        n = int(m.group(2)); how = 'dp' if m.group(3).startswith(('decimal', 'd.p')) else 'sf'
    else:
        n = m.group(4).lower()
        if n not in UNITS: return None
        how = 'near'
    try: bd, resf = rounding_board(xs, how, n)
    except Exception: return None
    if resf.replace(M_, '-').replace(',', '') not in re.sub(r'(?<=\d) (?=\d)', '', (ans or '').replace(M_, '-')) and not has(ans, float(resf.replace(M_, '-'))): return None
    return bd
def read_stdform(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-3') or t != 6: return None
    tt = norm(q)
    m = re.search(r'(?:[Ww]rite|[Ee]xpress)\s+(\d[\d ]*(?:\.\d+)?)\s+in standard form', tt) or re.search(r'about\s+(\d[\d ]*)\s+people', tt) or re.search(r'is\s+(0\.\d+)\s+m thick', tt)
    if not m: return None
    s = m.group(1).replace(' ', ''); x = Decimal(s)
    if x == 0: return None
    e = x.adjusted(); A = x.scaleb(-e).normalize()
    if '10^' not in (ans or '').replace('\u00d7 10', '10^') and '\u00d7' not in (ans or ''): return None
    digs = s.replace('.', ''); ip = s.split('.')[0]; pos_old = len(ip) if '.' in s else len(s)
    lead = len(digs) - len(digs.lstrip('0')); digs2 = digs.lstrip('0') if x < 1 else digs
    if x < 1:
        digs = digs; pos_new = lead + 1; pos_old = 1
    else: pos_new = 1
    n = len(digs); sp = 70; X0 = 640 - n * sp / 2.0; Y0 = 260
    gx = lambda p: X0 + p * sp          # x of the gap after p digits
    row = [W(d, X0 + i * sp + sp / 2, Y0, s=64, c=WH, k='center') for i, d in enumerate(digs)]
    if x < 1: pointold = gx(1)
    else: pointold = gx(len(ip) if '.' in s else n)
    pt_new = gx(pos_new)
    left = pt_new < pointold
    st = [('Step 1. Write the number %s with its decimal point. A whole number has the point just after its last digit.' % s, [row, W('.', pointold, Y0, s=64, c=OR, k='center')]),
          ('Step 2. Standard form is A \u00d7 10 to a power, where A is between 1 and 10. Put the point after the first non-zero digit: that is %s.' % _n(float(A)), [dot((pt_new, Y0 - 24), PK, 9), AR((pointold, Y0 - 56), (pt_new, Y0 - 56), PK, ctrl=((pointold + pt_new) / 2, Y0 - 140), width=5)]),
          ('Step 3. The point moved %d places to the %s, so the power of 10 is %s%d. So %s = %s \u00d7 10%s.' % (abs(e), 'left' if e > 0 else 'right', '' if e >= 0 else M_, abs(e), s, _n(float(A)), sup(e).replace('-', M_) if e < 0 else (sup(e) if e != 1 else '\u00b9')), [W('%s \u00d7 10%s' % (_n(float(A)), sup(e)), 640, 420, s=52, c=GR, k='center')])]
    return autofit(seq('Standard form', [(say(a), o) for a, o in st]))


# ------------------------------------------------------------------ integers on a number line: moves, gaps, order
def nice_step(span, maxticks=14):
    for s_ in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000):
        if span / float(s_) <= maxticks: return s_
    return 10000
def axis_ops(lo, hi, step, X0=140, w=1000, y=330, big=True):
    P = lambda v: X0 + w * (v - lo) / float(hi - lo)
    vals = list(range(int(lo), int(hi) + 1, int(step)))
    ops = [seg((X0, y), (X0 + w, y)), [LN((P(v), y - 10), (P(v), y + 10), WH, width=3) for v in vals], [W(str(v).replace('-', M_), P(v), y + 42, s=24, c=GY if v else Y, k='center') for v in vals]]
    return P, ops
def moves_board(start, moves, unit=''):
    pts = [start]
    for m in moves: pts.append(pts[-1] + m)
    lo, hi = min(pts + [0]), max(pts + [0]); step = nice_step(hi - lo + 2)
    lo = int(math.floor(lo / float(step))) * step - step; hi = int(math.ceil(hi / float(step))) * step + step
    P, base = axis_ops(lo, hi, step)
    f = lambda v: ('%d' % v).replace('-', M_)
    st = [('Step 1. Draw a number line with equal spaces, numbered in steps of %d. Positive numbers are to the right of 0, negative numbers to the left.' % step, base),
          ('Step 2. The start is %s%s: put a dot there.' % (f(start), (' ' + unit) if unit else ''), [dot((P(start), 330), PK, 10), lab(f(start), (P(start), 330), 0, -64, PK, 32)])]
    cols = [GR, OR, BL, PK]
    for i, m in enumerate(moves):
        a, b = pts[i], pts[i + 1]
        st.append(('Step %d. %s %d to the %s (%s): draw an arrow from %s to %s.' % (i + 3, 'Move', abs(m), 'right' if m > 0 else 'left', ('add %d' % m) if m > 0 else ('subtract %d' % -m), f(a), f(b)), [AR((P(a), 300 - i * 30), (P(b), 300 - i * 30), cols[i % 4], ctrl=((P(a) + P(b)) / 2, 250 - i * 30), width=5), W(('+%d' % m) if m > 0 else (M_ + '%d' % -m), (P(a) + P(b)) / 2, 288 - i * 30 - 30, s=28, c=cols[i % 4], k='center')]))
    st.append(('The last arrow ends at %s, so the answer is %s%s.' % (f(pts[-1]), f(pts[-1]), (' ' + unit) if unit else ''), [dot((P(pts[-1]), 330), GR, 12), W('answer = %s' % f(pts[-1]), 640, 470, s=40, c=PK, k='center')]))
    return autofit(seq('Moves on a number line', [(say(a), o) for a, o in st])), pts[-1]
UPV = r'(?:rises?|rose|goes up|climbs?|up|warmed|wins?|win|receives?|gains?|made|deposits?|earns?|adds?)'
DNV = r'(?:falls?|fell|goes down|down|cooled|loses?|lost|sends?|pays?|dives?|spends?|withdraws?|drops?|descends?)'
def read_moves(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-1') or t < 3: return None
    tt = norm(q).replace('(-', '(neg').replace('M-Pesa', 'MPesa')
    tt = re.sub(r'\d+\s*\(neg(\d+)\)', r'neg\1', tt)
    tt = re.sub(r'\bneg', '-', tt)
    if re.search(r'goal difference|each move|each time|each day|each term', tt): pass
    cl = [c for c in re.split(r'(?<=[A-Za-z0-9\xb0])[.,;]\s+| then | and then | and (?=(?:she|he|it|then|pays|sends|receives|dives|falls|rises|loses))', tt) if c.strip()]
    start = None; moves = []; last = 0
    for c in cl:
        nm = re.search(r'(-?\d+(?:\.\d+)?)', c.replace('Ksh ', 'Ksh').replace('Ksh', ''))
        if not nm or re.search(r'How|Find|find|Use a number', c) and not re.search(UPV + '|' + DNV + '|is |was |starts', c): continue
        v = float(nm.group(1))
        up = re.search(r'\b' + UPV + r'\b', c); dn = re.search(r'\b' + DNV + r'\b', c)
        if re.search(r'profit', c) and not dn: up = True
        if re.search(r'\bloss\b', c) and not up: dn = True
        if dn and not up:
            last = -1; moves.append(-abs(v))
        elif up and not dn:
            last = 1; moves.append(abs(v))
        elif start is None and not moves:
            start = v * (-1 if re.search(r'below', c) and v > 0 else 1)
        elif re.search(r'\bby\b', c) and last: moves.append(last * abs(v))
    if start is None: start = 0
    if not moves or len(moves) > 5: return None
    if any(abs(m) > 2000 for m in moves): return None
    final = start + sum(moves)
    if not has(ans, final): return None
    unit = 'Ksh' if 'Ksh' in tt else ('\xb0C' if re.search(r'\xb0|degree', tt) else '')
    bd, fin = moves_board(int(start), [int(m) for m in moves], unit)
    return bd
def diff_board(a, b, kind):
    lo, hi = min(a, b, 0), max(a, b, 0); step = nice_step(hi - lo + 2)
    lo = int(math.floor(lo / float(step))) * step - step; hi = int(math.ceil(hi / float(step))) * step + step
    P, base = axis_ops(lo, hi, step); f = lambda v: ('%g' % v).replace('-', M_)
    big, small = max(a, b), min(a, b); d = big - small
    st = [('Step 1. Draw a number line and mark the two values %s and %s.' % (f(small), f(big)), [base, dot((P(small), 330), OR, 10), dot((P(big), 330), GR, 10), W(f(small), P(small), 280, s=34, c=OR, k='center'), W(f(big), P(big), 280, s=34, c=GR, k='center')]),
          ('Step 2. The difference is the distance between them. Count the spaces from %s to %s, or subtract: bigger − smaller = %s − (%s).' % (f(small), f(big), f(big), f(small)), [AR((P(small), 380), (P(big), 380), PK, width=5), AR((P(big), 380), (P(small), 380), PK, width=5), W('%s' % f(d), (P(small) + P(big)) / 2, 420, s=36, c=PK, k='center')]),
          ('Step 3. %s − (%s) = %s + %s = %s.' % (f(big), f(small), f(big), f(-small), f(d)), [W('difference = %s' % f(d), 640, 470, s=40, c=PK, k='center')])]
    return autofit(seq('The gap between two numbers', [(say(a_), o) for a_, o in st]))
def ints_in(tt):
    tt = re.sub(r'\d+\s*\(-(\d+)\)', r'-\1', tt)
    return [float(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?(?![\w.]*\d)', tt)]
def read_gap(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-1') or t not in (2, 4): return None
    tt = norm(q)
    if not re.search(r'how much (?:warmer|colder|cooler|hotter|higher|lower|more)|apart|difference|gap|change in', tt, re.I): return None
    first = re.split(r'\. (?=[A-Z])', tt)
    body = ' '.join(x for x in first if not re.match(r'(?:How|Find|Plot|Mark)', x))
    v = ints_in(tt.replace('B3', '') if 'B3' in tt else body)
    if len(v) < 2: v = ints_in(tt)
    if len(v) < 2: return None
    a, b = max(v), min(v)
    if len(v) == 2 or re.search(r'hottest and coldest|highest and lowest', tt): pass
    if not has(ans, a - b): return None
    return diff_board(b, a, 'gap')
def read_order_ints(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-1') or t != 2: return None
    tt = norm(q)
    m = re.search(r'order, (least|smallest|greatest) first: ([-\d, ]+)', tt) or re.search(r'order[^:]*: ([-\d, ]+)', tt)
    if not m: return None
    v = [int(x) for x in re.findall(r'-?\d+', m.group(m.lastindex))]
    if len(v) < 3 or len(v) > 8: return None
    lo, hi = min(v + [0]), max(v + [0]); step = 1
    P, base = axis_ops(lo - 1, hi + 1, 1)
    srt = sorted(v)
    f = lambda x: str(x).replace('-', M_)
    st = [('Step 1. Draw a number line and mark every number on it. Numbers to the right are bigger.', [base, [dot((P(x), 330), [PK, OR, GR, BL][i % 4], 10) for i, x in enumerate(v)]]),
          ('Step 2. Read the numbers from the left to the right: they are in order from the least to the greatest.', [[W(f(x), P(x), 270 - (i % 2) * 40, s=34, c=[PK, OR, GR, BL][i % 4], k='center') for i, x in enumerate(srt)]]),
          ('So the order from the least is: %s.' % ', '.join(f(x) for x in srt), [W(', '.join(f(x) for x in srt), 640, 440, s=40, c=PK, k='center')])]
    if re.search(r'greatest first', tt): srt = srt[::-1]
    if not all(has(ans, x) for x in v): return None
    return autofit(seq('Ordering integers', [(say(a_), o) for a_, o in st]))

# ------------------------------------------------------------------ squares with sides and areas
def square_board(side=None, area=None, perim=False, title='A square with its side and area', wrongside=None):
    if side is not None: area = side * side
    else: side = math.sqrt(area)
    S = 190; X0, Y0 = 520, 190
    sd = _n(round(side, 2)) if side != int(side) else str(int(side)); ar = _n(round(area, 2))
    known_side = wrongside is None
    st = [('Step 1. A square has four equal sides. Draw a square with a ruler and a set square so that all the corners are right angles.', [BX(X0, Y0, S, S, WH)]),
          ('Step 2. Write the length of the side on the square: %s.' % (sd if known_side else 'we want to find it'), [W(sd if known_side else '?', X0 + S / 2, Y0 - 16, s=36, c=OR, k='center'), W(sd if known_side else '?', X0 - 36, Y0 + S / 2 + 12, s=36, c=OR, k='center')]),
          ('Step 3. Area of a square = side × side. %s' % (('Here %s × %s = %s.' % (sd, sd, ar)) if known_side else ('The area is %s, so what number multiplied by itself gives %s?' % (ar, ar))), [W('area = %s' % ar, X0 + S / 2, Y0 + S / 2 + 12, s=34, c=GR, k='center')])]
    if not known_side: st.append(('The square root undoes squaring: √%s = %s. So the side is %s.' % (ar, sd, sd), [W('√%s %s %s' % (ar, '=' if side == int(side) else '≈', sd), 900, 300, s=44, c=PK, k='center')]))
    else: st.append(('So %s² = %s, and the square root of %s is %s.' % (sd, ar, ar, sd), [W('%s² = %s' % (sd, ar), 900, 300, s=44, c=PK, k='center')]))
    if perim: st.append(('The distance round the square is 4 × side = 4 × %s = %s.' % (sd, _n(round(4 * side, 2))), [W('perimeter = 4 × %s = %s' % (sd, _n(round(4 * side, 2))), 640, 462, s=38, c=Y, k='center')]))
    return autofit(seq(title, [(say(a_), o) for a_, o in st]))
def read_squares(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-4'): return None
    tt = norm(q)
    if re.search(r'use it to find|tiles of side', tt): return None
    m = re.search(r'square[^.]*?sides? (?:of |is )?(\d+(?:\.\d+)?) ?m', tt) or re.search(r'sides? of (\d+(?:\.\d+)?) ?m', tt)
    if m:
        s_ = float(m.group(1))
        if has(ans, s_ * s_) and s_ * s_ < 1e7 and '72' not in tt.split('and use')[-1]: return square_board(side=s_, perim=bool(re.search(r'fence|round', tt)))
    m = re.search(r'area (?:of )?(?:a )?(?:square [a-z]+ )?(?:has area |is )?(\d+(?:\.\d+)?) ?(?:m\^2|m2|m)', tt) or re.search(r'area of (\d+(?:\.\d+)?)', tt) or re.search(r'has area (\d+(?:\.\d+)?)', tt)
    if m and re.search(r'side|fence', tt) and 'hectare' not in tt:
        a_ = float(m.group(1)); s_ = math.sqrt(a_)
        if has(ans, s_, 0.011) or (re.search(r'fence', tt) and has(ans, 4 * s_)): return square_board(area=a_, wrongside=True, perim=bool(re.search(r'fence|round', tt)))
    m = re.search(r'(?:[Ff]ind|to find|calculator to find) (\d+(?:\.\d+)?)\^2', tt) or re.search(r'[Ff]ind (\d+(?:\.\d+)?)\^2', tt) or re.search(r'(?<![\w.])(\d+(?:\.\d+)?)\^2', tt)
    if m and not re.search(r'\(a\)', tt):
        s_ = float(m.group(1))
        if has(ans, s_ * s_) and s_ < 100: return square_board(side=s_)
    m = re.search(r'(?:[Ff]ind|use a calculator to find) √(\d+(?:\.\d+)?)', q) or re.search(r'to find √(\d+(?:\.\d+)?)', q)
    if m:
        a_ = float(m.group(1))
        if has(ans, math.sqrt(a_), 0.011): return square_board(area=a_, wrongside=True)
    return None

# ------------------------------------------------------------------ rates, ratios, proportion, percentage change
def rate_boxes(total, n, tu, ru, per, title='A rate: share the total equally'):
    X0, Y0 = 140, 230; w = min(160, 1000 // max(n, 1) - 12); n_ = min(n, 6)
    st = [('Step 1. The total is %s %s for %d %s. Draw %d equal boxes, one for each %s.' % (_n(total), tu, n, per + 's' if n != 1 else per, n_, per) + (' (the picture shows %d)' % n_ if n > n_ else ''), [[BX(X0 + i * (w + 12), Y0, w, 80, BL) for i in range(n_)], W('%s %s in all' % (_n(total), tu), 640, Y0 - 24, s=34, c=Y, k='center')]),
          ('Step 2. Share the total equally: %s ÷ %d = %s %s each.' % (_n(total), n, _n(total / float(n)), tu), [[W(_n(total / float(n)), X0 + i * (w + 12) + w / 2, Y0 + 54, s=30, c=GR, k='center') for i in range(n_)]]),
          ('So the rate is %s %s per %s.' % (_n(total / float(n)), tu, per), [W('rate = %s %s per %s' % (_n(total / float(n)), tu, per), 640, 420, s=42, c=PK, k='center')])]
    return autofit(seq(title, [(say(a_), o) for a_, o in st]))
def read_rate(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((8, '1-5'), (8, '3-3')): return None
    tt = norm(q)
    m = re.search(r'(?:travels?|earns?|walks?|runs?|drives?|delivers?|covers?|cycles?)\s+(?:Ksh\s*)?(\d[\d ]*(?:\.\d+)?)\s*(km|Ksh|litres|kg|m)?[^.]*? in (\d+) (hours?|days?|minutes?|weeks?|seconds?)', tt)
    if m:
        A, n = float(m.group(1).replace(' ', '')), int(m.group(3)); unit = m.group(2) or ('Ksh' if 'Ksh' in tt else 'units'); per = m.group(4).rstrip('s')
        if n >= 2 and has(ans, A / n) and not re.search(r'tank|fill', tt): return rate_boxes(A, n, unit, unit, per)
    m = re.search(r'(\d+) (?:kg|litres|metres|m|pens|books|units) of [a-z ]+? (?:for|cost|costs) Ksh\s*(\d[\d ]*)', tt) or re.search(r'Ksh\s*(\d[\d ]*) for (\d+) (?:units|kg|litres)', tt)
    if m and re.search(r'per (?:kg|unit|litre)|price per|cost per|cost of 12', tt):
        a, b = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', ''))
        if 'Ksh' in tt.split(m.group(1))[0][-5:] or tt.find('Ksh') < tt.find(m.group(1)) and re.search(r'for \d', m.group(0)): a, b = b, a
        n, tot = (a, b) if a < b else (b, a)
        if n >= 2 and n == int(n) and has(ans, tot / n): return rate_boxes(tot, int(n), 'Ksh', 'Ksh', re.search(r'(kg|unit|litre)', tt).group(1))
    return None
def read_ratio2(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-5'): return None
    tt = norm(q)
    from figboard5 import ratio_board
    m = re.search(r'(?:[Ss]hare|[Dd]ivides?|[Ss]hared)[^.]*?(\d[\d ]*)\s*(kg|litres)?[^.]*?in the ratio ((?:\d+\s*:\s*)+\d+)', tt)
    if m and re.search(r'Ksh|kg|litres', tt) and not re.search(r'new ratio|more girls', tt):
        total = float(m.group(1).replace(' ', '')); parts = [int(x) for x in re.split(r'\s*:\s*', m.group(3))]
        unit = m.group(2) or ('Ksh' if 'Ksh' in tt else 'units'); s_ = sum(parts)
        if all(has(ans, p * total / s_) for p in parts): return ratio_board(total, parts, unit, 'share')
    m = re.search(r'(\d+) (?:boys|men|girls|women|red|blue|cows|goats) and (\d+) (?:boys|girls|men|women|blue|red|cows|goats)', tt)
    if m and re.search(r'ratio', tt):
        from figboard5 import read_ratio
        a, b = int(m.group(1)), int(m.group(2)); g = math.gcd(a, b)
        if g > 1 and has(ans, a // g) and has(ans, b // g): return read_ratio(8, '1-5', t, 'Simplify the ratio %d : %d' % (a, b), steps, ans)
    m = re.search(r'(\d+) : (\d+) = (\d+) : \?', tt)
    if m:
        a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if c % a == 0:
            k = c // a; X0 = 200; unit_w = 50
            st = [('Step 1. Draw the first ratio %d : %d as two rows of blocks.' % (a, b), [[BX(X0 + i * 56, 210, 50, 50, BL) for i in range(a)], [BX(X0 + i * 56, 290, 50, 50, OR) for i in range(b)]]),
                  ('Step 2. In %d : ? the first number has become %d. Find the multiplier: %d ÷ %d = %d.' % (c, c, c, a, k), [W('× %d' % k, 760, 270, s=44, c=PK, k='center'), AR((660, 285), (860, 285), PK, width=5)]),
                  ('Step 3. Multiply the second number by %d as well: %d × %d = %d. So %d : %d = %d : %d.' % (k, b, k, b * k, a, b, c, b * k), [W('%d : %d = %d : %d' % (a, b, c, b * k), 640, 440, s=46, c=GR, k='center')])]
            if has(ans, b * k): return autofit(seq('Equivalent ratios', [(say(a_), o) for a_, o in st]))
    return None
def chain_board(first, second, ask, kind):
    (n1, v1, l1, u1), (n3, l3) = first, second
    return None
def read_proportion(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-5') or t != 4: return None
    tt = norm(q)
    v = [float(x) for x in re.findall(r'(?<![\w.])(\d+(?:\.\d+)?)(?![\w.]*\d)', re.sub(r'\([a-z ]*\)', '', tt))]
    if len(v) < 3: return None
    n1, n2, n3 = v[0], v[1], v[2]
    cand = [(n2 * n3 / n1, 'direct'), (n1 * n3 / n2, 'direct'), (n1 * n2 / n3, 'inverse')]
    kind = 'inverse' if re.search(r'inverse|workers|km/h', tt) else 'direct'
    for val, kd in cand:
        if kd == kind and has(ans, val) and val != 0:
            if kd == 'direct':
                # decide which is the row: the quantity that scales
                a, b, c = (n1, n2, n3) if abs(val - n2 * n3 / n1) < 1e-9 else (n2, n1, n3)
                one = b / a
                rows = [('%s' % _n(a), '%s' % _n(b)), ('1', _n(one)), (_n(c), _n(val))]
                st = [('Step 1. Write what we know: %s units correspond to %s.' % (_n(a), _n(b)), [W('%s → %s' % rows[0], 640, 190, s=42, c=WH, k='center')]),
                      ('Step 2. Find ONE unit by dividing both by %s: %s ÷ %s = %s.' % (_n(a), _n(b), _n(a), _n(one)), [AR((560, 215), (560, 285), OR, width=4), W('÷ %s' % _n(a), 480, 255, s=30, c=OR, k='center'), W('%s → %s' % rows[1], 640, 320, s=42, c=WH, k='center')]),
                      ('Step 3. Multiply by %s to find the answer: %s × %s = %s.' % (_n(c), _n(one), _n(c), _n(val)), [AR((560, 345), (560, 415), GR, width=4), W('× %s' % _n(c), 480, 385, s=30, c=GR, k='center'), W('%s → %s' % rows[2], 640, 450, s=42, c=PK, k='center')])]
                return autofit(seq('Direct proportion: the unit method', [(say(a_), o) for a_, o in st]))
            else:
                tot = n1 * n2
                st = [('Step 1. In inverse proportion the TOTAL stays the same: %s × %s = %s.' % (_n(n1), _n(n2), _n(tot)), [W('%s × %s = %s' % (_n(n1), _n(n2), _n(tot)), 640, 220, s=46, c=WH, k='center'), W('total work (or total distance) stays the same', 640, 280, s=30, c=GY, k='center')]),
                      ('Step 2. Divide the total by the new number: %s ÷ %s = %s.' % (_n(tot), _n(n3), _n(val)), [W('%s ÷ %s = %s' % (_n(tot), _n(n3), _n(val)), 640, 380, s=46, c=PK, k='center')]),
                      ('When one quantity goes up the other goes down. So the answer is %s.' % _n(val), [W('answer = %s' % _n(val), 640, 450, s=40, c=GR, k='center')])]
                return autofit(seq('Inverse proportion', [(say(a_), o) for a_, o in st]))
    return None
def pct_board(whole, p, kind, unit='Ksh', res=None):
    part = whole * p / 100.0; sign = 1 if kind == 'up' else -1
    parts = [('%s %s%%' % ('increase' if sign > 0 else 'decrease', _n(p)), part, PK)]
    if sign < 0: parts.append(('new price', whole - part, GR))
    st = amount_bar(whole, parts, 'Percentage change', unit, say1='Step 1. The original %s %s is the whole bar, 100%%.' % (unit, _n(whole)))
    st.append(('%s%% of %s = %s ÷ 100 × %s = %s. New amount = %s %s %s = %s.' % (_n(p), _n(whole), _n(p), _n(whole), _n(part), _n(whole), '+' if sign > 0 else '−', _n(part), _n(whole + sign * part)), [W('new amount = %s %s' % (unit, _n(whole + sign * part)), 640, 440, s=38, c=Y, k='center')]))
    return autofit(seq('Percentage change on a bar', [(say(a_), o) for a_, o in st]))
def read_percent(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-5') or t != 5: return None
    tt = norm(q)
    m = re.search(r'from Ksh\s*(\d[\d ]*) to Ksh\s*(\d[\d ]*)', tt)
    if m:
        a, b = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', '')); d = abs(b - a); pc = 100 * d / a
        if not has(ans, pc): return None
        kind = 'up' if b > a else 'down'
        st = amount_bar(a, [('%s' % ('increase' if b > a else 'decrease'), d, PK)] + ([('left', b, GR)] if b < a else []), 'Percentage change', 'Ksh', say1='Step 1. The original amount Ksh %s is the whole bar, 100%%.' % _n(a))
        st.append(('Percentage %s = change ÷ original × 100 = %s ÷ %s × 100 = %s%%.' % ('increase' if b > a else 'decrease', _n(d), _n(a), _n(pc)), [W('%s%% %s' % (_n(pc), 'increase' if b > a else 'decrease'), 640, 440, s=40, c=Y, k='center')]))
        return autofit(seq('Percentage change on a bar', [(say(a_), o) for a_, o in st]))
    m = re.search(r'Ksh\s*(\d[\d ]*)[^.]*?(?:reduced|decreased|decreases|reduces|falls|discount|off)[^.]*?(\d+(?:\.\d+)?)%', tt)
    k = 'down'
    if not m: m = re.search(r'Ksh\s*(\d[\d ]*)[^.]*?(?:increases?|rises?|increased)[^.]*?(\d+(?:\.\d+)?)%', tt); k = 'up'
    if m and not re.search(r'\bFind \d+%', tt):
        w_, p = float(m.group(1).replace(' ', '')), float(m.group(2)); res = w_ * (1 + (p / 100 if k == 'up' else -p / 100))
        if has(ans, res): return pct_board(w_, p, k)
    m = re.search(r'[Ff]ind (\d+(?:\.\d+)?)% of Ksh\s*(\d[\d ]*) and increase', tt)
    if m:
        p, w_ = float(m.group(1)), float(m.group(2).replace(' ', ''))
        if has(ans, w_ * p / 100): return pct_board(w_, p, 'up')
    return None

# ------------------------------------------------------------------ money: changing currency, duty, VAT, commission, interest, hire purchase
def table2(rows, colx, y0, ysp, s=34, cols=None, head=None):
    ops = []
    if head: ops += [W(h, colx[i], y0 - 6, s=s - 4, c=Y, k='center') for i, h in enumerate(head)] + [seg((colx[0] - 90, y0 + 12), (colx[-1] + 90, y0 + 12), GY)]
    for r, row in enumerate(rows):
        for i, cell in enumerate(row): ops.append(W(str(cell), colx[i], y0 + 44 + r * ysp, s=s, c=(cols[i] if cols else WH), k='center'))
    return ops
def conv_board(u1, u2, a1, b1, amt, amt_is_first, res):
    """rate row: a1 u1 = b1 u2 ; the amount is in unit 1 (or 2); res is the other"""
    colx = (440, 840)
    k = (amt / a1) if amt_is_first else (amt / b1)
    st = [('Step 1. Write the exchange rate as a table: %s %s is the same money as %s %s.' % (_n(a1), u1, _n(b1), u2), [W(u1, colx[0], 200, s=36, c=Y, k='center'), W(u2, colx[1], 200, s=36, c=Y, k='center'), seg((250, 220), (1030, 220), GY), W(_n(a1), colx[0], 270, s=40, c=WH, k='center'), W(_n(b1), colx[1], 270, s=40, c=WH, k='center'), W('=', 640, 270, s=40, c=GY, k='center')]),
          ('Step 2. Write the amount we have under %s: %s %s. Under %s put a question mark.' % (u1 if amt_is_first else u2, _n(amt), u1 if amt_is_first else u2, u2 if amt_is_first else u1), [W(_n(amt) if amt_is_first else '?', colx[0], 370, s=40, c=OR, k='center'), W('?' if amt_is_first else _n(amt), colx[1], 370, s=40, c=OR, k='center')]),
          ('Step 3. Find the number that takes the rate row to the amount row: × %s (or ÷ %s). Do the same to the other column.' % (_n(k), _n(1 / k) if k else '1'), [AR((colx[0] - 120, 290), (colx[0] - 120, 360), PK, width=4), W('× %s' % _n(k), colx[0] - 190, 335, s=28, c=PK, k='center'), AR((colx[1] + 120, 290), (colx[1] + 120, 360), PK, width=4), W('× %s' % _n(k), colx[1] + 195, 335, s=28, c=PK, k='center')]),
          ('The answer: %s %s.' % (_n(res), u2 if amt_is_first else u1), [W('%s %s' % (_n(res), u2 if amt_is_first else u1), 640, 450, s=44, c=GR, k='center')])]
    return autofit(seq('Changing money with a table', [(say(a_), o) for a_, o in st]))
def rate_info(tt):
    """(unit1, a1, unit2, b1) from the first exchange rate in the text"""
    m = re.search(r'Ksh 1 = (\d+(?:\.\d+)?) ([^.(,]+?)\s*(?:\((\w+)\))?[.,]', tt)
    if m:
        nm_ = m.group(3) or m.group(2).strip()
        for k_, v_ in (('Tanzania', 'TZS'), ('Uganda', 'UGX'), ('Rwanda', 'RWF')):
            if k_ in nm_: nm_ = v_
        return 'Ksh', 1.0, nm_, float(m.group(1))
    m = re.search(r'1 (USD|pound|GBP|euro|dollar|US dollar)s? = Ksh\s*(\d+(?:\.\d+)?)', tt)
    if m: return m.group(1), 1.0, 'Ksh', float(m.group(2))
    m = re.search(r'Ksh\s*(\d+(?:\.\d+)?) per (dollar|pound|euro)', tt)
    if m: return {'dollar': 'USD'}.get(m.group(2), m.group(2)), 1.0, 'Ksh', float(m.group(1))
    return None
def read_convert(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-5'): return None
    tt = norm(q)
    if len(re.findall(r'1 (?:USD|pound|euro)\s*=', tt)) + len(re.findall(r'Ksh \d+ = [€\xa3]', tt)) > 1: return None
    ri = rate_info(tt)
    if not ri: return None
    u1, a1, u2, b1 = ri
    amts = re.findall(r'(Ksh|USD|US dollars|dollars?|pounds?)\s*(\d[\d ]*(?:\.\d+)?)|(\d[\d ]*)\s*(pounds|US dollars|dollars)', tt)
    nums = []
    for a in amts:
        if a[0] and a[1]: nums.append((a[0], float(a[1].replace(' ', ''))))
        elif a[2]: nums.append((a[3], float(a[2].replace(' ', ''))))
    nums = [(u, v) for u, v in nums if not (u == 'Ksh' and abs(v - b1) < 1e-9 and 'Ksh %s' % _n(b1) in tt.split('=')[1:2][0:1] if False else False)]
    for unit, amt in nums:
        if amt in (a1, b1) and len(nums) > 1: continue
        for first in (True, False):
            res = amt * (b1 / a1) if first else amt * (a1 / b1)
            if has(ans, res, 0.011):
                known_first = (unit.startswith('Ksh') and u1 == 'Ksh') or (not unit.startswith('Ksh') and u1 != 'Ksh')
                if known_first != first: continue
                return conv_board(u1, u2, a1, b1, amt, first, res)
    return None
def pct_part(whole, p, label, unit='Ksh'):
    part = whole * p / 100.0
    return amount_bar(whole, [('%s %s%%' % (label, _n(p)), part, PK), ('the rest', whole - part, BL)], label, unit, say1='Step 1. The whole amount is Ksh %s: draw it as one bar, 100%%.' % _n(whole)), part
def read_money2(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((9, '3-5'), (8, '3-3')): return None
    tt = norm(q); tt1 = tt.replace(' ', ' ')
    pc = re.search(r'(\d+(?:\.\d+)?)%', tt)
    ksh = [float(x.replace(' ', '')) for x in re.findall(r'Ksh\s*(\d[\d ]*(?:\.\d+)?)', tt)]
    kw = re.search(r'import duty|excise duty|duty|VAT|commission|discount|deduction|loss|profit', tt)
    # inclusive VAT
    m = re.search(r'(?:total of|bill is|total) Ksh\s*(\d[\d ]*)[^.]*?including (\d+(?:\.\d+)?)% VAT', tt) or re.search(r'Ksh\s*(\d[\d ]*) including (\d+(?:\.\d+)?)% VAT', tt)
    if m:
        tot, p = float(m.group(1).replace(' ', '')), float(m.group(2)); price = tot / (1 + p / 100.0); vat = tot - price
        if has(ans, vat) or has(ans, price):
            st = amount_bar(tot, [('price before VAT', price, BL), ('VAT %s%% of the price' % _n(p), vat, PK)], 'VAT', 'Ksh', say1='Step 1. The total Ksh %s includes VAT: draw it as one bar.' % _n(tot))
            st.append(('Price + VAT = %s%% of the price, so price = %s ÷ %s = Ksh %s and VAT = %s − %s = Ksh %s.' % (_n(100 + p), _n(tot), _n(1 + p / 100.0), _n(price), _n(tot), _n(price), _n(vat)), [W('VAT = Ksh %s' % _n(vat), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('VAT already in the price', [(say(a_), o) for a_, o in st]))
    # reverse percentage: Ksh D at p%, find the value
    m = re.search(r'(?:duty|commission|interest) of Ksh\s*(\d[\d ]*)[^.]*?(?:at|charged at|rate of|of)\s*(\d+(?:\.\d+)?)%', tt) or re.search(r'(?:paid|earned) (?:an? )?(?:import |excise )?(?:duty|commission)? ?(?:of )?Ksh\s*(\d[\d ]*)[^.]*?at (?:a rate of )?(\d+(?:\.\d+)?)%', tt) or re.search(r'earned Ksh\s*(\d[\d ]*) at (\d+(?:\.\d+)?)%', tt)
    if m and re.search(r'value|price before|sales|goods', tt):
        D, p = float(m.group(1).replace(' ', '')), float(m.group(2)); V = D * 100.0 / p
        if has(ans, V):
            lab = 'commission' if 'commission' in tt else 'duty'
            X0, w, Y0 = 190, 900, 250
            st = [('Step 1. The %s Ksh %s is %s%% of the whole. Draw the whole bar and shade the part that is %s%%.' % (lab, _n(D), _n(p), _n(p)), [BX(X0, Y0, w, 78, WH), BX(X0, Y0, w * p / 100.0, 78, PK), BX(X0 + 2, Y0 + 2, w * p / 100.0 - 4, 74, PK), W('Ksh %s = %s%%' % (_n(D), _n(p)), X0 + 140, Y0 + 112, s=30, c=PK, k='center')]),
                  ('Step 2. Find 1%%: Ksh %s ÷ %s = Ksh %s.' % (_n(D), _n(p), _n(D / p)), [W('1%% = %s' % _n(D / p), 640, 380, s=38, c=GR, k='center')]),
                  ('Step 3. The whole is 100%%, so multiply by 100: Ksh %s × 100 = Ksh %s.' % (_n(D / p), _n(V)), [W('whole = Ksh %s' % _n(V), 640, 450, s=40, c=PK, k='center')])]
            return autofit(seq('Finding the whole from a percentage', [(say(a_), o) for a_, o in st]))
    # salary + commission
    m = re.search(r'(?:salary|basic (?:salary|pay)|basic) of Ksh\s*(\d[\d ]*)[^.]*?(\d+(?:\.\d+)?)% commission on sales of Ksh\s*(\d[\d ]*)', tt) or re.search(r'basic pay of Ksh\s*(\d[\d ]*) plus (\d+(?:\.\d+)?)% commission on sales of Ksh\s*(\d[\d ]*)', tt)
    if m:
        S, p, T = float(m.group(1).replace(' ', '')), float(m.group(2)), float(m.group(3).replace(' ', '')); c = T * p / 100
        if has(ans, S + c) or has(ans, c):
            st, _ = pct_part(T, p, 'commission'); st.append(('Commission = %s%% of Ksh %s = Ksh %s. Total pay = basic + commission = %s + %s = Ksh %s.' % (_n(p), _n(T), _n(c), _n(S), _n(c), _n(S + c)), [W('total pay = Ksh %s' % _n(S + c), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('Basic pay and commission', [(say(a_), o) for a_, o in st]))
    # growth and decay
    m = re.search(r'(?:valued at|worth|bought (?:at|for)|for|costs?)\s*Ksh\s*(\d[\d ]*)[^.]*?(appreciates?|depreciates?)[^.]*?(\d+(?:\.\d+)?)%.*?(?:after|for)\s*(\d+) years', tt) or re.search(r'Ksh\s*(\d[\d ]*)[^.]*?(appreciates?|depreciates?) (?:by )?(\d+(?:\.\d+)?)%.*?(?:after|for)\s*(\d+) years', tt)
    if m:
        P, kind, p, n = float(m.group(1).replace(' ', '')), m.group(2), float(m.group(3)), int(m.group(4)); fac = 1 + (p / 100 if kind.startswith('app') else -p / 100)
        vals = [P * fac ** i for i in range(n + 1)]
        if 1 <= n <= 4 and has(ans, vals[-1]):
            X0, Y0, hh, bw = 200, 440, 230, 150; k = hh / max(vals); st = []
            for i, v in enumerate(vals):
                st.append(('Step %d. %s the value is Ksh %s%s.' % (i + 1, 'At the start' if i == 0 else 'After year %d' % i, _n(v), '' if i == 0 else ' (%s × %s)' % (_n(vals[i - 1]), _n(fac))), [BX(X0 + i * (bw + 60), Y0 - v * k, bw, v * k, [BL, GR, OR, PK][i % 4]), W(_n(v), X0 + i * (bw + 60) + bw / 2, Y0 - v * k - 12, s=28, c=Y, k='center'), W('year %d' % i, X0 + i * (bw + 60) + bw / 2, Y0 + 32, s=26, c=GY, k='center')]))
            return autofit(seq('Value year by year', [(say(a_), o) for a_, o in st]))
    # compound / simple interest
    m = re.search(r'Ksh\s*(\d[\d ]*)[^.]*?(\d+(?:\.\d+)?)% (compound|simple) interest[^.]*?(\d+) years', tt)
    if m and 'Compare' not in tt:
        P, p, kind, n = float(m.group(1).replace(' ', '')), float(m.group(2)), m.group(3), int(m.group(4))
        if kind == 'simple' and n <= 5:
            I = P * p * n / 100
            if has(ans, I):
                X0 = 150; w = 200; yr = P * p / 100
                st = [('Step 1. Draw the money lent, Ksh %s, as one block.' % _n(P), [BX(X0, 300, w, 70, BL), W('Ksh %s' % _n(P), X0 + w / 2, 345, s=28, c=BL, k='center')]),
                      ('Step 2. Each year earns %s%% of Ksh %s = Ksh %s. Draw one box of interest for each of the %d years.' % (_n(p), _n(P), _n(yr), n), [[BX(X0 + w + 30 + i * 170, 300, 150, 70, GR) for i in range(n)], [W(_n(yr), X0 + w + 30 + i * 170 + 75, 345, s=26, c=GR, k='center') for i in range(n)]]),
                      ('Step 3. Interest = %d × %s = Ksh %s. Amount to repay = %s + %s = Ksh %s.' % (n, _n(yr), _n(I), _n(P), _n(I), _n(P + I)), [W('interest = Ksh %s' % _n(I), 640, 440, s=36, c=PK, k='center')])]
                return autofit(seq('Simple interest year by year', [(say(a_), o) for a_, o in st]))
        if kind == 'compound' and n <= 4:
            vals = [P * (1 + p / 100) ** i for i in range(n + 1)]
            if has(ans, vals[-1]) or has(ans, vals[-1] - P):
                X0, Y0, hh, bw = 200, 440, 230, 150; k = hh / max(vals); st = []
                for i, v in enumerate(vals):
                    st.append(('Step %d. %s the amount is Ksh %s%s.' % (i + 1, 'At the start' if i == 0 else 'After year %d' % i, _n(v), '' if i == 0 else ' (%s × %s: the interest is added each year)' % (_n(vals[i - 1]), _n(1 + p / 100))), [BX(X0 + i * (bw + 60), Y0 - v * k, bw, v * k, [BL, GR, OR, PK][i % 4]), W(_n(v), X0 + i * (bw + 60) + bw / 2, Y0 - v * k - 12, s=28, c=Y, k='center'), W('year %d' % i, X0 + i * (bw + 60) + bw / 2, Y0 + 32, s=26, c=GY, k='center')]))
                return autofit(seq('Compound interest year by year', [(say(a_), o) for a_, o in st]))
    # hire purchase
    m = re.search(r'cash price (?:of )?Ksh\s*(\d[\d ]*)[^.]*?deposit (?:of |is )?Ksh\s*(\d[\d ]*)[^.]*?(\d+) (?:monthly )?instalments? of Ksh\s*(\d[\d ]*)', tt)
    if m:
        C, D, n, I = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', '')), int(m.group(3)), float(m.group(4).replace(' ', ''))
        HP = D + n * I
        if has(ans, HP) or has(ans, HP - C):
            X0, w = 190, 900; k = w / max(HP, C)
            st = [('Step 1. Draw a bar for the cash price: Ksh %s.' % _n(C), [BX(X0, 210, C * k, 60, BL), W('cash price %s' % _n(C), X0 + C * k / 2, 250, s=28, c=WH, k='center')]),
                  ('Step 2. Hire purchase: the deposit Ksh %s plus %d instalments of Ksh %s = %s + %s = Ksh %s. Draw it to the same scale.' % (_n(D), n, _n(I), _n(D), _n(n * I), _n(HP)), [BX(X0, 320, D * k, 60, OR), BX(X0 + D * k, 320, n * I * k, 60, GR), W('deposit', X0 + D * k / 2, 360, s=24, c=WH, k='center'), W('%d × %s' % (n, _n(I)), X0 + D * k + n * I * k / 2, 360, s=26, c=WH, k='center')]),
                  ('Step 3. The difference is the extra paid for buying on hire purchase: %s − %s = Ksh %s.' % (_n(HP), _n(C), _n(HP - C)), [W('hire purchase price = Ksh %s' % _n(HP), 640, 440, s=36, c=PK, k='center')])]
            return autofit(seq('Hire purchase against cash', [(say(a_), o) for a_, o in st]))
    # bill with units
    m = re.search(r'(\d+) units[^.]*?at Ksh\s*(\d+) a unit[^.]*?fixed charge of Ksh\s*(\d+)', tt)
    if m:
        n, pr, fx_ = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if has(ans, n * pr + fx_):
            X0 = 170
            st = [('Step 1. Each unit costs Ksh %d. For %d units: %d × %d = Ksh %d.' % (pr, n, n, pr, n * pr), [BX(X0, 240, 700, 70, BL), W('%d units × Ksh %d = %d' % (n, pr, n * pr), X0 + 350, 285, s=30, c=WH, k='center')]),
                  ('Step 2. Add the fixed charge Ksh %d: %d + %d = Ksh %d.' % (fx_, n * pr, fx_, n * pr + fx_), [BX(X0 + 700, 240, 700.0 * fx_ / max(n * pr, 1), 70, OR), W('+ %d' % fx_, X0 + 700 + 350.0 * fx_ / max(n * pr, 1), 285, s=26, c=WH, k='center'), W('bill = Ksh %d' % (n * pr + fx_), 640, 420, s=40, c=PK, k='center')])]
            return autofit(seq('A bill: units and a fixed charge', [(say(a_), o) for a_, o in st]))
    m = re.search(r'Ksh\s*(\d[\d ]*) for (\d+) units', tt)
    if m and has(ans, float(m.group(1).replace(' ', '')) / int(m.group(2))): return rate_boxes(float(m.group(1).replace(' ', '')), int(m.group(2)), 'Ksh', 'Ksh', 'unit', 'Cost of one unit') if int(m.group(2)) <= 12 else None
    # payslip deductions
    m = re.search(r'gross pay Ksh\s*(\d[\d ]*) and deductions of (\d+(?:\.\d+)?)%', tt)
    if m:
        G, p = float(m.group(1).replace(' ', '')), float(m.group(2))
        if has(ans, G * (1 - p / 100)):
            st = amount_bar(G, [('deductions %s%%' % _n(p), G * p / 100, PK), ('net pay', G * (1 - p / 100), GR)], 'Net pay', 'Ksh', say1='Step 1. The gross pay Ksh %s is the whole bar.' % _n(G))
            st.append(('Net pay = gross pay − deductions = %s − %s = Ksh %s.' % (_n(G), _n(G * p / 100), _n(G * (1 - p / 100))), [W('net pay = Ksh %s' % _n(G * (1 - p / 100)), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('Gross pay and net pay', [(say(a_), o) for a_, o in st]))
    # loss or profit percentage on cost
    m = re.search(r'(?:bought|costs?) (?:at )?Ksh\s*(\d[\d ]*)[^.]*?(?:sold at a|at a) (\d+(?:\.\d+)?)% (loss|profit)', tt)
    if m:
        C, p, kd = float(m.group(1).replace(' ', '')), float(m.group(2)), m.group(3); sp = C * (1 - p / 100 if kd == 'loss' else 1 + p / 100)
        if has(ans, sp):
            parts = [('%s %s%%' % (kd, _n(p)), C * p / 100, PK)] + ([('selling price', sp, GR)] if kd == 'loss' else [])
            st = amount_bar(C, parts, kd, 'Ksh', say1='Step 1. The cost price Ksh %s is the whole bar, 100%%.' % _n(C))
            st.append(('Selling price = %s %s %s = Ksh %s.' % (_n(C), '−' if kd == 'loss' else '+', _n(C * p / 100), _n(sp)), [W('selling price = Ksh %s' % _n(sp), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('Profit or loss on the cost price', [(say(a_), o) for a_, o in st]))
    # discount from marked to sold
    m = re.search(r'marked Ksh\s*(\d[\d ]*)[^.]*?(?:sold at|are sold at) Ksh\s*(\d[\d ]*)', tt)
    if m:
        mk, sp = float(m.group(1).replace(' ', '')), float(m.group(2).replace(' ', ''))
        if has(ans, 100 * (mk - sp) / mk) and 'further' not in tt:
            st = amount_bar(mk, [('discount', mk - sp, PK), ('you pay', sp, GR)], 'Discount', 'Ksh', say1='Step 1. The marked price Ksh %s is the whole bar.' % _n(mk))
            st.append(('Percentage discount = %s ÷ %s × 100 = %s%%.' % (_n(mk - sp), _n(mk), _n(100 * (mk - sp) / mk)), [W('discount = %s%%' % _n(100 * (mk - sp) / mk), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('Discount as part of a bar', [(say(a_), o) for a_, o in st]))
    # generic percentage of one amount: duty, VAT, commission, discount, excise
    if pc and kw and ksh and not re.search(r'compound|simple interest|further|then|Compare|each year', tt):
        p = float(pc.group(1))
        key = re.search(r'(?:valued at|worth|sales of|sold for|marked|costs?|price|goods)\s*(?:of\s*)?Ksh\s*(\d[\d ]*)', tt) or re.search(r'Ksh\s*(\d[\d ]*)', tt)
        whole = float(key.group(1).replace(' ', ''))
        part = whole * p / 100
        label = {'import duty': 'duty', 'excise duty': 'duty'}.get(kw.group(0), kw.group(0)); label = 'duty' if 'duty' in label else label
        ok = [part, whole + part, whole - part]
        if any(has(ans, x) for x in ok) or (re.search(r'\d+ bottles', tt) and has(ans, part * float(re.search(r'(\d+) bottles', tt).group(1)))):
            st, part = pct_part(whole, p, label)
            tail = 'Total cost = %s + %s = Ksh %s.' % (_n(whole), _n(part), _n(whole + part)) if label in ('duty', 'VAT') else ('Selling price = %s − %s = Ksh %s.' % (_n(whole), _n(part), _n(whole - part)) if label == 'discount' else '')
            st.append(('%s = %s%% of Ksh %s = %s ÷ 100 × %s = Ksh %s. %s' % (label[0].upper() + label[1:], _n(p), _n(whole), _n(p), _n(whole), _n(part), tail), [W('%s = Ksh %s' % (label, _n(part)), 640, 440, s=38, c=Y, k='center')]))
            return autofit(seq('Percentage of an amount', [(say(a_), o) for a_, o in st]))
    return None

# ------------------------------------------------------------------ errors: estimates, measurements, truncation
def gap_board(est, act, unit, pct=False, title='Estimate and actual value'):
    lo, hi = min(est, act), max(est, act); span = max(hi - lo, abs(act) * 0.02, 1e-9)
    a0, a1 = lo - span * 1.5, hi + span * 1.5; X0, X1, Y0 = 170, 1110, 310; P = lambda v: X0 + (X1 - X0) * (v - a0) / (a1 - a0)
    err = abs(est - act)
    st = [('Step 1. Draw a number line and mark the actual (true) value %s%s.' % (_n(act), unit), [seg((X0, Y0), (X1, Y0)), dot((P(act), Y0), GR, 11), W('actual %s' % _n(act), P(act), Y0 + 52, s=30, c=GR, k='center')]),
          ('Step 2. Mark the estimate or measured value %s%s.' % (_n(est), unit), [dot((P(est), Y0), OR, 11), W('estimate %s' % _n(est), P(est), Y0 - 40, s=30, c=OR, k='center')]),
          ('Step 3. The error is the gap between them: %s − %s = %s%s. The estimate is an %s-estimate.' % (_n(hi), _n(lo), _n(err), unit, 'over' if est > act else 'under'), [AR((P(lo), Y0 + 70), (P(hi), Y0 + 70), PK, width=5), AR((P(hi), Y0 + 70), (P(lo), Y0 + 70), PK, width=5), W('error = %s' % _n(err), (P(lo) + P(hi)) / 2, Y0 + 112, s=34, c=PK, k='center')])]
    if pct: st.append(('Percentage error = error ÷ actual value × 100 = %s ÷ %s × 100 = %s%%.' % (_n(err), _n(act), _n(100 * err / act)), [W('percentage error = %s%%' % _n(100 * err / act), 640, 480, s=38, c=Y, k='center')]))
    return autofit(seq(title, [(say(a_), o) for a_, o in st]))
def read_errors(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '3-6'): return None
    tt = norm(q)
    pct = bool(re.search(r'percentage error', tt))
    N = r'(\d[\d ]*(?:\.\d+)?)'
    f = lambda s: float(s.replace(' ', ''))
    m = re.search(r'estimates? [^.]*? as ' + N + r'[^.]*\. The actual [^.]*? is ' + N, tt)
    if m:
        est, act = f(m.group(1)), f(m.group(2))
        if has(ans, abs(est - act)) or (pct and has(ans, 100 * abs(est - act) / act)): return gap_board(est, act, '', pct)
    m = re.search(r'(?:of|is) ' + N + r'[^.]*? (?:is )?(?:estimated|measured) as ' + N, tt)
    if m:
        act, est = f(m.group(1)), f(m.group(2))
        if act != est and (has(ans, abs(est - act)) or (pct and has(ans, 100 * abs(est - act) / act))): return gap_board(est, act, '', pct)
    m = re.search(r'measured as ' + N + r'[^.]*? but is really ' + N, tt)
    if m:
        est, act = f(m.group(1)), f(m.group(2))
        if has(ans, abs(est - act)) or has(ans, abs(est - act) * 450): return gap_board(est, act, ' m', False)
    m = re.search(N + r' ?(?:cm|m)[^.]*? error of ' + N + r' ?(?:cm|m)', tt) or re.search(N + r' ?(?:cm|m) with a possible error of ' + N, tt)
    if m and pct:
        val, e = f(m.group(1)), f(m.group(2))
        if has(ans, 100 * e / val):
            lo, hi = val - e, val + e; X0, X1, Y0 = 170, 1110, 310; P = lambda v: X0 + (X1 - X0) * (v - (lo - e)) / ((hi + e) - (lo - e))
            st = [('Step 1. The measured value is %s. The true value is within %s of it: between %s and %s.' % (_n(val), _n(e), _n(lo), _n(hi)), [seg((X0, Y0), (X1, Y0)), dot((P(val), Y0), OR, 11), W(_n(val), P(val), Y0 - 40, s=32, c=OR, k='center'), LN((P(lo), Y0 - 16), (P(lo), Y0 + 16), WH, width=4), LN((P(hi), Y0 - 16), (P(hi), Y0 + 16), WH, width=4), W(_n(lo), P(lo), Y0 + 52, s=28, c=GY, k='center'), W(_n(hi), P(hi), Y0 + 52, s=28, c=GY, k='center')]),
                  ('Step 2. The error is %s. Percentage error = error ÷ value × 100.' % _n(e), [AR((P(val), Y0 + 70), (P(hi), Y0 + 70), PK, width=5), W('error %s' % _n(e), (P(val) + P(hi)) / 2, Y0 + 108, s=30, c=PK, k='center')]),
                  ('Step 3. %s ÷ %s × 100 = %s%%.' % (_n(e), _n(val), _n(100 * e / val)), [W('percentage error = %s%%' % _n(100 * e / val), 640, 480, s=40, c=Y, k='center')])]
            return autofit(seq('Percentage error', [(say(a_), o) for a_, o in st]))
    m = re.search(r'(?:measured as|shows)\s+' + N + r'\s*\w+ to the nearest ' + N, tt)
    if m:
        val, u = f(m.group(1)), f(m.group(2)); h = u / 2
        if has(ans, val - h) or has(ans, h):
            X0, X1, Y0 = 170, 1110, 310; P = lambda v: X0 + (X1 - X0) * (v - (val - u)) / (2 * u)
            st = [('Step 1. The reading %s is to the nearest %s. Mark it, and the neighbouring readings %s and %s.' % (_n(val), _n(u), _n(round(val - u, 4)), _n(round(val + u, 4))), [seg((X0, Y0), (X1, Y0)), [LN((P(v), Y0 - 14), (P(v), Y0 + 14), WH, width=3) for v in (val - u, val, val + u)], [W(_n(round(v, 4)), P(v), Y0 + 50, s=28, c=GY, k='center') for v in (val - u, val, val + u)], dot((P(val), Y0), OR, 10)]),
                  ('Step 2. Every true value halfway to each neighbour rounds to %s. Half of %s is %s, so the true value is between %s and %s.' % (_n(val), _n(u), _n(h), _n(round(val - h, 4)), _n(round(val + h, 4))), [BX(P(val - h), Y0 - 60, P(val + h) - P(val - h), 40, GR), W('range of the true value', P(val), Y0 - 76, s=26, c=GR, k='center')]),
                  ('The greatest possible error is %s. The true value lies between %s and %s.' % (_n(h), _n(round(val - h, 4)), _n(round(val + h, 4))), [W('%s ≤ true value < %s' % (_n(round(val - h, 4)), _n(round(val + h, 4))), 640, 450, s=38, c=PK, k='center')])]
            return autofit(seq('Greatest possible error', [(say(a_), o) for a_, o in st]))
    m = re.search(r'[Tt]runcate ' + N + r' to (\d+) decimal places?', tt) or re.search(r'[Tt]runcate ' + N + r' to (a whole)', tt)
    if m and not re.search(r'[Aa]dd|Multiply', tt):
        x = Decimal(m.group(1).replace(' ', '')); d = int(m.group(2)) if m.group(2).isdigit() else 0
        tr = (x * (10 ** d)).to_integral_value(rounding='ROUND_DOWN') / (10 ** d); err = x - tr
        if has(ans, float(tr)) or has(ans, float(err)):
            u = Decimal(1).scaleb(-d); lo, hi = tr, tr + u; X0, X1, Y0 = 220, 1060, 300; P = lambda v: X0 + (X1 - X0) * float((v - lo) / (hi - lo))
            fm_ = lambda v: ('{:.%df}' % d).format(v)
            st = [('Step 1. To truncate %s to %d decimal place%s, cut the number off after that digit and drop the rest. No rounding up.' % (m.group(1), d, '' if d == 1 else 's'), [seg((X0, Y0), (X1, Y0)), LN((X0, Y0 - 14), (X0, Y0 + 14), WH, width=4), LN((X1, Y0 - 14), (X1, Y0 + 14), WH, width=4), W(fm_(lo), X0, Y0 + 52, s=32, c=Y, k='center'), W(fm_(hi), X1, Y0 + 52, s=32, c=GY, k='center')]),
                  ('Step 2. Mark %s. Truncating always goes back to the left, to %s.' % (m.group(1), fm_(tr)), [dot((P(x), Y0), PK, 11), W(m.group(1), P(x), Y0 - 44, s=32, c=PK, k='center'), AR((P(x), Y0 + 100), (P(lo), Y0 + 100), GR, width=5), W('truncated = %s' % fm_(tr), 640, 440, s=40, c=GR, k='center')]),
                  ('Step 3. The error is the part that was cut off: %s − %s = %s.' % (m.group(1), fm_(tr), _n(float(err))), [W('error = %s' % _n(float(err)), 640, 480, s=34, c=Y, k='center')])]
            return autofit(seq('Truncating a number', [(say(a_), o) for a_, o in st]))
    return None

# ------------------------------------------------------------------ grouped data
def classes_in(q):
    t = norm(q).replace('–', '-').replace('−', '-')
    pr = re.findall(r'(\d[\d ]*)\s*-\s*(\d[\d ]*)\s*[a-z]*\s*\((?:f = |f=)(\d+)\)', t)
    m_ = re.search(r'frequencies ([\d, and]+) for the classes ((?:\d+\s*-\s*\d+[, and]*)+)', t)
    if m_:
        fs = [int(x) for x in re.findall(r'\d+', m_.group(1))]; cs = re.findall(r'(\d+)\s*-\s*(\d+)', m_.group(2))
        if len(fs) == len(cs): return [(int(a), int(b), f) for (a, b), f in zip(cs, fs)]
    if pr: return [(int(a.replace(' ', '')), int(b.replace(' ', '')), int(c)) for a, b, c in pr]
    pr = re.findall(r'(\d[\d ]*)\s*-\s*(\d[\d ]*) has (\d+)', t)
    if pr: return [(int(a.replace(' ', '')), int(b.replace(' ', '')), int(c)) for a, b, c in pr]
    cl = re.findall(r'(\d[\d ]*)\s*-\s*(\d[\d ]*)', t.split('requenc')[0] if 'requenc' in t else t)
    fr = re.findall(r'(?:frequencies|have frequencies)\D+([\d, and]+)', t)
    if cl and fr:
        fs = [int(x) for x in re.findall(r'\d+', fr[0])]
        if len(fs) == len(cl): return [(int(a.replace(' ', '')), int(b.replace(' ', '')), f) for (a, b), f in zip(cl, fs)]
    return None
def dash(c): return '%d–%d' % (c[0], c[1])
def hist_ops(cl, X0=180, Y0=410, W0=900, H0=210, hi=None, col=BL):
    mx = max(c[2] for c in cl); bw = W0 / float(len(cl)); ops = [seg((X0, Y0), (X0 + W0, Y0)), seg((X0, Y0), (X0, Y0 - H0 - 30))]
    for i, c in enumerate(cl):
        h = H0 * c[2] / float(mx); cc = PK if hi == i else col
        ops += [BX(X0 + i * bw, Y0 - h, bw, h, cc), W(str(c[2]), X0 + i * bw + bw / 2, Y0 - h - 12, s=28, c=Y, k='center'), W(dash(c), X0 + i * bw + bw / 2, Y0 + 34, s=26, c=GY, k='center')]
    return ops
def read_grouped(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '5-1'): return None
    tt = norm(q); at = ans or ''
    joined = (at + ' ' + ' '.join(s if isinstance(s, str) else s[0] for s in steps)).replace('–', '-')
    cl = classes_in(q)
    if cl and re.search(r'modal class', tt):
        i = max(range(len(cl)), key=lambda j: cl[j][2]); top = cl[i]
        if '%d-%d' % (top[0], top[1]) in joined.replace(' ', '') or dash(top) in at:
            st = [('Step 1. Draw a bar for each class. The height of a bar is its frequency.', [hist_ops(cl)]),
                  ('Step 2. The modal class is the class with the highest frequency, the tallest bar: %s with %d.' % (dash(top), top[2]), [hist_ops(cl, hi=i), W('modal class = %s' % dash(top), 640, 480, s=38, c=PK, k='center')])]
            return autofit(seq('The modal class', [(say(a_), o) for a_, o in st]))
    if cl and re.search(r'[Ff]ind the mean|mean (?:milk|mass|yield)', tt) and len(cl) <= 5:
        mids = [(c[0] + c[1]) / 2.0 for c in cl]; fx_ = [m_ * c[2] for m_, c in zip(mids, cl)]; N = sum(c[2] for c in cl); mean = sum(fx_) / N
        if not has(ans, mean, 0.06): return None
        colx = (210, 440, 640, 860); ys = 50; y0 = 160
        head = ['class', 'midpoint x', 'f', 'f × x']
        rows0 = [[dash(c), '', str(c[2]), ''] for c in cl]
        st = [('Step 1. Draw a table. Write each class and its frequency f.', [table2(rows0, colx, y0, ys, s=32, head=head)]),
              ('Step 2. Find the midpoint of each class: (lowest + highest) ÷ 2. For %s it is %s.' % (dash(cl[0]), _n(mids[0])), [[W(_n(m_), colx[1], y0 + 44 + i * ys, s=32, c=OR, k='center') for i, m_ in enumerate(mids)]]),
              ('Step 3. Multiply the midpoint by the frequency in each row: f × x.', [[W(_n(v), colx[3], y0 + 44 + i * ys, s=32, c=GR, k='center') for i, v in enumerate(fx_)]]),
              ('Step 4. Add up the f column and the f × x column: total f = %d, total fx = %s. Mean = %s ÷ %d = %s.' % (N, _n(sum(fx_)), _n(sum(fx_)), N, _n(round(mean, 2))), [seg((colx[0] - 90, y0 + 22 + (len(cl) + 0) * ys), (colx[3] + 90, y0 + 22 + len(cl) * ys), GY), W(str(N), colx[2], y0 + 44 + len(cl) * ys, s=32, c=Y, k='center'), W(_n(sum(fx_)), colx[3], y0 + 44 + len(cl) * ys, s=32, c=Y, k='center'), W('mean = %s' % _n(round(mean, 2)), 640, y0 + 120 + len(cl) * ys, s=38, c=PK, k='center')])]
        return autofit(seq('The mean from a grouped table', [(say(a_), o) for a_, o in st]))
    if cl and re.search(r'median', tt) and len(cl) <= 5:
        N = sum(c[2] for c in cl); half = N / 2.0; cum = 0; mc = None; cfs = []
        for c in cl:
            cum += c[2]; cfs.append(cum)
            if mc is None and cum >= half: mc = c
        if mc and (dash(mc) in at or ('%d-%d' % (mc[0], mc[1])) in joined.replace(' ', '') or '%d–%d' % (mc[0], mc[1]) in joined):
            colx = (260, 560, 860); ys = 54; y0 = 160; rows0 = [[dash(c), str(c[2]), ''] for c in cl]
            st = [('Step 1. Write each class with its frequency f.', [table2(rows0, colx, y0, ys, s=32, head=['class', 'f', 'cumulative f'])]),
                  ('Step 2. Add as you go down to get the cumulative frequency: %s.' % ', '.join(str(x) for x in cfs), [[W(str(v), colx[2], y0 + 44 + i * ys, s=32, c=GR, k='center') for i, v in enumerate(cfs)]]),
                  ('Step 3. The total is %d, so the middle is the %s-th value (%d ÷ 2). The first cumulative frequency of %s or more is %d, in the class %s.' % (N, _n(half), N, _n(half), cfs[cl.index(mc)], dash(mc)), [BX(colx[0] - 110, y0 + 44 + cl.index(mc) * ys - 36, colx[2] - colx[0] + 220, 50, PK), W('median class = %s' % dash(mc), 640, y0 + 120 + len(cl) * ys, s=38, c=PK, k='center')])]
            return autofit(seq('The median class', [(say(a_), o) for a_, o in st]))
    m = re.search(r'(?:run|range)s? from (\d+)(?: cm)? to (\d+)(?: cm)?.{0,70}?(?:about|for) (\d+) classes', tt)
    if m:
        a, b, n = int(m.group(1)), int(m.group(2)), int(m.group(3)); raw = (b - a) / float(n)
        cand = sorted({int(math.ceil(raw)), int(math.ceil(raw / 5.0) * 5), int(math.ceil(raw / 10.0) * 10)})
        w = next((x for x in cand if has(ans, x)), None)
        if w:
            start = (a // w) * w; X0, X1, Y0 = 150, 1130, 320; k = len(range(start, b + 1, w)); hi_ = start + k * w; P = lambda v: X0 + (X1 - X0) * (v - start) / float(hi_ - start)
            st = [('Step 1. The data run from %d (smallest) to %d (largest). The range is %d − %d = %d.' % (a, b, b, a, b - a), [seg((X0, Y0), (X1, Y0)), dot((P(a), Y0), OR, 10), dot((P(b), Y0), OR, 10), W(str(a), P(a), Y0 - 40, s=30, c=OR, k='center'), W(str(b), P(b), Y0 - 40, s=30, c=OR, k='center')]),
                  ('Step 2. Divide the range by the number of classes: %d ÷ %d = %s. Choose a neat width near it: %d.' % (b - a, n, _n(round(raw, 1)), w), [W('%d ÷ %d ≈ %s → width %d' % (b - a, n, _n(round(raw, 1)), w), 640, 420, s=36, c=PK, k='center')]),
                  ('Step 3. Mark the class boundaries every %d from %d: %s, …' % (w, start, ', '.join('%d' % v for v in range(start, min(start + 4 * w, hi_ + 1), w))), [[LN((P(v), Y0 - 16), (P(v), Y0 + 16), WH, width=3) for v in range(start, hi_ + 1, w)], [W(str(v), P(v), Y0 + 52, s=24, c=GY, k='center') for v in range(start, hi_ + 1, w)]])]
            return autofit(seq('Choosing a class width', [(say(a_), o) for a_, o in st]))
    return None

def tally_ops(x, y, k, col=WH):
    ops = []; g = 0
    while k > 0:
        n = min(5, k); k -= n
        for j in range(min(n, 4)): ops.append(LN((x + g * 66 + j * 12, y - 18), (x + g * 66 + j * 12, y + 12), col, width=3))
        if n == 5: ops.append(LN((x + g * 66 - 6, y + 8), (x + g * 66 + 48, y - 14), col, width=3))
        g += 1
    return ops
def read_tally(grade, mid, t, q, steps, ans):
    if (grade, mid) not in ((9, '5-1'), (8, '5-1')): return None
    tt = norm(q)
    m = re.search(r'(?:width|classes of width)\s*(\d+)(?: starting at (\d+))?[^:]*:\s*([\d, ]+)', tt) or re.search(r'[Gg]roup these[^:]*width (\d+)[^:]*:\s*([\d, ]+)', tt)
    m2 = re.search(r':\s*([\d, ]+)\.\s*Make a (?:frequency )?table (?:with )?(?:a )?(?:class )?width (\d+)(?: starting at (\d+))?', tt)
    if m2 and grade == 9:
        w = int(m2.group(2)); data = [int(x) for x in re.findall(r'\d+', m2.group(1))]; m = m2
    elif m and grade == 9:
        w = int(m.group(1)); data = [int(x) for x in re.findall(r'\d+', m.group(m.lastindex))]
    if m and grade == 9:
        if len(data) < 6 or len(data) > 30: return None
        start = int(m.group(3)) if (m is m2 and m2.group(3)) else (int(m.group(2)) if (m is not m2 and m.lastindex == 3 and m.group(2)) else (min(data) // w) * w)
        cls = []; lo = start
        while lo <= max(data): cls.append((lo, lo + w - 1)); lo += w
        if len(cls) > 6: return None
        fr = [sum(1 for d in data if c[0] <= d <= c[1]) for c in cls]
        colx = (240, 640, 1000); ys = 54; y0 = 150
        rows = [[dash(c), '', ''] for c in cls]
        st = [('Step 1. Make a table with the classes of width %d: %s, …' % (w, ', '.join(dash(c) for c in cls[:3])), [table2(rows, colx, y0, ys, s=32, head=['class', 'tally', 'frequency'])])]
        st.append(('Step 2. Go through the data one value at a time and make a tally mark in the class it belongs to.', [[tally_ops(colx[1] - 100, y0 + 44 + i * ys, f_, OR) for i, f_ in enumerate(fr)]]))
        st.append(('Step 3. Count the tally marks in each row to get the frequency. The frequencies add up to %d, the number of values.' % len(data), [[W(str(f_), colx[2], y0 + 44 + i * ys, s=32, c=GR, k='center') for i, f_ in enumerate(fr)], W('total = %d' % sum(fr), 640, y0 + 80 + len(cls) * ys, s=36, c=PK, k='center')]))
        return autofit(seq('A grouped frequency table', [(say(a_), o) for a_, o in st]))
    cl = classes_in(q)
    if cl and re.search(r'missing frequency|total is (\d+)', tt) and 'f' in tt:
        return None
    return None

# ------------------------------------------------------------------ comparing, opposites, charts from labelled values, frequency tables from a list
def read_compare(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '1-1') or t != 2: return None
    tt = norm(q); f = lambda x: str(int(x)).replace('-', M_)
    m = re.search(r'[Ww]hich is (greater|smaller|less|bigger),?\s*(-?\d+) or (-?\d+)', tt)
    if m:
        a, b = int(m.group(2)), int(m.group(3)); lo, hi = min(a, b, 0) - 1, max(a, b, 0) + 1
        P, base = axis_ops(lo, hi, 1)
        big = max(a, b)
        st = [('Step 1. Draw a number line and mark %s and %s.' % (f(a), f(b)), [base, dot((P(a), 330), OR, 10), dot((P(b), 330), BL, 10), W(f(a), P(a), 280, s=36, c=OR, k='center'), W(f(b), P(b), 280, s=36, c=BL, k='center')]),
              ('Step 2. A number further to the RIGHT is greater. %s is to the right of %s, so %s is greater than %s.' % (f(big), f(min(a, b)), f(big), f(min(a, b))), [AR((P(min(a, b)), 400), (P(big), 400), GR, width=5), W('%s > %s' % (f(big), f(min(a, b))), 640, 450, s=44, c=PK, k='center')])]
        return autofit(seq('Comparing two integers', [(say(a_), o) for a_, o in st]))
    m = re.search(r'opposite of ((?:-?\d+(?:, | and )?)+)', tt)
    if m:
        v = [int(x) for x in re.findall(r'-?\d+', m.group(1))]
        if not v or len(v) > 4 or any(abs(x) > 12 for x in v): return None
        r = max(abs(x) for x in v + [1]) + 1; P, base = axis_ops(-r, r, 1)
        cols = [PK, OR, GR, BL]
        st = [('Step 1. Draw a number line with 0 in the middle. The opposite of a number is the same distance from 0 on the other side.', [base])]
        for i, x in enumerate(v):
            st.append(('Step %d. %s is %d space%s from 0, so its opposite %s is %d space%s on the other side of 0.' % (i + 2, f(x), abs(x), '' if abs(x) == 1 else 's', f(-x), abs(x), '' if abs(x) == 1 else 's'), [dot((P(x), 330), cols[i], 10), dot((P(-x), 330), cols[i], 10), W(f(x), P(x), 280, s=32, c=cols[i], k='center'), W(f(-x), P(-x), 280 if x else 250, s=32, c=cols[i], k='center')] + ([AR((P(x), 300), (P(-x), 300), cols[i], ctrl=(P(0), 200), width=4)] if x else [])))
        return autofit(seq('Opposites on a number line', [(say(a_), o) for a_, o in st]))
    return None
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def read_chart(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '5-1'): return None
    tt = norm(q)
    if re.search(r'pictogram', tt): return None
    seg_ = tt.split(':', 1)
    if len(seg_) < 2: return None
    body = re.split(r'\. ', seg_[1])[0]
    pr = []
    if re.search(r'Monday to Friday', seg_[0]):
        vals = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', body)]
        if 3 <= len(vals) <= 7: pr = list(zip(DAYS[:len(vals)], vals))
    else:
        for piece in body.split(','):
            m = re.match(r'\s*(?:and )?([A-Za-z0-9 .]+?)\s+(\d+(?:\.\d+)?)\s*(?:mm|\xb0|cm|kg|C)?\s*$', piece.strip())
            if not m: pr = []; break
            pr.append((m.group(1).strip(), float(m.group(2))))
    if len(pr) < 3 or len(pr) > 8: return None
    line = bool(re.search(r'line graph|Temperatures', tt)); X0, Y0, hh = 200, 420, 220; mx = max(v for _, v in pr); k = hh / mx; bw = min(110, 800 / len(pr) - 30); gap = bw + 30
    st = [('Step 1. Draw the axes. Write the items along the bottom and number the side up to %s.' % _n(mx), [seg((X0, Y0), (X0 + len(pr) * gap + 20, Y0)), seg((X0, Y0), (X0, Y0 - hh - 30)), [W(a, X0 + 14 + i * gap + bw / 2, Y0 + 34, s=24 if len(a) > 8 else 28, c=GY, k='center') for i, (a, _) in enumerate(pr)], W(_n(mx), X0 - 30, Y0 - mx * k + 8, s=24, c=GY, k='center')])]
    if line:
        pts = [(X0 + 14 + i * gap + bw / 2, Y0 - v * k) for i, (_, v) in enumerate(pr)]
        st.append(('Step 2. Plot a point for each value: go along to the item and up to its value.', [[dot(p_, OR, 9) for p_ in pts], [W(_n(v), pts[i][0], pts[i][1] - 20, s=26, c=Y, k='center') for i, (_, v) in enumerate(pr)]]))
        st.append(('Step 3. Join the points with straight lines. Where the line goes up steeply the value rose most.', [[seg(pts[i], pts[i + 1], GR, 5) for i in range(len(pts) - 1)]]))
    else:
        for i, (a, v) in enumerate(pr):
            st.append(('Step %d. %s: draw a bar %s units high.' % (i + 2, a, _n(v)), [BX(X0 + 14 + i * gap, Y0 - v * k, bw, v * k, [BL, OR, GR, PK][i % 4]), W(_n(v), X0 + 14 + i * gap + bw / 2, Y0 - v * k - 12, s=26, c=Y, k='center')]))
        top = max(pr, key=lambda x: x[1])
        st.append(('The tallest bar is %s with %s. The total of all the bars is %s.' % (top[0], _n(top[1]), _n(sum(v for _, v in pr))), [W('total = %s' % _n(sum(v for _, v in pr)), 640, 486, s=32, c=PK, k='center')]))
    if len(st) > 9: return None
    return autofit(seq('A line graph' if line else 'A bar graph', [(say(a_), o) for a_, o in st]))
def read_freq_list(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '5-1') or t != 1: return None
    tt = norm(q)
    m = re.search(r':\s*([\d, ]+)\.\s*(?:Make|Complete|Write|Draw|Find)', tt)
    if not m or not re.search(r'frequency|tally', tt): return None
    data = [int(x) for x in re.findall(r'\d+', m.group(1))]
    vals = sorted(set(data))
    if len(data) < 8 or len(data) > 30 or len(vals) > 7: return None
    fr = [data.count(v) for v in vals]; colx = (300, 640, 980); ys = 52; y0 = 150
    rows = [[str(v), '', ''] for v in vals]
    st = [('Step 1. Make a table with the different values in the first column: %s.' % ', '.join(map(str, vals)), [table2(rows, colx, y0, ys, s=32, head=['value', 'tally', 'frequency'])]),
          ('Step 2. Go through the list one value at a time and make a tally mark in the row of that value. Cross every fifth mark.', [[tally_ops(colx[1] - 100, y0 + 44 + i * ys, f_, OR) for i, f_ in enumerate(fr)]]),
          ('Step 3. Count the tally marks to get each frequency. Check that the total is %d, the number of values in the list.' % len(data), [[W(str(f_), colx[2], y0 + 44 + i * ys, s=32, c=GR, k='center') for i, f_ in enumerate(fr)], W('total = %d' % sum(fr), 640, y0 + 80 + len(vals) * ys, s=36, c=PK, k='center')])]
    return autofit(seq('A frequency table from a list', [(say(a_), o) for a_, o in st]))
def read_fill_table(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '5-1') or t != 2: return None
    tt = norm(q).replace('–', '-')
    m = re.search(r'frequencies ([\d, andf]+) for the classes ((?:\d+\s*-\s*\d+[, and]*)+)', tt) or re.search(r'classes ((?:\d+\s*-\s*\d+[, and]*)+) have frequencies ([\d, andf]+)\.', tt)
    if not m: return None
    if tt.index('classes') < tt.index('frequencies'): cs_t, fs_t = m.group(1), m.group(2)
    else: fs_t, cs_t = m.group(1), m.group(2)
    cs = re.findall(r'(\d+)\s*-\s*(\d+)', cs_t); fs = re.findall(r'\d+|f', fs_t)
    if len(cs) != len(fs) or len(cs) > 6: return None
    tot = re.search(r'total is (\d+)', tt)
    miss = 'f' in fs
    known = [int(x) for x in fs if x != 'f']
    if miss:
        if not tot: return None
        fv = int(tot.group(1)) - sum(known)
        if not has(ans, fv): return None
    else: fv = None
    colx = (330, 760); ys = 52; y0 = 160
    rows = [['%s–%s' % c, ('f' if x == 'f' else x)] for c, x in zip(cs, fs)]
    tot_v = sum(known) + (fv or 0)
    st = [('Step 1. Write each class and its frequency in a table.', [table2(rows, colx, y0, ys, s=34, head=['class', 'frequency'])])]
    if miss:
        i = fs.index('f')
        st.append(('Step 2. The total is %s. The known frequencies add up to %s, so f = %s − %s = %d.' % (tot.group(1), ' + '.join(str(x) for x in known) + ' = ' + str(sum(known)), tot.group(1), sum(known), fv), [W(str(fv), colx[1], y0 + 44 + i * ys, s=34, c=GR, k='center'), BX(colx[1] - 40, y0 + 44 + i * ys - 36, 80, 50, GR)]))
    st.append(('Step %d. Add the frequencies to get the total: %s = %d.' % (len(st) + 1, ' + '.join(str(x) for x in (known if not miss else [int(v) if v != 'f' else fv for v in fs])), tot_v), [seg((colx[0] - 120, y0 + 24 + len(cs) * ys), (colx[1] + 100, y0 + 24 + len(cs) * ys), GY), W('total = %d' % tot_v, 640, y0 + 62 + len(cs) * ys, s=36, c=PK, k='center')]))
    return autofit(seq('A frequency table with a total', [(say(a_), o) for a_, o in st]))

READERS = [read_order, read_moves, read_gap, read_order_ints, read_compare, read_recip, read_fracdec, read_recur_frac, read_round, read_stdform, read_squares, read_rate, read_ratio2, read_proportion, read_percent, read_convert, read_money2, read_errors, read_grouped, read_tally, read_chart, read_freq_list, read_fill_table]


if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.'); sys.path.insert(0, os.path.join(HERE, 'maths8')); import worked9, worked8
    only = os.environ.get('ONLY'); tot = {}
    for g, W_ in ((9, worked9.WORKED), (8, worked8.WORKED)):
        for (mid, t), exs in sorted(W_.items()):
            for k, (q, st, a) in enumerate(exs):
                bd = None
                for r in READERS:
                    try: bd = r(g, mid, t, q, st, a)
                    except Exception as e: print('EXC', g, mid, t, k, r.__name__, repr(e)[:100]); bd = None
                    if bd: break
                n = tot.setdefault((g, mid), [0, 0]); n[1] += 1
                if bd:
                    n[0] += 1
                    if not only or only == '%d_%s' % (g, mid): render(bd, os.path.join(out, 'g6_%d_%s_%d_%d' % (g, mid.replace('-', ''), t, k)))
    for key, (a, b) in sorted(tot.items()):
        if a: print(key, a, '/', b)
