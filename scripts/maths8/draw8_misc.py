"""Grade 8 Mathematics: step-by-step drawing boards for 3.1 Circles, 3.2 Area, 4.2 Graphs, 4.3 Scale drawing, 4.4 Solids, 5.1 Data."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *

def rect(x, y, w, h, col=BL, fill=None): return PG([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, fill)

# ------------------------------------------------------------------ 4.2 Coordinates and graphs
def plane():
    ax = Ax(640, 300, 80, 60, -6, 6, -3, 3)
    return seq('Drawing the Cartesian plane', [
        ('Step 1. Draw a straight horizontal line with a ruler. This is the x-axis. Put an arrow on the right end.', [ax.xaxis()]),
        ('Step 2. Draw a vertical line that crosses the x-axis at a right angle. This is the y-axis. Put an arrow at the top.', [ax.yaxis(), RIGHT(ax.ox, ax.oy, 24, PK, 1, -1)]),
        ('Step 3. The two axes cross at the origin. Write O there. Its coordinates are (0, 0).', [ax.origin(), dot((ax.ox, ax.oy), Y, 8), W('(0, 0)', ax.ox + 70, ax.oy + 40, s=30, c=Y, k='center')]),
        ('Step 4. Choose a scale. Mark equal spaces on the x-axis. Numbers to the right of O are positive and to the left are negative.', [ax.xticks()]),
        ('Step 5. Mark equal spaces on the y-axis. Numbers above O are positive and numbers below O are negative. Use the same care with the spacing.', [ax.yticks()]),
        ('The axes divide the plane into four quadrants. The first has x and y positive, the second has x negative and y positive, the third has both negative and the fourth has x positive and y negative.', [W('1st (+, +)', 960, 180, s=34, c=GR, k='center'), W('2nd (−, +)', 320, 180, s=34, c=BL, k='center'), W('3rd (−, −)', 320, 440, s=34, c=PK, k='center'), W('4th (+, −)', 960, 440, s=34, c=OR, k='center')]),
    ])

def plot_points():
    ax = Ax(640, 300, 80, 60, -6, 6, -3, 3)
    base = [ax.xaxis(), ax.yaxis(), ax.xticks(), ax.yticks(), ax.origin()]
    pts = [('A', 3, 2, GR), ('B', -2, 2, BL), ('C', -3, -2, PK), ('D', 2, -3, OR)]
    st = [('We plot four points on a plane that has been drawn already. The rule is: go across first (x), then up or down (y). Always start from the origin O.', base)]
    desc = {'A': 'Plot A(3, 2). Start at O. The first number is 3, so move 3 spaces right along the x-axis. The second number is 2, so move 2 spaces up. Mark the point and label it A.',
            'B': 'Plot B(−2, 2). Start at O. The first number is −2, so move 2 spaces to the left. Then move 2 spaces up. Mark the point and label it B.',
            'C': 'Plot C(−3, −2). Start at O. Move 3 spaces to the left, then 2 spaces down because the y value is negative. Mark C.',
            'D': 'Plot D(2, −3). Start at O. Move 2 spaces to the right, then 3 spaces down. Mark D.'}
    for nm, x, y, col in pts:
        st.append((desc[nm], [AR(ax.p(0, 0), ax.p(x, 0), col, width=3), AR(ax.p(x, 0), ax.p(x, y), col, width=3), ax.pt(x, y, nm, 24 if x > 0 else -24, -18 if y > -3 else -14, col), W('(%s, %s)' % (n(x), n(y)), ax.p(x, y)[0] + (24 if x > 0 else -24) + (60 if y <= -3 else 0), ax.p(x, y)[1] + (14 if y > 0 else 56 if y > -3 else 6), s=28, c=col, k='center')]))
    st.append(('To read the coordinates of a point do the same journey: how far across, then how far up or down. A is (3, 2). B is (−2, 2). C is (−3, −2). D is (2, −3). Each point lies in its own quadrant.', [W('A: quadrant 1,  B: quadrant 2', 230, 150, s=30, c=Y, k='center'), W('C: quadrant 3,  D: quadrant 4', 230, 192, s=30, c=Y, k='center')]))
    return seq('Plotting points', st)

def line_graph():
    ax = Ax(760, 400, 70, 32, -3, 4, -2, 8, 1, 2, 24)
    base = [ax.xaxis(), ax.yaxis(), ax.xticks(), ax.yticks(), ax.origin()]
    xs = [-1, 0, 1, 2, 3]; ys = [2 * x + 1 for x in xs]
    tb = lambda k: [W('y = 2x + 1', 270, 150, s=44, c=Y, k='center')] + [W('x = %s:  y = 2(%s) + 1 = %s' % (n(xs[i]), n(xs[i]), n(ys[i])), 60, 215 + 56 * i, s=32, c=[BL, OR, GR, PK, Y][i]) for i in range(k)]
    st = [('We draw the graph of y = 2x + 1. First draw the axes and mark an even scale on each. Here each step on the x-axis is 1 unit and each step on the y-axis is 2 units.', base)]
    for i, (x, y) in enumerate(zip(xs, ys)):
        col = [BL, OR, GR, PK, Y][i]
        st.append(('Choose x = %s. Put it in the equation: y = 2(%s) + 1 = %s. So the point is (%s, %s). Plot it: go %s along the x-axis, then %s the y-axis.' % (n(x), n(x), n(y), n(x), n(y), ('%d right' % x) if x > 0 else ('%d left' % -x) if x < 0 else 'nowhere', ('up %d' % y) if y > 0 else ('down %d' % -y)), [tb(i + 1)[0], tb(i + 1)[i + 1], ax.guide(x, y), ax.pt(x, y, '', 0, 0, col)]))
    st.append(('The points lie in a straight line. Put the ruler against them and draw a line through all of them, extending it in both directions with arrows. Label the line y = 2x + 1.', [AR(ax.p(-1.5, -2), ax.p(3.5, 8), OR, width=4), W('y = 2x + 1', ax.p(3.2, 8)[0] + 85, ax.p(3.2, 8)[1] + 20, s=36, c=OR, k='center')]))
    st.append(('Every point on the line fits the equation. Check: x = 2 gives y = 5, and the line passes through (2, 5). The line crosses the y-axis at (0, 1), where x is 0.', [dot(ax.p(2, 5), Y, 10), W('(2, 5) is on the line', 610, 170, s=28, c=Y, k='center'), dot(ax.p(0, 1), PK, 10), W('crosses the y-axis at 1', 610, 215, s=28, c=PK, k='center')]))
    return seq('Drawing a linear graph', st)

def fare_graph():
    ax = Ax(200, 430, 100, 0.8, 0, 6, 0, 400, 1, 100, 26)
    return seq('Reading a graph', [
        ('A taxi charges a fixed Ksh 100 plus Ksh 50 for every kilometre. We draw a graph of the fare against distance. Draw the axes: distance in kilometres across, fare in shillings up.', [ax.xaxis(), ax.yaxis(), ax.xticks(), ax.yticks(), ax.origin(), W('distance (km)', 600, 482, s=30, c=GY, k='center'), W('fare (Ksh)', 340, 125, s=30, c=GY, k='center')]),
        ('At 0 km the fare is already Ksh 100 because of the fixed charge. Plot (0, 100).', [ax.pt(0, 100, '', 0, 0, Y), W('fixed charge', 330, ax.p(0, 100)[1] - 6, s=30, c=Y, k='center')]),
        ('At 2 km the fare is 100 + 2 × 50 = Ksh 200. Plot (2, 200). At 4 km it is 100 + 4 × 50 = Ksh 300. Plot (4, 300).', [ax.pt(2, 200, '', 0, 0, GR), ax.pt(4, 300, '', 0, 0, GR), ax.guide(2, 200), ax.guide(4, 300)]),
        ('Join the points with a ruler. The line rises by Ksh 50 for every 1 km, so it is a straight line.', [seg(ax.p(0, 100), ax.p(6, 400), OR, 4), dot(ax.p(6, 400), OR, 9)]),
        ('To read the graph, start at 3 km on the x-axis. Go straight up to the line, then go across to the y-axis. You reach Ksh 250. So the fare for 3 km is Ksh 250.', [DASH(ax.p(3, 0), ax.p(3, 250), PK, n=10), DASH(ax.p(3, 250), ax.p(0, 250), PK, n=10), dot(ax.p(3, 250), PK, 10), W('3 km  →  Ksh 250', ax.p(4.5, 150)[0], ax.p(4.5, 150)[1], s=38, c=PK, k='center')]),
        ('The steeper the line, the faster the fare rises. A flat line would mean the quantity does not change. Graphs help us read values and predict.', []),
    ])

# ------------------------------------------------------------------ 3.1 Circles
def circle_parts():
    O = (460, 300); r = 160; A_ = pol(O, r, 40); B_ = pol(O, r, 200); C_ = pol(O, r, 20); D_ = pol(O, r, 120); E_ = pol(O, r, 300)
    return seq('Parts of a circle', [
        ('Step 1. Set the compasses to the radius you want and put the point on the paper. Turn the compasses once round to draw a circle.', [pencil(O, r, 0, GY), CI(O[0], O[1], r, BL)]),
        ('Step 2. The point where the compass point stood is the centre. Mark it O. Every point on the circle is the same distance from O.', named('O', O, -24, 30)),
        ('Step 3. A line from the centre to the circle is a radius. Draw OA. The plural is radii. All radii are equal.', [seg(O, A_, GR, 4), named('A', A_, 24, -10, GR), W('radius', mid(O, A_)[0] + 30, mid(O, A_)[1] - 26, s=34, c=GR, k='center')]),
        ('Step 4. A line through the centre from one side to the other is a diameter. Draw BC through O. The diameter is two radii, so d = 2r.', [seg(pol(O, r, 210), pol(O, r, 30), OR, 4), dot(pol(O, r, 210), OR), dot(pol(O, r, 30), OR), W('diameter', O[0] - 70, O[1] + 40, s=34, c=OR, k='center')]),
        ('Step 5. A chord is a line that joins two points on the circle but does not pass through the centre. Draw the chord DE. The diameter is the longest chord.', [seg(D_, E_, PK, 4), dot(D_, PK), dot(E_, PK), W('chord', mid(D_, E_)[0] - 60, mid(D_, E_)[1] - 20, s=34, c=PK, k='center')]),
        ('Step 6. Any part of the circle line is an arc. The whole distance round the circle is the circumference. A half circle cut off by a diameter is a semicircle.', [arc(O, r + 12, 35, 85, Y), W('arc', pol(O, r + 55, 60)[0], pol(O, r + 55, 60)[1], s=34, c=Y, k='center'), W('circumference = the whole line round', 960, 220, s=34, c=Y, k='center'), W('semicircle = half a circle', 960, 290, s=34, c=Y, k='center')]),
    ])

def pi_roll():
    C0 = (260, 200); r = 60
    return seq('Discovering pi', [
        ('Draw a circle with a diameter of 1 unit, say 4 centimetres. Mark the diameter d across the circle.', [CI(C0[0], C0[1], r, BL), seg((C0[0] - r, C0[1]), (C0[0] + r, C0[1]), OR, 4), W('d', C0[0], C0[1] - 16, s=34, c=OR, k='center')]),
        ('Roll the circle along a straight line for one full turn. Mark where it starts and where it ends. The distance between those marks is the circumference.', [seg((100, 390), (1180, 390), GY), dot((140, 390), Y), W('start', 140, 430, s=28, c=Y, k='center')]),
        ('Now measure the circumference with the diameter. One diameter fits along the line…', [seg((140, 390), (260, 390), BL, 6), W('d', 200, 365, s=32, c=BL, k='center')]),
        ('…a second diameter fits…', [seg((260, 390), (380, 390), GR, 6), W('d', 320, 365, s=32, c=GR, k='center')]),
        ('…and a third diameter fits. But the line is not finished. There is a small piece left.', [seg((380, 390), (500, 390), PK, 6), W('d', 440, 365, s=32, c=PK, k='center')]),
        ('The small piece left over is about 0.14 of a diameter. So the circumference is a little more than 3 diameters, about 3.14 diameters.', [seg((500, 390), (517, 390), OR, 6), W('0.14 d', 540, 345, s=30, c=OR, k='center'), dot((517, 390), Y)]),
        ('This is true for every circle. The number 3.14 is called pi, written π, and it is also found as 22 over 7. So the circumference C = π × d, or C = 2πr.', [W('C ÷ d = π ≈ 3.14', 800, 200, s=44, c=Y, k='center'), W('C = π d = 2 π r', 800, 270, s=44, c=OR, k='center')]),
    ])

def semicircle():
    A_ = (360, 360); B_ = (840, 360); O = mid(A_, B_); r = 240
    return seq('Perimeter of a semicircle', [
        ('A semicircle is half a circle. Draw a straight line AB, which is the diameter. Say it is 14 centimetres long.', [seg(A_, B_, OR, 4), named('A', A_, -4, 38), named('B', B_, 4, 38), W('diameter d = 14 cm', O[0], 410, s=34, c=OR, k='center')]),
        ('Find the middle O of AB. Put the compass point on O and open the compasses to the length OA. Draw a half circle above AB from A to B.', [dot(O, Y), W('O', O[0], O[1] + 38, s=34, c=Y, k='center'), pencil(O, r, 90), arc(O, r, 0, 180, BL)]),
        ('The curved part is an arc. It is half the circumference of the full circle. Full circle: C = πd = 22 ÷ 7 × 14 = 44 cm. So the arc is 44 ÷ 2 = 22 cm.', [W('arc = ½ × π d = 22 cm', 1010, 170, s=38, c=BL, k='center')]),
        ('The perimeter is the distance all the way round the shape. We must also include the straight edge AB, because it is part of the boundary.', [W('+ straight edge AB = 14 cm', 1010, 230, s=38, c=OR, k='center')]),
        ('Perimeter = arc + diameter = 22 + 14 = 36 cm.', [W('perimeter = 22 + 14 = 36 cm', 990, 300, s=34, c=Y, k='center')]),
    ])

# ------------------------------------------------------------------ 3.2 Area and 4.4 Solids: nets
def cuboid_net(l, w, h, x0, y0, col=BL):
    """cross-shaped net. x0, y0 = top-left corner of the whole net. pieces drawn top to bottom: top face, back, bottom, front; side faces left and right of the bottom"""
    X = x0 + h
    return dict(top=rect(X, y0, l, w, col), back=rect(X, y0 + w, l, h, col), bottom=rect(X, y0 + w + h, l, w, col), front=rect(X, y0 + 2 * w + h, l, h, col), left=rect(x0, y0 + w + h, h, w, col), right=rect(X + l, y0 + w + h, h, w, col)), X

def cuboid_net_board(title, say):
    l, w, h = 156, 104, 78; x0, y0 = 120, 112; nets, X = cuboid_net(l, w, h, x0, y0)
    lab_ = lambda t, x, y, c=WH: W(t, x, y, s=30, c=c, k='center')
    return seq(title, [
        (say[0], [nets['bottom'], lab_('bottom', X + l / 2, y0 + w + h + w / 2 + 10, GR), lab_('6 × 4', X + l / 2, y0 + w + h + w / 2 + 44, GR)]),
        (say[1], [nets['front'], lab_('front', X + l / 2, y0 + 2 * w + h + h / 2 + 10, OR), lab_('6 × 3', X + l / 2, y0 + 2 * w + h + h / 2 + 42, OR)]),
        (say[2], [nets['back'], lab_('back', X + l / 2, y0 + w + h / 2 + 10, OR), lab_('6 × 3', X + l / 2, y0 + w + h / 2 + 42, OR)]),
        (say[3], [nets['top'], lab_('top', X + l / 2, y0 + w / 2 + 10, GR), lab_('6 × 4', X + l / 2, y0 + w / 2 + 44, GR)]),
        (say[4], [nets['left'], lab_('side', x0 + h / 2, y0 + w + h + w / 2 + 8, PK), lab_('4 × 3', x0 + h / 2, y0 + w + h + w / 2 + 40, PK), nets['right'], lab_('side', X + l + h / 2, y0 + w + h + w / 2 + 8, PK), lab_('4 × 3', X + l + h / 2, y0 + w + h + w / 2 + 40, PK)]),
        (say[5], [W('top + bottom = 2 × 24 = 48', 880, 190, s=38, c=GR, k='center'), W('front + back = 2 × 18 = 36', 880, 250, s=38, c=OR, k='center'), W('two sides = 2 × 12 = 24', 880, 310, s=38, c=PK, k='center'), W('total = 108 cm²', 880, 390, s=44, c=Y, k='center')]),
    ])

def cuboid_net_area():
    return cuboid_net_board('Net of a cuboid and its surface area', [
        'A cuboid 6 cm long, 4 cm wide and 3 cm high opens out into a net of six rectangles. Draw the bottom face first: 6 cm by 4 cm. Its area is 24 square centimetres.',
        'Attach the front face below the bottom, along the 6 cm edge. It is 6 cm by 3 cm, so its area is 18 square centimetres.',
        'Attach the back face above the bottom. It is also 6 cm by 3 cm, area 18 square centimetres. Opposite faces are equal.',
        'Attach the top face above the back. It is 6 cm by 4 cm, area 24 square centimetres. It is equal to the bottom.',
        'Attach the two side faces to the left and right of the bottom. Each is 4 cm by 3 cm, area 12 square centimetres.',
        'Fold the net back into a box. Add the areas of all six faces to get the surface area.'])

def cuboid_net_solids():
    return cuboid_net_board('Drawing the net of a cuboid', [
        'Step 1. On plain or squared paper, draw the bottom face of the box. For a box 6 cm by 4 cm by 3 cm, this is a rectangle 6 cm by 4 cm.',
        'Step 2. Draw the front face along the bottom edge of the rectangle. It is 6 cm wide and 3 cm high.',
        'Step 3. Draw the back face above the bottom face, on the opposite 6 cm edge. It is 6 cm by 3 cm as well.',
        'Step 4. Draw the top face above the back face. It is 6 cm by 4 cm, the same as the bottom.',
        'Step 5. Draw the two side faces, one on each 4 cm edge of the bottom face. Each is 4 cm by 3 cm.',
        'Step 6. Add flaps (tabs) to some edges, cut round the outside, fold along every inner line and glue the tabs. Check: 6 faces, opposite faces equal.'])

def cube_net():
    u = 80; x0 = 560; y0 = 120
    sq = lambda x, y, col: rect(x, y, u, u, col)
    L = lambda t, x, y, c=WH: W(t, x + u / 2, y + u / 2 + 10, s=30, c=c, k='center')
    return seq('Net of a cube', [
        ('A cube has six equal square faces. Draw the first square, the bottom face. Every side is the same length, say 3 centimetres.', [sq(x0, y0 + 2 * u, BL), L('bottom', x0, y0 + 2 * u, GR)]),
        ('Draw a square above it to be the back face. The squares share one edge exactly.', [sq(x0, y0 + u, BL), L('back', x0, y0 + u, OR)]),
        ('Draw a square above that for the top face.', [sq(x0, y0, BL), L('top', x0, y0, GR)]),
        ('Draw a square below the bottom face for the front face. The four squares now make a long column.', [sq(x0, y0 + 3 * u, BL), L('front', x0, y0 + 3 * u, OR)]),
        ('Draw one square to the left of the bottom face and one to the right. These are the two side faces.', [sq(x0 - u, y0 + 2 * u, BL), L('side', x0 - u, y0 + 2 * u, PK), sq(x0 + u, y0 + 2 * u, BL), L('side', x0 + u, y0 + 2 * u, PK)]),
        ('Count the squares: six. Fold along every shared edge and the net closes into a cube. Other arrangements of six squares can work too, but every net of a cube must have six squares.', [W('6 squares = 6 faces', 220, 230, s=40, c=Y, k='center'), W('fold along shared edges', 220, 300, s=36, c=Y, k='center')]),
    ])

def cylinder_net(area=False):
    r = 50; rx0, ry0 = 520, 190; wd = int(2 * math.pi * r); h = 110
    st = [
        ('A cylinder has two circular faces and one curved face. Here is a tin: a top circle, a bottom circle and a curved wall.', [CYL(260, 190, 90, 28, 200, GR)]),
        ('Cut along the height of the curved wall and flatten it. The curved surface opens out into a rectangle.', [rect(rx0, ry0, wd, h, GR)]),
        ('The height of the rectangle is the height of the cylinder, h. Its length is the distance round the circle, the circumference, 2πr. So the rectangle is 2πr long and h high.', [W('h', rx0 - 24, ry0 + h / 2 + 10, s=34, c=OR, k='center'), W('2πr', rx0 + 70, ry0 + h + 40, s=34, c=PK, k='center'), W('curved area = 2πr × h = 2πrh', 1000, 130, s=36, c=GR, k='center')]),
        ('Draw one circle of radius r touching the top edge of the rectangle, and another touching the bottom edge. These are the two ends.', [CI(rx0 + 80, ry0 - r, r, BL), CI(rx0 + wd - 80, ry0 + h + r, r, BL), W('πr²', rx0 + 80, ry0 - r + 10, s=30, c=BL, k='center'), W('πr²', rx0 + wd - 80, ry0 + h + r + 10, s=30, c=BL, k='center')]),
        ('The net has one rectangle and two circles. Total surface area = two circles + curved surface = 2πr² + 2πrh.', [W('total = 2πr² + 2πrh', 1000, 200, s=40, c=Y, k='center'), W('r = 7, h = 10:', 1000, 260, s=32, c=Y, k='center'), W('308 + 440 = 748 cm²', 1000, 305, s=34, c=Y, k='center')]),
    ]
    return seq('Net of a cylinder', st)

def cone_net():
    r = 60; sl = 170; th = 360 * r / sl; S = (700, 150)
    return seq('Net of a cone', [
        ('A cone has a circular base and a curved surface that rises to a point called the apex. The slant height is the length from the apex down the side to the edge of the base.', [CONE(200, 150, 90, 26, 230, OR), W('slant height', 330, 300, s=28, c=PK, k='center')]),
        ('Draw the circle for the base with a radius of 60 mm. This is one face of the net.', [CI(S[0], S[1] + sl + r, r, BL), W('base', S[0], S[1] + sl + r + 10, s=30, c=BL, k='center')]),
        ('Cut the curved surface open from the apex down and flatten it. It becomes a sector, a slice of a bigger circle. The radius of the sector is the slant height.', [SECTOR(S[0], S[1], sl, 270 - th / 2, 270 + th / 2, OR), dot(S, Y), W('apex', S[0], S[1] - 20, s=28, c=Y, k='center'), W('slant height', S[0] - 110, S[1] + 120, s=28, c=PK, k='center')]),
        ('The curved edge of the sector is as long as the circumference of the base circle. So the net of a cone is a sector, with radius equal to the slant height, and a circle joined to its curved edge.', [W('arc of sector =', 1010, 200, s=34, c=Y, k='center'), W('circumference of base', 1010, 245, s=34, c=Y, k='center'), W('radius of sector =', 1010, 310, s=34, c=Y, k='center'), W('slant height', 1010, 355, s=34, c=Y, k='center')]),
    ])

def pyramid_net():
    s = 110; X = 580; Y0 = 250
    A_, B_, C_, D_ = (X, Y0), (X + s, Y0), (X + s, Y0 + s), (X, Y0 + s)
    ap = lambda a, b, c: PG([a, b, c], OR)
    return seq('Net of a square-based pyramid', [
        ('A square-based pyramid has a square base and four triangle faces that meet at a point. Draw the square base first. Each side is 4 cm.', [PG([A_, B_, C_, D_], BL), W('base', X + s / 2, Y0 + s / 2 + 10, s=30, c=BL, k='center')]),
        ('Draw an isosceles triangle on the top edge of the square. Its base is the top edge, and its apex is straight above the middle of the edge.', [ap(A_, B_, (X + s / 2, Y0 - 120))]),
        ('Draw the same triangle on the bottom edge, with its apex straight below the middle.', [ap(D_, C_, (X + s / 2, Y0 + s + 120))]),
        ('Draw triangles on the left and right edges of the square in the same way.', [ap(A_, D_, (X - 120, Y0 + s / 2)), ap(B_, C_, (X + s + 120, Y0 + s / 2))]),
        ('The net has one square and four triangles, five faces. Fold each triangle up along its edge so that all four apexes meet at one point to form the pyramid.', [W('1 square + 4 triangles', 230, 290, s=34, c=Y, k='center'), W('= 5 faces', 230, 335, s=34, c=Y, k='center')]),
    ])

def circle_area():
    O = (300, 280); r = 120
    spokes = [seg(pol(O, r, a), pol(O, r, a + 180), OR, 2) for a in (0, 45, 90, 135)]
    return seq('Area of a circle', [
        ('Draw a circle of radius r. We want its area, the amount of surface inside it.', [CI(O[0], O[1], r, BL), seg(O, pol(O, r, 30), GR, 4), W('r', pol(O, r * 0.55, 30)[0] + 6, pol(O, r * 0.55, 30)[1] - 16, s=34, c=GR)]),
        ('Cut the circle into 8 equal sectors, like slices of a pizza, by drawing four diameters.', spokes),
        ('Now open the slices out and fit them together point to tail in a row. They make a shape that looks nearly like a rectangle.', [rect(560, 250, 420, 120, PK)]),
        ('The two long sides together make up the whole circumference, so each is half the circumference. Half of 2πr is πr. So the length of the rectangle is πr.', [W('length = πr', 770, 235, s=36, c=PK, k='center')]),
        ('The width of the rectangle is the height of a slice, which is the radius r.', [W('width = r', 1010, 320, s=36, c=GR)]),
        ('Area of a rectangle = length × width = πr × r = πr². So the area of a circle is A = πr². For r = 7 cm: A = 22/7 × 7 × 7 = 154 cm².', [W('A = πr²', 770, 440, s=48, c=Y, k='center')]),
    ])

# ------------------------------------------------------------------ 4.3 Scale drawing
def scale_ruler():
    x0 = 180; cm = 100
    return seq('Reading a scale', [
        ('A scale tells us how a length on the drawing stands for a real length. We will use the scale 1 cm to 5 m. This ruler shows centimetres on a drawing.', [seg((x0, 300), (x0 + 8 * cm, 300), WH, 4)] + [LN((x0 + i * cm, 300), (x0 + i * cm, 330), WH) for i in range(9)] + [W(str(i), x0 + i * cm, 366, s=30, c=GY, k='center') for i in range(9)] + [W('drawing (cm)', 640, 420, s=32, c=GY, k='center')]),
        ('Below each centimetre mark we write the real length it stands for. 1 cm stands for 5 m, 2 cm stand for 10 m, and so on.', [W(str(i * 5), x0 + i * cm, 250, s=30, c=OR, k='center') for i in range(9)] + [W('real length (m)', 640, 190, s=32, c=OR, k='center')]),
        ('To find a real length, multiply the drawing length by 5. Here 3 cm on the drawing stands for 3 × 5 = 15 m in real life.', [seg((x0, 300), (x0 + 3 * cm, 300), PK, 7), W('3 cm → 15 m', x0 + 1.5 * cm, 450, s=40, c=PK, k='center')]),
        ('To draw a real length, divide it by 5. A wall 30 m long is 30 ÷ 5 = 6 cm on the drawing.', [seg((x0, 300), (x0 + 6 * cm, 300), GR, 7), W('30 m → 6 cm', x0 + 3 * cm + 300, 450, s=40, c=GR, k='center')]),
    ])

def room_plan():
    u = 80; x0, y0 = 640, 130
    return seq('Making a scale drawing of a room', [
        ('A classroom is 8 m long and 6 m wide. We draw a plan with the scale 1 cm to 2 m. First work out the drawing lengths: 8 m ÷ 2 = 4 cm and 6 m ÷ 2 = 3 cm.', [W('scale 1 cm : 2 m', 300, 170, s=40, c=Y, k='center'), W('length 8 m ÷ 2 = 4 cm', 300, 250, s=36, c=BL, k='center'), W('width 6 m ÷ 2 = 3 cm', 300, 310, s=36, c=OR, k='center')]),
        ('Step 1. With a sharp pencil and ruler draw a horizontal line 4 cm long. This is the length of the room.', [seg((x0, y0 + 3 * u), (x0 + 4 * u, y0 + 3 * u), BL, 4), W('4 cm', x0 + 2 * u, y0 + 3 * u + 44, s=32, c=BL, k='center')]),
        ('Step 2. At each end draw a line 3 cm long, upwards at a right angle. Use a set square or the corner of the ruler to keep the angle at 90 degrees.', [seg((x0, y0 + 3 * u), (x0, y0), OR, 4), seg((x0 + 4 * u, y0 + 3 * u), (x0 + 4 * u, y0), OR, 4), W('3 cm', x0 - 50, y0 + 1.5 * u, s=32, c=OR, k='center'), RIGHT(x0, y0 + 3 * u, 20, PK, 1, -1), RIGHT(x0 + 4 * u, y0 + 3 * u, 20, PK, -1, -1)]),
        ('Step 3. Join the tops of the two lines with a 4 cm line to complete the rectangle. This is the plan of the classroom.', [seg((x0, y0), (x0 + 4 * u, y0), BL, 4)]),
        ('Step 4. Add a door 1 m wide in the bottom wall. 1 m ÷ 2 = 0.5 cm. Mark a gap of 0.5 cm and draw the door as a small arc.', [rect(x0 + 1.5 * u, y0 + 3 * u - 3, 0.5 * u, 6, GY, '#1e3228'), arc((x0 + 1.5 * u, y0 + 3 * u), 0.5 * u, 0, 90, GR), W('door 0.5 cm', x0 + 1.4 * u, y0 + 3 * u - 64, s=26, c=GR, k='center')]),
        ('Step 5. Write the scale beside the drawing and label the real sizes: 8 m by 6 m. A scale drawing always shows its scale.', [W('Scale 1 cm : 2 m', x0 + 2 * u, y0 + 1.5 * u - 10, s=38, c=Y, k='center'), W('8 m × 6 m', x0 + 2 * u, y0 + 1.5 * u + 40, s=34, c=WH, k='center')]),
    ])

def map_distance():
    A_ = (200, 280); cm = 95; Bp = (A_[0] + 8 * cm, A_[1])
    return seq('Finding a real distance from a map', [
        ('A map has the scale 1 cm to 5 km. Two towns, A and B, are shown on it. We find the real distance between them. Mark the towns on the map.', [named('A', A_, 0, -26), named('B', Bp, 0, -26)]),
        ('Step 1. Place a ruler on the map with 0 at town A and the edge running to town B.', [seg(A_, Bp, WH, 3)] + [LN((A_[0] + i * cm, A_[1]), (A_[0] + i * cm, A_[1] + 24), WH) for i in range(9)] + [W(str(i), A_[0] + i * cm, A_[1] + 58, s=26, c=GY, k='center') for i in range(9)]),
        ('Step 2. Read the ruler at B. It is 8 centimetres. So the map distance is 8 cm.', [seg(A_, Bp, PK, 6), W('8 cm on the map', mid(A_, Bp)[0], 380, s=38, c=PK, k='center')]),
        ('Step 3. Multiply by the scale. Each centimetre stands for 5 km, so 8 cm stands for 8 × 5 = 40 km.', [W('8 × 5 = 40 km', mid(A_, Bp)[0], 430, s=44, c=Y, k='center')]),
        ('The real distance from A to B is 40 kilometres. To go the other way, divide: a 60 km road is 60 ÷ 5 = 12 cm on the map.', [W('real distance AB = 40 km', mid(A_, Bp)[0], 160, s=42, c=GR, k='center')]),
    ])

# ------------------------------------------------------------------ 5.1 Data
def bar_graph():
    ax = Ax(260, 420, 0, 36, 0, 0, 0, 8, 1, 2, 26)
    xs = [380, 560, 740, 920]; names_ = ['mango', 'orange', 'banana', 'apple']; vals = [8, 6, 4, 2]; cols = [GR, OR, Y, RD]
    base = [AR((260, 420), (1130, 420), WH), AR((260, 420), (260, 110), WH)] + [LN((254, 420 - 36 * y), (266, 420 - 36 * y), WH) for y in range(2, 9, 2)] + [W(str(y), 228, 420 - 36 * y + 9, s=26, c=GY, k='center') for y in range(2, 9, 2)]
    st = [('We draw a bar graph of the favourite fruit of 20 learners. Step 1. Draw the horizontal axis and the vertical axis with a ruler. They meet at a right angle.', base[:2]),
          ('Step 2. Choose a scale on the vertical axis. Each 2 spaces stand for 2 learners, so mark 0, 2, 4, 6 and 8 with equal spaces.', base[2:]),
          ('Step 3. Label the axes. Write the fruit names under the horizontal axis and the title Number of learners on the vertical axis. Add a title for the graph.', [W('number of learners', 600, 118, s=28, c=GY, k='center'), W('Favourite fruit', 700, 78, s=40, c=Y, k='center')] + [W(nm, x + 40, 462, s=28, c=GY, k='center') for nm, x in zip(names_, xs)])]
    for nm, x, v, c in zip(names_, xs, vals, cols):
        st.append(('Mango has 8 learners. Draw a bar 8 units high. Every bar has the same width, with equal gaps between them.'.replace('Mango', nm.capitalize()).replace('8', str(v)) if True else '', [rect(x, 420 - 36 * v, 80, 36 * v, c, '#2a4a3a'), W(str(v), x + 40, 420 - 36 * v - 14, s=30, c=c, k='center')]))
    st.append(('Read the graph. The tallest bar is mango, so mango is the most popular fruit. The shortest bar is apple. Mango minus apple is 8 − 2 = 6 more learners. The total is 8 + 6 + 4 + 2 = 20 learners.', [W('most popular: mango', 960, 190, s=34, c=Y, k='center')]))
    return seq('Drawing a bar graph', st)

def line_graph_data():
    ox, oy = 220, 420; ux = 170; uy = 6.5
    mon = ['Jan', 'Feb', 'Mar', 'Apr']; val = [20, 35, 25, 45]; P = lambda i: (ox + (i + 1) * ux, oy - val[i] * uy)
    base = [AR((ox, oy), (1130, oy), WH), AR((ox, oy), (ox, 110), WH)] + [LN((ox - 6, oy - y * uy), (ox + 6, oy - y * uy), WH) for y in range(10, 51, 10)] + [W(str(y), ox - 34, oy - y * uy + 9, s=26, c=GY, k='center') for y in range(10, 51, 10)] + [W(m, ox + (i + 1) * ux, oy + 40, s=28, c=GY, k='center') for i, m in enumerate(mon)] + [W('rainfall (mm)', 380, 125, s=28, c=GY, k='center'), W('Rainfall in four months', 700, 78, s=40, c=Y, k='center')]
    st = [('A line graph shows how something changes with time. We show rainfall in millimetres for January to April. Draw the axes: months across, rainfall up, with an equal scale.', base)]
    for i in range(4):
        st.append(('%s had %d mm of rain. Find %s on the horizontal axis, go up to %d on the vertical scale and mark a point.%s' % (mon[i], val[i], mon[i], val[i], '' if i == 0 else ' Join it to the last point with a ruler.'), [DASH((P(i)[0], oy), P(i), GY, n=8), dot(P(i), [BL, OR, GR, PK][i], 9), W(str(val[i]), P(i)[0] + 6, P(i)[1] - 22, s=28, c=[BL, OR, GR, PK][i], k='center')] + ([seg(P(i - 1), P(i), WH, 4)] if i else [])))
    st.append(('Read the graph. The line goes up from January to February: the rainfall is increasing. It goes down from February to March: decreasing. April has the most rain, 45 mm.', [W('highest: April, 45 mm', 1060, 260, s=32, c=Y, k='center'), W('falls from Feb to Mar', 1060, 310, s=32, c=PK, k='center')]))
    return seq('Drawing a line graph', st)

def cuboid3d():
    F1, F2, F3, F4 = (300, 250), (600, 250), (600, 410), (300, 410); o = (120, -90)
    sh = lambda p: (p[0] + o[0], p[1] + o[1]); B1, B2, B3, B4 = sh(F1), sh(F2), sh(F3), sh(F4)
    return seq('Faces, edges and vertices of a cuboid', [
        ('Draw a cuboid, the shape of a box. Step 1. Draw the front face as a rectangle. This is one face, and it has 4 edges and 4 corners.', [PG([F1, F2, F3, F4], BL)]),
        ('Step 2. From the top left, top right and bottom right corners draw three short parallel lines going up and to the right. They must be the same length.', [seg(F1, B1, BL), seg(F2, B2, BL), seg(F3, B3, BL)]),
        ('Step 3. Join the ends of those lines to complete the top face and the right-hand face. These are the faces we can see.', [seg(B1, B2, BL), seg(B2, B3, BL)]),
        ('Step 4. The faces at the back are hidden. Show the hidden edges as dashed lines: from the bottom left corner to the back, along the back bottom and up the back left.', [DASH(F4, B4, GY, 8), DASH(B4, B3, GY, 10), DASH(B4, B1, GY, 8)]),
        ('Now count. A vertex is a corner. There are 8 vertices. Number them.', [dot(p, Y, 8) for p in (F1, F2, F3, F4, B1, B2, B3, B4)] + [W('8 vertices', 1000, 160, s=38, c=Y, k='center')]),
        ('An edge is where two faces meet. There are 4 edges along the front, 4 at the back and 4 joining them, which makes 12 edges.', [W('4 + 4 + 4 = 12 edges', 1000, 230, s=38, c=OR, k='center')]),
        ('A face is a flat surface: top, bottom, front, back, left and right. There are 6 faces. So a cuboid has 6 faces, 12 edges and 8 vertices.', [W('6 faces', 1000, 300, s=38, c=GR, k='center')]),
    ])

DRAW = {
    '3-1': {1: [circle_parts], 2: [pi_roll], 3: [semicircle]},
    '3-2': {1: [circle_area], 3: [cuboid_net_area], 4: [lambda: cylinder_net()]},
    '4-2': {1: [plane], 2: [plot_points], 4: [line_graph], 5: [fare_graph]},
    '4-3': {1: [scale_ruler], 4: [room_plan], 3: [map_distance]},
    '4-4': {2: [cuboid3d], 3: [cube_net, cuboid_net_solids, lambda: cylinder_net(), cone_net, pyramid_net]},
    '5-1': {2: [bar_graph], 3: [line_graph_data]},
}

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for mid_, tops in DRAW.items():
        for t, fs in tops.items():
            for i, f in enumerate(fs):
                bd = f(); nb = render(bd, os.path.join(out, 'dm_%s_t%d_%d' % (mid_, t, i))); print(mid_, t, bd['title'], nb)
