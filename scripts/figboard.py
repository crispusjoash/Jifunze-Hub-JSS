"""Drawn worked examples: for a worked example that is really a DRAWING (bearings, scale drawing with bearings, angles of elevation and depression, constructions ...)
the board shows the drawing being made, step by step, with the instruments (ruler, protractor, compasses) shown in use.
    drawn(grade, mid, t, k, q, steps, ans)  -> a board (mathdraw.seq) or None when the example has no drawing builder
The finished picture of each board is saved by register() as a PNG so that the notes card and the revision notes show the same drawing.
Everything is parsed from the example's own question, so every example gets its own numbers."""
import re, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathdraw import *
import instruments as I
M_ = '−'
FIG = {}          # (grade, module, topic, example index) -> picture key of the finished drawing
NUM = r'(\d+(?:\.\d+)?)'
def _n(x): return ('%g' % round(x, 1))
def b3(deg): return '%03d' % (int(round(deg)) % 360)

def _north(p, h=120, col=GY):
    return [DASH(p, (p[0], p[1] - h), col, n=10), W('N', p[0], p[1] - h - 12, s=30, c=col, k='center')]

# ------------------------------------------------------------------ bearings
def bearing_from_offsets(A, B, east, north, unit='km'):
    """bearing of B from A when B is `east` east and `north` north of A (negative: west / south)"""
    th = math.degrees(math.atan2(east, north)) % 360
    big = max(abs(east), abs(north), 0.001); s = 190 / big; O = (420, 330)
    P = (O[0] + east * s, O[1] - north * s)
    steps = [
        ('Step 1. Draw point %s. Through %s draw a straight north line, pointing up the page. Bearings are always measured from north.' % (A, A), [named(A, O, -26, 34), _north(O, 150)]),
        ('Step 2. Place %s: it is %s %s %s and %s %s %s of %s. Go %s across, then %s %s, and mark the point %s. Draw dotted lines to show the right-angled triangle.' % (B, _n(abs(east)), unit, 'east' if east >= 0 else 'west', _n(abs(north)), unit, 'north' if north >= 0 else 'south', A, 'right' if east >= 0 else 'left', 'up' if north >= 0 else 'down', '' , B),
         [DASH(O, (P[0], O[1]), GY, n=8), DASH((P[0], O[1]), P, GY, n=8), named(B, P, 24 if east >= 0 else -24, -14 if north >= 0 else 30),
          lab('%s %s' % (_n(abs(east)), unit), ((O[0] + P[0]) / 2, O[1]), 0, 34 if north >= 0 else -14, GR, 30), lab('%s %s' % (_n(abs(north)), unit), (P[0], (O[1] + P[1]) / 2), 56 if east >= 0 else -56, 8, GR, 30)]),
        ('Step 3. Join %s to %s with a ruler. The bearing of %s from %s is the angle measured CLOCKWISE from the north line to the line %s%s.' % (A, B, B, A, A, B), [seg(O, P, OR, 4), BARC(O[0], O[1], 70, 0, th, PK)], I.ruler(O, P, max(2, int(D(O, P) / 40)), D(O, P) / max(2, int(D(O, P) / 40)), 1, 34, label=False)),
        ('Step 4. Check with a protractor. %s' % ('Put its centre on %s and its 0 line along north. Read clockwise: %d degrees.' % (A, round(th)) if th <= 180 else 'Reading clockwise needs more than 180, so measure the other way: %d degrees anticlockwise from north. Then 360 − %d = %d degrees clockwise.' % (round(360 - th), round(360 - th), round(th))),
         [lab('%s°' % b3(th), O, 100 * math.sin(math.radians(th / 2)) + 8, -100 * math.cos(math.radians(th / 2)), PK, 34)], I.protractor(O, 90, 130, flip=(th <= 180), mark=(th if th <= 180 else 360 - th))),
        ('The tangent of the angle from north is east ÷ north = %s ÷ %s, so the angle is %d degrees. The bearing of %s from %s is %s degrees. A bearing is always written with three figures.' % (_n(abs(east)), _n(abs(north)) if north else '0', round(th), B, A, b3(th)),
         [W('bearing of %s from %s = %s°' % (B, A, b3(th)), O[0] + 330, 190, s=34, c=Y, k='center')]),
    ]
    return autofit(seq('Bearing of %s from %s' % (B, A), steps))

