"""Extra Coordinates and Graphs topics, part 2: simultaneous equations, the curve y = x squared, and choosing scales (after topic t7)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

AFTER = 't7'
OUT = [('+', 'Solve simultaneous equations by drawing graphs'), ('+', 'Draw the curve y = x² and read values from it'), ('+', 'Choose a scale and read information from a graph')]
def GA(pts=None, ls=None): return AX(130, 130, 410, 330, -2, 6, -2, 6, pts=pts or [], ls=ls or [], step=1)
def CG(pts=None, ls=None): return AX(130, 130, 410, 330, -4, 4, -1, 10, pts=pts or [], ls=ls or [], step=1)
def GRAPH(ox, oy, w, h, xmax, ymax, xt, yt, xl, yl, c=WH):
    """simple axes from the origin (ox, oy): w wide and h high, with tick labels every xt and yt"""
    o = [AR((ox, oy), (ox + w + 20, oy), c), AR((ox, oy), (ox, oy - h - 20), c)]
    v = 0
    while v <= xmax + 1e-9: o += [LN((ox + v / xmax * w, oy), (ox + v / xmax * w, oy + 8), c), W('%g' % v, ox + v / xmax * w, oy + 40, s=28, c=GY, k='center')]; v += xt
    v = yt
    while v <= ymax + 1e-9: o += [LN((ox, oy - v / ymax * h), (ox - 8, oy - v / ymax * h), c), W('%g' % v, ox - 16, oy - v / ymax * h + 10, s=28, c=GY, k='right')]; v += yt
    return o + [W(xl, ox + w, oy + 68, s=32, c=BL, k='center'), W(yl, ox - 10, oy - h - 40, s=32, c=GR, k='center')]
def PX(ox, oy, w, h, xmax, ymax, x, y): return (ox + x / xmax * w, oy - y / ymax * h)

def notes():
    sm = board('Simultaneous equations by graph', [
        B('Each equation like x plus y equals 5 is a straight line. Two equations give two lines. The point where they cross is on both lines, so its coordinates satisfy both equations. That point is the solution.', head('The idea'), GA(ls=[{'a': [-1, 6], 'b': [6, -1], 'c': 'blue', 't': ''}, {'a': [-0.5, -2], 'b': [3.5, 6], 'c': 'green', 't': ''}], pts=[{'p': [2, 3], 'c': 'orange', 't': 'P'}]), W('x + y = 5', 850, 240, s=48, c=BL, k='center'), W('2x − y = 1', 850, 320, s=48, c=GR, k='center'), W('they cross at P', 850, 420, s=44, c=Y, k='center'), clear=True),
        B('To draw x plus y equals 5, find two or three points. When x is 0, y is 5. When y is 0, x is 5. When x is 2, y is 3. For 2x minus y equals 1: x is 0 gives y negative 1; x is 1 gives y is 1; x is 2 gives y is 3.', head('Tables for both lines'), TBL([['x + y = 5', '', '', ''], ['x', '0', '2', '5'], ['y', '5', '3', '0']], 160, 165, 150, 46, s=34, cws=[240, 130, 130, 130]), TBL([['2x − y = 1', '', '', ''], ['x', '0', '1', '2'], ['y', '−1', '1', '3']], 160, 330, 150, 46, s=34, cws=[240, 130, 130, 130]), clear=True),
        B('Plot the points for each line and join them with a ruler. The first line passes through 0, 5 and 5, 0. The second passes through 0, negative 1 and 2, 3. Extend both lines until they cross.', head('Draw both lines'), GA(pts=[{'p': [0, 5], 'c': 'blue', 't': ''}, {'p': [5, 0], 'c': 'blue', 't': ''}, {'p': [0, -1], 'c': 'green', 't': ''}, {'p': [2, 3], 'c': 'green', 't': ''}], ls=[{'a': [-1, 6], 'b': [6, -1], 'c': 'blue', 't': ''}, {'a': [-0.5, -2], 'b': [3.5, 6], 'c': 'green', 't': ''}]), W('x + y = 5', 850, 260, s=46, c=BL, k='center'), W('2x − y = 1', 850, 340, s=46, c=GR, k='center'), clear=True),
        B('Read the crossing point: x is 2 and y is 3. Always check in both equations. 2 plus 3 is 5, correct. 2 times 2 minus 3 is 1, correct. So the solution is x equals 2 and y equals 3.', head('Read and check'), GA(pts=[{'p': [2, 3], 'c': 'orange', 't': 'P(2, 3)'}], ls=[{'a': [-1, 6], 'b': [6, -1], 'c': 'blue', 't': ''}, {'a': [-0.5, -2], 'b': [3.5, 6], 'c': 'green', 't': ''}]), steps(['x + y = 2 + 3 = 5  ✓', '2x − y = 4 − 3 = 1  ✓', 'x = 2,  y = 3'], 850, 230, dy=80, s=44, colors=[BL, GR, Y], k='center'), clear=True),
    ])
    pts = [(-3, 9), (-2, 4), (-1, 1), (0, 0), (1, 1), (2, 4), (3, 9)]
    cv = [{'a': [a / 2, (a / 2) ** 2], 'b': [(a + 1) / 2, ((a + 1) / 2) ** 2], 'c': 'blue', 't': ''} for a in range(-6, 6)]
    qd = board('The curve y = x²', [
        B('A curve is drawn from a table of values. For y equals x squared, square each value of x. Negative 3 squared is 9, negative 2 squared is 4, negative 1 squared is 1, 0 is 0, and then 1, 4 and 9 again.', head('Table of values'), TBL([['x', '−3', '−2', '−1', '0', '1', '2', '3'], ['y = x²', '9', '4', '1', '0', '1', '4', '9']], 100, 220, 150, 62, s=38, cws=[210, 130, 130, 130, 130, 130, 130, 130]), clear=True),
        B('Plot the seven points, then join them with a smooth curve, not with a ruler. The curve is called a parabola. It is symmetrical about the y axis and its lowest point, the turning point, is at the origin.', head('Plot and join smoothly'), CG(pts=[{'p': [x, y], 'c': 'orange', 't': ''} for x, y in pts], ls=cv), W('y = x²', 850, 250, s=64, c=Y, k='center'), W('smooth curve', 850, 350, s=44, c=BL, k='center'), W('symmetrical', 850, 430, s=44, c=GR, k='center'), clear=True),
        B('Reading from the graph. To find 3.1 squared, go to x equals 3.1 on the x axis, up to the curve, and across to the y axis: about 9.6. To find x when y is 5, go across from 5 to the curve, then down: x is about 2.2 or minus 2.2.', head('Read values'), CG(pts=[{'p': [3.1, 9.61], 'c': 'orange', 't': ''}, {'p': [2.24, 5], 'c': 'green', 't': ''}, {'p': [-2.24, 5], 'c': 'green', 't': ''}], ls=cv), steps(['3.1² ≈ 9.6', 'y = 5  →  x ≈ ±2.2'], 850, 260, dy=100, s=50, colors=[OR, GR], k='center'), clear=True),
    ])
    sc = board('Choosing a scale', [
        B('A good scale uses most of the graph paper, lets us plot every point, and is easy to read. Do not draw a tiny graph, and do not choose a scale that cannot fit all the data. Give the graph a title and label both axes.', head('A good scale'), steps(['use most of the page', 'fit all the data', 'equal steps on each axis', 'title + labelled axes'], 200, 215, dy=82, s=52, colors=[Y, BL, GR, OR]), clear=True),
        B('Example. A man walks for 4 hours at 5 kilometres per hour. The distances are 0, 5, 10, 15 and 20 kilometres after 0, 1, 2, 3 and 4 hours. For the vertical axis we need up to 20 kilometres, so a scale of 1 square to 5 kilometres suits.', head('Table and scale'), TBL([['time (h)', '0', '1', '2', '3', '4'], ['distance (km)', '0', '5', '10', '15', '20']], 100, 200, 150, 62, s=36, cws=[260, 130, 130, 130, 130, 130]), W('horizontal: 1 cm = 1 hour', 640, 400, s=40, c=BL, k='center'), W('vertical: 1 cm = 5 km', 640, 460, s=40, c=GR, k='center'), clear=True),
        B('Plot the points and join them. They lie on a straight line through the origin, because the speed is steady. Read the graph: after 2.5 hours the distance is 12.5 kilometres, and 15 kilometres takes 3 hours.', head('Draw and read'), *GRAPH(180, 420, 520, 210, 4, 20, 1, 5, 'time (hours)', 'distance (km)'), *[DT(*PX(180, 420, 520, 210, 4, 20, t, 5 * t), OR, 8) for t in range(5)], LN(PX(180, 420, 520, 210, 4, 20, 0, 0), PX(180, 420, 520, 210, 4, 20, 4, 20), BL, width=6), *DASH(PX(180, 420, 520, 210, 4, 20, 2.5, 0), PX(180, 420, 520, 210, 4, 20, 2.5, 12.5), Y, n=8), *DASH(PX(180, 420, 520, 210, 4, 20, 0, 12.5), PX(180, 420, 520, 210, 4, 20, 2.5, 12.5), Y, n=8), W('2.5 h → 12.5 km', 1000, 280, s=44, c=Y, k='center'), W('15 km → 3 h', 1000, 370, s=44, c=GR, k='center'), clear=True),
    ])
    return {'e1': [sm], 'e2': [qd], 'e3': [sc]}

def practice():
    S = {}
    S['e1'] = solve('Graphical solution', [P_('Two lines cross at (2, 3). What is x?', '2', 'The first coordinate.', ['x = 2']), P_('Two lines cross at (2, 3). What is y?', '3', 'The second coordinate.', ['y = 3']), P_('For x + y = 5, find y when x = 0.', '5', '0 + y = 5.', ['5']), P_('For 2x − y = 1, find y when x = 2.', '3', '4 − y = 1.', ['y = 3']), P_('The lines x + y = 4 and x − y = 2 cross at (3, 1). Check: what is 3 + 1?', '4', 'Substitute.', ['4 ✓'])])
    S['e2'] = solve('The curve y = x²', [P_('For y = x², find y when x = −3.', '9', '(−3)².', ['9']), P_('For y = x², find y when x = 2.', '4', '2².', ['4']), P_('Where is the turning point of y = x²? Type as (x,y).', '(0,0)', 'The lowest point.', ['(0, 0)']), P_('The curve y = x² is symmetrical about which axis? Type x or y.', 'y', 'Left and right match.', ['the y axis']), P_('Use y = x² to find 1.5² (decimal).', '2.25', '1.5 × 1.5.', ['2.25'])])
    S['e3'] = solve('Scales and reading graphs', [P_('A man walks at 5 km/h. How far does he walk in 2.5 hours? (km)', '12.5', '5 × 2.5.', ['12.5'], 'km'), P_('How long to walk 15 km at 5 km/h? (hours)', '3', '15 ÷ 5.', ['3'], 'hours'), P_('A graph needs a vertical axis up to 20 km. With 1 cm to 5 km, how many cm tall is the axis?', '4', '20 ÷ 5.', ['4'], 'cm'), P_('Name one thing every graph needs. Type title or labels.', 'title', 'Also labelled axes.', ['a title and labels'])])
    return S

def revision():
    RV, EX = {}, {}
    RV['e1'] = [Q('How do we solve simultaneous equations by drawing graphs?', OL('Make a <b>table</b> for each equation and plot its points.', 'Draw both straight lines with a ruler.', 'Read the <b>point where they cross</b>: its coordinates are x and y.', '<b>Check</b> the answer in both equations.'), DIA('graph', 'x + y = 5 and 2x − y = 1 cross at (2, 3)', xmin=-2, xmax=6, ymin=-2, ymax=6, step=1, h=260, lines=[{'a': [-1, 6], 'b': [6, -1], 'c': 'b', 't': 'x + y = 5'}, {'a': [-0.5, -2], 'b': [3.5, 6], 'c': 'g', 't': '2x − y = 1'}], pts=[{'p': [2, 3], 'c': 'o', 't': 'P (2, 3)'}]), BOX('Solution: <b>x = 2, y = 3</b>'))]
    EX['e1'] = [('Solve graphically: x + y = 4 and x − y = 2. (4 marks)', 'The lines cross at (3, 1): x = 3, y = 1.')]
    RV['e2'] = [Q('How do we draw the curve y = x² and read values from it?', TB(['x', '−3', '−2', '−1', '0', '1', '2', '3'], ['y = x²', '9', '4', '1', '0', '1', '4', '9']), UL('Plot the points and join with a <b>smooth curve</b>, never a ruler.', 'The curve is a <b>parabola</b>, symmetrical about the y axis, with its turning point at (0, 0).', 'To read a value go up to the curve and across to the other axis.'))]
    EX['e2'] = [('Draw y = x² for −3 ≤ x ≤ 3 and read 3.1² from the graph. (4 marks)', 'About 9.6.')]
    RV['e3'] = [Q('How do we choose a scale and read information from a graph?', UL('Use <b>most of the page</b> and fit all the data.', 'Use <b>equal steps</b> on each axis.', 'Give the graph a <b>title</b> and label both axes.'), TB(['Time (h)', '0', '1', '2', '3', '4'], ['Distance (km)', '0', '5', '10', '15', '20']), P('Reading: 2.5 h → 12.5 km; 15 km → 3 h.'))]
    EX['e3'] = [('A motorist drives at 80 km/h. Choose a scale and draw the distance–time graph for 4 hours. (4 marks)', 'Vertical 1 cm : 40 km, horizontal 1 cm : 1 h; a straight line to (4, 320).')]
    return RV, EX

def quiz():
    Q_ = {}; T = [o[1] for o in OUT]
    Q_['e1'] = [mcq(T[0], 'The solution of two simultaneous equations is where the lines:', 'Cross', ['Are parallel', 'Start', 'Are drawn']), mcq(T[0], 'Lines cross at (2, 3). Then x =', '2', ['3', '5', '6']), mcq(T[0], 'x + y = 5 passes through:', '(2, 3)', ['(2, 2)', '(3, 3)', '(5, 5)']), mcq(T[0], 'After reading the crossing point we should:', 'Check in both equations', ['Stop', 'Redraw the graph', 'Add the equations']), tf(T[0], 'Two parallel lines have no crossing point.', True)]
    Q_['e2'] = [mcq(T[1], 'For y = x², when x = −3, y =', '9', ['−9', '6', '−6']), mcq(T[1], 'The graph of y = x² is:', 'A smooth curve', ['A straight line', 'A circle', 'A zigzag']), mcq(T[1], 'The turning point of y = x² is:', '(0, 0)', ['(1, 1)', '(0, 1)', '(−1, 1)']), tf(T[1], 'We join the points of a curve with a ruler.', False, wrong='Use a smooth curve drawn freehand.')]
    Q_['e3'] = [mcq(T[2], 'A good scale:', 'Uses most of the page', ['Makes a tiny graph', 'Skips data', 'Has unequal steps']), mcq(T[2], 'Walking at 5 km/h for 2.5 hours covers:', '12.5 km', ['10 km', '7.5 km', '15 km']), tf(T[2], 'Every graph needs a title and labelled axes.', True)]
    return Q_
