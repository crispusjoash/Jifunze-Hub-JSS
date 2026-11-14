"""Grade 7 only drawn worked examples (see figboard7.py): place value and number words, factor trees, GCD and LCM, angles, polygons, the Pythagorean relationship,
drawing angles with a protractor, constructions, circles, pie charts, pictographs, line and travel graphs and unit changes.  Readers return a board or None."""
import re, math, sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths8')); sys.path.insert(0, os.path.join(HERE, 'maths'))
from mathdraw import *
import instruments as I
from figboard3 import norm, _n
M_ = '−'
FIL = ['rgba(120,170,255,.35)', 'rgba(255,170,90,.35)', 'rgba(120,230,150,.35)', 'rgba(255,130,200,.35)', 'rgba(200,160,255,.35)', 'rgba(255,230,120,.35)']
COLS = [BL, OR, GR, PK, PU, Y]
def N(s): return float(str(s).replace(' ', '').replace(',', ''))

# ------------------------------------------------------------------ place value and number words
NAMES = ['hundred millions', 'ten millions', 'millions', 'hundred thousands', 'ten thousands', 'thousands', 'hundreds', 'tens', 'ones']
SHORT = ['HM', 'TM', 'M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O']
def place_board(s, digit=None):
    ds = [c for c in s if c.isdigit()]; n = len(ds); k0 = 9 - n; cw = 110; x0 = 640 - cw * n / 2
    hd = []; cells = []; dg = []
    for i, d in enumerate(ds):
        x = x0 + i * cw; hd.append(W(SHORT[k0 + i], x + cw / 2, 205, s=30, c=Y, k='center')); cells.append(BX(x, 225, cw, 100, BL if ((n - 1 - i) // 3) % 2 == 0 else OR))
        dg.append(W(d, x + cw / 2, 295, s=60, c=WH, k='center'))
    st = [('Step 1. Draw a table with one column for each place. From the right the places are ones, tens, hundreds, thousands, ten thousands, hundred thousands, millions and so on.', hd + cells),
          ('Step 2. Write the digits of %s in the table, one digit in each column.' % s, dg)]
    if digit is not None and str(digit) in ds:
        i = ds.index(str(digit)); x = x0 + i * cw; pv = 10 ** (n - 1 - i)
        st.append(('Step 3. The digit %s is in the %s column, so its place value is %s. Draw a ring round it.' % (digit, NAMES[k0 + i], format(pv, ',').replace(',', ' ')), [OV(x + cw / 2, 282, 44, 44, PK), W('place value = %s' % format(pv, ',').replace(',', ' '), 640, 390, s=36, c=PK, k='center')]))
        st.append(('Step 4. The total value is the digit times its place value: %s × %s = %s.' % (digit, format(pv, ',').replace(',', ' '), format(int(digit) * pv, ',').replace(',', ' ')),
                   [W('total value = %s × %s = %s' % (digit, format(pv, ',').replace(',', ' '), format(int(digit) * pv, ',').replace(',', ' ')), 640, 450, s=38, c=GR, k='center')]))
    return autofit(seq('Place value and total value', st))

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = ' ten twenty thirty forty fifty sixty seventy eighty ninety'.split(' ')
def w3(n):
    h, r = divmod(n, 100); p = []
    if h: p.append(ONES[h] + ' hundred')
    if r:
        if h: p.append('and')
        p.append(ONES[r] if r < 20 else TENS[r // 10] + ('-' + ONES[r % 10] if r % 10 else ''))
    return ' '.join(p)
def words(n):
    parts = []; names = ['', ' thousand', ' million', ' billion']; g = []
    while n: g.append(n % 1000); n //= 1000
    for i in range(len(g) - 1, -1, -1):
        if g[i]: parts.append(w3(g[i]) + names[i])
    if len(parts) > 1 and g[0] and g[0] < 100 and 'and' not in parts[-1]: parts[-1] = 'and ' + parts[-1]
    return ', '.join(parts).replace(', and ', ' and ')
def words_board(n):
    s = format(n, ',').replace(',', ' '); gs = s.split(' '); names = ['', 'thousand', 'million', 'billion']; k = len(gs)
    cw = 200; x0 = 640 - cw * k / 2; boxes = []; nums = []; nm = []
    for i, g in enumerate(gs):
        x = x0 + i * cw; boxes.append(BX(x + 10, 190, cw - 20, 90, COLS[i % 3])); nums.append(W(g, x + cw / 2, 255, s=54, c=WH, k='center')); nm.append((g, names[k - 1 - i], x + cw / 2))
    st = [('Step 1. Split the number %s into groups of three digits, starting from the right. Each group has a name: ones, thousand, million.' % s, boxes + nums)]
    for g, nme, x in nm:
        gi = int(g)
        if gi == 0: continue
        st.append(('Step %d. Read the group %s as "%s"%s.' % (len(st) + 1, g, w3(gi), (' and add the word ' + nme) if nme else ''), [W((w3(gi) + (' ' + nme if nme else '')), x, 330 + 46 * (len(st) % 3), s=26, c=GR, k='center')]))
    st.append(('Put the groups together: %s.' % words(n), [W(words(n), 640, 460, s=28, c=Y, k='center')]))
    return autofit(seq('Writing a number in words', st))
def read_numbers(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '1-1'): return None
    low = q
    if t in (1, 2) and re.search(r'place value', low) or t == 1:
        m = re.search(r'\d{1,3}(?: \d{3})+|\d{4,}', q)
        if m and re.search(r'digit', q):
            d = re.search(r'digit (\d)', q)
            return place_board(m.group(0), d.group(1) if d else None)
    if t == 2 and re.search(r'in words|as it would be written', q):
        m = re.search(r'(\d{1,3}(?: \d{3})+)', q)
        if m: return words_board(int(m.group(1).replace(' ', '')))
    return None

# ------------------------------------------------------------------ factor trees, GCD and LCM
def pf(n):
    out = []; p = 2
    while n > 1:
        while n % p == 0: out.append(p); n //= p
        p += 1
    return out
def idx(ps):
    from collections import Counter
    sup = {'2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸'}; c = Counter(ps); return ' × '.join('%d%s' % (p, sup.get(str(e), '^' + str(e)) if e > 1 else '') for p, e in sorted(c.items()))
def factor_tree(n):
    ps = pf(n); k = len(ps) - 1; X0 = 640 - 70 * k; Y0 = 135; dy = 62; cur = n; st = []; ops_all = []
    for i, p in enumerate(ps[:-1]):
        cx = X0 + i * 140; cy = Y0 + i * dy; m = cur // p
        why = {2: 'it is even', 3: 'the digits add up to a multiple of 3', 5: 'it ends in 5 or 0', 7: 'we try 7'}.get(p, 'we try %d' % p)
        ops = []
        if i == 0: ops.append(W(str(cur), cx, cy, s=44, c=Y, k='center'))
        ops += [LN((cx - 10, cy + 8), (cx - 60, cy + dy - 38), WH, width=3), LN((cx + 10, cy + 8), (cx + 60, cy + dy - 38), WH, width=3), W(str(p), cx - 70, cy + dy, s=44, c=GR, k='center'), OV(cx - 70, cy + dy - 14, 24, 24, GR),
                W(str(m), cx + 70, cy + dy, s=44, c=Y if m not in ps or i < k - 1 else GR, k='center')]
        st.append(('Step %d. %s is divisible by %d because %s. Divide: %d ÷ %d = %d. Draw two branches: %d is prime, so ring it; %d goes on.' % (i + 1, cur, p, why, cur, p, m, p, m) if i < k - 1 else
                   'Step %d. %s is divisible by %d: %d ÷ %d = %d. Both %d and %d are prime, so ring both. The tree has reached its ends.' % (i + 1, cur, p, cur, p, m, p, m), ops))
        cur = m
    last = X0 + (k - 1) * 140 + 70 if k >= 1 else 640; lyy = Y0 + k * dy
    if k >= 1: st[-1][1].append(OV(last, Y0 + (k - 1) * dy + dy - 14, 24, 24, GR))
    if k == 0: st = [('%d is a prime number: its only factors are 1 and %d.' % (n, n), [W(str(n), 640, 260, s=60, c=GR, k='center')])]
    else: st.append(('Collect all the ringed primes: %s. So %d = %s = %s.' % (' × '.join(str(p) for p in ps), n, ' × '.join(str(p) for p in ps), idx(ps)), [W('%d = %s' % (n, ' × '.join(str(p) for p in ps)), 640, lyy + 70, s=36, c=PK, k='center'), W('= %s' % idx(ps), 640, lyy + 120, s=36, c=PK, k='center')]))
    return autofit(seq('Prime factors by a factor tree', st))
def gcd_lcm_board(a, b):
    from collections import Counter
    pa, pb = Counter(pf(a)), Counter(pf(b)); allp = sorted(set(pa) | set(pb)); g = 1; l = 1
    for p in allp: g *= p ** min(pa[p], pb[p]); l *= p ** max(pa[p], pb[p])
    sa = idx(pf(a)); sb = idx(pf(b))
    return autofit(seq('GCD and LCM from prime factors', [
        ('Step 1. Write each number as a product of prime factors: %d = %s and %d = %s.' % (a, sa, b, sb), [W('%d = %s' % (a, sa), 640, 170, s=44, c=BL, k='center'), W('%d = %s' % (b, sb), 640, 240, s=44, c=OR, k='center')]),
        ('Step 2. Make a table of the primes. Write the index each number has for every prime: %s.' % '; '.join('%d: %d and %d' % (p, pa[p], pb[p]) for p in allp),
         [W('prime', 330, 320, s=30, c=Y, k='center'), W('in %d' % a, 520, 320, s=30, c=BL, k='center'), W('in %d' % b, 700, 320, s=30, c=OR, k='center'), W('lowest | highest', 940, 320, s=30, c=GY, k='center')] +
         [W(str(p), 330, 370 + 44 * i, s=34, c=Y, k='center') for i, p in enumerate(allp)] + [W(str(pa[p]), 520, 370 + 44 * i, s=34, c=BL, k='center') for i, p in enumerate(allp)] + [W(str(pb[p]), 700, 370 + 44 * i, s=34, c=OR, k='center') for i, p in enumerate(allp)] +
         [W('%d | %d' % (min(pa[p], pb[p]), max(pa[p], pb[p])), 940, 370 + 44 * i, s=34, c=GY, k='center') for i, p in enumerate(allp)]),
        ('Step 3. The GCD takes the LOWEST index of each prime: %s = %d. The LCM takes the HIGHEST index of every prime: %s = %d.' % (' × '.join('%d^%d' % (p, min(pa[p], pb[p])) for p in allp if min(pa[p], pb[p])), g, ' × '.join('%d^%d' % (p, max(pa[p], pb[p])) for p in allp), l),
         [W('GCD = %d     LCM = %d' % (g, l), 640, 470 if len(allp) < 3 else 500, s=40, c=GR, k='center')]),
        ('Check: GCD × LCM = %d × %d = %d, and %d × %d = %d. They are equal.' % (g, l, g * l, a, b, a * b), [W('%d × %d = %d = %d × %d' % (g, l, g * l, a, b), 640, 120, s=32, c=Y, k='center')])]))
def read_factors(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '1-2'): return None
    if t == 2:
        m = re.search(r'(?:Express|Write|Use prime factors to show that)\s+(\d+)', q) or re.search(r'(\d+) (?:as a product|is a perfect)', q)
        if m and 4 <= int(m.group(1)) <= 400: return factor_tree(int(m.group(1)))
    if t == 3:
        m = re.search(r'GCD and the LCM of (\d+) and (\d+)', q)
        if m: return gcd_lcm_board(int(m.group(1)), int(m.group(2)))
    return None

# ------------------------------------------------------------------ angles
def _arc_lab(O, r, a0, a1, col, text, rr=None):
    m = (a0 + a1) / 2.0; p = pol(O, rr or r + 34, m); return [arc(O, r, a0, a1, col), lab(text, p, 0, 12, col, 32)]
def line_board(a):
    O = (640, 400); A = pol(O, 330, a)
    return autofit(seq('Angles on a straight line', [
        ('Step 1. Draw a straight line with a ruler and mark a point O on it. A straight line is half a turn, which is 180 degrees.', [seg((240, 400), (1040, 400), WH, 5), named('O', O, 0, 40)]),
        ('Step 2. Draw a ray from O that makes an angle of %s degrees with the line. Mark that angle.' % _n(a), [seg(O, A, BL, 5)] + _arc_lab(O, 70, 0, a, OR, '%s°' % _n(a), 105)),
        ('Step 3. The line and the ray make another angle on the other side. Call it x and mark it.', _arc_lab(O, 70, a, 180, GR, 'x', 105)),
        ('Step 4. Angles on a straight line add up to 180 degrees, so %s + x = 180 and x = 180 − %s = %s degrees.' % (_n(a), _n(a), _n(180 - a)), [W('%s + x = 180' % _n(a), 330, 150, s=40, c=Y, k='center'), W('x = 180 − %s = %s°' % (_n(a), _n(180 - a)), 330, 205, s=40, c=PK, k='center')])]))
def point_board(known):
    O = (640, 320); tot = sum(known); x = 360 - tot; angs = [0]
    for k in known + [x]: angs.append(angs[-1] + k)
    st = [('Step 1. Mark a point O. Angles that fill the whole space round a point make one full turn, which is 360 degrees.', [named('O', O, 0, 40)])]
    for i, k in enumerate(known): st.append(('Step %d. Draw the next ray and mark the angle of %s degrees.' % (i + 2, _n(k)), [seg(O, pol(O, 210, angs[i]), BL, 5), seg(O, pol(O, 210, angs[i + 1]), BL, 5)] + _arc_lab(O, 40 + 15 * i, angs[i], angs[i + 1], COLS[i % 5], '%s°' % _n(k), 72 + 28 * i)))
    st.append(('Step %d. The angle left over is x. Angles at a point add up to 360 degrees: %s + x = 360, so x = 360 − %s = %s degrees.' % (len(known) + 2, ' + '.join(_n(k) for k in known), _n(tot), _n(x)),
               _arc_lab(O, 60, angs[-2], angs[-1], GR, 'x', 100) + [W('%s + x = 360' % ' + '.join(_n(k) for k in known), 1000, 150, s=32, c=Y, k='center'), W('x = %s°' % _n(x), 1000, 200, s=38, c=PK, k='center')]))
    return autofit(seq('Angles at a point', st))
def cross_board(ea, eb, xv, ans):
    O = (640, 330); A = math.radians(32)
    def ev(e): return eval(e.replace('x', '*%s' % xv).replace('−', '-').replace('*', '*', 1) if False else re.sub(r'(\d)x', r'\1*x', e).replace('x', str(xv)).replace('−', '-'))
    ang = ev(ea)
    return autofit(seq('Vertically opposite angles', [
        ('Step 1. Draw two straight lines that cross at a point. Four angles are made. The angles facing each other are vertically opposite angles.', [seg(pol(O, 280, 32), pol(O, 280, 212), WH, 5), seg(pol(O, 280, 122), pol(O, 280, 302), WH, 5), dot(O)]),
        ('Step 2. Write the expression %s° in one angle and %s° in the angle opposite it.' % (ea, eb), [W('%s°' % ea, 880, 300, s=36, c=BL, k='center'), W('%s°' % eb, 400, 380, s=36, c=OR, k='center')]),
        ('Step 3. Vertically opposite angles are equal, so %s = %s. Solve it: x = %s.' % (ea, eb, _n(xv)), [W('%s = %s' % (ea, eb), 640, 130, s=38, c=Y, k='center'), W('x = %s' % _n(xv), 640, 180, s=40, c=PK, k='center')]),
        ('Step 4. Put x back: %s = %s degrees. The opposite angle is also %s degrees.' % (ea, _n(ang), _n(ang)), [W('angle = %s°' % _n(ang), 1000, 330, s=40, c=GR, k='center')])]))
def transversal_board(l1, l2, rel):
    P1 = (520, 200); P2 = (720, 420); tx = lambda y: 520 + (y - 200) * 200.0 / 220
    pos = {'corresponding': ((600, 175), (800, 395)), 'alternate': ((595, 225), (650, 395)), 'co-interior': ((595, 225), (800, 395))}
    nm = {'corresponding': 'Corresponding angles (an F shape)', 'alternate': 'Alternate angles (a Z shape)', 'co-interior': 'Co-interior angles (a C shape)'}
    rule = {'corresponding': 'equal', 'alternate': 'equal', 'co-interior': 'add up to 180°'}[rel]
    return autofit(seq('Parallel lines and a transversal', [
        ('Step 1. Draw two parallel lines. Mark each with arrows. Draw a transversal: a straight line that cuts across both.', [seg((200, 200), (1000, 200), BL, 5), seg((200, 420), (1000, 420), BL, 5), seg((430, 520), (780, 100), WH, 5), W('>', 960, 190, s=34, c=BL, k='center'), W('>', 960, 410, s=34, c=BL, k='center')]),
        ('Step 2. Mark the angle %s° at the top line, and the angle %s° at the bottom line. They are %s angles.' % (l1, l2, rel), [W('%s°' % l1, pos[rel][0][0], pos[rel][0][1], s=34, c=OR, k='center'), W('%s°' % l2, pos[rel][1][0], pos[rel][1][1], s=34, c=GR, k='center')]),
        ('Step 3. %s: they %s. So %s %s %s.' % (nm[rel], rule, l1, '=' if rel != 'co-interior' else '+', l2 + (' = 180' if rel == 'co-interior' else '')), [W(('%s = %s' % (l1, l2)) if rel != 'co-interior' else '%s + %s = 180' % (l1, l2), 1000, 520 if False else 130, s=34, c=Y, k='center')])]))
def transversal_numbers(a):
    O1 = (560, 200); O2 = (720, 420)
    return autofit(seq('Angles on a transversal', [
        ('Step 1. Draw two parallel lines (mark them with arrows) and a transversal that cuts across both. Eight angles are made.', [seg((200, 200), (1000, 200), BL, 5), seg((200, 420), (1000, 420), BL, 5), seg((430, 520), (780, 100), WH, 5), W('>', 960, 190, s=34, c=BL, k='center'), W('>', 960, 410, s=34, c=BL, k='center')]),
        ('Step 2. Mark the given angle of %s degrees at the top line.' % _n(a), [W('%s°' % _n(a), 640, 180, s=34, c=OR, k='center'), arc(O1, 40, 0, 58, OR)]),
        ('Step 3. The corresponding angle at the bottom line is in the same position, so it is also %s degrees.' % _n(a), [W('%s°' % _n(a), 800, 400, s=34, c=GR, k='center')]),
        ('Step 4. The alternate angle is on the other side of the transversal inside the lines: %s degrees. The co-interior angle is next to it on the same side: 180 − %s = %s degrees.' % (_n(a), _n(a), _n(180 - a)), [W('%s°' % _n(a), 640, 450, s=34, c=PK, k='center'), W('%s°' % _n(180 - a), 790, 450, s=34, c=Y, k='center')])]))
def para_board(a):
    A, B, C, D_ = (320, 440), (760, 440), (900, 200), (460, 200)
    return autofit(seq('Angles in a parallelogram', [
        ('Step 1. Draw a parallelogram ABCD: opposite sides are parallel and equal. Mark angle A as %s degrees.' % _n(a), [PG([A, B, C, D_], WH), named('A', A, -26, 30), named('B', B, 26, 30), named('C', C, 26, -14), named('D', D_, -26, -14), W('%s°' % _n(a), A[0] + 80, A[1] - 28, s=30, c=OR, k='center')]),
        ('Step 2. Opposite angles of a parallelogram are equal. So angle C = angle A = %s degrees.' % _n(a), [W('%s°' % _n(a), C[0] - 80, C[1] + 40, s=30, c=OR, k='center')]),
        ('Step 3. Neighbouring angles add up to 180 degrees. So angle B = 180 − %s = %s degrees, and angle D is also %s degrees.' % (_n(a), _n(180 - a), _n(180 - a)), [W('%s°' % _n(180 - a), B[0] - 80, B[1] - 28, s=30, c=GR, k='center'), W('%s°' % _n(180 - a), D_[0] + 80, D_[1] + 40, s=30, c=GR, k='center')]),
        ('Check: %s + %s + %s + %s = 360 degrees, the sum of the angles of any four-sided figure.' % (_n(a), _n(180 - a), _n(a), _n(180 - a)), [W('%s + %s + %s + %s = 360°' % (_n(a), _n(180 - a), _n(a), _n(180 - a)), 640, 520 if False else 130, s=34, c=Y, k='center')])]))
def polygon_board(n, kind='sum', ext=None):
    O = (640, 300); R = 170; pts = [pol(O, R, 90 - 360.0 * i / n) for i in range(n)]; nm = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon', 12: 'dodecagon'}.get(n, '%d-gon' % n)
    tri = [seg(pts[0], pts[i], OR, 3) for i in range(2, n - 1)]; S = (n - 2) * 180
    st = [('Step 1. Draw a %s with %d sides.' % (nm, n), [PG(pts, WH)]),
          ('Step 2. From one corner draw lines to the other corners. This splits the polygon into %d − 2 = %d triangles.' % (n, n - 2), tri + [dot(pts[0], Y)]),
          ('Step 3. Each triangle has angles that add up to 180 degrees, so the angles of the polygon add up to %d × 180 = %d degrees. The formula is (n − 2) × 180.' % (n - 2, S), [W('(%d − 2) × 180 = %d°' % (n, S), 1000, 160, s=34, c=Y, k='center')])]
    if kind in ('regular',): st.append(('Step 4. A regular polygon has equal angles. One interior angle = %d ÷ %d = %s degrees. Each exterior angle = 180 − %s = %s degrees, and %d × %s = 360.' % (S, n, _n(S / n), _n(S / n), _n(180 - S / n), n, _n(180 - S / n)),
                                       [W('one angle = %d ÷ %d = %s°' % (S, n, _n(S / n)), 1000, 230, s=32, c=GR, k='center'), W('exterior = %s°' % _n(180 - S / n), 1000, 290, s=32, c=PK, k='center')]))
    if kind == 'ext': pass
    return autofit(seq('Interior angles of a polygon', st))
def ext_board(e):
    n = int(round(360 / e)); O = (640, 300); R = 170; pts = [pol(O, R, 90 - 360.0 * i / n) for i in range(n)]
    return autofit(seq('Exterior angles and the number of sides', [
        ('Step 1. Draw the regular polygon and extend one side. The angle between the extended side and the next side is an exterior angle. Here it is %s degrees.' % _n(e), [PG(pts, WH), seg(pts[0], ext(pts[1], pts[0], 0.5), GY, 3), W('%s°' % _n(e), pts[0][0] + 80, pts[0][1] - 20, s=30, c=PK, k='center')]),
        ('Step 2. The exterior angles of any polygon add up to 360 degrees. All are equal here, so the number of sides = 360 ÷ %s.' % _n(e), [W('360 ÷ %s = %d' % (_n(e), n), 1000, 200, s=38, c=Y, k='center')]),
        ('The polygon has %d sides.' % n, [W('%d sides' % n, 1000, 280, s=44, c=GR, k='center')])]))
def read_angles(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '4-1'): return None
    qq = q.replace(M_, '-')
    if t == 1:
        m = re.search(r'straight line has angles x and (\d+)', qq)
        if m: return line_board(float(m.group(1)))
        m = re.search(r'round a point are ([\d°, and]+)x', qq.replace('°', ''))
        if m:
            ks = [float(x) for x in re.findall(r'\d+', m.group(1))]
            if ks: return point_board(ks)
        m = re.search(r'\(([^)]+)\)°.*?vertically opposite it is \(([^)]+)\)°', qq)
        mx = re.search(r'x = (\d+)', ans + ' ' + ' '.join(s if isinstance(s, str) else s[0] for s in steps))
        if m and mx: return cross_board(m.group(1).replace('-', M_), m.group(2).replace('-', M_), float(mx.group(1)), ans)
    if t == 2:
        m = re.search(r'One angle is (\d+)°', qq)
        if m and 'parallel' in qq: return transversal_numbers(float(m.group(1)))
        m = re.search(r'Co-interior angles are (\S+?)° and \((.+?)\)°', qq)
        if m: return transversal_board(m.group(1), '(%s)' % m.group(2).replace('-', M_), 'co-interior')
        m = re.search(r'Corresponding angles on parallel lines are \((.+?)\)° and (\d+)°', qq)
        if m: return transversal_board('(%s)' % m.group(1).replace('-', M_), m.group(2), 'corresponding')
    if t == 3:
        m = re.search(r'parallelogram ABCD angle A = (\d+)', qq)
        if m: return para_board(float(m.group(1)))
    if t == 4:
        names = {'triangle': 3, 'quadrilateral': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8, 'nonagon': 9, 'decagon': 10}
        for w, n_ in names.items():
            if w in qq.lower(): return polygon_board(n_, 'regular' if re.search(r'regular|one interior', qq) else 'sum')
        m = re.search(r'exterior angle of a regular polygon is (\d+)', qq)
        if m: return ext_board(float(m.group(1)))
    return None

# ------------------------------------------------------------------ the Pythagorean relationship
def sq_ops(P, Q, col, fill, label, third):
    """the square on the side P -> Q, drawn on the side away from the third corner of the triangle, with its area written inside"""
    dx, dy = Q[0] - P[0], Q[1] - P[1]; nx, ny = -dy, dx
    if nx * (third[0] - P[0]) + ny * (third[1] - P[1]) > 0: nx, ny = -nx, -ny
    R_, S_ = (Q[0] + nx, Q[1] + ny), (P[0] + nx, P[1] + ny); c = ((P[0] + R_[0]) / 2, (P[1] + R_[1]) / 2)
    return [PG([P, Q, R_, S_], col, fill), W(label, c[0], c[1] + 12, s=34, c=col, k='center')]
def pyth_board(a, b, c, find='c', names=('a', 'b', 'c'), unit='cm', check=False, title='The Pythagorean relationship'):
    if check:
        s = 150.0 / max(a, b, c); ok = abs(a * a + b * b - c * c) < 1e-6
        O = [(130, 380), (130 + a * s + 80, 380), (130 + a * s + b * s + 160, 380)]
        return autofit(seq(title, [
            ('Step 1. Draw a square on each side of the triangle. The squares have areas %s², %s² and %s² square %s.' % (_n(a), _n(b), _n(c), unit), [PG([(O[0][0], 380 - a * s), (O[0][0] + a * s, 380 - a * s), (O[0][0] + a * s, 380), (O[0][0], 380)], BL, FIL[0]), W('%s² = %s' % (_n(a), _n(a * a)), O[0][0] + a * s / 2, 380 - a * s / 2, s=30, c=BL, k='center'),
                  PG([(O[1][0], 380 - b * s), (O[1][0] + b * s, 380 - b * s), (O[1][0] + b * s, 380), (O[1][0], 380)], OR, FIL[1]), W('%s² = %s' % (_n(b), _n(b * b)), O[1][0] + b * s / 2, 380 - b * s / 2, s=30, c=OR, k='center'),
                  PG([(O[2][0], 380 - c * s), (O[2][0] + c * s, 380 - c * s), (O[2][0] + c * s, 380), (O[2][0], 380)], GR, FIL[2]), W('%s² = %s' % (_n(c), _n(c * c)), O[2][0] + c * s / 2, 380 - c * s / 2, s=30, c=GR, k='center')]),
            ('Step 2. Add the two smaller squares: %s + %s = %s. Compare with the biggest square: %s.' % (_n(a * a), _n(b * b), _n(a * a + b * b), _n(c * c)), [W('%s + %s = %s   and   %s² = %s' % (_n(a * a), _n(b * b), _n(a * a + b * b), _n(c), _n(c * c)), 640, 440, s=34, c=Y, k='center')]),
            ('%s So the triangle %s a right angle.' % ('The two sides agree: a² + b² = c².' if ok else 'The numbers are not equal: a² + b² is not c².', 'has' if ok else 'does NOT have'), [W('right-angled' if ok else 'not right-angled', 640, 490, s=38, c=GR if ok else RD, k='center')])]))
    s = 190.0 / max(a, b, c); A_ = (420, 220); B_ = (A_[0] + a * s, A_[1]); C_ = (A_[0], A_[1] + b * s) if False else (A_[0], A_[1] - b * s)
    A_ = (420, 300); B_ = (A_[0] + a * s, A_[1]); C_ = (A_[0], A_[1] - b * s)
    unk = {'a': 0, 'b': 1, 'c': 2}[find]; vals = [a, b, c]; lbl = [_n(v) if i != unk else '?' for i, v in enumerate(vals)]
    tri = [PG([A_, B_, C_], WH), RIGHT(A_[0], A_[1], 24, PK, 1, -1) if 'RIGHT' in globals() else LN(A_, A_), W('%s %s' % (lbl[0], unit), (A_[0] + B_[0]) / 2, A_[1] + 36, s=30, c=BL, k='center'), W('%s %s' % (lbl[1], unit), A_[0] - 70, (A_[1] + C_[1]) / 2, s=30, c=OR, k='center'),
           W('%s %s' % (lbl[2], unit), (B_[0] + C_[0]) / 2 + 60, (B_[1] + C_[1]) / 2 - 10, s=30, c=GR, k='center')]
    st = [('Step 1. Draw the right-angled triangle. The side opposite the right angle is the hypotenuse c. Write the known sides and put a ? on the one we want.', tri),
          ('Step 2. Draw a square on each side. The squares have areas a², b² and c². Pythagoras says: the two small squares together are as big as the square on the hypotenuse.', sq_ops(A_, B_, BL, FIL[0], 'a²', C_) + sq_ops(A_, C_, OR, FIL[1], 'b²', B_) + sq_ops(B_, C_, GR, FIL[2], 'c²', A_))]
    if find == 'c': st.append(('Step 3. a² + b² = c², so c² = %s² + %s² = %s + %s = %s, and c = √%s = %s %s.' % (_n(a), _n(b), _n(a * a), _n(b * b), _n(a * a + b * b), _n(a * a + b * b), _n(c), unit), [W('c² = %s + %s = %s' % (_n(a * a), _n(b * b), _n(a * a + b * b)), 1000, 130, s=32, c=Y, k='center'), W('c = %s %s' % (_n(c), unit), 1000, 190, s=38, c=PK, k='center')]))
    else:
        o_, k_ = (a, 'a') if find == 'b' else (b, 'b'); x_ = b if find == 'b' else a
        st.append(('Step 3. The unknown side is a shorter side: %s² = c² − %s² = %s − %s = %s, and %s = √%s = %s %s.' % (find, k_, _n(c * c), _n(o_ * o_), _n(c * c - o_ * o_), find, _n(c * c - o_ * o_), _n(x_), unit),
                   [W('%s² = %s − %s = %s' % (find, _n(c * c), _n(o_ * o_), _n(x_ * x_)), 1000, 130, s=32, c=Y, k='center'), W('%s = %s %s' % (find, _n(x_), unit), 1000, 190, s=38, c=PK, k='center')]))
    return autofit(seq(title, st))
def read_pyth(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '3-1'): return None
    qq = q.replace(M_, '-').replace(' cm', ' cm')
    if t == 2:
        m = re.search(r'sides (\d+) cm, (\d+) cm and (\d+) cm', qq)
        if m: a, b, c = (float(m.group(i)) for i in (1, 2, 3)); return pyth_board(a, b, c, check=True)
    if t == 3:
        m = re.search(r'shorter sides (\d+) cm and (\d+) cm', qq)
        if m: a, b = float(m.group(1)), float(m.group(2)); return pyth_board(a, b, math.hypot(a, b), 'c')
        m = re.search(r'hypotenuse (\d+) cm and one shorter side (\d+) cm', qq)
        if m: c, a = float(m.group(1)), float(m.group(2)); return pyth_board(a, math.sqrt(c * c - a * a), c, 'b')
        m = re.search(r'ladder (\d+(?:\.\d+)?) m.*?foot is (\d+(?:\.\d+)?) m', qq)
        if m: c, a = float(m.group(1)), float(m.group(2)); return pyth_board(a, math.sqrt(c * c - a * a), c, 'b', unit='m')
        m = re.search(r'(\d+) m long and (\d+) m wide', qq)
        if m and 'diagonal' in qq: a, b = float(m.group(1)), float(m.group(2)); return pyth_board(a, b, math.hypot(a, b), 'c', unit='m')
    return None
try:
    RIGHT
except NameError:
    def RIGHT(x, y, s, col, dx, dy): return PG([(x + dx * s, y), (x + dx * s, y + dy * s), (x, y + dy * s)], col, None, close=False)

# ------------------------------------------------------------------ drawing angles with a protractor
def protractor_board(deg):
    O = (360, 400); r = 190; A = pol(O, 330, deg)
    kind = 'acute' if deg < 90 else 'a right angle' if deg == 90 else 'obtuse'
    return autofit(seq('Drawing an angle with a protractor', [
        ('Step 1. Draw a straight base line with a ruler and mark the vertex O at its left end.', [seg((300, 400), (900, 400), WH, 5), named('O', O, -4, 40)], I.ruler((300, 400), (900, 400), 15, 40, side=1, width=36, label=False)),
        ('Step 2. Put the centre of the protractor on O and its 0 line along the base line. Find %s on the scale that starts from 0 on the base line, and make a small mark.' % _n(deg), [dot(pol(O, r, deg), PK, 7)], I.protractor(O, 0, r, mark=deg)),
        ('Step 3. Take the protractor away. Join O to the mark with the ruler and draw the arm.', [seg(O, A, OR, 5)], I.ruler(O, A, 8, 40, side=-1, width=36, label=False)),
        ('Step 4. Mark the angle with a small arc and write %s° in it. It is between %s, so it is %s.' % (_n(deg), '0° and 90°' if deg < 90 else '90° and 180°' if deg > 90 else '', kind), [arc(O, 70, 0, deg, GR), lab('%s°' % _n(deg), pol(O, 110, deg / 2.0), 0, 12, GR, 34), W(kind, 940, 200, s=36, c=Y, k='center')])]))

# ------------------------------------------------------------------ constructions: reuse the Grade 8 boards
def read_construct7(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '4-2'): return None
    import draw8_41 as C, figboard
    qq = q.replace(M_, '-'); low = qq.lower(); nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', qq)]
    if t == 1:
        m = re.search(r'angle of (\d+)°', qq)
        if m and re.search(r'protractor', low): return protractor_board(float(m.group(1)))
    if t == 2:
        m = re.search(r'[Bb]isect an angle of (\d+)°', qq)
        if m: return C.bisect_angle(int(m.group(1)))
        if re.search(r'60°.*30°', qq): return C.angle60_30()
        if re.search(r'90°.*45°', qq): return C.angle90_45()
    if t == 3:
        import draw8_41b
        m = re.search(r'angle of (\d+(?:\.\d+)?)°', qq)
        if m and float(m.group(1)) == 120: return C.angle120()
        if m and float(m.group(1)) in draw8_41b.RECIPES: return draw8_41b.angle_by(float(m.group(1)))
    if t == 4:
        m = re.search(r'sides (\d+(?:\.\d+)?) cm, (\d+(?:\.\d+)?) cm and (\d+(?:\.\d+)?) cm', qq)
        if m: a, b, c = (float(m.group(i)) for i in (1, 2, 3)); return C.triangle_sss(int(a) if a == int(a) else a, int(b) if b == int(b) else b, int(c) if c == int(c) else c, 45)
        m = re.search(r'equilateral triangle of sides? (\d+(?:\.\d+)?) cm', qq)
        if m: a = float(m.group(1)); return C.triangle_sss(int(a), int(a), int(a), 50)
        m = re.search(r'AB = (\d+(?:\.\d+)?) cm and AC = (\d+(?:\.\d+)?) cm and the angle at A equal to (\d+)', qq)
        if m: return C.triangle_sas(int(float(m.group(1))), int(float(m.group(2))), int(m.group(3)))
    if t == 5:
        m = re.search(r'regular hexagon of side (\d+(?:\.\d+)?) cm', qq)
        if m: return figboard.hexagon(float(m.group(1)))
        m = re.search(r'circle of radius (\d+(?:\.\d+)?) cm', qq)
        if m and 'concentric' not in low: return circle_board(float(m.group(1)))
        m = re.search(r'concentric circles with radii (\d+(?:\.\d+)?) cm and (\d+(?:\.\d+)?) cm', qq)
        if m: return concentric_board(float(m.group(1)), float(m.group(2)))
    return None
def circle_board(r):
    u = min(40, 200 // max(1, int(r))); R = r * u; O = (480, 300)
    return autofit(seq('Drawing a circle with compasses', [
        ('Step 1. Mark the centre O with a pencil dot. The centre is the one fixed point; every point on the circle is the same distance from it.', [named('O', O, 0, 40)]),
        ('Step 2. Open the compasses to %s cm. Hold the ruler against the needle and the pencil and check the opening.' % _n(r), [W('compasses opening = %s cm' % _n(r), O[0] + R + 150, O[1] + 100, s=28, c=Y, k='center')], I.ruler((O[0], O[1] + 120), (O[0] + R, O[1] + 120), max(2, int(r) + 1), u, side=1, width=30, label=True)),
        ('Step 3. Put the needle on O. Keep the opening the same and turn the pencil all the way round to draw the circle.', [CI(O[0], O[1], R, OR)], I.compasses(O, R, 40)),
        ('Step 4. Draw the radius from O to the circle (%s cm) and a diameter straight through O (%s cm). The diameter is twice the radius.' % (_n(r), _n(2 * r)), [seg(O, (O[0] + R * 0.7, O[1] - R * 0.7), PK, 4), seg((O[0] - R, O[1]), (O[0] + R, O[1]), GR, 4), W('r = %s cm' % _n(r), O[0] + R * 0.1, O[1] - R * 0.55, s=28, c=PK, k='center'), W('d = %s cm' % _n(2 * r), O[0], O[1] + 70, s=28, c=GR, k='center')])]))
def concentric_board(r1, r2):
    u = min(40, 200 // max(1, int(max(r1, r2)))); O = (480, 300)
    return autofit(seq('Concentric circles', [
        ('Step 1. Mark one centre O. Concentric circles share the same centre.', [named('O', O, 0, 40)]),
        ('Step 2. Open the compasses to %s cm and draw the smaller circle.' % _n(r1), [CI(O[0], O[1], r1 * u, OR)], I.compasses(O, r1 * u, 40)),
        ('Step 3. Keep the needle on O. Open the compasses to %s cm and draw the larger circle.' % _n(r2), [CI(O[0], O[1], r2 * u, GR)], I.compasses(O, r2 * u, 40)),
        ('The ring between them is %s − %s = %s cm wide. Both circles have the same centre O.' % (_n(r2), _n(r1), _n(r2 - r1)), [seg(O, (O[0] + r2 * u, O[1]), PK, 4), W('%s cm wide' % _n(r2 - r1), O[0] + (r1 + r2) * u / 2, O[1] - 30, s=26, c=PK, k='center')])]))

# ------------------------------------------------------------------ pie charts, pictographs, line and travel graphs
def sector(O, r, a0, a1, fill, col):
    n = max(2, int((a1 - a0) / 6)); pts = [O] + [pol(O, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]; return PG(pts, col, fill)
def pie_board(items, total, unit='Sh', title='Drawing a pie chart'):
    """items = [(name, amount)]; angles = amount ÷ total × 360"""
    O = (420, 300); R = 170; tot = float(sum(v for _, v in items)); ang = 90.0; st = []; rows = []
    angs = [360.0 * v / tot for _, v in items]
    st.append(('Step 1. The whole is %s %s, which is the whole circle of 360 degrees. For each part, angle = part ÷ whole × 360.' % (format(int(tot), ',').replace(',', ' '), unit), [CI(O[0], O[1], R, WH), dot(O, WH, 5), W('whole = 360°', 940, 160, s=30, c=Y, k='center')]))
    for i, ((nm, v), a_) in enumerate(zip(items, angs)):
        a1 = ang; a0 = ang - a_
        txt = '%s: %s ÷ %s × 360 = %s°' % (nm, format(int(v), ',').replace(',', ' '), format(int(tot), ',').replace(',', ' '), _n(a_))
        st.append(('Step %d. %s Use the protractor to draw this sector.' % (i + 2, txt + '.'), [sector(O, R, a0, a1, FIL[i % 6], COLS[i % 6]), lab('%s°' % _n(a_), pol(O, R * 0.6, (a0 + a1) / 2), 0, 12, WH, 28), W(txt, 940, 220 + 48 * i, s=24, c=COLS[i % 6], k='center')], I.protractor(O, a1, 150, flip=True) if False else []))
        ang = a0
    st.append(('Check: the angles add up to %s = 360 degrees. Label each sector and give the pie chart a title.' % ' + '.join(_n(a_) for a_ in angs), [W('%s = 360°' % ' + '.join(_n(a_) for a_ in angs), 940, 220 + 48 * len(items) + 20, s=26, c=PK, k='center')]))
    return autofit(seq(title, st))
def angle_count_board(a, total, subject='learners'):
    O = (420, 300); R = 170; f = Fraction(int(round(a)), 360)
    return autofit(seq('Reading a pie chart', [
        ('Step 1. The whole circle is %d %s and 360 degrees. One sector has an angle of %s degrees.' % (total, subject, _n(a)), [CI(O[0], O[1], R, WH), sector(O, R, 90 - a, 90, FIL[0], BL), lab('%s°' % _n(a), pol(O, R * 0.6, 90 - a / 2), 0, 12, WH, 30)]),
        ('Step 2. Write the sector as a fraction of the circle: %s ÷ 360 = %d/%d.' % (_n(a), f.numerator, f.denominator), [W('%s ÷ 360 = %d/%d' % (_n(a), f.numerator, f.denominator), 960, 200, s=32, c=Y, k='center')]),
        ('Step 3. Take that fraction of the total: %d/%d × %d = %s %s.' % (f.numerator, f.denominator, total, _n(float(f) * total), subject), [W('%d/%d × %d = %s' % (f.numerator, f.denominator, total, _n(float(f) * total)), 960, 270, s=34, c=GR, k='center')])]))
def read_pie(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '5-1') or t != 4: return None
    qq = norm(q)
    body = q.split(':', 1)[1] if ':' in q else q
    am = re.findall(r'([a-z]+(?: [a-z]+)?)\s+Sh\s*(\d+)', re.sub(r'(\d) (\d{3})\b', r'\1\2', body))
    if len(am) >= 3 and re.search(r'pie chart', q, re.I):
        return pie_board([(re.sub(r'^(?:and|the)\s+', '', a.strip()).capitalize(), float(b)) for a, b in am], sum(float(b) for a, b in am))
    m = re.search(r'pie chart of (\d+) learners.*?angle of (\d+)°', qq)
    if m: return angle_count_board(float(m.group(2)), int(m.group(1)))
    m = re.search(r'for (\d+) learners has sectors for (.+?)\.', qq)
    if m:
        items = re.findall(r'([a-z]+) (\d+)°', m.group(2).replace(' and ', ', '))
        if len(items) >= 2:
            tot = float(m.group(1)); O = (420, 300); R = 170; ang = 90.0; st = [('Step 1. The whole pie chart is 360 degrees and stands for %d learners. A sector with angle a stands for a ÷ 360 × %d learners.' % (tot, tot), [CI(O[0], O[1], R, WH)])]
            for i, (nm, a_) in enumerate(items):
                a_ = float(a_); cnt = a_ / 360 * tot; st.append(('Step %d. %s: %s ÷ 360 × %d = %s learners.' % (i + 2, nm.capitalize(), _n(a_), tot, _n(cnt)), [sector(O, R, ang - a_, ang, FIL[i % 6], COLS[i % 6]), lab('%s°' % _n(a_), pol(O, R * 0.6, ang - a_ / 2), 0, 12, WH, 28), W('%s: %s ÷ 360 × %d = %s' % (nm, _n(a_), tot, _n(cnt)), 940, 200 + 56 * i, s=26, c=COLS[i % 6], k='center')])); ang -= a_
            return autofit(seq('Reading a pie chart', st))
    return None

def picto_board(items, key, unit='books'):
    X0 = 260; dy = 80; st = []; ops = []
    for i, (nm, v) in enumerate(items):
        n = v / float(key); ful = int(n); half = n - ful >= 0.5
        row = [W(nm, X0 - 30, 190 + dy * i, s=34, c=COLS[i % 5])]
        for j in range(ful): row.append(CI(X0 + 200 + 62 * j, 178 + dy * i, 24, COLS[i % 5], FIL[i % 5]))
        if half: row.append(PG([(X0 + 200 + 62 * ful + 24 * math.cos(math.radians(a_)), 178 + dy * i - 24 * math.sin(math.radians(a_))) for a_ in range(90, 271, 15)], COLS[i % 5], FIL[i % 5]))
        row.append(W('%s ÷ %s = %s' % (_n(v), _n(key), _n(n)) + (' (a half symbol)' if half else ''), 900, 190 + dy * i, s=26, c=GY, k='center'))
        st.append(('Step %d. %s: %s ÷ %s = %s, so draw %d symbol%s%s.' % (i + 2, nm, _n(v), _n(key), _n(n), ful, 's' if ful != 1 else '', ' and one half symbol' if half else ''), row))
    first = ('Step 1. Choose the key: one symbol stands for %s %s. Divide each number by the key to find how many symbols to draw.' % (_n(key), unit), [W('key: ● = %s %s' % (_n(key), unit), 640, 130, s=34, c=Y, k='center')])
    return autofit(seq('Drawing a pictograph', [first] + st))
def read_picto(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '5-1') or t != 2: return None
    qq = norm(q)
    m = re.search(r'key (?:where )?one symbol (?:stands for|represents) (\d+)', qq) or re.search(r'one symbol stands for (\d+)', qq)
    days = re.findall(r'(\d+)(?: \w+)? on (Monday|Tuesday|Wednesday|Thursday|Friday)', qq)
    if m and len(days) >= 2: return picto_board([(d, float(v)) for v, d in days], float(m.group(1)))
    m = re.search(r'Choose a suitable key.*?for (\d+), (\d+) and (\d+) trees', qq)
    if m:
        vs = [float(m.group(i)) for i in (1, 2, 3)]; g = vs[0]
        for v in vs[1:]: g = math.gcd(int(g), int(v))
        return picto_board([('Class %s' % 'ABC'[i], v) for i, v in enumerate(vs)], float(g), 'trees')
    return None

def graph_board(points, xl, yl, title, xlab, xmin, xmax, ymin, ymax, xs, ys, notes, scale=(80.0, None)):
    ux = 800.0 / (xmax - xmin); uy = 300.0 / (ymax - ymin); ax = Ax(180 - xmin * ux, 440 + ymin * uy, ux, uy, int(xmin), int(xmax), int(ymin), int(ymax), xs, ys, 22)
    P = lambda x, y: (180 + (x - xmin) * ux, 440 - (y - ymin) * uy)
    base = [AR((180, 440), (180 + 800 + 20, 440), WH), AR((180, 440), (180, 130), WH), W(xl, 1010, 450, s=28, c=Y), W(yl, 100, 125, s=28, c=Y)]
    for x in range(int(xmin), int(xmax) + 1, xs): base += [LN((P(x, ymin)[0], 436), (P(x, ymin)[0], 446), WH), W(xlab(x), P(x, ymin)[0], 474, s=22, c=GY, k='center')]
    for y in range(int(ymin), int(ymax) + 1, ys): base += [LN((176, P(0, y)[1]), (186, P(0, y)[1]), WH), W(str(y), 150, P(0, y)[1] + 8, s=22, c=GY, k='center')]
    st = [('Step 1. Draw the axes. Put %s along the bottom and %s up the side. Choose an even scale on each axis and write the numbers.' % (xl, yl), base)]
    for i, ((x, y), note) in enumerate(zip(points, notes)):
        ops = [dot(P(x, y), COLS[i % 5], 8), W('(%s, %s)' % (xlab(x), _n(y)), P(x, y)[0] + 10, P(x, y)[1] - 16, s=22, c=COLS[i % 5])]
        if i > 0: ops.append(LN(P(*points[i - 1]), P(x, y), OR, width=4))
        st.append(('Step %d. %s' % (i + 2, note), ops))
    return autofit(seq(title, st))
def read_graphs(grade, mid, t, q, steps, ans):
    if (grade, mid) != (7, '5-1') or t != 5: return None
    qq = norm(q)
    m = re.findall(r'(\d+) C at (\d+) (a\.m\.|p\.m\.|noon)', qq.replace('°C', ' C')) or re.findall(r'(\d+) C at (\d+)(\s*)', qq.replace('°C', ' C'))
    if 'temperature' in qq and 'line graph' in qq:
        pr = re.findall(r'(\d+) C at (\d+)(?::\d+)? (a\.m\.|p\.m\.)|(\d+) C at (noon)', qq.replace('°C', ' C'))
        pts = []
        for a, h, ap, b, nn in pr:
            if nn: pts.append((12, float(b)))
            else: hh = int(h) % 12 + (12 if ap == 'p.m.' else 0); pts.append((hh, float(a)))
        if len(pts) >= 3:
            lo = min(p[1] for p in pts); hi = max(p[1] for p in pts)
            return graph_board(pts, 'time (hours)', 'temperature (°C)', 'Drawing a line graph', lambda x: str(int(x)), 6, 15, int(lo // 2 * 2 - 2), int(hi // 2 * 2 + 4), 3, 2,
                               ['Plot the point for %s hours: %s °C. Mark it with a dot.' % (_n(x), _n(y)) if i == 0 else 'Plot (%s hours, %s °C) and join it to the last point with a ruler.' % (_n(x), _n(y)) for i, (x, y) in enumerate(pts)])
    if 'cyclist' in qq:
        pts = [(0, 0), (1, 20), (1.5, 20), (2.5, 40)]
        return graph_board(pts, 'time (hours after 8:00)', 'distance (km)', 'A travel graph', lambda x: _n(x), 0, 3, 0, 40, 1, 10,
                           ['Start at home: time 0, distance 0.', 'At 9:00 (1 hour) he is 20 km away. Plot (1, 20) and join: a steep line means he is moving.', 'He rests until 9:30: the line is flat at 20 km. A flat line means no movement.',
                            'At 10:30 he is 40 km away. Plot (2.5, 40). Speed = distance ÷ time: 20 km ÷ 1 h = 20 km/h in each moving part.'])
    return None

# ------------------------------------------------------------------ changing units
def read_units(grade, mid, t, q, steps, ans):
    if grade != 7: return None
    import figboard4
    qq = norm(q).replace('m^2', 'm2').replace('cm^2', 'cm2').replace('m^3', 'm3').replace('cm^3', 'cm3').replace('mm^3', 'mm3')
    pairs = {('km', 'm'): (1000, True), ('m', 'km'): (1000, False), ('m', 'cm'): (100, True), ('cm', 'm'): (100, False), ('cm', 'mm'): (10, True), ('mm', 'cm'): (10, False), ('ha', 'm2'): (10000, True), ('m2', 'ha'): (10000, False),
             ('m2', 'cm2'): (10000, True), ('cm2', 'm2'): (10000, False), ('m3', 'cm3'): (1000000, True), ('cm3', 'm3'): (1000000, False), ('mm3', 'cm3'): (1000, False), ('litres', 'cm3'): (1000, True), ('cm3', 'litres'): (1000, False), ('h', 'min'): (60, True), ('min', 'h'): (60, False)}
    if (mid, t) not in (('3-2', 1), ('3-3', 1), ('3-4', 1), ('3-4', 3), ('3-5', 1)): return None
    m = re.search(r'(?:Change|Convert|Express)\s+(\d+(?:\.\d+)?)\s*(km|m3|m2|cm3|mm3|cm2|ha|litres|cm|mm|m|h|min)\s+to\s+(?:the\s+)?(km|m3|m2|cm3|mm3|cm2|ha|litres|cm|mm|m|h|min)\b', qq)
    if not m: return None
    v, a, b = float(m.group(1)), m.group(2), m.group(3)
    if (a, b) not in pairs: return None
    f, mult = pairs[(a, b)]
    return figboard4.convert_board(v, a, b, f, mult)

READERS = [read_numbers, read_factors, read_angles, read_pyth, read_construct7, read_pie, read_picto, read_graphs, read_units]