def compass_to_true(parts):
    """parts: list of (ns, deg, ew) compass bearings such as N30°E; draws each from the same centre and shows the true bearing"""
    O = (420, 330); R = 190; cols = [OR, GR, PK]; steps = []
    steps.append(('Step 1. A compass bearing is written from north or south, then an angle, then east or west. Draw a cross with N at the top, S at the bottom, E on the right and W on the left, meeting at the centre.',
                  [seg((O[0] - R - 40, O[1]), (O[0] + R + 40, O[1]), GY), seg((O[0], O[1] - R - 40), (O[0], O[1] + R + 40), GY), W('N', O[0], O[1] - R - 52, s=34, c=Y, k='center'), W('S', O[0], O[1] + R + 78, s=34, c=Y, k='center'),
                   W('E', O[0] + R + 62, O[1] + 10, s=34, c=Y, k='center'), W('W', O[0] - R - 62, O[1] + 10, s=34, c=Y, k='center'), dot(O)]))
    for i, (ns, deg, ew) in enumerate(parts[:3]):
        col = cols[i % 3]
        t = {('N', 'E'): deg, ('N', 'W'): 360 - deg, ('S', 'E'): 180 - deg, ('S', 'W'): 180 + deg}[(ns, ew)]
        P = BPT(O[0], O[1], R, t); side = 'north' if ns == 'N' else 'south'; wh = 'east' if ew == 'E' else 'west'
        base_b = 0 if ns == 'N' else 180
        how = {('N', 'E'): 'The angle is from north towards east, so the true bearing is %d°.' % deg, ('N', 'W'): 'From north towards west: the true bearing is 360 − %d = %d°.' % (deg, t),
               ('S', 'E'): 'From south towards east: the true bearing is 180 − %d = %d°.' % (deg, t), ('S', 'W'): 'From south towards west: the true bearing is 180 + %d = %d°.' % (deg, t)}[(ns, ew)]
        steps.append(('Step %d. %s%d°%s: start at %s, turn %d degrees towards %s and draw the line. Then count the bearing clockwise from north. %s' % (i + 2, ns, deg, ew, side, deg, wh, how),
                      [seg(O, P, col, 5), arc_b(O, 60 + 14 * i, base_b, t if ns == 'N' and ew == 'E' else (base_b + (deg if ew == 'E' else -deg)), col), W('%s°' % b3(t), P[0] + (44 if P[0] >= O[0] else -44), P[1] + (-8 if P[1] < O[1] else 24), s=32, c=col, k='center')],
                      I.protractor(O, 90 if ns == 'N' else 270, 140, flip=(ew == 'E') == (ns == 'N'), mark=deg)))
    steps.append(('So %s. A true bearing is the angle measured clockwise from north, written with three figures.' % ', '.join('%s%d°%s = %s°' % (ns, d, ew, b3({('N', 'E'): d, ('N', 'W'): 360 - d, ('S', 'E'): 180 - d, ('S', 'W'): 180 + d}[(ns, ew)])) for ns, d, ew in parts[:3]), []))
    return autofit(seq('Compass bearing to true bearing', steps))

def arc_b(O, r, b0, b1, col):
    b0 %= 360; b1 %= 360
    if b1 < b0: b0, b1 = b1, b0
    return BARC(O[0], O[1], r, b0, b1, col)

def true_to_compass(degs):
    O = (420, 330); R = 190; cols = [OR, GR, PK]; steps = []
    steps.append(('Step 1. Draw a cross with N, S, E and W. A true bearing is measured clockwise from north, so we start at the top and turn clockwise.', [seg((O[0] - R - 40, O[1]), (O[0] + R + 40, O[1]), GY), seg((O[0], O[1] - R - 40), (O[0], O[1] + R + 40), GY), W('N', O[0], O[1] - R - 52, s=34, c=Y, k='center'), W('S', O[0], O[1] + R + 78, s=34, c=Y, k='center'), W('E', O[0] + R + 62, O[1] + 10, s=34, c=Y, k='center'), W('W', O[0] - R - 62, O[1] + 10, s=34, c=Y, k='center'), dot(O)]))
    for i, t in enumerate(degs[:3]):
        col = cols[i % 3]; P = BPT(O[0], O[1], R, t)
        if t <= 90: ns, a, ew = 'N', t, 'E'
        elif t <= 180: ns, a, ew = 'S', 180 - t, 'E'
        elif t <= 270: ns, a, ew = 'S', t - 180, 'W'
        else: ns, a, ew = 'N', 360 - t, 'W'
        steps.append(('Step %d. Draw the line at %s°: turn %d degrees clockwise from north with the protractor. It lies in the %s%s quarter. The nearest of north or south is %s, at %d degrees, so the compass bearing is %s%d°%s.' % (i + 2, b3(t), t, 'north' if ns == 'N' else 'south', 'east' if ew == 'E' else 'west', 'north' if ns == 'N' else 'south', a, ns, a, ew),
                      [seg(O, P, col, 5), BARC(O[0], O[1], 60 + 14 * i, 0, t, col), W('%s°%s%s' % (ns, a, ew), P[0] + (70 if P[0] >= O[0] else -70), P[1] + (-8 if P[1] < O[1] else 26), s=30, c=col, k='center')],
                      I.protractor(O, 90, 140, flip=(t <= 180), mark=t if t <= 180 else 360 - t)))
    return autofit(seq('True bearing to compass bearing', steps))

