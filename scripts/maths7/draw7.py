"""Grade 7 Mathematics: step-by-step drawing boards that are not tied to a worked example (area of a parallelogram and a trapezium, a thermometer in Celsius and kelvin,
a bill, the ladder of length units, perimeter).  The boards of figboard7b.py and of Grade 8 are collected in drawreg7.py."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *

FIL = ['rgba(120,170,255,.35)', 'rgba(255,170,90,.35)', 'rgba(120,230,150,.35)']

def para_area():
    A, B, C, D_ = (300, 420), (660, 420), (780, 220), (420, 220); F = (420, 420); G = (780, 420)
    return autofit(seq('Area of a parallelogram', [
        ('Step 1. Draw a parallelogram with base 6 cm. Its slanting side is NOT the height.', [PG([A, B, C, D_], WH), W('base 6 cm', 480, 462, s=28, c=BL, k='center')]),
        ('Step 2. Draw the height: a line from the top side straight down to the base, at a right angle. Here the height is 4 cm.', [DASH(D_, F, OR, n=10), RIGHT(F[0], F[1], 20, OR, 1, -1), W('height 4 cm', 380, 330, s=28, c=OR, k='center')]),
        ('Step 3. Cut off the triangle on the left side along the height.', [LN(D_, F, OR, width=4), PG([A, F, D_], PK, FIL[1])]),
        ('Step 4. Slide the triangle to the right-hand side. It fits exactly, and the parallelogram becomes a rectangle.', [PG([B, G, C], PK, FIL[1]), PG([F, G, C, D_], GR)]),
        ('Step 5. The rectangle is 6 cm by 4 cm, so its area is 6 × 4 = 24 cm². The parallelogram has the same area: area = base × perpendicular height.', [W('area = base × height = 6 × 4 = 24 cm²', 640, 130, s=36, c=Y, k='center')])]))

def trap_area():
    P1, P2, P3, P4 = (300, 420), (700, 420), (620, 220), (380, 220)
    Q = [(1020, 220), (620, 220), (700, 420), (940, 420)]
    return autofit(seq('Area of a trapezium', [
        ('Step 1. Draw a trapezium: one pair of parallel sides, a = 6 cm on top and b = 10 cm at the bottom. The height h = 5 cm is the distance between them.', [PG([P1, P2, P3, P4], WH), W('a', 500, 205, s=30, c=BL, k='center'), W('b', 500, 465, s=30, c=OR, k='center'), DASH(P4, (380, 420), GR, n=8), W('h', 360, 330, s=30, c=GR, k='center')]),
        ('Step 2. Make a copy of the trapezium and turn it upside down. Fit it against the slanting side.', [PG(Q, PK, FIL[1])]),
        ('Step 3. The two trapeziums make one parallelogram. Its base is a + b and its height is h, so its area is (a + b) × h.', [LN(P4, (1020, 220), BL, width=3), W('base = a + b', 660, 470, s=28, c=Y, k='center')]),
        ('Step 4. The trapezium is half of the parallelogram. So area = ½ × (a + b) × h = ½ × (6 + 10) × 5 = ½ × 16 × 5 = 40 cm².', [W('area = ½ (a + b) × h = 40 cm²', 640, 130, s=36, c=Y, k='center')])]))

def thermometer():
    X = 420; Y0 = 470; Y1 = 150; P = lambda c: Y0 - (Y0 - Y1) * (c + 20) / 140.0
    sc = [LN((X, Y1 - 20), (X, Y0), WH, width=6), LN((X + 40, Y1 - 20), (X + 40, Y0), WH, width=6), CI(X + 20, Y0 + 8, 36, WH)]
    return autofit(seq('Celsius and kelvin', [
        ('Step 1. Draw a thermometer tube with a bulb. Its scale shows degrees Celsius (°C) on the left. Mark every 20 degrees.', sc + [W('°C', X - 120, Y1 - 10, s=30, c=BL, k='center')] + [W(str(c), X - 60, P(c) + 8, s=26, c=BL, k='center') for c in range(-20, 121, 20)] + [LN((X - 20, P(c)), (X, P(c)), BL, width=2) for c in range(-20, 121, 20)]),
        ('Step 2. Mark the freezing point of water: 0 °C. On the kelvin scale (K) the same temperature is 273 K.', [DT(X + 20, P(0), PK, 9), LN((X + 40, P(0)), (X + 220, P(0)), PK, width=3), W('0 °C = 273 K', X + 330, P(0) + 8, s=32, c=PK, k='center')]),
        ('Step 3. Mark the boiling point of water: 100 °C, which is 100 + 273 = 373 K.', [DT(X + 20, P(100), OR, 9), LN((X + 40, P(100)), (X + 220, P(100)), OR, width=3), W('100 °C = 373 K', X + 340, P(100) + 8, s=32, c=OR, k='center')]),
        ('Step 4. Each kelvin is the same size as one degree Celsius; only the starting point is different. K = °C + 273. For example 25 °C = 298 K, and 0 K = −273 °C is the lowest possible temperature.', [W('K = °C + 273', 900, 300, s=40, c=Y, k='center'), W('25 °C = 25 + 273 = 298 K', 900, 360, s=30, c=GR, k='center'), W('0 K = −273 °C', 900, 410, s=30, c=PK, k='center')])]))

def bill():
    rows = [('3 exercise books', '3 × 45', '135'), ('2 pens', '2 × 20', '40'), ('1 ruler', '1 × 30', '30')]
    x = [140, 520, 800]; st = [('Step 1. A bill lists each item, the quantity and price, and the amount. Draw the headings and rule a line under them.', [W('Item', x[0], 160, s=34, c=Y), W('Working', x[1], 160, s=34, c=Y), W('Amount (Sh)', x[2] + 60, 160, s=34, c=Y), LN((100, 176), (1100, 176), WH, width=3)])]
    for i, (a, b, c) in enumerate(rows):
        y = 225 + 56 * i; st.append(('Step %d. Write %s: %s = %s shillings.' % (i + 2, a, b, c), [W(a, x[0], y, s=32, c=BL), W(b, x[1], y, s=32, c=OR), W(c, x[2] + 100, y, s=32, c=GR, k='center')]))
    st.append(('Step 5. Add the amounts and write the total: 135 + 40 + 30 = 205 shillings. Draw a double line under the total.', [LN((700, 380), (1100, 380), WH, width=3), W('TOTAL', x[0], 420, s=36, c=Y), W('205', x[2] + 100, 420, s=36, c=PK, k='center'), LN((700, 435), (1100, 435), WH, width=2), LN((700, 442), (1100, 442), WH, width=2)]))
    return autofit(seq('Preparing a bill', st))

def unit_ladder():
    names = ['km', 'm', 'cm', 'mm']; fac = ['× 1 000', '× 100', '× 10']; X0 = 140; dx = 300
    boxes = [BX(X0 + i * dx - 60, 220, 120, 80, [BL, OR, GR, PK][i]) for i in range(4)] + [W(names[i], X0 + i * dx, 275, s=44, c=[BL, OR, GR, PK][i], k='center') for i in range(4)]
    return autofit(seq('Changing units of length', [
        ('Step 1. Write the units of length from the largest to the smallest: kilometre, metre, centimetre and millimetre.', boxes),
        ('Step 2. Going to a smaller unit we multiply: 1 km = 1 000 m, 1 m = 100 cm and 1 cm = 10 mm. Draw an arrow to the right under each pair.', [AR((X0 + i * dx + 50, 340), (X0 + (i + 1) * dx - 50, 340), WH) for i in range(3)] + [W(fac[i], X0 + i * dx + dx / 2, 385, s=30, c=Y, k='center') for i in range(3)]),
        ('Step 3. Going to a larger unit we divide by the same numbers. Draw the arrows back to the left.', [AR((X0 + (i + 1) * dx - 50, 190), (X0 + i * dx + 50, 190), GY) for i in range(3)] + [W('÷ ' + fac[i][2:], X0 + i * dx + dx / 2, 160, s=30, c=GY, k='center') for i in range(3)]),
        ('For example 3.5 km = 3.5 × 1 000 = 3 500 m, and 4 500 cm = 4 500 ÷ 100 = 45 m.', [W('3.5 km = 3 500 m', 400, 450, s=32, c=Y, k='center'), W('4 500 cm = 45 m', 900, 450, s=32, c=PK, k='center')])]))

def perimeter():
    A, B, C, D_ = (400, 400), (760, 400), (760, 200), (400, 200)
    return autofit(seq('Perimeter of a rectangle', [
        ('Step 1. Draw a rectangle 12 cm long and 8 cm wide. The perimeter is the distance all the way round the edge.', [PG([A, B, C, D_], WH), W('12 cm', 580, 440, s=30, c=BL, k='center'), W('8 cm', 345, 305, s=30, c=OR, k='center')]),
        ('Step 2. Opposite sides are equal, so label the other two sides: 12 cm on the top and 8 cm on the right.', [W('12 cm', 580, 185, s=30, c=BL, k='center'), W('8 cm', 815, 305, s=30, c=OR, k='center')]),
        ('Step 3. Add the four sides: 12 + 8 + 12 + 8 = 40 cm. A shorter way: 2 × (12 + 8) = 2 × 20 = 40 cm.', [W('P = 2 × (l + w)', 1000, 250, s=34, c=Y, k='center'), W('= 2 × (12 + 8) = 40 cm', 1000, 310, s=30, c=PK, k='center')])]))
