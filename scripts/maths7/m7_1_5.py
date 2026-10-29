"""Grade 7 Mathematics 1.5 Squares and Square Roots (KICD design: 5 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '1-5', 'Squares and Square Roots'
KIQ = ['How do we work out squares and square roots?', 'Where do we use squares and square roots in real life?']
OUT = [('a', 'Work out squares of whole numbers, fractions and decimals'), ('b', 'Work out square roots of perfect squares by factors and division'), ('c', 'Use squares and square roots in real life')]
GLOSS = [('Square', 'The answer when a number is multiplied by itself.'), ('Square root', 'The number that gives the original number when multiplied by itself.'), ('Perfect square', 'A number whose square root is a whole number, such as 36.'), ('Factor method', 'Finding a square root by writing the number as prime factors and pairing them.'), ('Division method', 'A step by step long division way of finding a square root.')]
T = [
 dict(name='Squares of Numbers',
  beats=[('The square of a number is the number multiplied by itself. 9² = 9 × 9 = 81. For a fraction, square the numerator and the denominator: (2/3)² = 4/9. For a decimal, multiply it by itself: 0.4² = 0.16 and 1.5² = 2.25.', 'Squaring', ['9² = 81', '(2/3)² = 4/9', '0.4² = 0.16', '1.5² = 2.25']),
         ('Squares can be found by long multiplication or from a grid or chart. 23² = 23 × 23: 23 × 20 = 460 and 23 × 3 = 69, so 460 + 69 = 529. A calculator can check the answer using the square key.', 'Long multiplication', ['23 × 23', '23 × 20 = 460', '23 × 3 = 69', '460 + 69 = 529'])],
  prac=[('Find 14².', '196', '14 × 14.', ['196']), ('Find (3/5)². Type the answer as a fraction.', '9/25', '3² over 5².', ['9/25']), ('Find 0.7².', '0.49', '7 × 7 = 49; two places.', ['0.49']), ('Find 2.5².', '6.25', '25 × 25 = 625.', ['6.25'])],
  rev=('ul', 'How do we work out squares?', ['<b>Multiply the number by itself</b>.', 'Fractions: square the <b>numerator and denominator</b>.', 'Decimals: multiply and count the <b>decimal places</b> (twice as many).'], False),
  ex=('Work out 1.2² and (3/4)². (2 marks)', '1.44 and 9/16.'),
  quiz=[('m', '12² =', '144', ['24', '122', '1 212']), ('m', '(1/2)² =', '1/4', ['1/2', '2/4', '1']), ('t', '0.3² = 0.09', True)]),
 dict(name='Square Roots of Perfect Squares',
  beats=[('The square root undoes squaring. √144 = 12 because 12 × 12 = 144. By the factor method, write the number as prime factors, pair them, and take one from each pair. 144 = 2 × 2 × 2 × 2 × 3 × 3, pairs: (2×2)(2×2)(3×3), so √144 = 2 × 2 × 3 = 12.', 'Factor method', ['√144 = ?', '144 = 2⁴ × 3²', 'one from each pair', '2 × 2 × 3 = 12']),
         ('Square roots of fractions and decimals: take the root of the top and bottom, √(16/25) = 4/5. For decimals change to a fraction or use place value: √0.49 = 0.7 because 0.7 × 0.7 = 0.49. The division method works digit by digit for large perfect squares and a calculator gives the answer quickly.', 'Fractions and decimals', ['√(16/25) = 4/5', '√0.49 = 0.7', '√0.0025 = 0.05', 'check by squaring'])],
  prac=[('Find √225 by the factor method.', '15', '225 = 3² × 5².', ['3 × 5 = 15']), ('Find √(49/81). Type the fraction.', '7/9', '√49 = 7, √81 = 9.', ['7/9']), ('Find √0.36.', '0.6', '0.6 × 0.6 = 0.36.', ['0.6']), ('Find √1 600.', '40', '16 × 100.', ['40'])],
  rev=('ul', 'How do we find square roots of perfect squares?', ['<b>Factor method</b>: write as prime factors, pair them, take one from each pair.', 'Fractions: root of the <b>top and bottom</b>.', 'Decimals: <b>0.7 × 0.7 = 0.49</b> so √0.49 = 0.7; check by squaring.'], False),
  ex=('Find √784 using prime factors. (3 marks)', '784 = 2⁴ × 7²; √784 = 2 × 2 × 7 = 28.'),
  worked=[('Find √324 using prime factors.', [('324 = 2 × 2 × 3 × 3 × 3 × 3', 'Divide by primes.'), ('Pair: (2×2)(3×3)(3×3)', 'Make pairs.'), ('Take one from each: 2 × 3 × 3', 'One from every pair.'), ('= 18', 'Multiply.')], '18'),
          ('Find √(121/169).', [('√121 = 11', 'Root of the top.'), ('√169 = 13', 'Root of the bottom.')], '11/13'),
          ('Find √2.25.', [('2.25 = 225/100', 'Write as a fraction.'), ('√225 = 15 and √100 = 10', 'Take roots.'), ('15/10 = 1.5', 'Back to a decimal.')], '1.5')],
  quiz=[('m', '√81 =', '9', ['8', '27', '40.5']), ('m', '√0.04 =', '0.2', ['0.02', '0.4', '2']), ('t', 'The square root of 100 is 10.', True)]),
 dict(name='Squares and Roots in Real Life',
  beats=[('The area of a square is side × side = side². A square plot of side 14 m has area 196 m². If the area of a square plot is 225 m², its side is √225 = 15 m. The perimeter is then 4 × 15 = 60 m.', 'Squares in measuring', ['area = side²', 'side 14 m: 196 m²', 'area 225 m²: side 15 m', 'perimeter = 4 × 15 = 60 m']),
         ('Squares and roots help in building and farming. A farmer has 400 seedlings to plant in a square with equal rows and columns. The number in each row is √400 = 20, so he plants 20 rows of 20. A tiler covering a square floor of 64 tiles needs 8 tiles along each side.', 'Planting and tiling', ['400 seedlings', '√400 = 20 per row', '20 rows of 20', '64 tiles: 8 per side'])],
  prac=[('A square floor has side 9 m. Find its area (m²).', '81', '9².', ['81']), ('The area of a square field is 169 m². Find its side (m).', '13', '√169.', ['13']), ('A square garden has area 256 m². Find the fence needed to go round it (m).', '64', 'Side 16; 4 × 16.', ['64']), ('144 chairs are arranged in a square. How many chairs are in each row?', '12', '√144.', ['12'])],
  rev=('ul', 'Where do we use squares and square roots?', ['<b>Area of a square</b> = side²; <b>side</b> = √area.', 'Arranging things in a <b>square pattern</b> (chairs, plants, tiles).', 'In <b>building and farming</b>, for example fencing a square plot.'], True),
  ex=('A square plot has area 625 m². Find the cost of fencing it at Sh 150 per metre. (4 marks)', 'Side = 25 m; perimeter = 100 m; cost = 100 × 150 = Sh 15 000.'),
  quiz=[('m', 'A square of area 100 cm² has side:', '10 cm', ['50 cm', '25 cm', '1 000 cm']), ('m', 'A square of side 12 cm has area:', '144 cm²', ['48 cm²', '24 cm²', '122 cm²']), ('t', 'We find the side of a square by taking the square root of its area.', True)])
]
GAME = [('A number multiplied by itself', 'square'), ('The opposite of squaring', 'square root'), ('A number with a whole number square root', 'perfect square'), ('A method that pairs prime factors', 'factor method')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