def directions_to_true(items):
    """items: [(word, bearing)] such as ('east', 90): a cross with the lines drawn and read clockwise from north"""
    O = (420, 330); R = 190; cols = [OR, GR, PK]; steps = []
    steps.append(('Step 1. Draw a cross: N at the top, E on the right, S at the bottom and W on the left. True bearings are measured clockwise from north.', [seg((O[0] - R - 40, O[1]), (O[0] + R + 40, O[1]), GY), seg((O[0], O[1] - R - 40), (O[0], O[1] + R + 40), GY), W('N', O[0], O[1] - R - 52, s=34, c=Y, k='center'), W('S', O[0], O[1] + R + 78, s=34, c=Y, k='center'), W('E', O[0] + R + 62, O[1] + 10, s=34, c=Y, k='center'), W('W', O[0] - R - 62, O[1] + 10, s=34, c=Y, k='center'), dot(O)]))
    for i, (w, b) in enumerate(items):
        col = cols[i % 3]; P = BPT(O[0], O[1], R, b)
        steps.append(('Step %d. Due %s: start at north and turn clockwise until you face %s. You turn %d degrees, so the true bearing of %s is %s°.' % (i + 2, w, w, b, w, b3(b)), [seg(O, P, col, 5), BARC(O[0], O[1], 60 + 14 * i, 0, b, col) if b else [], W('%s° (%s)' % (b3(b), w), P[0] + (70 if P[0] > O[0] + 5 else -70 if P[0] < O[0] - 5 else 0), P[1] + (-14 if P[1] < O[1] - 5 else 30 if P[1] > O[1] + 5 else 0) - (24 if abs(P[0] - O[0]) < 5 and P[1] < O[1] else 0), s=30, c=col, k='center')], I.protractor(O, 90, 140, flip=(b <= 180), mark=(b if b <= 180 else 360 - b)) if b else []))
    steps.append(('So %s. Remember: north is 000°, east 090°, south 180° and west 270°; the in-between directions are 045°, 135°, 225° and 315°.' % ', '.join('%s = %s°' % (w, b3(b)) for w, b in items), []))
    return autofit(seq('True bearings of directions', steps))

def angle_abc(A, B, b1, B2, C, b2):
    """B is on bearing b1 from A and C on bearing b2 from B: draw both legs and find the angle ABC at B"""
    ba = (b1 + 180) % 360; ang = abs((ba - b2 + 180) % 360 - 180)
    O = (380, 400); L1 = 170; L2 = 170
    P = BPT(O[0], O[1], L1, b1); Q = BPT(P[0], P[1], L2, b2)
    steps = [('Step 1. Draw %s and a north line through it. Draw %s on a bearing of %s° from %s: protractor at %s, 0 line on north, %s° clockwise.' % (A, B, b3(b1), A, A, b3(b1)), [named(A, O, -26, 34), _north(O, 120), seg(O, P, OR, 4), named(B, P, 24, -10), BARC(O[0], O[1], 60, 0, b1, PK)], I.protractor(O, 90, 110, flip=(b1 <= 180), mark=b1 if b1 <= 180 else 360 - b1)),
             ('Step 2. Draw a north line through %s. Measure %s° clockwise from this north line and draw the line %s%s.' % (B, b3(b2), B, C), [_north(P, 120), seg(P, Q, GR, 4), named(C, Q, 24, -10), BARC(P[0], P[1], 60, 0, b2, PK)], I.protractor(P, 90, 110, flip=(b2 <= 180), mark=b2 if b2 <= 180 else 360 - b2)),
             ('Step 3. The angle ABC lies between BA and BC. The bearing of %s from %s is %s° + 180° = %s°, and the bearing of %s from %s is %s°. So angle %s%s%s = %s° − %s° = %s°.' % (A, B, b3(b1), b3(ba), C, B, b3(b2), A, B, C, b3(max(ba, b2)), b3(min(ba, b2)), round(ang)), [DASH(P, O, GY, n=8), W('angle %s%s%s = %d°' % (A, B, C, round(ang)), 950, 190, s=32, c=Y, k='center')])]
    return autofit(seq('Angle %s%s%s from two bearings' % (A, B, C), steps))

def back_bearing(A, B, deg):
    back = (deg + 180) % 360; O = (330, 400); L = 230
    P = BPT(O[0], O[1], L, deg); Pn = (P[0], P[1] - 150 if P[1] > 190 else P[1] + 0)
    if P[1] < 190: P = (P[0], 190)
    steps = [
        ('Step 1. Draw point %s and a north line through it. Draw %s at a bearing of %s° from %s: measure %s° clockwise from north with a protractor and draw the line %s%s.' % (A, B, b3(deg), A, b3(deg), A, B),
         [named(A, O, -26, 34), _north(O, 160), seg(O, P, OR, 4), named(B, P, 24, -10), BARC(O[0], O[1], 70, 0, deg % 360 if deg <= 360 else 0, PK), W('%s°' % b3(deg), O[0] + 60 * math.sin(math.radians(deg / 2)) * 1.6 + 8, O[1] - 100, s=30, c=PK, k='center')],
         I.protractor(O, 90, 120, flip=(deg <= 180), mark=deg if deg <= 180 else 360 - deg)),
        ('Step 2. Now we want the bearing of %s from %s. Draw a north line through %s as well. The two north lines are parallel.' % (A, B, B), [_north(P, 130), DASH(P, O, GY, n=8)]),
        ('Step 3. At %s measure clockwise from north to the line %s%s. Because the north lines are parallel, the angle beside the line is %d° (alternate angles), so the bearing is %d° + 180° = %s°.' % (B, B, A, deg, deg, b3(back)), [BARC(P[0], P[1], 60, 0, back % 360, GR), W('%s°' % b3(back), P[0] + 20 * (1 if back < 180 else -1) + (48 if back < 180 else -48), P[1] + 40, s=30, c=GR, k='center')],
         I.protractor(P, 90, 120, flip=(back <= 180), mark=back if back <= 180 else 360 - back)),
        ('The bearing of %s from %s is %s° and the bearing of %s from %s is %s°. They differ by 180°: add 180° if the bearing is less than 180°, subtract 180° if it is more.' % (B, A, b3(deg), A, B, b3(back)), [W('back bearing = %s° %s 180° = %s°' % (b3(deg), '+' if deg < 180 else M_, b3(back)), 950, 180, s=30, c=Y, k='center')]),
    ]
    return autofit(seq('Bearing of %s from %s' % (A, B), steps))

