"""Grade 7 Mathematics 3.3 Area (KICD design: 8 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-3', 'Area'
KIQ = ['Why do we work out area?', 'Where do we use area in real life?']
OUT = [('a', 'Use square metres, acres and hectares as units of area'), ('b', 'Work out the area of rectangles, parallelograms, rhombuses and trapeziums'), ('c', 'Work out the area of circles'), ('d', 'Work out the area of borders and combined shapes')]
GLOSS = [('Area', 'The amount of surface a shape covers.'), ('Square metre', 'The area of a square 1 metre by 1 metre, written m².'), ('Hectare', 'A unit of land area equal to 10 000 square metres.'), ('Acre', 'A unit of land area; 1 hectare is about 2.47 acres.'), ('Parallelogram', 'A four-sided shape with two pairs of parallel sides.'), ('Trapezium', 'A four-sided shape with one pair of parallel sides.'), ('Rhombus', 'A parallelogram with four equal sides.')]
T = [
 dict(name='Units of Area',
  beats=[('Area is measured in square units. 1 m² is the area of a square of side 1 m. Since 1 m = 100 cm, 1 m² = 100 × 100 = 10 000 cm². Large land is measured in hectares: 1 hectare (ha) = 10 000 m², which is a square of side 100 m.', 'Square units', ['1 m² = 10 000 cm²', '1 ha = 10 000 m²', '1 ha: square 100 m by 100 m', '1 km² = 100 ha']),
         ('Land in Kenya is also sold in acres. 1 acre is about 4 047 m², so 1 hectare is about 2.5 acres. To convert: 3 ha = 3 × 10 000 = 30 000 m². A 50 000 m² plot is 50 000 ÷ 10 000 = 5 ha.', 'Hectares and acres', ['3 ha = 30 000 m²', '50 000 m² = 5 ha', '1 acre ≈ 4 047 m²', '1 ha ≈ 2.5 acres'])],
  prac=[('Change 2 m² to cm².', '20000', '× 10 000.', ['20000']), ('Change 4 ha to m².', '40000', '× 10 000.', ['40000']), ('Change 75 000 m² to hectares. Type the number.', '7.5', '÷ 10 000.', ['7.5']), ('Change 3.5 m² to cm².', '35000', '× 10 000.', ['35000'])],
  rev=('tb', 'What are the units of area?', ['Unit', 'Meaning'], [['1 m²', '10 000 cm²'], ['1 hectare', '10 000 m²'], ['1 km²', '100 hectares'], ['1 acre', 'about 4 047 m²']], False),
  ex=('Express 2.5 ha in m² and a plot of 30 000 m² in hectares. (2 marks)', '25 000 m²; 3 ha.'),
  quiz=[('m', '1 hectare =', '10 000 m²', ['100 m²', '1 000 m²', '100 000 m²']), ('m', '3 m² in cm² is:', '30 000', ['300', '3 000', '300 000']), ('t', 'Area is measured in square units.', True)]),
 dict(name='Area of Quadrilaterals',
  beats=[('A rectangle: area = length × width. For 12 m by 7 m the area is 84 m². A square: area = side × side. A parallelogram: area = base × perpendicular height. With base 10 cm and height 6 cm, the area is 60 cm². The height is measured at right angles to the base, not along the slanted side.', 'Rectangle and parallelogram', ['rectangle: l × w', '12 × 7 = 84 m²', 'parallelogram: b × h', '10 × 6 = 60 cm²']),
         ('A rhombus is a parallelogram with equal sides, so its area is also base × height. A trapezium has two parallel sides a and b and a height h: area = ½ (a + b) × h. For parallel sides 8 cm and 12 cm with height 5 cm: ½ × 20 × 5 = 50 cm².', 'Rhombus and trapezium', ['rhombus: b × h', 'trapezium: ½(a + b) × h', 'a = 8, b = 12, h = 5', '½ × 20 × 5 = 50 cm²'])],
  prac=[('Find the area of a rectangle 15 m by 9 m (m²).', '135', '15 × 9.', ['135']), ('Find the area of a parallelogram with base 14 cm and height 8 cm (cm²).', '112', '14 × 8.', ['112']), ('Find the area of a trapezium with parallel sides 6 and 10 cm and height 4 cm (cm²).', '32', '½ × 16 × 4.', ['32']), ('A rhombus has base 9 cm and height 7 cm. Find its area (cm²).', '63', '9 × 7.', ['63'])],
  rev=('tb', 'What are the area formulas?', ['Shape', 'Area'], [['Rectangle', 'length × width'], ['Square', 'side × side'], ['Parallelogram', 'base × height'], ['Rhombus', 'base × height'], ['Trapezium', '½ (a + b) × h']], False),
  ex=('A trapezium-shaped plot has parallel sides 30 m and 20 m, and the distance between them is 16 m. Find its area. (3 marks)', '½ × 50 × 16 = 400 m².'),
  worked=[('Find the area of a parallelogram with base 12 cm and height 5 cm.', [('Area = base × height', 'Formula.'), ('12 × 5', 'Substitute.'), ('= 60', 'Work out.')], '60 cm²'),
          ('Find the area of a trapezium with parallel sides 7 cm and 13 cm, and height 6 cm.', [('Area = ½ (a + b) × h', 'Formula.'), ('½ × (7 + 13) × 6', 'Substitute.'), ('½ × 20 × 6 = 60', 'Work out.')], '60 cm²'),
          ('A rectangular room 6 m by 4.5 m is to be carpeted at Sh 800 per m². Find the cost.', [('Area = 6 × 4.5', 'Find the area.'), ('= 27 m²', 'Work out.'), ('Cost = 27 × 800', 'Cost per m².'), ('= 21 600', 'Work out.')], 'Sh 21 600')],
  quiz=[('m', 'Area of a parallelogram:', 'base × height', ['base + height', '½ base × height', '2(b + h)']), ('m', 'Area of a rectangle 8 cm by 5 cm is:', '40 cm²', ['26 cm²', '13 cm²', '40 cm']), ('t', 'A trapezium has one pair of parallel sides.', True)]),
 dict(name='Area of a Circle',
  beats=[('Cut a circle into sectors and arrange them in a row to make a shape like a rectangle. Its length is half the circumference, πr, and its width is the radius r. So the area is πr × r. The area of a circle is A = πr².', 'Area of a circle', ['cut into sectors', 'length πr, width r', 'A = πr × r', 'A = πr²']),
         ('Find the area of a circle of radius 7 cm using π = 22/7: A = 22/7 × 7 × 7 = 154 cm². If we are given the diameter, halve it first: d = 20 cm gives r = 10 and A = 3.14 × 10 × 10 = 314 cm². Area is in square units.', 'Using the formula', ['r = 7: A = 154 cm²', 'd = 20: r = 10', 'A = 3.14 × 100 = 314', 'cm² for area'])],
  prac=[('Find the area of a circle of radius 14 cm (π = 22/7), in cm².', '616', '22/7 × 14 × 14.', ['616']), ('Find the area of a circle of diameter 10 cm (π = 3.14), in cm².', '78.5', 'r = 5.', ['78.5']), ('Find the area of a circle of radius 21 cm (π = 22/7), in cm².', '1386', '22/7 × 441.', ['1386']), ('Find the area of a circle of radius 2 m (π = 3.14), in m².', '12.56', '3.14 × 4.', ['12.56'])],
  rev=('ul', 'How do we find the area of a circle?', ['<b>A = πr²</b>.', 'If given the <b>diameter</b>, halve it to get the radius first.', 'Use <b>π = 22/7</b> or <b>3.14</b>.'], False),
  ex=('A circular flower bed has diameter 14 m. Find its area (π = 22/7). (3 marks)', 'r = 7 m; A = 22/7 × 49 = 154 m².'),
  quiz=[('m', 'Area of a circle of radius 3 cm (π = 3.14):', '28.26 cm²', ['18.84 cm²', '9.42 cm²', '56.52 cm²']), ('m', 'Which formula gives the area of a circle?', 'πr²', ['2πr', 'πd', '2r²']), ('t', 'The area of a circle uses the radius, not the diameter.', True)]),
 dict(name='Borders and Combined Shapes',
  beats=[('A border is the area between an outer shape and an inner shape. Border area = outer area − inner area. A picture 30 cm by 20 cm has a frame 3 cm wide round it. The inner part is 24 cm by 14 cm. Outer area 600, inner area 336, so the border is 600 − 336 = 264 cm².', 'Borders', ['border = outer − inner', 'outer 30 × 20 = 600', 'inner 24 × 14 = 336', 'border = 264 cm²']),
         ('A combined shape is split into simple shapes: rectangles, triangles, semicircles. A shape made of a 10 cm by 6 cm rectangle and a triangle on top with base 10 cm and height 4 cm has area 60 + ½ × 10 × 4 = 60 + 20 = 80 cm².', 'Combined shapes', ['split into simple shapes', 'rectangle 10 × 6 = 60', 'triangle ½ × 10 × 4 = 20', 'total = 80 cm²'])],
  prac=[('A path 2 m wide is round a 20 m by 15 m lawn. The outer part is 24 m by 19 m. Find the area of the path (m²).', '156', '456 − 300.', ['156']), ('A rectangle 8 cm by 5 cm has a 3 cm by 2 cm rectangle cut from it. Find the remaining area (cm²).', '34', '40 − 6.', ['34']), ('A shape is a rectangle 12 cm by 5 cm with a triangle of base 12 cm and height 3 cm on top. Find the area (cm²).', '78', '60 + 18.', ['78']), ('A square of side 10 cm has a circle of radius 3 cm cut out. Use π = 3.14. Find the remaining area (cm²).', '71.74', '100 − 28.26.', ['71.74'])],
  rev=('ul', 'How do we find the area of borders and combined shapes?', ['<b>Border</b> = outer area − inner area.', 'Split a combined shape into <b>simple shapes</b>, find each area and add.', 'For a hole, <b>subtract</b>.'], True),
  ex=('A rectangular hall 20 m by 12 m has a 2 m wide veranda round it, outside. Find the area of the veranda. (4 marks)', 'Outer 24 m by 16 m = 384; inner 240; veranda 144 m².'),
  quiz=[('m', 'Area of a border is:', 'outer area − inner area', ['outer + inner', 'outer × inner', 'inner − outer']), ('m', 'A shape made of two rectangles of area 24 cm² and 16 cm² has area:', '40 cm²', ['8 cm²', '384 cm²', '20 cm²']), ('t', 'We can split a combined shape into simple shapes.', True)])
]
GAME = [('The amount of surface a shape covers', 'area'), ('A unit equal to 10 000 square metres', 'hectare'), ('A shape with one pair of parallel sides', 'trapezium'), ('A parallelogram with four equal sides', 'rhombus')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
