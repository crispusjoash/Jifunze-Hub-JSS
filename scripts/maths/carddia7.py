"""Grade 7 diagrams for the right-hand panel of the maths Notes cards (see carddia.py): the picture that fits each topic, drawn with the example's own numbers when they can be read."""
import re, math
import carddia
from carddia import Cv, GEN, INK, BL, OR, GR, PK, PU, GY, M, _fmt, _data_spec, _ineq, W, H

def placevalue(num='3 475 218', title='Place value chart'):
    """the digits of a whole number under their place-value names"""
    c = Cv(); c.title(title)
    names = ['hundred millions', 'ten millions', 'millions', 'hundred thousands', 'ten thousands', 'thousands', 'hundreds', 'tens', 'ones']
    short = {'hundred millions': 'HM', 'ten millions': 'TM', 'millions': 'M', 'hundred thousands': 'HTh', 'ten thousands': 'TTh', 'thousands': 'Th', 'hundreds': 'H', 'tens': 'T', 'ones': 'O'}
    ds = [ch for ch in num if ch.isdigit()][-9:]; n = len(ds); nm = names[9 - n:]
    cw = min(110, 880 // max(n, 1)); x0 = 500 - cw * n / 2
    for i, (d, nme) in enumerate(zip(ds, nm)):
        x = x0 + i * cw; grp = ((n - i - 1) // 3) % 2
        c.d.rectangle([x, 200, x + cw, 330], fill=(225, 236, 255) if grp == 0 else (255, 232, 205), outline=INK, width=4)
        c.text((x + cw / 2, 265), d, 64, [BL, OR, GR, PK, PU][i % 5]); c.text((x + cw / 2, 160), short[nme], 28, INK)
        c.text((x + cw / 2, 380 + (i % 2) * 44), nme, 22, (90, 90, 100))
    c.text((500, 520), 'total value = digit × place value', 38, PU)
    return c.im

def thermometer(value=25, lo=-10, hi=50, unit='°C', title='Thermometer'):
    value = float(value); lo = min(lo, int(math.floor(value / 10.0)) * 10 - 10); hi = max(hi, int(math.ceil(value / 10.0)) * 10 + 10)
    c = Cv(); c.title(title); x, y0, y1 = 300, 500, 120; Y = lambda v: y0 - (y0 - y1) * (v - lo) / float(hi - lo)
    c.d.rounded_rectangle([x - 26, y1 - 20, x + 26, y0 + 10], radius=26, fill=(240, 240, 245), outline=INK, width=6)
    c.d.ellipse([x - 52, y0 - 10, x + 52, y0 + 94], fill=(215, 40, 40), outline=INK, width=6)
    c.d.rectangle([x - 14, Y(value), x + 14, y0 + 20], fill=(215, 40, 40))
    step = 10 if hi - lo > 40 else 5
    v = lo
    while v <= hi:
        c.line((x + 32, Y(v)), (x + 62, Y(v)), INK, 4); c.text((x + 80, Y(v)), _fmt(v), 28, INK, 'lm'); v += step
    c.arrow((x + 420, Y(value)), (x + 70, Y(value)), PK, 7, 24)
    c.text((x + 440, Y(value) - 8), '%s %s' % (_fmt(value), unit), 52, PK, 'lm'); c.text((x + 440, Y(value) + 56), '= %s K' % _fmt(value + 273), 38, BL, 'lm')
    return c.im

def angles(kind='line', a=65, title=''):
    heads = {'line': 'Angles on a straight line add up to 180°', 'point': 'Angles at a point add up to 360°', 'cross': 'Vertically opposite angles are equal', 'parallel': 'Parallel lines and a transversal', 'para': 'Angles in a parallelogram'}
    c = Cv(); c.title(title or heads.get(kind, ''))
    if kind == 'line':
        cx, cy = 500, 450; c.line((120, cy), (880, cy), INK, 8); r = 350; A = math.radians(a)
        c.line((cx, cy), (cx + r * math.cos(A), cy - r * math.sin(A)), BL, 8)
        c.arc([cx - 90, cy - 90, cx + 90, cy + 90], -a, 0, OR, 8); c.arc([cx - 130, cy - 130, cx + 130, cy + 130], -180, -a, GR, 8)
        c.text((cx + 135, cy - 40), '%g°' % a, 38, OR); c.text((cx - 150, cy - 90), 'x', 44, GR); c.text((500, 540), '%g° + x = 180°' % a, 40, PU)
    elif kind == 'point':
        cx, cy = 500, 340; angs = [0, 100, 215, 360]; cols = [BL, OR, GR]
        for an in angs[:3]: c.line((cx, cy), (cx + 250 * math.cos(math.radians(an)), cy - 250 * math.sin(math.radians(an))), INK, 8)
        for k in range(3):
            a0, a1 = angs[k], angs[k + 1]; c.arc([cx - 90 - 20 * k, cy - 90 - 20 * k, cx + 90 + 20 * k, cy + 90 + 20 * k], -a1, -a0, cols[k], 8)
            m = math.radians((a0 + a1) / 2); c.text((cx + (150 + 30 * k) * math.cos(m), cy - (150 + 30 * k) * math.sin(m)), 'abc'[k], 42, cols[k])
        c.dot((cx, cy), INK, 10); c.text((500, 560), 'a + b + c = 360°', 42, PU)
    elif kind == 'cross':
        cx, cy = 500, 340; A = math.radians(35)
        for d in (A, A + math.radians(70)):
            c.line((cx - 330 * math.cos(d), cy + 330 * math.sin(d)), (cx + 330 * math.cos(d), cy - 330 * math.sin(d)), INK, 8)
        c.text((cx + 150, cy + 5), 'a', 44, BL); c.text((cx - 150, cy + 5), 'a', 44, BL); c.text((cx, cy - 110), 'b', 44, OR); c.text((cx, cy + 120), 'b', 44, OR)
        c.text((500, 560), 'a = a      b = b      a + b = 180°', 38, PU)
    elif kind == 'parallel':
        c.line((120, 220), (880, 220), BL, 8); c.line((120, 440), (880, 440), BL, 8); c.line((330, 540), (650, 120), INK, 8)
        c.text((860, 170), 'parallel', 30, BL, 'rm'); c.text((590, 190), 'a', 40, OR); c.text((420, 410), 'a', 40, OR); c.text((660, 250), 'b', 40, GR); c.text((330, 480), 'b', 40, GR)
        c.text((500, 590), 'corresponding: equal   alternate: equal   co-interior: 180°', 30, PU)
    else:
        pts = [(250, 450), (700, 450), (810, 190), (360, 190)]; c.poly(pts, BL, 8, (225, 236, 255))
        for p_, lab, col in zip(pts, ('A', 'B', 'C', 'D'), (OR, GR, OR, GR)): c.text((p_[0] + (-34 if p_[0] < 500 else 34), p_[1] + (30 if p_[1] > 300 else -30)), lab, 40, col)
        c.text((530, 320), 'opposite angles are equal', 34, PU); c.text((500, 540), 'neighbouring angles add up to 180°', 34, PU)
    return c.im

def piechart(labels=('A', 'B', 'C'), values=(2, 3, 5), title='Pie chart'):
    c = Cv(); c.title(title); tot = float(sum(values)); cx, cy, R = 340, 350, 220; ang = 90.0; cols = [BL, OR, GR, PK, PU, (180, 150, 0)]
    for i, (lab, v) in enumerate(zip(labels, values)):
        sweep = 360 * v / tot; a0, a1 = ang - sweep, ang
        c.d.pieslice([cx - R, cy - R, cx + R, cy + R], -a1, -a0, fill=cols[i % 6], outline=(255, 255, 255), width=5)
        m = math.radians((a0 + a1) / 2); c.text((cx + R * .62 * math.cos(m), cy - R * .62 * math.sin(m)), '%d°' % round(sweep), 30, (255, 255, 255))
        c.d.rectangle([640, 170 + 62 * i, 676, 206 + 62 * i], fill=cols[i % 6]); c.text((694, 188 + 62 * i), str(lab), 32, INK, 'lm')
        ang = a0
    c.text((500, 610), 'angle = part ÷ whole × 360°', 34, PU)
    return c.im

GEN.update(placevalue=placevalue, thermometer=thermometer, angles=angles, piechart=piechart)

_FR = re.compile(r'\\f\{(\d+)\|(\d+)\}')
def _fm(title, *lines): return ('formula', dict(title=title, lines=list(lines)))

def example_extra7(mid, q):
    """a per-example diagram from the question's own numbers (data, pie charts, temperatures); None when the question has none"""
    t = q.replace(M, '-')
    if mid == '5-1':
        if re.search(r'pie chart', t, re.I):
            am = re.findall(r'([A-Za-z]+(?: [a-z]+)?)\s+Sh\s*(\d[\d ]*\d)', t)
            if len(am) >= 3: return ('piechart', dict(labels=[re.sub(r'^(?:and|the)\s+', '', a.strip()).capitalize() for a, b in am], values=[float(b.replace(' ', '')) for a, b in am], title='Pie chart'))
        else:
            d = _data_spec(t.replace('Sh ', ''))
            if d: return ('bars', dict(labels=d['labels'], values=d['values'], title=d['title']))
    if mid == '3-6':
        m = re.search(r'(-?\d+(?:\.\d+)?)\s*°C', t)
        if m: return ('thermometer', dict(value=float(m.group(1))))
    return None

def spec7(mid, t, q='', ans='', name=''):
    txt = (q + ' ' + ans).replace(M, '-')
    if mid == '1-1':
        mn = re.search(r'\d{1,3}(?: \d{3})+|\d{4,}', txt)
        if t in (1, 2): return ('placevalue', dict(num=mn.group(0) if mn else '3 475 218'))
        if t == 3: return _fm('Rounding off', 'find the digit to round', 'look at the digit on its right', '5 or more: round up', 'less than 5: round down')
        if t == 4: return _fm('Even, odd and prime', 'even: ends in 0, 2, 4, 6, 8', 'odd: ends in 1, 3, 5, 7, 9', 'prime: exactly two factors', '2 is the only even prime')
        return _fm('Order of operations', 'Brackets first', 'then Of, Division, Multiplication', 'then Addition, Subtraction', 'left to right')
    if mid == '1-2':
        if t == 1: return _fm('Divisibility tests', 'by 2: last digit even', 'by 3 and 9: digit sum', 'by 4: last two digits', 'by 11: alternate digit sums')
        if t == 2: return _fm('Prime factors', 'divide by 2, 3, 5, 7 ...', 'until the answer is 1', 'write the primes as a product', 'use indices: 2² × 3²')
        return _fm('GCD and LCM', 'GCD: common primes, lowest powers', 'LCM: all primes, highest powers', 'GCD × LCM = product of the two')
    if mid == '1-3':
        m = _FR.search(q)
        if t == 4: return _fm('Reciprocals', 'turn the fraction upside down', 'a/b becomes b/a', 'divide by a fraction:', 'multiply by its reciprocal')
        if m and int(m.group(2)) <= 12 and int(m.group(1)) <= int(m.group(2)): return ('fractionbar', dict(num=int(m.group(1)), den=int(m.group(2)), title='Fractions: equal parts'))
        return None  # No arbitrary fraction for unrelated questions or concept pages.
    if mid == '1-4':
        if t == 1: return _fm('Decimal places', '0.1 = one tenth', '0.01 = one hundredth', '0.001 = one thousandth', 'each place is 10 times smaller')
        if t == 2: return _fm('Multiplying decimals', 'ignore the points', 'multiply the whole numbers', 'count the decimal places', 'put the point back')
        if t == 3: return _fm('Dividing decimals', 'make the divisor a whole number', 'multiply both by 10, 100 ...', 'divide as for whole numbers')
        return ('table', dict(cols=['item', 'price (Sh)'], rows=[['rice 2.5 kg', '350'], ['milk 1.5 litres', '120'], ['meat 0.5 kg', '240']], title='Decimals in shopping'))
    if mid == '1-5':
        if t == 2: return _fm('Square roots', '√49 = 7 because 7 × 7 = 49', 'pair up equal prime factors', 'one of each pair gives the root')
        return ('rect', dict(w=5, h=5, unit='cm', title='Square: area = side × side'))
    if mid == '2-1':
        if t == 1: return _fm('Forming expressions', 'a letter stands for a number', 'n more than 5: n + 5', '3 times y: 3y', '6 pens at x each: 6x')
        if t == 2: return _fm('Like terms', 'same letter, same power', '3a + 5a = 8a', '4x + 3y stays 4x + 3y', 'collect, then add')
        return _fm('Using expressions', 'substitute the numbers', 'follow the order of operations', '3a + 2b with a = 4, b = 3 is 18')
    if mid == '2-2':
        m = re.search(r'[Ss]olve\s+([^.?]+?)\s*[.?]', q.replace(M, '-'))
        if m and '=' in m.group(1):
            l_, r_ = m.group(1).split('=', 1); l_ = _FR.sub(lambda k: '%s/%s' % k.groups(), l_)
            if len(l_) < 14 and len(r_) < 14: return ('balance', dict(left=l_.strip(), right=r_.strip(), title='Do the same to both sides'))
        return ('balance', dict(left='x + 7', right='15', title='Do the same to both sides'))
    if mid == '2-3':
        r = _ineq(ans) or _ineq(q)
        return ('numberline', r) if r else ('numberline', dict(lo=0, hi=8, rays=[(3, False, 1, 'x > 3')]))
    if mid == '3-1':
        return ('righttri', dict(title='a² + b² = c²', vals=dict(opp='a', adj='b', hyp='c (hypotenuse)')))
    if mid == '3-2':
        if t == 1: return _fm('Units of length', '1 km = 1 000 m', '1 m = 100 cm', '1 cm = 10 mm', 'to a smaller unit: multiply')
        if t == 2: return _fm('Operations with length', 'change to one unit first', 'add, subtract, multiply or divide', 'change back to the larger unit')
        if t == 3: return ('rect', dict(w=12, h=8, unit='cm', title='Perimeter = 2 (length + width)', area=False))
        return ('circle', dict(r=7, title='Circumference C = πd = 2πr'))
    if mid == '3-3':
        if t == 1: return _fm('Units of area', '1 m² = 10 000 cm²', '1 ha = 10 000 m²', '1 acre ≈ 4 047 m²')
        if t == 3: return ('circle', dict(r=7, title='Area = πr²'))
        return ('rect', dict(w=8, h=5, unit='cm', title='Area = length × width'))
    if mid == '3-4':
        if t == 1: return _fm('Cubic units', '1 m³ = 1 000 000 cm³', '1 cm³ = 1 000 mm³', 'cube the length factor')
        if t == 3: return _fm('Volume and capacity', '1 litre = 1 000 cm³', '1 m³ = 1 000 litres', '1 litre = 1 000 ml')
        if re.search(r'cylind|tin|can', txt) or t == 4: return ('cylinder', dict(title='Cylinder: V = πr²h'))
        return ('cuboid', dict(l=6, w=4, h=3, title='Cuboid: V = l × w × h'))
    if mid == '3-5':
        if t == 1: return ('clock', dict(h=3, m=45, title='Reading time'))
        if t == 3: return _fm('Changing speed', 'km/h → m/s: × 5/18', 'm/s → km/h: × 3.6', '72 km/h = 20 m/s')
        return ('trio', dict(top='D', left='S', right='T', title='Speed = distance ÷ time'))
    if mid == '3-6':
        m = re.search(r'(-?\d+(?:\.\d+)?)\s*°C', txt)
        return ('thermometer', dict(value=float(m.group(1)) if m else 25))
    if mid == '3-7':
        if t == 1: return _fm('Profit and loss', 'profit = selling − buying', 'loss = buying − selling', '% profit = profit ÷ buying × 100')
        if t == 2: return _fm('Discount', 'discount = marked − selling', '% discount = discount ÷ marked × 100', 'price paid = marked − discount')
        if t == 3: return _fm('Commission', 'commission = rate % of the sales', '% = commission ÷ sales × 100', 'pay = salary + commission')
        if t == 4: return ('table', dict(cols=['item', 'qty', 'amount (Sh)'], rows=[['books', '3', '135'], ['pens', '2', '40'], ['ruler', '1', '30'], ['TOTAL', '', '205']], title='A bill'))
        return _fm('Mobile money', 'amount sent + charge', 'is taken from the account', 'balance = old balance − total')
    if mid == '4-1':
        if t == 4: return ('polygon', dict(n=6, side=6, title='Interior angles: (n − 2) × 180°'))
        return ('angles', dict(kind={1: 'line', 2: 'parallel'}.get(t, 'para')))
    if mid == '4-2':
        title = {1: 'Using a protractor', 2: 'Bisecting angles', 3: 'Multiples of 7.5°', 4: 'Constructing triangles'}.get(t, 'Constructing circles')
        lines = {1: ['centre on the vertex', '0 line on one arm', 'read from 0', 'mark and join'], 2: ['arc from the vertex', 'equal arcs from the marks', 'join to the crossing'], 3: ['step 60° and 120° round an arc', 'bisect between two lines', 'repeat to reach the angle'], 4: ['draw the base', 'arc from each end', 'join to the crossing']}.get(t, ['centre = fixed point', 'set the radius', 'turn the pencil'])
        return _fm(title, *lines)
    if mid == '5-1':
        if t == 2: return _fm('Pictograph', 'choose a key: 1 symbol = 10', 'symbols = value ÷ key', 'half a symbol = half the key')
        if t == 4: return ('piechart', dict(labels=['Food', 'Rent', 'Fees', 'Other'], values=[12, 9, 6, 9], title='Pie chart'))
        if t == 5: return ('dtgraph', dict(points=[(0, 0), (1, 20), (1.5, 20), (2.5, 40)], xl='time (h)', yl='distance (km)', title='A travel graph'))
        return ('bars', dict(labels=['Mango', 'Banana', 'Orange', 'Apple'], values=[12, 8, 15, 5], title='Bar graph'))
    return ('formula', dict(title=name or 'Key idea', lines=['read the question', 'write the working', 'check the answer']))