def journey(legs, scale_cm, scale_km, unit='km', start='A'):
    """legs: [(distance, bearing)].  A scale drawing with ruler and protractor; the last step finds the closing distance and bearing"""
    names = [start] + [chr(ord(start) + i + 1) for i in range(len(legs))]
    # positions in map units
    pts = [(0.0, 0.0)]
    for d, b in legs: pts.append((pts[-1][0] + d * math.sin(math.radians(b)), pts[-1][1] + d * math.cos(math.radians(b))))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys), 1e-6); s = min(300.0 / span, 24.0 * scale_km / scale_cm * 0 + 300.0 / span)
    cx = 640 - (max(xs) + min(xs)) / 2 * s; cy = 320 + (max(ys) + min(ys)) / 2 * s
    P = [(cx + x * s, cy - y * s) for x, y in pts]
    steps = [('Step 1. Choose the scale: 1 cm on the map stands for %s %s. Draw point %s and a north line through it.' % (_n(scale_km), unit, names[0]), [named(names[0], P[0], -26, 34), _north(P[0], 90)])]
    for i, (d, b) in enumerate(legs):
        cm = d / scale_km * scale_cm
        steps.append(('Step %d. %s %s on a bearing of %s° is %s cm on the map (%s ÷ %s). Draw a north line at %s, put the protractor on it and mark %s° clockwise from north, then measure %s cm along that line with the ruler and mark %s.' % (i + 2, _n(d), unit, b3(b), _n(cm), _n(d), _n(scale_km), names[i], b3(b), _n(cm), names[i + 1]),
                      [seg(P[i], P[i + 1], OR, 4), named(names[i + 1], P[i + 1], 22 if P[i + 1][0] >= P[i][0] else -22, -12), BARC(P[i][0], P[i][1], 44, 0, b % 360 if b <= 360 else 0, PK), W('%s°' % b3(b), P[i][0] + 22 + 28 * math.sin(math.radians(b / 2)), P[i][1] - 70, s=26, c=PK, k='center') ] + ([_north(P[i], 90)] if i else []),
                      I.protractor(P[i], 90, 110, flip=(b <= 180), mark=(b if b <= 180 else 360 - b)) + I.ruler(P[i], P[i + 1], max(2, int(D(P[i], P[i + 1]) / 40)), D(P[i], P[i + 1]) / max(2, int(D(P[i], P[i + 1]) / 40)), 1, 30, label=False)))
    if len(legs) >= 2:
        dx, dy = pts[-1][0] - pts[0][0], pts[-1][1] - pts[0][1]; dist = math.hypot(dx, dy); th = math.degrees(math.atan2(dx, dy)) % 360
        steps.append(('Step %d. Join %s to %s with the ruler. It measures %s cm on the map, so the real distance is %s × %s = %s %s. The bearing of %s from %s is %s°.' % (len(legs) + 2, names[0], names[-1], _n(dist / scale_km * scale_cm), _n(dist / scale_km * scale_cm), _n(scale_km), _n(dist), unit, names[-1], names[0], b3(th)),
                      [seg(P[0], P[-1], GR, 4), W('%s %s' % (_n(dist), unit), (P[0][0] + P[-1][0]) / 2 + 40, (P[0][1] + P[-1][1]) / 2, s=28, c=GR, k='center')]))
    else:
        steps.append(('The point %s is %s %s from %s on a bearing of %s°. Always draw the north line first, measure the angle clockwise, then measure the distance with the scale.' % (names[1], _n(legs[0][0]), unit, names[0], b3(legs[0][1])), [W('scale 1 cm : %s %s' % (_n(scale_km), unit), 1000, 190, s=30, c=Y, k='center')]))
    return autofit(seq('Scale drawing with a bearing', steps))

