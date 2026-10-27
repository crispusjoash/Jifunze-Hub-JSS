"""Extra Coordinates and Graphs topics, part 1: horizontal and vertical lines, and y = mx + c drawn from the intercept and gradient (after topic t2)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

AFTER = 't2'
OUT = [('+', 'Draw horizontal and vertical lines'), ('+', 'Draw the line y = mx + c quickly from its gradient and y-intercept')]
def G4(pts=None, ls=None): return AX(130, 130, 410, 330, -5, 5, -4, 4, pts=pts or [], ls=ls or [], step=1)

def notes():
    h = board('Horizontal and vertical lines', [
        B('Look at y equals 3. Whatever x is, y is always 3. Points like negative 3, 3; 0, 3; and 2, 3 all have y equal to 3. Join them and we get a line going straight across, parallel to the x axis.', head('y = 3'), G4(pts=[{'p': [-3, 3], 'c': 'orange', 't': ''}, {'p': [0, 3], 'c': 'orange', 't': ''}, {'p': [2, 3], 'c': 'orange', 't': ''}], ls=[{'a': [-5, 3], 'b': [5, 3], 'c': 'blue', 't': ''}]), TBL([['x', '−3', '0', '2'], ['y', '3', '3', '3']], 640, 190, 90, 56, s=36), W('y = 3', 830, 380, s=60, c=Y, k='center'), W('horizontal', 830, 450, s=44, c=BL, k='center'), clear=True),
        B('Now x equals negative 2. Whatever y is, x is always negative 2. Points negative 2, negative 3; negative 2, 0; and negative 2, 3 are on the line. It goes straight up and down, parallel to the y axis.', head('x = −2'), G4(pts=[{'p': [-2, -3], 'c': 'orange', 't': ''}, {'p': [-2, 0], 'c': 'orange', 't': ''}, {'p': [-2, 3], 'c': 'orange', 't': ''}], ls=[{'a': [-2, -4], 'b': [-2, 4], 'c': 'green', 't': ''}]), TBL([['x', '−2', '−2', '−2'], ['y', '−3', '0', '3']], 640, 190, 90, 56, s=36), W('x = −2', 830, 380, s=60, c=Y, k='center'), W('vertical', 830, 450, s=44, c=GR, k='center'), clear=True),
        B('So y equals a number is a horizontal line, and x equals a number is a vertical line. The x axis itself is y equals 0 and the y axis is x equals 0. An equation like y minus 4 equals 0 is just y equals 4.', head('Remember'), steps(['y = k  →  horizontal line', 'x = h  →  vertical line', 'x axis: y = 0,  y axis: x = 0', 'y − 4 = 0  means  y = 4'], 130, 215, dy=88, s=52, colors=[BL, GR, OR, PK]), clear=True),
        B('The gradient of a horizontal line is 0, because it does not rise. A vertical line is so steep that its gradient is not defined. Two horizontal lines are parallel, and a horizontal line is perpendicular to a vertical line.', head('Gradients'), steps(['horizontal line: gradient = 0', 'vertical line: gradient undefined', 'y = 3 ⟂ x = −2  (right angle)'], 130, 240, dy=100, s=52, colors=[BL, GR, Y]), clear=True),
    ])
    c = board('y = mx + c quickly', [
        B('A quick way to draw y equals m x plus c without a table. Read m, the gradient, and c, the y-intercept. For y equals a half x plus 1, m is a half and c is 1. Plot the point 0, 1 on the y axis first.', head('y = ½x + 1'), G4(pts=[{'p': [0, 1], 'c': 'orange', 't': 'c = 1'}]), W('y = ' + F(1, 2) + 'x + 1', 830, 230, s=60, c=Y, k='center'), W('m = ' + F(1, 2), 830, 330, s=52, c=GR, k='center'), W('c = 1', 830, 420, s=52, c=OR, k='center'), clear=True),
        B('The gradient is rise over run, so a half means: go right 2 and up 1. From 0, 1 go right 2 and up 1 to reach 2, 2. Do it again to reach 4, 3. These points are on the line.', head('Rise over run'), G4(pts=[{'p': [0, 1], 'c': 'orange', 't': ''}, {'p': [2, 2], 'c': 'green', 't': ''}, {'p': [4, 3], 'c': 'green', 't': ''}]), W('right 2, up 1', 830, 280, s=54, c=GR, k='center'), W('rise ÷ run = ' + F(1, 2), 830, 380, s=48, c=Y, k='center'), clear=True),
        B('Join the points with a ruler and extend the line. To check, use the equation: when x is 2, y is a half times 2 plus 1, which is 2. The point 2, 2 is on our line, so the line is right.', head('Draw and check'), G4(pts=[{'p': [0, 1], 'c': 'orange', 't': ''}, {'p': [2, 2], 'c': 'green', 't': ''}, {'p': [4, 3], 'c': 'green', 't': ''}], ls=[{'a': [-4, -1], 'b': [5, 3.5], 'c': 'blue', 't': ''}]), steps(['x = 2:  y = ½ × 2 + 1 = 2  ✓'], 830, 300, s=44, colors=[GR], k='center'), clear=True),
        B('A negative gradient slopes down. For y equals negative x plus 2, c is 2 and the gradient is negative 1: go right 1 and down 1. Plot 0, 2, then 1, 1 and 2, 0. Join them. The line falls from left to right.', head('y = −x + 2'), G4(pts=[{'p': [0, 2], 'c': 'orange', 't': ''}, {'p': [1, 1], 'c': 'green', 't': ''}, {'p': [2, 0], 'c': 'green', 't': ''}], ls=[{'a': [-2, 4], 'b': [5, -3], 'c': 'blue', 't': ''}]), W('m = −1: right 1, down 1', 830, 260, s=42, c=GR, k='center'), W('falls to the right', 830, 350, s=44, c=Y, k='center'), clear=True),
    ])
    return {'e1': [h], 'e2': [c]}

def practice():
    S = {}
    S['e1'] = solve('Horizontal and vertical lines', [P_('Is y = 4 a horizontal or vertical line? Type h or v.', 'h', 'y fixed: across.', ['horizontal']), P_('Is x = −3 a horizontal or vertical line? Type h or v.', 'v', 'x fixed: up and down.', ['vertical']), P_('What is the gradient of the line y = 5?', '0', 'It does not rise.', ['0']), P_('Write y − 4 = 0 as y = ... (number only).', '4', 'Add 4.', ['y = 4']), P_('Where does the line x = 2 cross the x axis? Give the x value.', '2', 'Vertical line.', ['2'])])
    S['e2'] = solve('Quick y = mx + c', [P_('For y = ½x + 1, what is the y-intercept c?', '1', 'The constant.', ['c = 1']), P_('From (0, 1) go right 2 and up 1 on y = ½x + 1. What is the new point? Type as (x,y).', '(2,2)', '0 + 2, 1 + 1.', ['(2, 2)']), P_('For y = −x + 2, which way does the line slope? Type up or down (left to right).', 'down', 'Negative gradient.', ['down']), P_('For y = 2x − 3, find y when x = 2.', '1', 'Substitute.', ['2(2) − 3 = 1']), P_('Where does y = 2x − 3 cross the y axis? Give y.', '-3', 'c.', ['−3'])])
    return S

def revision():
    RV, EX = {}, {}
    RV['e1'] = [Q('How do we draw horizontal and vertical lines?', DIA('graph', 'y = 3 is horizontal and x = −2 is vertical', xmin=-4, xmax=4, ymin=-3, ymax=4, step=1, h=240, lines=[{'a': [-4, 3], 'b': [4, 3], 'c': 'b', 't': 'y = 3'}, {'a': [-2, -3], 'b': [-2, 4], 'c': 'g', 't': 'x = −2'}]), TB(['Equation', 'Line', 'Gradient'], ['y = k', 'Horizontal (parallel to the x axis)', '0'], ['x = h', 'Vertical (parallel to the y axis)', 'Not defined']), P('The x axis is <b>y = 0</b>; the y axis is <b>x = 0</b>.'))]
    EX['e1'] = [('Draw the lines y = −6 and x = 2 on the same axes. (3 marks)', 'y = −6 is horizontal through −6; x = 2 is vertical through 2.'), ('State the gradient of y = 7. (1 mark)', '0.')]
    RV['e2'] = [Q('How do we draw y = mx + c quickly?', OL('Read <b>c</b>, the y-intercept, and plot (0, c).', 'Read <b>m</b> as rise ÷ run.', 'From (0, c) go <b>right the run, up (or down) the rise</b>; repeat.', 'Join with a ruler, extend, and check one point with the equation.'), DIA('graph', 'y = ½x + 1: start at (0, 1), then right 2 and up 1', xmin=-2, xmax=6, ymin=-1, ymax=5, step=1, h=240, lines=[{'a': [-2, 0], 'b': [6, 4], 'c': 'b', 't': 'y = ½x + 1'}], pts=[{'p': [0, 1], 'c': 'o', 't': 'c = 1'}, {'p': [2, 2], 'c': 'g', 't': ''}, {'p': [4, 3], 'c': 'g', 't': ''}]))]
    EX['e2'] = [('Draw the graph of y = ½x + 1 using the gradient and intercept. (3 marks)', 'Plot (0, 1), then (2, 2), (4, 3); join.')]
    return RV, EX

def quiz():
    Q_ = {}; T = [o[1] for o in OUT]
    Q_['e1'] = [mcq(T[0], 'The line y = 3 is:', 'Horizontal', ['Vertical', 'Slanting', 'The y axis']), mcq(T[0], 'The line x = −2 is:', 'Vertical', ['Horizontal', 'Slanting', 'The x axis']), mcq(T[0], 'The gradient of a horizontal line is:', '0', ['1', 'Not defined', '−1']), mcq(T[0], 'The x axis has the equation:', 'y = 0', ['x = 0', 'y = x', 'x = 1']), tf(T[0], 'y − 4 = 0 is the line y = 4.', True)]
    Q_['e2'] = [mcq(T[1], 'In y = ½x + 1, the y-intercept is:', '1', ['½', '0', '2']), mcq(T[1], 'A gradient of ½ means: right 2 and:', 'Up 1', ['Up 2', 'Down 1', 'Up 4']), mcq(T[1], 'y = −x + 2 slopes:', 'Down to the right', ['Up to the right', 'Not at all', 'Vertically']), tf(T[1], 'We can draw a line using just c and m.', True)]
    return Q_
