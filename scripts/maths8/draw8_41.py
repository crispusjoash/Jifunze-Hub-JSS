"""Grade 8 Mathematics 4.1 Geometrical Constructions: step-by-step drawing boards."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *

def bisect_line():
    A, Bp = (380, 330), (900, 330); r = 290; M_ = mid(A, Bp); P, Q = cc(A, r, Bp, r)
    return seq('Bisecting a line', [
        ('Step 1. Draw the line AB with a ruler and a sharp pencil. Label the ends A and B. We shall bisect it, which means cut it into two equal halves.', [seg(A, Bp, WH), named('A', A, 0, 38), named('B', Bp, 0, 38)]),
        ('Step 2. Open the compasses to more than half of AB. Put the sharp point on A. Keep this width for the whole construction.', [pencil(A, r, 35)]),
        ('Step 3. Without changing the width, draw an arc above the line and another arc below the line, both centred at A.', [arc(A, r, 8, 48), arc(A, r, -48, -8)]),
        ('Step 4. Now put the compass point on B. Keep the same width. Draw an arc above and below the line so that they cut the first arcs.', [pencil(Bp, r, 145, GY), arc(Bp, r, 132, 172), arc(Bp, r, 188, 228)]),
        ('Step 5. The arcs cross at two points. Mark them P above the line and Q below the line.', [named('P', P, 28, -8), named('Q', Q, 28, 12)]),
        ('Step 6. Place the ruler through P and Q and draw a straight line. It cuts AB at M.', [seg(ext(Q, P, 0.06), ext(P, Q, 0.06), OR), named('M', M_, 22, 38, OR)]),
        ('M is the midpoint of AB, so AM equals MB. The line PQ meets AB at a right angle. We call PQ the perpendicular bisector of AB.', [tick(mid(A, M_), 0), tick(mid(M_, Bp), 0), RIGHT(M_[0], M_[1], 26, PK, 1, -1), W('AM = MB', 1010, 220, s=40, c=Y, k='center'), W('PQ is at 90° to AB', 1010, 280, s=40, c=PK, k='center')]),
    ])

def bisect_angle():
    B_ = (300, 430); A_ = pol(B_, 400, 50); C_ = pol(B_, 640, 0); P = pol(B_, 170, 50); Q = pol(B_, 170, 0); R = max(cc(P, 110, Q, 110), key=lambda p: D(p, B_)); Z = pol(B_, 520, 25)
    return seq('Bisecting an angle', [
        ('Step 1. Draw any angle ABC. B is the corner, called the vertex. BA and BC are the two arms.', [seg(B_, A_), seg(B_, C_), named('B', B_, -24, 36), named('A', A_, -10, -18), named('C', C_, 10, 36)]),
        ('Step 2. Put the compass point on B. Draw an arc that cuts both arms. Call the points where it cuts the arms P and Q.', [pencil(B_, 170, 20), arc(B_, 170, -5, 55), named('P', P, -26, -8), named('Q', Q, 10, 36)]),
        ('Step 3. Put the compass point on P. Open the compasses to more than half of PQ and draw an arc inside the angle.', [pencil(P, 110, 300), thru(P, 110, R, 24)]),
        ('Step 4. Keep the same width. Put the compass point on Q and draw another arc that crosses the first one. Mark the crossing point R.', [pencil(Q, 110, 150), thru(Q, 110, R, 24), named('R', R, 18, -14)]),
        ('Step 5. Place the ruler on B and R. Draw a straight line from B through R. This is the angle bisector.', [seg(B_, Z, OR, 4)]),
        ('The line BR divides the angle into two equal angles. If angle ABC is 50 degrees, each part is 25 degrees. Check with a protractor.', [arc(B_, 90, 0, 25, PK), arc(B_, 118, 25, 50, GR), lab('25°', B_, 215, -8, PK, 34), lab('25°', B_, 150, -130, GR, 34), W('equal angles', 900, 230, s=40, c=Y, k='center')]),
    ])

def angle60():
    A = (300, 400); Bp = (860, 400); r = 260; Cp = (A[0] + r, A[1]); Dp = pol(A, r, 60)
    return seq('Constructing 60 degrees and 30 degrees', [
        ('Step 1. Draw a line AB with a ruler. Mark the point A where the angle will be.', [seg(A, Bp), named('A', A, 0, 38), named('B', Bp, 0, 38)]),
        ('Step 2. Open the compasses to a radius of about 6 centimetres. Put the point on A and draw an arc that cuts AB at C and curves up above the line.', [pencil(A, r, 20), arc(A, r, -3, 75), named('C', Cp, 10, 38)]),
        ('Step 3. Keep the same width. Move the compass point to C and draw a second arc that cuts the first arc. Mark the crossing point D.', [pencil(Cp, r, 130), thru(Cp, r, Dp, 24), named('D', Dp, -26, -10)]),
        ('Step 4. Join A to D with a ruler and extend the line a little. The angle DAB is 60 degrees.', [seg(A, pol(A, 440, 60), OR, 4), arc(A, 80, 0, 60, PK), lab('60°', A, 40, -85, PK, 36)]),
        ('Step 5. To make 30 degrees, bisect this 60 degree angle. From C and from D draw two arcs of equal radius that cross inside the angle at E.', [thru(Cp, 150, pol(A, 200, 30), 20, GR), thru(Dp, 150, pol(A, 200, 30), 20, GR)]),
        ('Step 6. Draw the line AE. Now angle EAB is 30 degrees and angle DAE is 30 degrees.', [seg(A, pol(A, 420, 30), GR, 4), arc(A, 110, 0, 30, GR), lab('30°', A, 215, -8, GR, 34), W('60° ÷ 2 = 30°', 1000, 180, s=40, c=Y, k='center')]),
    ])

def angle90():
    A = (500, 420); L = (140, 420); Rr = (900, 420); r1 = 150; P = (A[0] - r1, 420); Q = (A[0] + r1, 420); r2 = 210; R = cc(P, r2, Q, r2)[0]
    return seq('Constructing 90 degrees and 45 degrees', [
        ('Step 1. Draw a line and mark a point A on it. We shall construct a 90 degree angle at A, a perpendicular to the line.', [seg(L, Rr), named('A', A, 0, 38)]),
        ('Step 2. Put the compass point on A. With any radius draw arcs that cut the line on both sides of A. Mark the points P and Q.', [pencil(A, r1, 45), arc(A, r1, 0, 70), arc(A, r1, 110, 180), named('P', P, 0, 38), named('Q', Q, 0, 38)]),
        ('Step 3. Open the compasses wider than AP. Put the point on P and draw an arc above the line.', [pencil(P, r2, 40), thru(P, r2, R, 26)]),
        ('Step 4. Keep the same width. Put the point on Q and draw an arc that crosses the first one at R.', [pencil(Q, r2, 140), thru(Q, r2, R, 26), named('R', R, 22, -12)]),
        ('Step 5. Join A to R with a ruler. The angle RAQ is 90 degrees.', [seg(A, ext(A, R, 0.12), OR, 4), RIGHT(A[0], A[1], 30, PK, 1, -1), lab('90°', A, 80, -60, PK, 36)]),
        ('Step 6. To make 45 degrees, bisect the 90 degree angle. Draw arcs of equal radius from the points where an arc cuts the two arms, and join A to where they cross.', [arc(A, 100, 0, 90, GR), thru(pol(A, 100, 0), 90, pol(A, 150, 45), 22, GR), thru(pol(A, 100, 90), 90, pol(A, 150, 45), 22, GR), seg(A, pol(A, 330, 45), GR, 4), lab('45°', A, 140, -55, GR, 34)]),
    ])

def triangle_sss():
    u = 45; A = (360, 430); Bp = (A[0] + 6 * u, A[1]); rb, ra = 5 * u, 4 * u; C = cc(A, ra, Bp, rb)[0]
    return seq('Constructing a triangle with three sides', [
        ('We construct triangle ABC with AB = 6 cm, AC = 4 cm and BC = 5 cm. Step 1. Draw the base AB exactly 6 centimetres long using a ruler.', [seg(A, Bp), named('A', A, -4, 40), named('B', Bp, 4, 40), lab('6 cm', mid(A, Bp), 0, 44, GR, 34)]),
        ('Step 2. Open the compasses to 4 centimetres on the ruler. Put the point on A and draw an arc above AB.', [pencil(A, ra, 70), arc(A, ra, 40, 95)]),
        ('Step 3. Open the compasses to 5 centimetres. Put the point on B and draw an arc that cuts the first arc. The crossing point is C.', [pencil(Bp, rb, 110), thru(Bp, rb, C, 22), named('C', C, 0, -18)]),
        ('Step 4. Join A to C and B to C with the ruler. Triangle ABC is complete.', [seg(A, C, OR), seg(Bp, C, OR), lab('4 cm', mid(A, C), -50, -4, GR, 34), lab('5 cm', mid(Bp, C), 52, -4, GR, 34)]),
        ('Check with the ruler: AB is 6 cm, AC is 4 cm and BC is 5 cm. Any triangle can be built this way when the three sides are known. This is called the SSS construction.', [W('SSS: side, side, side', 1000, 150, s=40, c=Y, k='center')]),
    ])

def _tri(y=440, u=45, x=330):
    A = (x, y); Bp = (A[0] + 6 * u, A[1]); C = cc(A, 4 * u, Bp, 5 * u)[0]; return A, Bp, C

def perp_bisector_ops(P, Q, r, side=0):
    """the arcs and the line for the perpendicular bisector of P-Q (compass arcs drawn on both sides)"""
    X, Y_ = cc(P, r, Q, r); return X, Y_

def circumcircle():
    A, Bp, C = _tri(350)
    def pb(P, Q, r):
        X, Y_ = cc(P, r, Q, r); return [thru(P, r, X, 14), thru(P, r, Y_, 14), thru(Q, r, X, 14), thru(Q, r, Y_, 14)], X, Y_
    r1, r2 = 160, 170
    a1, X1, Y1 = pb(A, Bp, r1); a2, X2, Y2 = pb(Bp, C, r2)
    O = line_x(X1, Y1, X2, Y2); R = D(O, A)
    return seq('Circle through the three corners of a triangle', [
        ('We want a circle that passes through A, B and C. This is the circumcircle. Step 1. Construct triangle ABC with a ruler and compasses.', [seg(A, Bp), seg(A, C), seg(Bp, C), named('A', A, -6, 40), named('B', Bp, 6, 40), named('C', C, 0, -18)]),
        ('Step 2. Construct the perpendicular bisector of AB. Open the compasses to more than half of AB, and draw arcs above and below AB from both A and B.', a1 + [seg(ext(Y1, X1, 0.01), ext(X1, Y1, 0.01), OR)]),
        ('Step 3. Construct the perpendicular bisector of BC in the same way. Draw arcs from B and from C and join where they cross.', a2 + [seg(ext(Y2, X2, 0.1), ext(X2, Y2, 0.1), GR)]),
        ('Step 4. The two bisectors meet at the point O. This is the centre of the circle. It is the same distance from A, B and C.', [named('O', O, 20, 30, PK)]),
        ('Step 5. Open the compasses to the length OA. Put the point on O and draw a circle. It passes through A, B and C.', [pencil(O, R, 200), CI(O[0], O[1], R, PK)]),
        ('The circumcircle passes through all three corners of the triangle. Its centre is where the perpendicular bisectors meet.', [W('OA = OB = OC', 1010, 160, s=40, c=Y, k='center')]),
    ])

def incircle():
    A, Bp, C = _tri(430, 62, 300)
    def bis(V, P1, P2, r1, r2):
        """angle bisector at V between rays to P1 and P2"""
        a1, a2 = ang(V, P1), ang(V, P2); X = pol(V, r1, a1); Y_ = pol(V, r1, a2); R = max(cc(X, r2, Y_, r2), key=lambda p: D(p, V))
        return X, Y_, R
    XA, YA, RA = bis(A, Bp, C, 150, 100); XB, YB, RB = bis(Bp, C, A, 150, 100)
    I = line_x(A, RA, Bp, RB)
    F = foot(I, A, Bp); rr = D(I, F); s = 1.4 * rr
    pa, pb_ = (I[0] - 90, A[1]), (I[0] + 90, A[1]); S = (I[0] - math.sqrt(max(rr * 1.8 ** 2 - (A[1] - I[1]) ** 2, 0)) if False else 0, 0)
    rad = rr * 1.6; hx = math.sqrt(rad ** 2 - (A[1] - I[1]) ** 2); X1, X2 = (I[0] - hx, A[1]), (I[0] + hx, A[1])
    return seq('Circle touching the three sides of a triangle', [
        ('We want a circle that touches all three sides from inside. This is the incircle. Step 1. Construct triangle ABC.', [seg(A, Bp), seg(A, C), seg(Bp, C), named('A', A, -6, 40), named('B', Bp, 6, 40), named('C', C, 0, -18)]),
        ('Step 2. Bisect angle A. Draw an arc from A that cuts AB and AC, then two equal arcs from those points that cross inside the triangle. Join A to the crossing point.', [arc(A, 150, 0, ang(A, C)), thru(XA, 100, RA, 22), thru(YA, 100, RA, 22), seg(A, ext(A, RA, 0.9), OR)]),
        ('Step 3. Bisect angle B in the same way. Draw an arc from B cutting BA and BC, then equal arcs that cross, and join B to the crossing point.', [arc(Bp, 150, ang(Bp, C), 180, GR), thru(XB, 100, RB, 22, GR), thru(YB, 100, RB, 22, GR), seg(Bp, ext(Bp, RB, 0.9), GR)]),
        ('Step 4. The two bisectors meet at the point I. This is the centre of the incircle.', [named('I', I, 18, -16, PK)]),
        ('Step 5. Find the radius. From I draw an arc that cuts AB at two points. From each of those points draw equal arcs below AB and join I to where they cross. This line meets AB at F at a right angle.', [arc(I, rad, ang(I, X1) , ang(I, X2) - 360 if False else ang(I, X2), PK), dot(X1, PK), dot(X2, PK), named('F', F, 0, 40, Y), seg(I, F, Y), RIGHT(F[0], F[1], 22, Y, 1, -1)]),
        ('Step 6. Open the compasses to the length IF. Put the point on I and draw the circle. It touches AB, BC and CA from inside.', [pencil(I, rr, 150), CI(I[0], I[1], rr, PK), W('IF is the radius', 1030, 170, s=40, c=Y, k='center')]),
    ])

def triangle_sas():
    A = (330, 430); u = 45; Bp = (A[0] + 6 * u, A[1]); r = 130; P = (A[0] + r, A[1]); Q = pol(A, r, 60); C = pol(A, 4 * u, 60)
    return seq('Triangle with two sides and an angle', [
        ('We construct triangle ABC with AB = 6 cm, AC = 4 cm and the angle at A equal to 60 degrees. Step 1. Draw the line AB, 6 centimetres long.', [seg(A, Bp), named('A', A, -4, 40), named('B', Bp, 4, 40), lab('6 cm', mid(A, Bp), 90, 80, GR, 34)]),
        ('Step 2. Make the 60 degree angle at A. Put the compass point on A and draw an arc that cuts AB at P and curves above the line.', [pencil(A, r, 20), arc(A, r, -3, 75), named('P', P, 6, 38)]),
        ('Step 3. Keep the same width. Put the compass point on P and draw an arc across the first arc. Mark the crossing point Q.', [thru(P, r, Q, 24), named('Q', Q, -26, -8)]),
        ('Step 4. Draw a long line from A through Q. The angle between this line and AB is 60 degrees.', [seg(A, pol(A, 340, 60), OR, 4), arc(A, 70, 0, 60, PK), lab('60°', A, 100, -40, PK, 34)]),
        ('Step 5. Open the compasses to 4 centimetres on the ruler. Put the point on A and mark an arc across the line from A. Where it cuts the line is C.', [pencil(A, 4 * u, 60), thru(A, 4 * u, C, 12, GR), named('C', C, -22, -8)]),
        ('Step 6. Join C to B with the ruler. Triangle ABC is complete. Two sides and the angle between them are known, so this is the SAS construction.', [seg(C, Bp, OR, 4), lab('4 cm', mid(A, C), -52, -4, GR, 34), W('SAS: side, angle, side', 1000, 160, s=38, c=Y, k='center')]),
    ])

BOARDS = {1: [bisect_line, bisect_angle], 2: [angle60, angle90], 3: [triangle_sss, triangle_sas], 4: [circumcircle, incircle]}   # topic index (from 1) -> board builders
def draws(): return {k: [f() for f in v] for k, v in BOARDS.items()}

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for k, fs in BOARDS.items():
        for f in fs:
            bd = f(); nb = render(bd, os.path.join(out, 'd41_%s' % f.__name__)); print(f.__name__, nb, 'beats')