# ------------------------------------------------------------------ angles of elevation and depression
def elevation(kind, height=None, dist=None, theta=None, sight=None):
    """kind 'elevation' or 'depression'.  height = vertical side (m), dist = horizontal distance (m), theta = the angle (degrees); None means 'to find' """
    h = height; d = dist; th = theta
    if th is None and h and d: th = math.degrees(math.atan2(h, d))
    if h is None and d and th: h = d * math.tan(math.radians(th))
    if d is None and h and th: d = h / math.tan(math.radians(th))
    if not (h and d): return None
    k = 300.0 / max(h, d) * 1.0
    s = min(230 / h, 400 / d)
    O = (260, 430); F = (260 + d * s, 430); T = (F[0], 430 - h * s)
    unk_h = height is None; unk_d = dist is None; unk_t = theta is None
    if kind == 'elevation':
        steps = [
            ('Step 1. Draw the ground as a horizontal line. Mark the observer at O. At the other end draw the vertical side of the right-angled triangle up from the ground, and mark its foot F.', [seg(O, (F[0] + 40, F[1])), named('O', O, -10, 38), named('F', F, 0, 38), seg(F, T, GR, 4), RIGHT(F[0], F[1], 24, Y, -1, -1)]),
            ('Step 2. Mark the top T. The line of sight is the straight line from the eye at O up to the top T. Draw it with a ruler.', [named('T', T, 20, -10), seg(O, T, OR, 4), W('line of sight', (O[0] + T[0]) / 2 - 20, (O[1] + T[1]) / 2 - 40, s=26, c=OR, k='center')], I.ruler(O, T, max(2, int(D(O, T) / 40)), D(O, T) / max(2, int(D(O, T) / 40)), -1, 30, label=False)),
            ('Step 3. The angle of elevation is the angle between the horizontal ground line and the line of sight, measured upwards at O. Mark it with an arc.%s' % (' It is %s°.' % _n(th) if not unk_t else ' It is the angle we must find.'), [arc(O, 90, 0, math.degrees(math.atan2(h, d)), PK), W('%s' % ('%s°' % _n(th) if not unk_t else 'θ = ?'), O[0] + 140, O[1] - 26, s=32, c=PK, k='center')], I.protractor(O, 0, 90, mark=math.degrees(math.atan2(h, d)))),
            ('Step 4. Write the known lengths on the sides: the vertical side FT = %s and the horizontal side OF = %s.' % ('%s m' % _n(h) if not unk_h else 'h (unknown)', '%s m' % _n(d) if not unk_d else 'd (unknown)'), [lab('%s' % ('%s m' % _n(h) if not unk_h else 'h = ?'), (F[0], (F[1] + T[1]) / 2), 62, 0, GR, 30), lab('%s' % ('%s m' % _n(d) if not unk_d else 'd = ?'), ((O[0] + F[0]) / 2, O[1]), 0, 44, GR, 30)]),
            ('The triangle OFT is right-angled at F, so we use tan θ = opposite ÷ adjacent = FT ÷ OF = height ÷ distance.', [W('tan θ = height ÷ distance', F[0] + 20, 190, s=30, c=Y, k='center')]),
        ]
        return autofit(seq('Angle of elevation', steps))
    # depression: observer on top of a cliff or tower looking down
    O = (260, 430); F = (260 + d * s, 430)       # O: the object seen on the ground; F: foot of the tower; T: the top
    T = (F[0], 430 - h * s); Hh = (T[0] - 300, T[1])
    steps = [
        ('Step 1. Draw the ground and the vertical tower or cliff. The foot of the tower is F and its top, where the observer stands, is T. Mark the object on the ground at O.', [seg((O[0] - 40, O[1]), (F[0] + 60, F[1])), named('O', O, -10, 38), named('F', F, 0, 38), seg(F, T, GR, 4), named('T', T, 22, -10), RIGHT(F[0], F[1], 24, Y, -1, -1)]),
        ('Step 2. From T draw a dotted horizontal line. This is the level of the observer\'s eyes.', [DASH(T, Hh, GY, n=14), W('horizontal', (T[0] + Hh[0]) / 2, T[1] - 18, s=26, c=GY, k='center')]),
        ('Step 3. Draw the line of sight from T down to the object at O.', [seg(T, O, OR, 4), W('line of sight', (O[0] + T[0]) / 2 + 30, (O[1] + T[1]) / 2 - 30, s=26, c=OR, k='center')], I.ruler(T, O, max(2, int(D(O, T) / 40)), D(O, T) / max(2, int(D(O, T) / 40)), 1, 30, label=False)),
        ('Step 4. The angle of depression is measured DOWN from the horizontal at T to the line of sight. Mark it.%s' % (' It is %s°.' % _n(th) if not unk_t else ' It is the angle we must find.'), [ANG(T[0], T[1], 90, 180, 180 + math.degrees(math.atan2(h, d)), PK), W('%s' % ('%s°' % _n(th) if not unk_t else 'θ = ?'), T[0] - 130, T[1] + 36, s=32, c=PK, k='center')], I.protractor(T, 180, 90, flip=True, mark=math.degrees(math.atan2(h, d)))),
        ('Step 5. The horizontal at T and the ground are parallel, so the angle of elevation of T from O is equal to the angle of depression of O from T (alternate angles).', [ANG(O[0], O[1], 90, 0, math.degrees(math.atan2(h, d)), GR), W('%s' % ('%s°' % _n(th) if not unk_t else 'θ'), O[0] + 140, O[1] - 20, s=32, c=GR, k='center')]),
        ('Write the known lengths: the tower FT = %s and the distance OF = %s. In the right-angled triangle OFT, tan θ = FT ÷ OF.' % ('%s m' % _n(h) if not unk_h else 'h (unknown)', '%s m' % _n(d) if not unk_d else 'd (unknown)'), [lab('%s' % ('%s m' % _n(h) if not unk_h else 'h = ?'), (F[0], (F[1] + T[1]) / 2), 62, 0, GR, 30), lab('%s' % ('%s m' % _n(d) if not unk_d else 'd = ?'), ((O[0] + F[0]) / 2, O[1]), 0, 44, GR, 30)]),
    ]
    return autofit(seq('Angle of depression', steps))

