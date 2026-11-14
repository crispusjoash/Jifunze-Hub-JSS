"""Grade 8 Mathematics 4.1 Geometrical Constructions: step-by-step drawing boards.
Every construction is a generator with its own numbers, so each case has several complete worked videos (three or more)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *
import instruments

U = 40      # pixels for 1 cm on the board

# ------------------------------------------------------------------ bisecting a line
def bisect_line(cm, u=U):
    L = cm * u; A, Bp = (380, 320), (380 + L, 320); r = 0.55 * L; M_ = mid(A, Bp); P, Q = cc(A, r, Bp, r); th = math.degrees(math.acos((L / 2) / r))
    return autofit(seq('Bisecting a %d cm line' % cm, [
        ('Step 1. Draw a line AB exactly %d centimetres long with a ruler and a sharp pencil. Label the ends A and B. We will bisect it, which means cut it into two equal halves.' % cm, [seg(A, Bp, WH), named('A', A, 0, 38), named('B', Bp, 0, 38), lab('%d cm' % cm, M_, -L * 0.3, -28, GR, 34)], instruments.ruler(A, Bp, cm + 1, u, 1, 52)),
        ('Step 2. Open the compasses to more than half of AB. Here we use %.1f cm, which is more than %.1f cm. Put the sharp point on A. Keep this width for the whole construction.' % (r / u, cm / 2), [pencil(A, r, 35)]),
        ('Step 3. Without changing the width, draw an arc above the line and another arc below the line, both centred at A.', [arc(A, r, th - 18, th + 22), arc(A, r, -th - 22, -th + 18)]),
        ('Step 4. Now put the compass point on B. Keep the same width. Draw an arc above and below the line so that they cut the first two arcs.', [pencil(Bp, r, 180 - 35, GY), arc(Bp, r, 180 - th - 22, 180 - th + 18), arc(Bp, r, 180 + th - 18, 180 + th + 22)]),
        ('Step 5. The arcs cross at two points. Mark them P above the line and Q below the line.', [named('P', P, 28, -8), named('Q', Q, 28, 12)]),
        ('Step 6. Place the ruler through P and Q and draw a straight line. It cuts AB at M.', [seg(ext(Q, P, 0.06), ext(P, Q, 0.06), OR), named('M', M_, 22, 38, OR)]),
        ('M is the midpoint, so AM = MB = %.1f cm. The line PQ meets AB at a right angle, so PQ is the perpendicular bisector of AB. Check with a ruler that AM and MB are equal.' % (cm / 2), [tick(mid(A, M_), 0), tick(mid(M_, Bp), 0), RIGHT(M_[0], M_[1], 26, PK, 1, -1), W('AM = MB = %.1f cm' % (cm / 2), 1010, 220, s=38, c=Y, k='center'), W('PQ is at 90° to AB', 1010, 280, s=38, c=PK, k='center')]),
    ]))

# ------------------------------------------------------------------ bisecting an angle
def bisect_angle(deg):
    B_ = (300, 430); half = deg / 2; armA = min(380, 250 / math.sin(math.radians(deg if deg < 90 else 90))); A_ = pol(B_, armA, deg); C_ = pol(B_, 640, 0)
    rr = 170; P = pol(B_, rr, deg); Q = pol(B_, rr, 0); pq = D(P, Q); r2 = 0.8 * pq; R = max(cc(P, r2, Q, r2), key=lambda p: D(p, B_)); Z = pol(B_, min(430, 250 / math.sin(math.radians(half))), half)
    return autofit(seq('Bisecting a %d° angle' % deg, [
        ('Step 1. Draw an angle ABC of %d degrees. Measure it with a protractor. B is the corner, called the vertex. BA and BC are the arms.' % deg, [seg(B_, A_), seg(B_, C_), named('B', B_, -24, 36), named('A', A_, -10, -18), named('C', C_, 10, 36), arc(B_, 60, 0, deg, PK), lab('%d°' % deg, B_, 105, -30, PK, 34)], instruments.protractor(B_, 0, 160, mark=deg)),
        ('Step 2. Put the compass point on B. Draw an arc that cuts both arms. Call the points where the arc cuts the arms P and Q.', [pencil(B_, rr, 20), arc(B_, rr, -5, deg + 5), named('P', P, -26, -8), named('Q', Q, 10, 36)]),
        ('Step 3. Put the compass point on P. Open the compasses to more than half of PQ and draw an arc inside the angle.', [pencil(P, r2, 300), thru(P, r2, R, 24)]),
        ('Step 4. Keep the same width. Put the compass point on Q and draw another arc that crosses the first one. Mark the crossing point R.', [pencil(Q, r2, 150), thru(Q, r2, R, 24), named('R', R, 18, -14)]),
        ('Step 5. Place the ruler on B and R. Draw a straight line from B through R. This is the angle bisector.', [seg(B_, Z, OR, 4)]),
        ('The line BR divides the angle into two equal angles. Because angle ABC is %d degrees, each part is %d ÷ 2 = %d degrees. Measure each part with a protractor to check.' % (deg, deg, half), [arc(B_, 100, 0, half, PK), arc(B_, 128, half, deg, GR), W('%d° + %d° = %d°' % (half, half, deg), 980, 230, s=40, c=Y, k='center')]),
    ]))

# ------------------------------------------------------------------ constructing angles
def angle60_30():
    A = (300, 400); Bp = (860, 400); r = 220; Cp = (A[0] + r, A[1]); Dp = pol(A, r, 60)
    return autofit(seq('Constructing 60° and 30°', [
        ('Step 1. Draw a line AB with a ruler. Mark the point A where the angle will be.', [seg(A, Bp), named('A', A, 0, 38), named('B', Bp, 0, 38)]),
        ('Step 2. Open the compasses to a radius of about 6 centimetres. Put the point on A and draw an arc that cuts AB at C and curves up above the line.', [pencil(A, r, 20), arc(A, r, -3, 75), named('C', Cp, 10, 38)]),
        ('Step 3. Keep the same width. Move the compass point to C and draw a second arc that cuts the first arc. Mark the crossing point D.', [pencil(Cp, r, 130), thru(Cp, r, Dp, 24), named('D', Dp, -26, -10)]),
        ('Step 4. Join A to D with a ruler and extend the line a little. The angle DAB is 60 degrees. Measure it to check.', [seg(A, pol(A, 340, 60), OR, 4), arc(A, 80, 0, 60, PK), lab('60°', A, 40, -85, PK, 36)]),
        ('Step 5. To make 30 degrees, bisect this 60 degree angle. From C and from D draw two arcs of equal radius that cross inside the angle at E.', [thru(Cp, 150, pol(A, 200, 30), 20, GR), thru(Dp, 150, pol(A, 200, 30), 20, GR)]),
        ('Step 6. Draw the line AE. Now angle EAB is 30 degrees and angle DAE is 30 degrees.', [seg(A, pol(A, 380, 30), GR, 4), arc(A, 110, 0, 30, GR), lab('30°', A, 215, -8, GR, 34), W('60° ÷ 2 = 30°', 1000, 180, s=40, c=Y, k='center')]),
    ]))

def angle120():
    A = (320, 420); Bp = (860, 420); r = 170; C = (A[0] + r, A[1]); Dp = pol(A, r, 60); E = pol(A, r, 120)
    return autofit(seq('Constructing 120°', [
        ('We construct an angle of 120 degrees. This is two angles of 60 degrees side by side. Step 1. Draw a line AB and mark the point A.', [seg(A, Bp), named('A', A, 0, 38), named('B', Bp, 0, 38)]),
        ('Step 2. With the compass point on A and any radius, draw a long arc that cuts AB at C and goes up and over to the left of A.', [pencil(A, r, 20), arc(A, r, -3, 132), named('C', C, 10, 38)]),
        ('Step 3. Keep the same radius. Put the point on C and mark the arc at D. This is 60 degrees from AB.', [pencil(C, r, 130), thru(C, r, Dp, 22), named('D', Dp, 24, -12)]),
        ('Step 4. Still keep the same radius. Move the compass point to D and mark the arc again at E. This is another 60 degrees.', [pencil(Dp, r, 190), thru(Dp, r, E, 22), named('E', E, -26, -12)]),
        ('Step 5. Join A to E with a ruler and extend the line. The angle EAB is 60 + 60 = 120 degrees. Measure with a protractor to check.', [seg(A, pol(A, 290, 120), OR, 4), arc(A, 90, 0, 120, PK), lab('120°', A, 75, -105, PK, 36), W('60° + 60° = 120°', 1000, 180, s=40, c=Y, k='center')]),
    ]))

def angle90_45():
    A = (500, 420); L = (140, 420); Rr = (900, 420); r1 = 150; P = (A[0] - r1, 420); Q = (A[0] + r1, 420); r2 = 210; R = cc(P, r2, Q, r2)[0]
    return autofit(seq('Constructing 90° and 45°', [
        ('Step 1. Draw a line and mark a point A on it. We shall construct a 90 degree angle at A, a perpendicular to the line.', [seg(L, Rr), named('A', A, 0, 38)]),
        ('Step 2. Put the compass point on A. With any radius draw arcs that cut the line on both sides of A. Mark the points P and Q. AP and AQ are equal.', [pencil(A, r1, 45), arc(A, r1, 0, 70), arc(A, r1, 110, 180), named('P', P, 0, 38), named('Q', Q, 0, 38)]),
        ('Step 3. Open the compasses wider than AP. Put the point on P and draw an arc above the line.', [pencil(P, r2, 40), thru(P, r2, R, 26)]),
        ('Step 4. Keep the same width. Put the point on Q and draw an arc that crosses the first one at R.', [pencil(Q, r2, 140), thru(Q, r2, R, 26), named('R', R, 22, -12)]),
        ('Step 5. Join A to R with a ruler. The angle RAQ is 90 degrees. Put a small square in the corner to show a right angle.', [seg(A, ext(A, R, 0.12), OR, 4), RIGHT(A[0], A[1], 30, PK, 1, -1), lab('90°', A, 80, -60, PK, 36)]),
        ('Step 6. To make 45 degrees, bisect the 90 degree angle. Draw an arc from A cutting both arms, then equal arcs from those two points, and join A to where they cross.', [arc(A, 100, 0, 90, GR), thru(pol(A, 100, 0), 90, pol(A, 150, 45), 22, GR), thru(pol(A, 100, 90), 90, pol(A, 150, 45), 22, GR), seg(A, pol(A, 330, 45), GR, 4), lab('45°', A, 140, -55, GR, 34)]),
    ]))

def angle90_end():
    A = (360, 420); Bp = (A[0] + 400, 420); r1 = 150; P = (A[0] - r1, 420); Q = (A[0] + r1, 420); r2 = 210; R = cc(P, r2, Q, r2)[0]
    return autofit(seq('90° at the end of a line', [
        ('Sometimes the angle must be made at the end of a line. Step 1. Draw the line AB. The right angle will be at the end A.', [seg(A, Bp), named('A', A, 0, 38), named('B', Bp, 0, 38)]),
        ('Step 2. The perpendicular needs room on both sides of A, so extend the line backwards to the left beyond A using a dotted line.', [DASH(A, (A[0] - 240, 420), GY, 8)]),
        ('Step 3. Put the compass point on A. Draw an arc that cuts the line on the left at P and on the right at Q. AP = AQ.', [pencil(A, r1, 45), arc(A, r1, 0, 70), arc(A, r1, 110, 180), named('P', P, 0, 38), named('Q', Q, 0, 38)]),
        ('Step 4. Open the compasses wider. Draw an arc above the line centred at P, then an arc centred at Q with the same width. Mark where they cross as R.', [pencil(P, r2, 40), thru(P, r2, R, 26), pencil(Q, r2, 140), thru(Q, r2, R, 26), named('R', R, 22, -12)]),
        ('Step 5. Join A to R. The angle RAB is 90 degrees, a right angle at the end of the line.', [seg(A, ext(A, R, 0.1), OR, 4), RIGHT(A[0], A[1], 30, PK, 1, -1), lab('90°', A, 80, -60, PK, 36)]),
    ]))

def angle135():
    A = (500, 420); L = (140, 420); Rr = (900, 420); r1 = 150; P = (A[0] - r1, 420); Q = (A[0] + r1, 420); r2 = 210; R = cc(P, r2, Q, r2)[0]; S = pol(A, r1, 90); T = pol(A, 230, 135)
    return autofit(seq('Constructing 135°', [
        ('We construct 135 degrees. This is 90 degrees plus 45 degrees. Step 1. Draw a line and mark A on it. Construct a 90 degree angle at A: arcs from A cut the line at P and Q.', [seg(L, Rr), named('A', A, 0, 38), arc(A, r1, 0, 70), arc(A, r1, 110, 180), named('P', P, 0, 38), named('Q', Q, 0, 38)]),
        ('Step 2. From P and Q draw equal arcs above the line that cross at R. Join A to R to make the 90 degree angle.', [thru(P, r2, R, 26), thru(Q, r2, R, 26), named('R', R, 0, -22), seg(A, ext(A, R, 0.12), OR, 4), RIGHT(A[0], A[1], 28, PK, 1, -1)]),
        ('Step 3. The angle between AR and AP is also 90 degrees. We will bisect this angle to get 45 degrees. First mark the point S where the arc from A cuts AR.', [arc(A, r1, 90, 180, GR), named('S', S, 26, 6)]),
        ('Step 4. From P and from S draw two arcs of equal radius that cross between the lines at T.', [thru(P, 110, pol(A, 200, 135), 22, GR), thru(S, 110, pol(A, 200, 135), 22, GR)]),
        ('Step 5. Join A to T with a ruler and extend it. The angle between AT and AP is 45 degrees.', [seg(A, T, GR, 4), named('T', T, -24, -10, GR)]),
        ('Now measure from the right-hand line AQ round to AT: 90 + 45 = 135 degrees. Measure with a protractor to check.', [arc(A, 70, 0, 135, PK), lab('135°', A, 0, -95, PK, 36), W('90° + 45° = 135°', 1010, 180, s=38, c=Y, k='center')]),
    ]))

# ------------------------------------------------------------------ triangles
def _place(a, b, c, u, x=330, y=430):
    """triangle with AB = a, AC = b, BC = c (in cm); returns A, B, C"""
    A = (x, y); Bp = (x + a * u, y); C = cc(A, b * u, Bp, c * u)[0]; return A, Bp, C

def triangle_sss(a, b, c, u):
    A, Bp, C = _place(a, b, c, u)
    return autofit(seq('Triangle with sides %d, %d and %d cm' % (a, b, c), [
        ('We construct triangle ABC with AB = %d cm, AC = %d cm and BC = %d cm. Step 1. Draw the base AB exactly %d centimetres long using a ruler.' % (a, b, c, a), [seg(A, Bp), named('A', A, -4, 40), named('B', Bp, 4, 40), lab('%d cm' % a, mid(A, Bp), 0, 44, GR, 34)]),
        ('Step 2. Open the compasses to %d centimetres on the ruler. Put the point on A and draw an arc above AB.' % b, [pencil(A, b * u, 70), thru(A, b * u, C, 26)]),
        ('Step 3. Open the compasses to %d centimetres. Put the point on B and draw an arc that cuts the first arc. The crossing point is C.' % c, [pencil(Bp, c * u, 110), thru(Bp, c * u, C, 26), named('C', C, 0, -18)]),
        ('Step 4. Join A to C and B to C with the ruler. Triangle ABC is complete.', [seg(A, C, OR), seg(Bp, C, OR), lab('%d cm' % b, mid(A, C), -50, -4, GR, 34), lab('%d cm' % c, mid(Bp, C), 52, -4, GR, 34)]),
        ('Check with the ruler: AB is %d cm, AC is %d cm and BC is %d cm. This is the SSS construction: side, side, side.' % (a, b, c), [W('SSS: side, side, side', 1010, 170, s=38, c=Y, k='center')]),
    ]))

def triangle_sas(a, b, deg):
    u = 40; A = (330, 430); Bp = (A[0] + a * u, A[1]); r = 130; C = pol(A, b * u, deg)
    if deg == 60:
        P = (A[0] + r, A[1]); Q = pol(A, r, 60)
        mk = [('Step 2. Make the 60 degree angle at A. Put the compass point on A and draw an arc that cuts AB at P and curves above the line.', [pencil(A, r, 20), arc(A, r, -3, 75), named('P', P, 6, 38)]),
              ('Step 3. Keep the same width. Put the compass point on P and draw an arc across the first arc. Mark the crossing point Q.', [thru(P, r, Q, 24), named('Q', Q, -26, -8)]),
              ('Step 4. Draw a long line from A through Q. The angle between this line and AB is 60 degrees.', [seg(A, pol(A, 340, 60), OR, 4), arc(A, 70, 0, 60, PK), lab('60°', A, 100, -40, PK, 34)])]
    else:
        r = 110; P = (A[0] - r, A[1]); Q = (A[0] + r, A[1]); Rr = cc(P, 150, Q, 150)[0]
        mk = [('Step 2. Make the 90 degree angle at A. Put the compass point on A and draw arcs that cut the line at P (left of A) and Q (right of A). Extend the line to the left first.', [DASH(A, (A[0] - 160, A[1]), GY, 8), pencil(A, r, 45), arc(A, r, 0, 70), arc(A, r, 110, 180), named('P', P, 0, 38), named('Q', Q, 0, 38)]),
              ('Step 3. Open the compasses wider. Draw equal arcs from P and from Q that cross above A at R.', [thru(P, 150, Rr, 24), thru(Q, 150, Rr, 24), named('R', Rr, 22, -12)]),
              ('Step 4. Draw a long line from A through R. The angle between this line and AB is 90 degrees.', [seg(A, pol(A, 250, 90), OR, 4), RIGHT(A[0], A[1], 28, PK, 1, -1), lab('90°', A, 70, -60, PK, 34)])]
    st = [('We construct triangle ABC with AB = %d cm, AC = %d cm and the angle at A equal to %d degrees. Step 1. Draw the line AB, %d centimetres long.' % (a, b, deg, a), [seg(A, Bp), named('A', A, -4, 40), named('B', Bp, 4, 40), lab('%d cm' % a, mid(A, Bp), 90, 50, GR, 34)])]
    st += mk
    st += [('Step 5. Open the compasses to %d centimetres on the ruler. Put the point on A and draw a small arc across the line from A. Where it cuts the line is C.' % b, [pencil(A, b * u, deg), thru(A, b * u, C, 12, GR), named('C', C, -22, -8)]),
           ('Step 6. Join C to B with the ruler. Triangle ABC is complete. Two sides and the angle between them were given, so this is the SAS construction.', [seg(C, Bp, OR, 4), lab('%d cm' % b, mid(A, C), -52, -4, GR, 34), W('SAS: side, angle, side', 1010, 170, s=36, c=Y, k='center')])]
    return autofit(seq('Triangle: %d cm, %d cm and %d°' % (a, b, deg), st))

# ------------------------------------------------------------------ circles and triangles
def _pb(P, Q, r):
    X, Y_ = cc(P, r, Q, r); return [thru(P, r, X, 14), thru(P, r, Y_, 14), thru(Q, r, X, 14), thru(Q, r, Y_, 14)], X, Y_

def circumcircle(a, b, c, u):
    A, Bp, C = _place(a, b, c, u, 330, 370)
    r1 = max(0.62 * a * u, 0.5 * a * u + 25); r2 = max(0.62 * c * u, 0.5 * c * u + 25)
    a1, X1, Y1 = _pb(A, Bp, r1); a2, X2, Y2 = _pb(Bp, C, r2); O = line_x(X1, Y1, X2, Y2); R = D(O, A)
    kind = 'right-angled' if abs(a * a - b * b - c * c) < 0.01 or abs(b * b - a * a - c * c) < 0.01 or abs(c * c - a * a - b * b) < 0.01 else 'acute'
    return autofit(seq('Circle through the corners of a %d-%d-%d triangle' % (a, b, c), [
        ('We want a circle that passes through A, B and C. This is the circumcircle. Step 1. Construct triangle ABC with sides %d cm, %d cm and %d cm, using the compasses and ruler.' % (a, b, c), [seg(A, Bp), seg(A, C), seg(Bp, C), named('A', A, -6, 40), named('B', Bp, 6, 40), named('C', C, 0, -18)]),
        ('Step 2. Construct the perpendicular bisector of AB. Open the compasses to more than half of AB and draw arcs above and below AB from both A and B. Join the crossing points.', a1 + [seg(ext(Y1, X1, 0.01), ext(X1, Y1, 0.01), OR)]),
        ('Step 3. Construct the perpendicular bisector of BC in the same way. Draw arcs from B and from C and join where they cross.', a2 + [seg(ext(Y2, X2, 0.1), ext(X2, Y2, 0.1), GR)]),
        ('Step 4. The two bisectors meet at the point O. This is the centre of the circle. It is the same distance from A, B and C. %s' % ('In a right-angled triangle O lies on the longest side.' if kind == 'right-angled' else 'Here O lies inside the triangle.'), [named('O', O, 20, 30, PK)]),
        ('Step 5. Open the compasses to the length OA. Put the point on O and draw a circle. It passes through A, B and C.', [pencil(O, R, 200), CI(O[0], O[1], R, PK)]),
        ('The circumcircle passes through all three corners of the triangle. Its centre is where the perpendicular bisectors meet, and OA = OB = OC.', [W('OA = OB = OC', 1010, 170, s=40, c=Y, k='center')]),
    ]))

def incircle(a, b, c, u):
    A, Bp, C = _place(a, b, c, u, 300, 430)
    def bis(V, P1, P2, r1, r2):
        a1, a2 = ang(V, P1), ang(V, P2); X = pol(V, r1, a1); Y_ = pol(V, r1, a2); R = max(cc(X, r2, Y_, r2), key=lambda p: D(p, V)); return X, Y_, R
    XA, YA, RA = bis(A, Bp, C, 150, 100); XB, YB, RB = bis(Bp, C, A, 150, 100); I = line_x(A, RA, Bp, RB); F = foot(I, A, Bp); rr = D(I, F)
    rad = rr * 1.6; hx = math.sqrt(rad ** 2 - (A[1] - I[1]) ** 2); X1, X2 = (I[0] - hx, A[1]), (I[0] + hx, A[1])
    return autofit(seq('Circle inside a %d-%d-%d triangle' % (a, b, c), [
        ('We want a circle that touches all three sides from inside. This is the incircle. Step 1. Construct triangle ABC with sides %d cm, %d cm and %d cm.' % (a, b, c), [seg(A, Bp), seg(A, C), seg(Bp, C), named('A', A, -6, 40), named('B', Bp, 6, 40), named('C', C, 0, -18)]),
        ('Step 2. Bisect angle A. Draw an arc from A that cuts AB and AC, then two equal arcs from those points that cross inside the triangle. Join A to the crossing point.', [arc(A, 150, 0, ang(A, C)), thru(XA, 100, RA, 22), thru(YA, 100, RA, 22), seg(A, ext(A, RA, 0.9), OR)]),
        ('Step 3. Bisect angle B in the same way. Draw an arc from B cutting BA and BC, then equal arcs that cross, and join B to the crossing point.', [arc(Bp, 150, ang(Bp, C), 180, GR), thru(XB, 100, RB, 22, GR), thru(YB, 100, RB, 22, GR), seg(Bp, ext(Bp, RB, 0.9), GR)]),
        ('Step 4. The two bisectors meet at the point I. This is the centre of the incircle.', [named('I', I, 18, -16, PK)]),
        ('Step 5. Find the radius. From I draw an arc that cuts AB at two points. From each of those points draw equal arcs below AB and join I to where they cross. This line meets AB at F at a right angle.', [arc(I, rad, ang(I, X1), ang(I, X2), PK), dot(X1, PK), dot(X2, PK), named('F', F, 0, 40, Y), seg(I, F, Y), RIGHT(F[0], F[1], 22, Y, 1, -1)]),
        ('Step 6. Open the compasses to the length IF. Put the point on I and draw the circle. It touches AB, BC and CA from inside.', [pencil(I, rr, 150), CI(I[0], I[1], rr, PK), W('IF is the radius', 1030, 170, s=38, c=Y, k='center')]),
    ]))

# topic number -> list of builders (three or more worked videos for every case)
BOARDS = {
    1: [lambda: bisect_line(6, 60), lambda: bisect_line(8, 50), lambda: bisect_line(10, 40), lambda: bisect_angle(50), lambda: bisect_angle(80), lambda: bisect_angle(100)],
    2: [angle60_30, angle120, angle90_45, angle90_end, angle135],
    3: [lambda: triangle_sss(6, 4, 5, 45), lambda: triangle_sss(7, 5, 6, 40), lambda: triangle_sss(5, 5, 5, 50), lambda: triangle_sas(6, 4, 60), lambda: triangle_sas(5, 4, 90), lambda: triangle_sas(7, 5, 60)],
    9: [lambda: circumcircle(6, 4, 5, 45), lambda: circumcircle(5, 4, 3, 50), lambda: circumcircle(6, 5, 5, 45), lambda: incircle(6, 4, 5, 60), lambda: incircle(5, 4, 3, 70), lambda: incircle(6, 5, 5, 60)],
}

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for k, fs in BOARDS.items():
        for i, f in enumerate(fs):
            try: bd = f(); nb = render(bd, os.path.join(out, 'e41_%d_%d' % (k, i))); print(k, i, bd['title'], nb)
            except AssertionError as e: print('FAIL', k, i, e)
