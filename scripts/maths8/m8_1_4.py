"""Grade 8 Mathematics 1.4 Squares and Square Roots (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m8

ID, TITLE = '1-4', 'Squares and Square Roots'
KIQ = ['What are squares and square roots of numbers?', 'Where do we apply squares and square roots in real life situations?']
OUT = [('a', 'Work out squares of numbers using tables'), ('b', 'Work out square roots of numbers using tables'), ('c', 'Work out squares and square roots using a calculator'), ('d', 'Apply squares and square roots in real life situations')]
GLOSS = [('Square', 'The answer when a number is multiplied by itself, such as 5 × 5 = 25.'), ('Square root', 'The number that is multiplied by itself to give a number; the square root of 25 is 5.'), ('Perfect square', 'A number that is the square of a whole number, such as 1, 4, 9, 16, 25.'), ('Table of squares', 'A table that lists numbers and their squares.'),
         ('Table of square roots', 'A table that lists numbers and their square roots.'), ('Calculator', 'A device used to do calculations quickly.')]
T = [
 dict(name='Squares of Numbers from Tables',
  beats=[('The square of a number is the number multiplied by itself. The square of 6 is 6 times 6, which is 36. We write it as 6 squared or 6 with a small 2. A square table lists numbers and their squares so that we can read them directly.', 'Squares', ['6² = 6 × 6 = 36', '9² = 81', '12² = 144', 'square = number × itself']),
         ('To read a square from a table, find the number in the first column, then read across to the squares column. For a decimal like 3.4, find 3.4 in the row labelled 3.4 and read its square: 11.56. Square of 2.5 is 6.25.', 'Reading the table', ['n     n²', '3.4  11.56', '2.5  6.25', 'find the row, read across'])],
  prac=[('Find 8 squared.', '64', '8 × 8.', ['64']), ('Find 12 squared.', '144', '12 × 12.', ['144']), ('Using tables, the square of 3.4 is 11.56. Find 3.4 × 3.4.', '11.56', 'Same thing.', ['11.56']), ('Find 0.5 squared.', '0.25', '0.5 × 0.5.', ['0.25'])],
  rev=('ul', 'How do we work out squares of numbers from tables?', ['The <b>square</b> of a number is the number <b>multiplied by itself</b>.', 'Find the number in the <b>first column</b> of the table and <b>read across</b> to its square.', 'Examples: 6² = 36, 12² = 144, 2.5² = 6.25.'], False),
  ex=('Find the square of 7.2 using the idea 7.2 × 7.2. (2 marks)', '51.84.'),
  quiz=[('m', 'The square of 9 is:', '81', ['18', '99', '3']), ('m', '10 squared =', '100', ['20', '1000', '10']), ('t', 'The square of a number is the number multiplied by itself.', True)]),
 dict(name='Square Roots of Numbers from Tables',
  beats=[('The square root is the opposite of squaring. The square root of 49 is 7 because 7 times 7 is 49. We write it with the root sign. Perfect squares are numbers like 1, 4, 9, 16, 25, 36 whose square roots are whole numbers.', 'Square roots', ['√49 = 7 (7 × 7 = 49)', '√100 = 10', '√144 = 12', 'perfect squares: 1, 4, 9, 16, 25']),
         ('Square root tables give the square roots of other numbers. The square root of 2 is 1.414 and of 5 is 2.236. To read it, find the number in the first column and read its square root. These values are approximate, so the answer is rounded.', 'Reading the table', ['n     √n', '2   1.414', '5   2.236', 'values are rounded'])],
  prac=[('Find the square root of 81.', '9', '9 × 9 = 81.', ['9']), ('Find the square root of 169.', '13', '13 × 13.', ['13']), ('Using tables, the square root of 5 is 2.236. What is the square root of 5 to 1 decimal place?', '2.2', 'Round off.', ['2.2']), ('Is 50 a perfect square? Type yes or no.', 'no', '7×7 = 49, 8×8 = 64.', ['no'])],
  rev=('ul', 'How do we work out square roots of numbers from tables?', ['The <b>square root</b> undoes squaring: √49 = 7.', 'Find the number in the table and read its <b>square root</b>.', '<b>Perfect squares</b> (1, 4, 9, 16, 25...) have whole number roots; other roots are rounded.'], False),
  ex=('Find the square root of 196. (1 mark)', '14.'),
  quiz=[('m', '√64 =', '8', ['32', '6', '16']), ('m', 'A perfect square is:', '25', ['26', '30', '18']), ('t', 'The square root of 100 is 10.', True)]),
 dict(name='Squares and Roots Using a Calculator',
  beats=[('A calculator gives squares and square roots quickly. To find the square of 23, press 2, 3 and the squared key. The answer is 529. To find the square root of 529, press the root key and then 5, 2, 9. The answer is 23.', 'Using the keys', ['23² : 2 3 x² = 529', '√529 : √ 5 2 9 = 23', 'check by multiplying']),
         ('For numbers that are not perfect squares, the calculator shows a long decimal. The square root of 7 is 2.6457513... so we round it, for example to 2.65 or 2.6 correct to 2 decimal places. Always check: 2.65 times 2.65 is close to 7.', 'Rounding the answer', ['√7 = 2.6457513...', '= 2.65 (2 d.p.)', 'check: 2.65² = 7.02', 'close to 7'])],
  prac=[('Use a calculator to find 23 squared.', '529', 'x² key.', ['529']), ('Use a calculator to find the square root of 1296.', '36', '√ key.', ['36']), ('Find √7 to 2 decimal places.', '2.65', 'Round off.', ['2.65']), ('Find √2 to 2 decimal places.', '1.41', '1.4142...', ['1.41'])],
  rev=('ul', 'How do we work out squares and square roots using a calculator?', ['Use the <b>x²</b> key for squares and the <b>√</b> key for square roots.', 'Round the answer to the <b>required decimal places</b>.', '<b>Check</b> by multiplying the root by itself.'], False),
  ex=('Use a calculator to find √20 correct to 2 decimal places. (1 mark)', '4.47.'),
  quiz=[('m', '√2 to 2 d.p. is:', '1.41', ['1.42', '1.4', '2.00']), ('m', '35 squared =', '1225', ['70', '1235', '1125']), ('t', 'The square root of 7 is a whole number.', False)]),
 dict(name='Applying Squares and Square Roots',
  beats=[('The area of a square is its side multiplied by itself, so area equals side squared. A square with side 7 metres has area 49 square metres. If the area of a square plot is 81 square metres, the side is the square root of 81, which is 9 metres.', 'Area of a square', ['area = side²', 'side 7 m: area 49 m²', 'area 81 m²: side = √81', 'side = 9 m']),
         ('A farmer wants a square field of area 400 square metres. The side is the square root of 400, which is 20 metres. The fence needs 4 sides of 20 metres, which is 80 metres. Squares and roots are used in building, farming and design.', 'A square field', ['area 400 m²', 'side = √400 = 20 m', 'fence = 4 × 20 = 80 m', 'used in building and farming'])],
  prac=[('A square has side 11 cm. Find its area (number of cm squared).', '121', '11 × 11.', ['121']), ('The area of a square is 144 cm². Find its side in cm.', '12', '√144.', ['12']), ('A square field has area 625 m². Find the length of its side in metres.', '25', '√625.', ['25']), ('A square field has side 15 m. Find the length of fence needed to go round it in metres.', '60', '4 × 15.', ['60'])],
  rev=('ul', 'Where do we apply squares and square roots in real life situations?', ['Finding the <b>area of a square</b>: area = side².', 'Finding the <b>side</b> of a square from its area: side = √area.', 'In <b>building, farming and design</b>, for example fencing a square plot.'], True),
  ex=('The area of a square plot is 900 m². Find the length of fence needed to go round it. (3 marks)', 'Side = √900 = 30 m; fence = 4 × 30 = 120 m.'),
  quiz=[('m', 'A square of side 6 cm has area:', '36 cm²', ['12 cm²', '24 cm²', '6 cm²']), ('m', 'A square of area 49 m² has side:', '7 m', ['24.5 m', '49 m', '14 m']), ('t', 'Area of a square = side squared.', True)])
]
T = more_m8.extend(ID, T)
GLOSS = GLOSS + more_m8.GLOSS.get(ID, [])
GAME = [('A number multiplied by itself', 'square'), ('The opposite of squaring', 'square root'), ('A number such as 1, 4, 9, 16', 'perfect square'), ('A list of numbers and their squares', 'table of squares')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