# ------------------------------------------------------------------ question readers
def _f(x): return float(x)
def read_bearing(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '4-2'): return None
    ql = q.replace(M_, '-')
    cb = re.findall(r'([NS])\s*(\d+)\s*°\s*([EW])', ql)
    if t in (1, 4) and cb and re.search(r'true', ql, re.I) and not re.search(r'to compass', ql, re.I):
        return compass_to_true([(a, int(b), c) for a, b, c in cb])
    if t in (1, 4) and re.search(r'to compass bearings?', ql, re.I):
        degs = [int(x) for x in re.findall(r'\b(\d{3})\s*°', ql)]
        if degs: return true_to_compass(degs)
    words = {'north-east': 45, 'north-west': 315, 'south-east': 135, 'south-west': 225, 'north': 0, 'east': 90, 'south': 180, 'west': 270}
    if t in (1, 4) and re.search(r'true bearings? of|true bearing of', ql, re.I):
        found = [(w, b) for w, b in sorted(words.items(), key=lambda kv: -len(kv[0])) if re.search(r'\b' + w + r'\b', ql.lower())]
        seen = []; [seen.append(x) for x in found if not any(x[0] in y[0] and x[0] != y[0] for y in found)]
        if seen: return directions_to_true(sorted(seen, key=lambda x: ql.lower().index(x[0]))[:3])
    if t in (1, 4) and re.search(r'compass bearing', ql, re.I) and re.search(r'\b(\d{3})\s*°', ql) and not cb: return true_to_compass([int(x) for x in re.findall(r'\b(\d{3})\s*°', ql)])
    m = re.search(r'compass bearing (\d{3})\s*°|change (\d{3})\s*° to a compass', ql, re.I)
    if t in (1, 4) and re.search(r'change (\d{3})\s*°', ql, re.I) and cb: return true_to_compass([int(re.search(r'change (\d{3})\s*°', ql, re.I).group(1))])
    if t == 2:
        D4 = r'(east|west|north|south)'
        mm = re.search(r'(?:[A-Z][a-z]+ )?([A-Z]) is ' + NUM + r' km (?:due )?' + D4 + r'(?: and ' + NUM + r' km ' + D4 + r')? of (?:[a-z]+ )?([A-Z])\b', ql)
        if mm:
            to, d1, w1, d2, w2, frm = mm.groups(); e = n_ = 0.0
            for dd, ww in ((d1, w1), (d2, w2)):
                if not dd: continue
                v = _f(dd)
                if ww == 'east': e += v
                elif ww == 'west': e -= v
                elif ww == 'north': n_ += v
                else: n_ -= v
            return bearing_from_offsets(frm, to, e, n_)
        mm = re.search(r'(?:[A-Z][a-z]+ )?([A-Z]) is ' + NUM + r' km (?:due )?' + D4 + r' (?:of|from) (?:[a-z]+ )?([A-Z])\b', ql)
        if mm:
            to, d1, w1, frm = mm.groups(); v = _f(d1); e = v if w1 == 'east' else -v if w1 == 'west' else 0; n_ = v if w1 == 'north' else -v if w1 == 'south' else 0
            return bearing_from_offsets(frm, to, e, n_)
    if t == 5:
        mm = re.search(r'bearing of ([A-Z]) from ([A-Z]) is (\d{3})\s*° and (?:the bearing )?of ([A-Z]) from ([A-Z]) is (\d{3})\s*°', ql)
        if mm: return angle_abc(mm.group(2), mm.group(1), int(mm.group(3)), mm.group(5), mm.group(4), int(mm.group(6)))
    if t == 5:
        mm = re.search(r'bearing of ([A-Z]) from ([A-Z]) is (\d{3})\s*°', ql)
        if mm and re.search(r'bearing of ([A-Z]) from ([A-Z])\.', ql) is None and re.search(r'Find the bearing', ql):
            to, frm, deg = mm.groups(); return back_bearing(frm, to, int(deg))
        mm = re.search(r'bearing of ([A-Z]) from ([A-Z]) is (\d{3})\s*°', ql)
        if mm: to, frm, deg = mm.groups(); return back_bearing(frm, to, int(deg))
    if t in (3, 6):
        sc = re.search(r'1\s*cm\s*:\s*' + NUM + r'\s*(km|m)', ql)
        scale = _f(sc.group(1)) if sc else 1.0; unit = sc.group(2) if sc else ('km' if re.search(r'\bkm\b', ql) else 'm')
        legs = [(_f(a), int(b)) for a, b in re.findall(NUM + r'\s*(?:km|m)\s*(?:from [^.]*?)?(?:on|at)?\s*(?:a )?(?:bearing of\s*)?(\d{3})\s*°', ql)]
        if not legs: legs = [(_f(a), int(b)) for a, b in re.findall(NUM + r'\s*km on (\d{3})\s*°', ql)]
        if legs: return journey(legs, 1, scale, unit)
    return None

