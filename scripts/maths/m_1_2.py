"""Grade 9 Mathematics 1.2 Cubes and Cube Roots (KICD design: 5 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

ID, TITLE = '1-2', 'Cubes and Cube Roots'
KIQ = ['How do we work out the cubes of numbers?', 'How do we work out the cube roots of numbers?', 'Where do we apply cubes and cube roots in real life situations?']
OUT = [('a', 'Work out cubes of numbers by multiplication in real life situations'), ('b', 'Determine cubes of numbers from mathematical tables in different situations'), ('c', 'Determine cube roots of numbers by factor method in different situations'),
       ('d', 'Determine cube roots of numbers from mathematical tables in different situations'), ('e', 'Apply cubes and cube roots in real life situations'), ('f', 'Work out cubes and cube roots using IT devices')]
GLOSS = [('Cube', 'The result of multiplying a number by itself three times. The cube of 3 is 3 × 3 × 3 = 27.'), ('Cube root', 'The number that is multiplied by itself three times to give a number. The cube root of 27 is 3.'),
         ('Perfect cube', 'A number whose cube root is a whole number, such as 8, 27, 64 and 125.'), ('Prime factor', 'A factor that is a prime number. 216 = 2 × 2 × 2 × 3 × 3 × 3.'),
         ('Index', 'The small raised number that tells how many times a number is multiplied by itself, as in 4³.'), ('Mathematical tables', 'Printed tables of values such as squares, cubes and cube roots, used to find answers quickly.')]
def cube(x): return round(x ** 3, 2)
def croot(x): return round(x ** (1 / 3), 3)
def fmt(v): return ('%g' % v)

def notes():
    # ---------------- a) cubes by multiplication
    what = board('What is a cube?', [
        B('A <b>cube</b> is a solid with six equal square faces. Its volume is length times width times height, and for a cube all three are the same. Here the side is 1, so the volume is 1.', head('What is a cube?'), CUBOID(540, 330, 110, 110, 110, BL, 'rgba(79,195,247,.12)'), W('side = 1', 640, 470, s=44, c=BL, k='center'), W('1 × 1 × 1 = 1', 900, 300, s=52, c=Y), clear=True),
        B('Now make the side 2. The cube is built from small cubes: 2 along the length, 2 across, and 2 up. That is 2 times 2 times 2, which is 8 small cubes.', CUBOID(380, 290, 170, 170, 170, GR, 'rgba(129,199,132,.10)'), LN((465, 290), (465, 460), GR), LN((380, 375), (550, 375), GR), W('side = 2', 465, 170, s=44, c=GR, k='center'), W('2 × 2 × 2 = 8', 900, 300, s=52, c=Y), clear=True),
        B('We write this with a small raised 3, called an <b>index</b>. Two cubed means 2 times 2 times 2. The cube of a number is the number multiplied by itself three times.', head('Cube notation'), W('2³ = 2 × 2 × 2 = 8', 640, 230, s=76, c=Y, k='center'), W('"2 cubed"', 640, 310, s=44, c=GY, k='center'), W('n³ = n × n × n', 640, 430, s=64, c=GR, k='center'), clear=True),
        B('Here are the first ten cubes. They are called perfect cubes. It is useful to remember the first few: 1, 8, 27, 64 and 125.', head('Perfect cubes'), TBL([['n', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], ['n³'] + [str(i ** 3) for i in range(1, 11)]], 60, 170, 105, 90, s=40, cws=[110] + [104] * 10), clear=True),
    ])
    work = board('Working out cubes', [
        B('To cube a whole number, multiply it by itself three times. Five cubed: five times five is twenty-five, and twenty-five times five is one hundred and twenty-five.', head('Example 1'), steps(['5³', '= 5 × 5 × 5', '= 25 × 5', '= 125'], 300, 200, dy=80, s=60, colors=[WH, BL, OR, GR]), clear=True),
        B('Cubing a negative number. Negative three cubed is negative three times negative three times negative three. Two negatives make a positive, then a third negative makes it negative again.', head('Example 2'), steps(['(−3)³', '= (−3) × (−3) × (−3)', '= 9 × (−3)', '= −27'], 300, 200, dy=80, s=60, colors=[WH, BL, OR, GR]), clear=True),
        B('The cube of a negative number is always negative, and the cube of a positive number is always positive. So a cube keeps the sign of the number.', head('Sign of a cube'), W('(+)³ = +', 300, 250, s=64, c=GR), W('(−)³ = −', 700, 250, s=64, c=BL), W('2³ = 8', 300, 350, s=54), W('(−2)³ = −8', 700, 350, s=54), clear=True),
        B('Decimals and fractions work the same way. One point five cubed is 3.375. Two thirds cubed: cube the top and cube the bottom, which gives eight over twenty-seven.', head('Decimals and fractions'), W('1.5³ = 1.5 × 1.5 × 1.5 = 3.375', 100, 230, s=50, c=BL), W('(' + F(2, 3) + ')³ = ' + F('2³', '3³') + ' = ' + F(8, 27), 100, 390, s=56, c=GR), clear=True),
    ])
    # ---------------- b) cubes from tables
    rows = [['x', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']] + [['%.1f' % (4 + i / 10)] + [fmt(cube(4 + i / 10 + j / 100)) for j in range(10)] for i in range(4)]
    tab = board('Cubes from tables', [
        B('Mathematical tables give cubes of numbers from 1.000 to 9.999. Find the first two digits down the left side, and the third digit across the top.', head('The cube table'), TBL(rows, 40, 150, 100, 62, s=30, cws=[80] + [112] * 10, colors=[[None] * 11] + [[None] * 11 for _ in range(4)]), W('first two digits down, third digit across', 640, 482, s=34, c=GY, k='center'), clear=True),
        B('Example: find the cube of 4.27. Go down to the row 4.2, then across to the column 7. The table gives 77.85. So four point two seven cubed is about 77.85.', head('4.27³'), TBL(rows[:1] + rows[3:4], 40, 150, 100, 70, s=34, cws=[80] + [112] * 10), W('row 4.2, column 7', 640, 360, s=44, c=OR, k='center'), W('4.27³ = ' + fmt(cube(4.27)), 640, 450, s=64, c=Y, k='center'), clear=True),
        B('For a number bigger than 10 or smaller than 1, write it in standard form first. Forty-two point seven is 4.27 times 10, so its cube is 77.85 times 1000, which is 77 850.', head('42.7³'), steps(['42.7 = 4.27 × 10', '42.7³ = 4.27³ × 10³', '= ' + fmt(cube(4.27)) + ' × 1000', '= ' + fmt(round(cube(4.27) * 1000))], 200, 210, dy=75, s=54, colors=[WH, BL, OR, GR]), clear=True),
        B('Small numbers work the same way. Zero point four two seven is 4.27 divided by 10, so its cube is 77.85 divided by 1000, which is 0.07785.', head('0.427³'), steps(['0.427 = 4.27 ÷ 10', '0.427³ = 4.27³ ÷ 10³', '= ' + fmt(cube(4.27)) + ' ÷ 1000', '= ' + fmt(round(cube(4.27) / 1000, 5))], 200, 210, dy=75, s=54, colors=[WH, BL, OR, GR]), clear=True),
    ])
    # ---------------- c) cube roots by factors
    root = board('What is a cube root?', [
        B('The <b>cube root</b> undoes a cube. Since 3 cubed is 27, the cube root of 27 is 3. The cube root is the number that multiplied by itself three times gives the answer.', head('Cube roots'), W('3³ = 27', 330, 240, s=70, c=BL, k='center'), W('^3√27 = 3', 900, 240, s=70, c=GR, k='center'), AR((470, 240), (730, 240), Y, ctrl=(600, 190)), W('cube', 600, 170, s=34, c=BL, k='center'), AR((730, 280), (470, 280), Y, ctrl=(600, 330)), W('cube root', 600, 350, s=34, c=GR, k='center'), clear=True),
        B('The symbol is a root sign with a small 3. Read it as the cube root of. The cube root of 8 is 2, of 64 is 4, and of 125 is 5.', head('Writing cube roots'), W('^3√8 = 2', 200, 240, s=64, c=GR), W('^3√64 = 4', 200, 340, s=64, c=GR), W('^3√125 = 5', 200, 440, s=64, c=GR), W('because 2³ = 8', 700, 240, s=48, c=GY), W('because 4³ = 64', 700, 340, s=48, c=GY), W('because 5³ = 125', 700, 440, s=48, c=GY), clear=True),
    ])
    fac = board('The factor method', [
        B('For bigger numbers use prime factors. To find the cube root of 216, divide by prime numbers until you reach 1. Divide by 2: 108, then 54, then 27. Then divide by 3 three times.', head('Cube root of 216'),
          *[[W(a, 300, 168 + i * 46, s=40, c=OR, k='right'), LN((312, 142 + i * 46), (312, 180 + i * 46), GY), W(b, 340, 168 + i * 46, s=40, c=WH), LN((312, 180 + i * 46), (420, 180 + i * 46), GY, width=2)] for i, (a, b) in enumerate([('2', '216'), ('2', '108'), ('2', '54'), ('3', '27'), ('3', '9'), ('3', '3'), ('', '1')])], clear=True),
        B('So 216 equals 2 times 2 times 2 times 3 times 3 times 3. Put the factors into groups of three equal ones. Each group contributes one factor to the cube root.', head('Group in threes'), W('216 = 2 × 2 × 2 × 3 × 3 × 3', 640, 230, s=56, k='center'), W('= (2 × 2 × 2) × (3 × 3 × 3)', 640, 330, s=56, c=BL, k='center'), W('= 2³ × 3³ = (2 × 3)³ = 6³', 640, 430, s=56, c=GR, k='center'), clear=True),
        B('Take one factor from each group and multiply: 2 times 3 is 6. So the cube root of 216 is 6.', head('Answer'), W('^3√216 = 2 × 3', 640, 230, s=70, k='center'), W('= 6', 640, 340, s=100, c=GR, k='center'), W('check: 6 × 6 × 6 = 216', 640, 450, s=46, c=Y, k='center'), clear=True),
        B('Another example. 1728 is 2 six times and 3 three times. Group the 2s in threes and the 3s in threes. Then take one from each group: 2 times 2 times 3, which is 12.', head('Cube root of 1728'), W('1728 = 2×2×2 × 2×2×2 × 3×3×3', 640, 230, s=46, k='center'), W('^3√1728 = 2 × 2 × 3', 640, 340, s=56, c=BL, k='center'), W('= 12', 640, 440, s=80, c=GR, k='center'), clear=True),
        B('Fractions and negatives. The cube root of a fraction is the cube root of the top over the cube root of the bottom. The cube root of negative 64 is negative 4.', head('More examples'), W('^3√(' + F(125, 343) + ') = ' + F('^3√125', '^3√343') + ' = ' + F(5, 7), 100, 250, s=54, c=BL), W('^3√(−64) = −4', 100, 420, s=56, c=GR), W('because (−4)³ = −64', 700, 420, s=40, c=GY), clear=True),
    ])
    # ---------------- d) cube roots from tables
    rr = [['n', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']] + [['%d' % (40 + i * 10 // 10 * 0 + i)] + [fmt(croot(40 + i + j / 10)) for j in range(10)] for i in range(0, 4)]
    rt = board('Cube roots from tables', [
        B('There are tables of cube roots too. To find the cube root of 43, look down the left for 43, and across for the tenths digit. Here we read the column 0, giving 3.503.', head('The cube root table'), TBL(rr, 40, 135, 100, 54, s=30, cws=[80] + [112] * 10), W('^3√43 = ' + fmt(croot(43)), 640, 468, s=48, c=Y, k='center'), clear=True),
        B('For 43.6 use the column 6 on the row for 43. The table gives ' + fmt(croot(43.6)) + '. The cube root of forty-three point six is about ' + fmt(croot(43.6)) + '.', head('^3√43.6'), W('row 43, column 6', 640, 260, s=50, c=OR, k='center'), W('^3√43.6 = ' + fmt(croot(43.6)), 640, 380, s=70, c=Y, k='center'), clear=True),
        B('Large numbers: write the number as something from 1 to 1000 times 1000, because the cube root of 1000 is 10. The cube root of 43 000 is 3.503 times 10, which is 35.03.', head('^3√43 000'), steps(['43 000 = 43 × 1000', '^3√43 000 = ^3√43 × ^3√1000', '= ' + fmt(croot(43)) + ' × 10', '= ' + fmt(round(croot(43) * 10, 2))], 130, 210, dy=75, s=52, colors=[WH, BL, OR, GR]), clear=True),
        B('Small numbers: zero point zero four three is 43 divided by 1000. So its cube root is 3.503 divided by 10, which is 0.3503.', head('^3√0.043'), steps(['0.043 = 43 ÷ 1000', '^3√0.043 = ^3√43 ÷ ^3√1000', '= ' + fmt(croot(43)) + ' ÷ 10', '= ' + fmt(round(croot(43) / 10, 4))], 130, 210, dy=75, s=52, colors=[WH, BL, OR, GR]), clear=True),
    ])
    # ---------------- e) applications
    app = board('Cubes in real life', [
        B('A cube-shaped tank has sides of 3 metres. Its volume is the cube of the side: 3 times 3 times 3 is 27 cubic metres. One cubic metre holds 1000 litres, so the tank holds 27 000 litres.', head('Volume of a cube'), CUBOID(160, 300, 150, 150, 150, BL, 'rgba(79,195,247,.12)'), W('3 m', 235, 200, s=44, c=BL, k='center'), steps(['V = 3³ = 27 m³', '27 × 1000 = 27 000 litres'], 600, 270, dy=80, s=50, colors=[Y, GR]), clear=True),
        B('Working backwards: a cubical box has a volume of 125 cubic centimetres. The side is the cube root of 125, which is 5. So each side of the box is 5 centimetres.', head('Side from volume'), steps(['V = 125 cm³', 'side = ^3√125', '= 5 cm'], 300, 220, dy=90, s=60, colors=[WH, BL, GR]), clear=True),
        B('Stacking small cubes. How many 2 cm cubes make a cube with 10 cm sides? Along each edge there are 10 divided by 2, which is 5. So 5 cubed, or 125, small cubes are needed.', head('Stacking cubes'), steps(['along one edge: 10 ÷ 2 = 5', 'number of cubes = 5³', '= 125'], 200, 220, dy=90, s=58, colors=[WH, BL, GR]), clear=True),
    ])
    # ---------------- f) IT devices
    it = board('Cubes and roots with IT', [
        B('On a scientific calculator there is a cube key, marked x cubed, and a cube root key. To cube 4.27, type 4.27 and press the cube key. The display shows 77.854483.', head('Calculator'), *[[BX(60 + i * 195, 220, 170, 100, c), W(t, 145 + i * 195, 285, s=44, c=c, k='center')] for i, (t, c) in enumerate([('4.27', WH), ('x³', BL), ('=', GR), ('77.85', Y), ('', WH)][:4])], W('cube: 4.27³', 640, 420, s=48, c=GY, k='center'), clear=True),
        B('For a cube root, press the cube root key, then the number. The cube root of 216 gives 6. Some calculators use shift and the cube key. Check your own calculator.', head('Cube root key'), *[[BX(60 + i * 195, 220, 170, 100, c), W(t, 145 + i * 195, 285, s=44, c=c, k='center')] for i, (t, c) in enumerate([('^3√', BL), ('216', WH), ('=', GR), ('6', Y)])], clear=True),
        B('In a spreadsheet use the power operator. To cube the number in A1 type equals A1 caret 3. For a cube root type equals A1 caret open bracket 1 over 3 close bracket.', head('Spreadsheet'), W('=A1^3', 640, 230, s=64, c=BL, k='center'), W('cube of A1', 640, 290, s=36, c=GY, k='center'), W('=A1^(1/3)', 640, 390, s=64, c=GR, k='center'), W('cube root of A1', 640, 450, s=36, c=GY, k='center'), clear=True),
    ])
    return {'t1': [what, work], 't2': [tab], 't3': [root, fac], 't4': [rt], 't5': [app], 't6': [it]}

def practice():
    S = {}
    S['t1'] = solve('Working out cubes', [
        P_('Work out: 6³', '216', 'Multiply 6 × 6 × 6.', ['6 × 6 = 36', '36 × 6', '= 216']), P_('Work out: (−5)³', '-125', 'The cube of a negative number is negative.', ['(−5) × (−5) = 25', '25 × (−5)', '= −125']),
        P_('Work out: 0.4³', '0.064', '4 × 4 × 4 = 64. Count the decimal places.', ['0.4 × 0.4 × 0.4', '= 0.064']), P_('Work out: (½)³ as a fraction. Give the answer as a/b.', '1/8', 'Cube the top and cube the bottom.', ['1³ = 1 and 2³ = 8', '= 1/8']),
        P_('What is the volume of a cube with side 9 cm?', '729', 'Volume = side × side × side.', ['9³ = 9 × 9 × 9', '= 729'], 'cm³')])
    S['t2'] = solve('Cubes from tables', [
        P_('The cube table gives 4.27³ = 77.85. Use this to find 42.7³.', '77850', '42.7 = 4.27 × 10, so multiply the table value by 1000.', ['42.7³ = 4.27³ × 1000', '= 77.85 × 1000', '= 77 850']),
        P_('The table gives 4.27³ = 77.85. Find 0.427³ (give 5 decimal places).', '0.07785', '0.427 = 4.27 ÷ 10, so divide by 1000.', ['77.85 ÷ 1000', '= 0.07785']),
        P_('Using a table, 3.14³ = ' + fmt(cube(3.14)) + '. What is 31.4³?', fmt(round(cube(3.14) * 1000)), 'Multiply by 10³ = 1000.', [fmt(cube(3.14)) + ' × 1000', '= ' + fmt(round(cube(3.14) * 1000))]),
        P_('Using a table, 5.6³ = ' + fmt(cube(5.6)) + '. What is 0.56³?', fmt(round(cube(5.6) / 1000, 5)), 'Divide by 1000.', [fmt(cube(5.6)) + ' ÷ 1000', '= ' + fmt(round(cube(5.6) / 1000, 5))])])
    S['t3'] = solve('Cube roots by factors', [
        P_('Work out the cube root of 27.', '3', 'Which number multiplied by itself three times gives 27?', ['3 × 3 × 3 = 27', 'so the cube root is 3']), P_('Find the cube root of 343 using prime factors.', '7', '343 = 7 × 7 × 7.', ['343 ÷ 7 = 49, 49 ÷ 7 = 7', '343 = 7 × 7 × 7', 'cube root = 7']),
        P_('Find the cube root of 1000.', '10', '1000 = 2×2×2 × 5×5×5.', ['1000 = (2 × 5)³', 'cube root = 10']), P_('Find the cube root of 1728.', '12', '1728 = 2⁶ × 3³ = (2² × 3)³.', ['1728 = 2×2×2×2×2×2×3×3×3', 'one from each group of three: 2 × 2 × 3', '= 12']),
        P_('Find the cube root of −64.', '-4', 'The cube root of a negative number is negative.', ['(−4)³ = −64', 'cube root = −4'])])
    S['t4'] = solve('Cube roots from tables', [
        P_('A table gives the cube root of 43 as ' + fmt(croot(43)) + '. What is the cube root of 43 000? (2 d.p.)', fmt(round(croot(43) * 10, 2)), '43 000 = 43 × 1000, and the cube root of 1000 is 10.', [fmt(croot(43)) + ' × 10', '= ' + fmt(round(croot(43) * 10, 2))]),
        P_('A table gives the cube root of 8.5 as ' + fmt(croot(8.5)) + '. What is the cube root of 8500? (2 d.p.)', fmt(round(croot(8.5) * 10, 2)), '8500 = 8.5 × 1000.', [fmt(croot(8.5)) + ' × 10', '= ' + fmt(round(croot(8.5) * 10, 2))]),
        P_('A table gives the cube root of 60 as ' + fmt(croot(60)) + '. What is the cube root of 0.06? (3 d.p.)', fmt(round(croot(60) / 10, 3)), '0.06 = 60 ÷ 1000.', [fmt(croot(60)) + ' ÷ 10', '= ' + fmt(round(croot(60) / 10, 3))])])
    S['t5'] = solve('Cubes in real life', [
        P_('A cubical water tank has sides of 2 m. How many litres does it hold? (1 m³ = 1000 litres)', '8000', 'Volume = 2³ = 8 m³.', ['2³ = 8 m³', '8 × 1000 = 8000'], 'litres'),
        P_('A cubical box has a volume of 512 cm³. What is the length of one side?', '8', 'Side = cube root of the volume.', ['^3√512 = 8 because 8³ = 512'], 'cm'),
        P_('How many cubes of side 3 cm fill a cube of side 12 cm?', '64', 'Along each edge: 12 ÷ 3 = 4 cubes. Then cube it.', ['12 ÷ 3 = 4', '4³ = 64'], 'cubes'),
        P_('A solid cubical block of wood has a volume of 27 000 cm³. How long is each side?', '30', 'Find the cube root of 27 000 = 27 × 1000.', ['^3√27 000 = 3 × 10', '= 30'], 'cm')])
    S['t6'] = solve('Cubes and roots with IT', [
        P_('Use a calculator: 1.8³ (give 3 decimal places).', '5.832', 'Type 1.8, press the cube key.', ['1.8 × 1.8 × 1.8', '= 5.832']),
        P_('Use a calculator: the cube root of 2744.', '14', 'Use the cube root key.', ['14³ = 2744', 'so the cube root is 14']),
        P_('A spreadsheet cell A1 holds 5. What does =A1^3 give?', '125', 'The caret ^ means "to the power of".', ['5^3 = 5 × 5 × 5', '= 125'])])
    return S

def revision():
    RV = {}
    RV['t1'] = [
        Q('What is the cube of a number?', P('The <b>cube</b> of a number is the number multiplied by itself <b>three times</b>: n³ = n × n × n.'),
          DIA('shapes', 'A cube of side 2 is built from 2 × 2 × 2 = 8 small cubes', h=220, items=[{'k': 'poly', 'pts': [[200, 190], [340, 190], [340, 70], [200, 70]], 'c': 'b', 'fill': '#e8f4fd'}, {'k': 'poly', 'pts': [[200, 70], [250, 30], [390, 30], [340, 70]], 'c': 'b', 'fill': '#cfe8fb'}, {'k': 'poly', 'pts': [[340, 70], [390, 30], [390, 150], [340, 190]], 'c': 'b', 'fill': '#9fcdf0'}, {'k': 'line', 'a': [270, 70], 'b': [270, 190], 'c': 'b'}, {'k': 'line', 'a': [200, 130], 'b': [340, 130], 'c': 'b'}, {'k': 'text', 'x': 270, 'y': 212, 't': 'side = 2, volume = 2³ = 8', 'c': 'p', 'fs': 14}]),
          TB(['n', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], ['n³', '1', '8', '27', '64', '125', '216', '343', '512', '729', '1000'])),
        Q('How do we work out the cubes of numbers?', OL('Write the number three times with × between: 5³ = 5 × 5 × 5.', 'Multiply the first two, then multiply by the third.', 'Keep track of the <b>sign</b>: a positive number has a positive cube; a negative number has a negative cube.'),
          TB(['Number', 'Working', 'Cube'], ['5', '5 × 5 × 5', '<b>125</b>'], ['−3', '(−3) × (−3) × (−3)', '<b>−27</b>'], ['1.5', '1.5 × 1.5 × 1.5', '<b>3.375</b>'], ['2/3', '8/27 (cube top and bottom)', '<b>8/27</b>']), kiq=True)]
    RV['t2'] = [
        Q('How do we find a cube from the mathematical tables?', OL('Write the number in <b>standard form</b> if it is not between 1 and 10.', 'Find the first two digits down the left of the table.', 'Find the third digit across the top.', 'Read the cube where the row and column meet.', 'Multiply or divide by <b>1000</b> for each factor of 10 you removed or added.'),
          TB(['Number', 'Working', 'Cube'], ['4.27', 'read from the table', '<b>' + fmt(cube(4.27)) + '</b>'], ['42.7', '4.27³ × 10³ = ' + fmt(cube(4.27)) + ' × 1000', '<b>' + fmt(round(cube(4.27) * 1000)) + '</b>'], ['0.427', '4.27³ ÷ 10³ = ' + fmt(cube(4.27)) + ' ÷ 1000', '<b>' + fmt(round(cube(4.27) / 1000, 5)) + '</b>']),
          BOX('Cubing 10 gives 1000. So multiplying a number by 10 multiplies its cube by 1000.'))]
    RV['t3'] = [
        Q('What is a cube root?', P('The <b>cube root</b> of a number is the number that, multiplied by itself three times, gives the first number. It undoes a cube: 3³ = 27, so the cube root of 27 is 3.'), TB(['Cube', 'Cube root'], ['8', '2'], ['27', '3'], ['64', '4'], ['125', '5'], ['1000', '10'])),
        Q('How do we find a cube root by the factor method?', DIA('flow', 'Cube root of 216', steps=['Divide by prime numbers until you reach 1', 'Write the number as a product of prime factors: 216 = 2×2×2×3×3×3', 'Group the factors in threes', 'Take one factor from each group', 'Multiply them: 2 × 3 = 6'], col='g'),
          TB(['Number', 'Prime factors', 'Cube root'], ['216', '2×2×2×3×3×3', '<b>6</b>'], ['1728', '2×2×2×2×2×2×3×3×3', '<b>12</b>'], ['125/343', '5×5×5 over 7×7×7', '<b>5/7</b>'], ['−64', '−(4×4×4)', '<b>−4</b>']), kiq=True)]
    RV['t4'] = [
        Q('How do we find a cube root from the tables?', OL('If the number is between 1 and 1000, read it straight from the cube root table.', 'If it is bigger, write it as a number from 1 to 1000 <b>times 1000</b> (the cube root of 1000 is 10).', 'If it is smaller, write it as a number divided by 1000.', 'Multiply or divide the table value by <b>10</b> for each factor of 1000.'),
          TB(['Number', 'Working', 'Cube root'], ['43', 'read from the table', '<b>' + fmt(croot(43)) + '</b>'], ['43 000', '∛43 × 10', '<b>' + fmt(round(croot(43) * 10, 2)) + '</b>'], ['0.043', '∛43 ÷ 10', '<b>' + fmt(round(croot(43) / 10, 4)) + '</b>']), kiq=True)]
    RV['t5'] = [
        Q('Where do we apply cubes and cube roots in real life?', UL('<b>Volume of a cube</b>: V = side³, for tanks, boxes and containers.', '<b>Side from volume</b>: side = cube root of the volume.', '<b>Packing and stacking</b> small cubes into bigger cubes.', 'Sizing <b>cubical storage</b>, building blocks and crates.'),
          TB(['Problem', 'Working', 'Answer'], ['A cube tank with side 3 m: volume?', '3³', '<b>27 m³ = 27 000 litres</b>'], ['A cube with volume 125 cm³: side?', '∛125', '<b>5 cm</b>'], ['2 cm cubes in a 10 cm cube?', '(10 ÷ 2)³ = 5³', '<b>125 cubes</b>']), kiq=True)]
    RV['t6'] = [
        Q('How do we work out cubes and cube roots using IT devices?', UL('A <b>calculator</b> has a cube key (x³) and a cube root key (∛), or use shift.', 'In a <b>spreadsheet</b> use <b>=A1^3</b> for the cube and <b>=A1^(1/3)</b> for the cube root.', '<b>Check</b> the answer by cubing the root or by estimating.'),
          TB(['To find', 'Calculator', 'Spreadsheet'], ['4.27³', '4.27, x³, =', '=4.27^3'], ['cube root of 216', '∛, 216, =', '=216^(1/3)']))]
    EX = {'t1': [('Work out (−4)³. (2 marks)', '−64.'), ('A cube has sides of 7 cm. Find its volume. (2 marks)', '7³ = 343 cm³.')], 't2': [('Given that 2.5³ = 15.63 from the tables, find 25³. (2 marks)', '15.63 × 1000 = 15 630.')],
          't3': [('Find the cube root of 729 by the factor method. (3 marks)', '729 = 3×3×3×3×3×3, so the cube root is 3 × 3 = 9.'), ('Evaluate the cube root of 8/27. (2 marks)', '2/3.')], 't4': [('The cube root of 5.6 is 1.776 from the tables. Find the cube root of 5600. (2 marks)', '1.776 × 10 = 17.76.')],
          't5': [('A cubical tank has a volume of 64 m³. Find the length of its side. (2 marks)', 'cube root of 64 = 4 m.')], 't6': [('State the spreadsheet formula for the cube root of the number in B2. (1 mark)', '=B2^(1/3).')]}
    return RV, EX

def quiz():
    T = {'t%d' % (i + 1): o[1] for i, o in enumerate(OUT)}; Q_ = {}
    Q_['t1'] = [mcq(T['t1'], 'What is 4³?', '64', ['12', '16', '81']), mcq(T['t1'], 'What is (−2)³?', '−8', ['8', '−6', '6']), mcq(T['t1'], 'The volume of a cube with side 5 cm is:', '125 cm³', ['25 cm³', '15 cm³', '625 cm³']),
                tf(T['t1'], 'The cube of a negative number is negative.', True), tf(T['t1'], '3³ = 9.', False, wrong='3³ = 3 × 3 × 3 = 27.'), mcq(T['t1'], 'What is 0.2³?', '0.008', ['0.06', '0.8', '0.08'])]
    Q_['t2'] = [mcq(T['t2'], 'From the table 4.27³ = 77.85. What is 42.7³?', '77 850', ['7785', '778.5', '778 500']), mcq(T['t2'], 'From the table 4.27³ = 77.85. What is 0.427³?', '0.07785', ['0.7785', '0.007785', '7.785']), mcq(T['t2'], 'If you multiply a number by 10, its cube is multiplied by:', '1000', ['10', '30', '100']),
                tf(T['t2'], 'To use the cube table for 42.7 we first write it as 4.27 × 10.', True), mcq(T['t2'], 'The first two digits of the number are found:', 'Down the left side of the table', ['Across the top', 'At the bottom', 'In the corner'])]
    Q_['t3'] = [mcq(T['t3'], 'What is the cube root of 125?', '5', ['25', '15', '12.5']), mcq(T['t3'], 'What is the cube root of 216?', '6', ['12', '36', '8']), mcq(T['t3'], 'What is the cube root of −27?', '−3', ['3', '9', 'It does not exist']),
                tf(T['t3'], '1728 = 2 × 2 × 2 × 2 × 2 × 2 × 3 × 3 × 3, so its cube root is 12.', True), mcq(T['t3'], 'In the factor method we group the prime factors in:', 'Threes', ['Twos', 'Fours', 'Fives']), fill(T['t3'], 'The {1} root of 8 is 2 because 2³ = {2}.', ['cube', '8'])]
    Q_['t4'] = [mcq(T['t4'], 'The cube root of 43 is 3.503. The cube root of 43 000 is:', '35.03', ['350.3', '3.503', '0.3503']), mcq(T['t4'], 'The cube root of 1000 is:', '10', ['100', '30', '333']), mcq(T['t4'], 'The cube root of 43 is 3.503. The cube root of 0.043 is:', '0.3503', ['0.03503', '3.503', '35.03']),
                tf(T['t4'], 'A number bigger than 1000 can be written as a number from 1 to 1000 times 1000.', True), mcq(T['t4'], 'We read cube roots of numbers from:', 'The cube root table', ['A multiplication chart', 'A clock', 'A map'])]
    Q_['t5'] = [mcq(T['t5'], 'A cubical tank has sides of 2 m. Its volume is:', '8 m³', ['6 m³', '4 m³', '2 m³']), mcq(T['t5'], 'A cube has a volume of 64 cm³. Each side is:', '4 cm', ['8 cm', '16 cm', '32 cm']), mcq(T['t5'], 'How many 2 cm cubes make a cube with 6 cm sides?', '27', ['9', '3', '18']),
                tf(T['t5'], 'One cubic metre holds 1000 litres.', True), tf(T['t5'], 'The side of a cube is found by squaring its volume.', False, wrong='The side is the cube root of the volume.')]
    Q_['t6'] = [mcq(T['t6'], 'Which spreadsheet formula cubes the number in A1?', '=A1^3', ['=A1*3', '=A1+3', '=3^A1']), mcq(T['t6'], 'Which spreadsheet formula gives the cube root of A1?', '=A1^(1/3)', ['=A1^3', '=A1/3', '=A1*(1/3)']), mcq(T['t6'], 'On a calculator the cube key is marked:', 'x³', ['x÷', '+/−', 'MC']),
                tf(T['t6'], 'You should check a calculator answer by cubing the root.', True), tf(T['t6'], 'A calculator cannot find cube roots.', False, wrong='Most scientific calculators have a cube root key, or use shift.')]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    return assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EX, QZ, [('The result of multiplying a number by itself three times', 'cube'), ('The number that gives the first number when multiplied by itself three times', 'cube root'), ('A number whose cube root is a whole number', 'perfect cube'), ('The small raised number in 4³', 'index')])
