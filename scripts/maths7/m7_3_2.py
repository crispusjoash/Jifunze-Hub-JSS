"""Grade 7 Mathematics 3.2 Length (KICD design: 6 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-2', 'Length'
KIQ = ['Why do we measure length in different units?', 'Where do we use length in real life?']
OUT = [('a', 'Convert units of length'), ('b', 'Perform operations involving units of length'), ('c', 'Work out the perimeter of plane figures'), ('d', 'Work out the circumference of circles')]
GLOSS = [('Perimeter', 'The total distance around a plane figure.'), ('Circumference', 'The distance around a circle.'), ('Diameter', 'A straight line through the centre of a circle, from one side to the other.'), ('Radius', 'The distance from the centre of a circle to its edge; half the diameter.'), ('Pi', 'The number π ≈ 3.14 or 22/7: circumference divided by diameter.'), ('Hectometre', 'A unit of length equal to 100 metres.')]
T = [
 dict(name='Converting Units of Length',
  beats=[('The units of length from small to large are millimetre, centimetre, decimetre, metre, decametre, hectometre and kilometre. 1 cm = 10 mm, 1 dm = 10 cm, 1 m = 10 dm = 100 cm, 1 dam = 10 m, 1 hm = 100 m, 1 km = 1 000 m.', 'The units', ['1 dm = 10 cm', '1 m = 100 cm', '1 dam = 10 m, 1 hm = 100 m', '1 km = 1 000 m']),
         ('To change to a smaller unit we multiply; to a larger unit we divide. 3.5 m = 3.5 × 100 = 350 cm. 4 200 m = 4 200 ÷ 1 000 = 4.2 km. 5 hm = 5 × 100 = 500 m. 250 cm = 2.5 m.', 'Converting', ['3.5 m = 350 cm', '4 200 m = 4.2 km', '5 hm = 500 m', 'smaller unit: ×, larger unit: ÷'])],
  prac=[('Change 4.5 m to cm.', '450', '× 100.', ['450']), ('Change 3 600 m to km. Type the number.', '3.6', '÷ 1 000.', ['3.6']), ('Change 7 hm to m.', '700', '× 100.', ['700']), ('Change 85 dm to m. Type the number.', '8.5', '÷ 10.', ['8.5'])],
  rev=('tb', 'How do we change units of length?', ['Change', 'Do', 'Example'], [['cm to mm', '× 10', '4 cm = 40 mm'], ['m to cm', '× 100', '3.5 m = 350 cm'], ['km to m', '× 1 000', '2 km = 2 000 m'], ['m to km', '÷ 1 000', '4 200 m = 4.2 km'], ['hm to m', '× 100', '5 hm = 500 m']], False),
  ex=('Express 2.35 km in metres and in centimetres. (2 marks)', '2 350 m; 235 000 cm.'),
  quiz=[('m', '1 km =', '1 000 m', ['100 m', '10 m', '10 000 m']), ('m', '600 cm =', '6 m', ['60 m', '0.6 m', '600 m']), ('t', 'To change metres to centimetres we multiply by 100.', True)]),
 dict(name='Operations with Length',
  beats=[('To add or subtract lengths, write them in the same unit first. 2 m 40 cm + 1 m 85 cm: cm: 40 + 85 = 125 cm = 1 m 25 cm; m: 2 + 1 = 3, and 1 m carried gives 4. The sum is 4 m 25 cm. Subtraction: 5 m − 2 m 30 cm = 4 m 100 cm − 2 m 30 cm = 2 m 70 cm.', 'Adding and subtracting', ['2 m 40 cm + 1 m 85 cm', '40 + 85 = 125 cm', '= 4 m 25 cm', '5 m − 2 m 30 cm = 2 m 70 cm']),
         ('To multiply or divide, work in one unit. 3 pieces of 1.25 m is 3 × 1.25 = 3.75 m. A 6 m ribbon cut into pieces of 40 cm: change 6 m to 600 cm, then 600 ÷ 40 = 15 pieces. Always check that the units are the same before dividing.', 'Multiplying and dividing', ['3 × 1.25 m = 3.75 m', '6 m = 600 cm', '600 ÷ 40 = 15', 'same units first'])],
  prac=[('Work out 3 m 50 cm + 2 m 70 cm in metres.', '6.2', '350 + 270 = 620 cm.', ['6.2']), ('Work out 10 m − 4.35 m.', '5.65', 'Subtract.', ['5.65']), ('A 9 m rope is cut into pieces of 75 cm. How many pieces?', '12', '900 ÷ 75.', ['12']), ('A fence uses 24 posts 2.5 m apart for each gap. 23 gaps. Find the length of the fence in metres.', '57.5', '23 × 2.5.', ['57.5'])],
  rev=('ul', 'How do we do operations with lengths?', ['Write the lengths in the <b>same unit</b> first.', 'Add or subtract, carrying or borrowing between units.', 'To divide a length into pieces, <b>divide in the same unit</b>.'], False),
  ex=('A tailor has 12.5 m of cloth. He uses 3 pieces of 2 m 40 cm each. How much is left? (3 marks)', '3 × 2.4 = 7.2 m; 12.5 − 7.2 = 5.3 m.'),
  quiz=[('m', '1 m 20 cm + 80 cm =', '2 m', ['1 m 100 cm', '3 m', '1 m 90 cm']), ('m', '4 m ÷ 50 cm =', '8', ['80', '0.8', '200']), ('t', 'We can add 3 m and 40 cm directly as 43.', False)]),
 dict(name='Perimeter of Plane Figures',
  beats=[('The perimeter is the total distance around a figure. For a rectangle, perimeter = 2 × (length + width). For a rectangle 12 cm by 5 cm: 2 × (12 + 5) = 34 cm. For a square of side 6 cm, perimeter = 4 × 6 = 24 cm.', 'Rectangle and square', ['rectangle: 2(l + w)', '12 by 5: 34 cm', 'square: 4 × side', 'side 6: 24 cm']),
         ('For a triangle or any polygon, add all the sides. A triangle with sides 7, 9 and 11 cm has perimeter 27 cm. For a combined shape, add only the outside edges. An L-shape with sides 8, 3, 4, 5, 4, 8 has perimeter 8 + 3 + 4 + 5 + 4 + 8 = 32 cm.', 'Other shapes', ['triangle: 7 + 9 + 11 = 27', 'add all outside sides', 'L-shape: 32 cm', 'give the unit'])],
  prac=[('Find the perimeter of a rectangle 15 cm by 8 cm.', '46', '2 × (15 + 8).', ['46']), ('A square has perimeter 36 cm. Find its side.', '9', '36 ÷ 4.', ['9']), ('A triangle has sides 5, 12 and 13 cm. Find its perimeter (cm).', '30', 'Add.', ['30']), ('A rectangular plot is 40 m by 25 m. Fence costs Sh 20 per metre. Find the cost (shillings).', '2600', 'Perimeter 130 m.', ['2600'])],
  rev=('ul', 'How do we find perimeter?', ['<b>Perimeter</b> is the distance round a figure.', 'Rectangle: <b>2(l + w)</b>; square: <b>4 × side</b>.', 'Other figures: <b>add all the outside sides</b>.'], True),
  ex=('A rectangular garden 18 m by 12 m has a gate 2 m wide. Find the length of fence needed. (3 marks)', 'Perimeter 60 m; fence 58 m.'),
  quiz=[('m', 'Perimeter of a rectangle 9 cm by 4 cm is:', '26 cm', ['36 cm', '13 cm', '18 cm']), ('m', 'Perimeter of a square of side 5 m is:', '20 m', ['25 m', '10 m', '5 m']), ('t', 'Perimeter is measured in square units.', False)]),
 dict(name='Circumference of a Circle',
  beats=[('The distance round a circle is its circumference. The diameter d is the line across the circle through the centre and the radius r is half of it. If you divide the circumference of any circle by its diameter you always get about 3.14. This number is called pi, π.', 'Circle and pi', ['diameter d = 2r', 'C ÷ d is always about 3.14', 'π ≈ 3.14 or 22/7', 'C = πd']),
         ('Circumference C = πd or C = 2πr. A wheel of diameter 70 cm, using π = 22/7: C = 22/7 × 70 = 220 cm. A circle of radius 7 cm: C = 2 × 22/7 × 7 = 44 cm. Using 3.14, a circle of diameter 10 cm has C = 31.4 cm.', 'Working out C', ['C = πd = 2πr', 'd = 70: C = 220 cm', 'r = 7: C = 44 cm', 'd = 10: C = 31.4 cm'])],
  prac=[('Find the circumference of a circle of diameter 14 cm (π = 22/7).', '44', '22/7 × 14.', ['44']), ('Find the circumference of a circle of radius 21 cm (π = 22/7).', '132', '2 × 22/7 × 21.', ['132']), ('Find the circumference of a circle of diameter 20 cm (π = 3.14).', '62.8', '3.14 × 20.', ['62.8']), ('The circumference of a circle is 88 cm. Find the diameter (π = 22/7).', '28', '88 ÷ 22/7.', ['28'])],
  rev=('ul', 'How do we find the circumference of a circle?', ['<b>C = πd</b> or <b>C = 2πr</b>.', '<b>π ≈ 22/7 or 3.14</b>.', 'The <b>radius</b> is half the diameter.'], False),
  ex=('A bicycle wheel has a diameter of 56 cm. How far does it travel in 100 turns? Use π = 22/7. (3 marks)', 'C = 176 cm; 100 turns = 17 600 cm = 176 m.'),
  worked=[('Find the circumference of a circle of radius 14 cm. Use π = 22/7.', [('C = 2πr', 'Use the formula.'), ('C = 2 × 22/7 × 14', 'Substitute.'), ('C = 88', 'Work out.')], '88 cm'),
          ('The diameter of a circular table is 1.4 m. Find its circumference. Use π = 22/7.', [('C = πd', 'Use the formula.'), ('C = 22/7 × 1.4', 'Substitute.'), ('C = 4.4', 'Work out.')], '4.4 m'),
          ('A circular track has circumference 440 m. How many times must an athlete run round to cover 2.2 km?', [('2.2 km = 2 200 m', 'Change to metres.'), ('2 200 ÷ 440', 'Divide.'), ('= 5', 'Work out.')], '5 times')],
  quiz=[('m', 'Circumference C of a circle with d = 7 cm (π = 22/7):', '22 cm', ['44 cm', '154 cm', '11 cm']), ('m', 'Radius is:', 'half the diameter', ['twice the diameter', 'the same as diameter', 'a third of diameter']), ('t', 'C = πd.', True)])
]
GAME = [('The distance around a plane figure', 'perimeter'), ('The distance around a circle', 'circumference'), ('Half the diameter', 'radius'), ('About 3.14', 'pi')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