def _first(rx, text, g=1):
    m = re.search(rx, text, re.I); return _f(m.group(g)) if m else None
def _classify(ql):
    """the lengths in metres of an elevation / depression problem: ([heights], [distances]) read from the words next to each number"""
    HW = r'high|tall|height|cliff|tower|pole|tree|lighthouse|above|wall|tank|building|flagpole|balcony'
    DW = r'from|away|shadow|long|along|touches|stand|foot|horizontal|distance'
    hs, ds = [], []
    for m in re.finditer(NUM + r'\s*m\b', ql):
        val = _f(m.group(1)); after = ql[m.end(): m.end() + 16].lower(); before = ql[max(0, m.start() - 26): m.start()].lower()
        if re.search(r'eyes?|your height|ignore', ql[max(0, m.start() - 22): m.end() + 22].lower()) and val < 3: continue
        if re.match(r'\s*(?:' + HW + r')', after) and not re.match(r'\s*(?:from|away)', after): hs.append(val)
        elif re.match(r'\s*(?:' + DW + r')', after): ds.append(val)
        elif re.search(r'(?:' + HW + r')[^.]*$', before) and not re.search(r'(?:from|stand)', before[-12:]): hs.append(val)
        elif re.search(r'(?:' + DW + r')', before[-14:]): ds.append(val)
        else: (hs if not hs else ds).append(val)
    return hs, ds
def read_elevation(grade, mid, t, q, steps, ans):
    if (grade, mid) != (9, '4-2') or t < 7: return None
    ql = q.replace(M_, '-').replace('\u00a0', ' ')
    if re.search(r'two boats|two cars|explain why|difference|between them', ql, re.I): return None
    kind = 'depression' if re.search(r'depression', ql, re.I) else 'elevation'
    ask_angle = bool(re.search(r'find the angle', ql, re.I)); ask_h = bool(re.search(r'find the (?:tower )?height|how high|height of the', ql, re.I)); ask_d = bool(re.search(r'find (?:the|its) (?:horizontal )?distance|how far', ql, re.I))
    given = _first(r'(?:angle[^.]*?(?:of|is|at)|elevation of|depression of|at an angle of|at)\s*' + NUM + r'\s*°', ql) or _first(NUM + r'\s*°', ql)
    hs, ds = _classify(ql); nums = hs + ds
    if given is not None and ask_angle and (hs or ds) and kind == 'depression': return elevation('depression', (hs or ds)[0] if hs else None, None if hs else ds[0], given)
    if given is not None and not ask_angle:
        if ask_h: return elevation(kind, None, (ds or hs or [None])[0], given)
        if ask_d: return elevation(kind, (hs or ds or [None])[0], None, given)
        if hs and ds: return elevation(kind, hs[0], ds[0], given)
        if hs: return elevation(kind, hs[0], None, given)
        if ds: return elevation(kind, None, ds[0], given)
        return None
    if hs and ds: return elevation(kind, hs[0], ds[0], None)
    return None


# ------------------------------------------------------------------ constructions (Grade 8 4.1): the same drawing boards as the lesson, with the example's own numbers
def hexagon(cm):
    u = int(min(55, 170 / cm)); r = cm * u; O = (640, 300); pts = [pol(O, r, 90 - 60 * i) for i in range(6)]; names = 'ABCDEF'
    steps = [('Step 1. Mark the centre O. Open the compasses to %s cm, the side of the hexagon, using the ruler. Draw a circle with this radius. The radius of a regular hexagon equals its side.' % _n(cm), [named('O', O, 0, 38), CI(O[0], O[1], r, OR)], I.ruler((O[0], O[1]), (O[0] + r, O[1]), max(2, int(cm) + 1), u, 1, 46) + I.compasses(O, r, 0)),
             ('Step 2. Mark a point A on the circle. Keep the compasses at the same %s cm. Put the needle on A and mark an arc on the circle: this is B.' % _n(cm), [named('A', pts[0], 0, -22), thru(pts[0], r, pts[1], 18), named('B', pts[1], 26, -10)], I.compasses(pts[0], r, ang(pts[0], pts[1]) + 20, names=False))]
    for i in range(2, 6):
        steps.append(('Step %d. Move the needle to %s and mark %s on the circle with the same opening.' % (i + 1, names[i - 1], names[i]), [thru(pts[i - 1], r, pts[i], 18), named(names[i], pts[i], 26 if pts[i][0] >= O[0] else -26, -10 if pts[i][1] <= O[1] else 30)], I.compasses(pts[i - 1], r, ang(pts[i - 1], pts[i]) + 20, names=False)))
    steps.append(('Step 7. Join the six points in order with a ruler: AB, BC, CD, DE, EF and FA. This is the regular hexagon. Each side is %s cm, so the perimeter is 6 × %s = %s cm.' % (_n(cm), _n(cm), _n(6 * cm)), [PG(pts, GR), W('perimeter = 6 × %s = %s cm' % (_n(cm), _n(6 * cm)), 1070, 150, s=30, c=Y, k='center')]))
    return autofit(seq('Regular hexagon of side %s cm' % _n(cm), steps))

def read_construct(grade, mid, t, q, steps, ans):
    if (grade, mid) != (8, '4-1'): return None
    sys.path.insert(0, os.path.join(HERE, 'maths8')); import draw8_41 as C
    ql = q.replace(M_, '-'); nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', ql)]; low = ql.lower()
    if t == 1:
        if re.search(r'\d+\s*°', ql) and 'angle' in low: return C.bisect_angle(int(re.search(r'(\d+)\s*°', ql).group(1)))
        cm = nums[0] if 'midpoint' in low or 'middle' in low else (nums[0] if nums else 8)
        if re.search(r'apart', low): cm = nums[0]
        return C.bisect_line(int(cm), int(min(60, 420 / cm)))
    if t == 2:
        if re.search(r'45', ql) or 'mitre' in low: return C.angle90_45()
        return C.angle60_30()
    if t == 3:
        if 'equilateral' in low: return C.triangle_sss(int(nums[0]), int(nums[0]), int(nums[0]), 50)
        mm = re.search(r'sides? (\d+(?:\.\d+)?)\s*(m|cm)[^.]*?(\d+(?:\.\d+)?)\s*(?:m|cm)[^.]*?(\d+(?:\.\d+)?)\s*(?:m|cm)', ql)
        sc = re.search(r'1\s*cm\s*:\s*(\d+(?:\.\d+)?)\s*m', ql)
        if mm and sc:
            k = float(sc.group(1)); a, b, c = float(mm.group(1)) / k, float(mm.group(3)) / k, float(mm.group(4)) / k
            return C.triangle_sss(int(a), int(b), int(c), 45) if a == int(a) and b == int(b) and c == int(c) else C.triangle_sss(a, b, c, 45)
        mm = re.search(r'AB = (\d+(?:\.\d+)?) cm and AC = (\d+(?:\.\d+)?) cm and the angle at A equal to (\d+)', ql)
        if mm: return C.triangle_sas(int(float(mm.group(1))), int(float(mm.group(2))), int(mm.group(3)))
    if t in (4, 5, 6, 7, 8):
        import draw8_41b
        return draw8_41b.read8(t, q)
    if t == 9:
        mm = re.search(r'sides? (?:of )?(\d+)\D+(\d+)\D+(\d+) cm', ql) or re.search(r'sides (\d+), (\d+) and (\d+)', ql) or re.search(r'(\d+), (\d+) and (\d+) cm', ql)
        if mm:
            a, b, c = (int(mm.group(i)) for i in (1, 2, 3))
            if re.search(r'touch', low): return C.incircle(a, b, c, 60)
            return C.circumcircle(a, b, c, 45)
    return None

READERS = [read_bearing, read_elevation, read_construct]
def drawn(grade, mid, t, k, q, steps, ans):
    for r in READERS:
        try:
            bd = r(grade, mid, t, q, steps, ans)
        except Exception as e:
            bd = None
        if bd:
            bd['title'] = 'Drawing example %d: %s' % (k + 1, bd['title'])
            return bd
    return None

def register(bd, grade, mid, t, k):
    """saves the picture of every step of the drawing and remembers the finished one for the card and the revision notes"""
    cut = os.path.join(HERE, '..', 'art', 'web', 'cut')
    fr = frames(bd, 'fb%d_%s_t%d_%d' % (grade, mid.replace('-', '_'), t, k), cut)
    FIG[(grade, mid, t, k)] = fr[-1][0]
    return fr

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    sys.path.insert(0, os.path.join(HERE, 'maths')); import worked9
    n = 0; tot = 0
    for (mid, t), exs in sorted(worked9.WORKED.items()):
        if mid != '4-2': continue
        for k, (q, st, a) in enumerate(exs):
            tot += 1; bd = drawn(9, mid, t, k, q, st, a)
            if bd: n += 1; render(bd, os.path.join(out, 'fb_%d_%d' % (t, k)))
            else: print('NO DRAWING', t, k, q[:110])
    print(n, '/', tot)

try:
    import figboard2
    READERS += figboard2.READERS
except ImportError: pass
try:
    import figboard3
    READERS += figboard3.READERS
except ImportError: pass
try:
    import figboard4
    READERS += figboard4.READERS
except ImportError: pass
try:
    import figboard5
    READERS += figboard5.READERS
except ImportError: pass
try:
    import figboard6
    READERS += figboard6.READERS
except ImportError: pass
try:
    import figboard7
    READERS += figboard7.READERS
except ImportError: pass
