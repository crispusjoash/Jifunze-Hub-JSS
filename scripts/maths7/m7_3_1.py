"""Grade 7 Mathematics 3.1 Pythagorean Relationship (KICD design: 4 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-1', 'Pythagorean Relationship'
KIQ = ['How are the sides of a right-angled triangle related?', 'Where do we use the Pythagorean relationship in real life?']
OUT = [('a', 'Identify the sides of a right-angled triangle'), ('b', 'Establish the Pythagorean relationship'), ('c', 'Apply the Pythagorean relationship to real life situations')]
GLOSS = [('Right-angled triangle', 'A triangle with one angle of 90°.'), ('Hypotenuse', 'The longest side of a right-angled triangle, opposite the right angle.'), ('Pythagorean relationship', 'In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides.'), ('Pythagorean triple', 'Three whole numbers that fit the relationship, such as 3, 4, 5.')]
T = [
 dict(name='Sides of a Right-Angled Triangle',
  beats=[('A right-angled triangle has one angle of 90°. The side opposite the right angle is the longest and is called the hypotenuse. The two sides that make the right angle are called the base and the height. A ladder leaning on a wall makes such a triangle: wall = height, ground = base, ladder = hypotenuse.', 'Naming the sides', ['one angle of 90°', 'hypotenuse: longest side', 'base and height: the others', 'ladder on a wall']),
         ('Always find the right angle first. The hypotenuse is the side facing it. In a triangle with sides 5 cm, 12 cm and 13 cm, the longest side, 13 cm, is the hypotenuse. Every right-angled triangle has exactly one hypotenuse, whatever way it is turned.', 'Finding the hypotenuse', ['find the right angle', 'hypotenuse faces it', '5, 12, 13: hypotenuse 13', 'turning does not change it'])],
  prac=[('Which is the hypotenuse in a triangle with sides 6, 8 and 10? Type the length.', '10', 'The longest side.', ['10']), ('How many right angles does a right-angled triangle have?', '1', 'Exactly one.', ['1']), ('A ladder 5 m long leans on a wall. Which part of the triangle is the ladder? Type hypotenuse, base or height.', 'hypotenuse', 'It faces the right angle at the ground and wall.', ['hypotenuse']), ('The hypotenuse of a triangle is 13 cm and one side is 5 cm. Is the hypotenuse the shortest side? Type yes or no.', 'no', 'It is the longest.', ['no'])],
  rev=('ul', 'What are the sides of a right-angled triangle?', ['The <b>hypotenuse</b> is the longest side, opposite the right angle.', 'The other two sides are the <b>base</b> and the <b>height</b>.', 'A ladder leaning on a wall is a good picture.'], False),
  ex=('Name the hypotenuse in a right-angled triangle with sides 9 cm, 12 cm and 15 cm. (1 mark)', '15 cm.'),
  quiz=[('m', 'The hypotenuse is:', 'the side opposite the right angle', ['the shortest side', 'the base', 'any side']), ('m', 'In 7, 24, 25 the hypotenuse is:', '25', ['7', '24', '31']), ('t', 'A right-angled triangle has one angle of 90°.', True)]),
 dict(name='The Pythagorean Relationship',
  beats=[('Draw squares on each side of a right-angled triangle with sides 3, 4 and 5. The areas are 9, 16 and 25. Notice that 9 + 16 = 25. The square on the hypotenuse equals the sum of the squares on the other two sides. This is the Pythagorean relationship.', 'The 3, 4, 5 triangle', ['squares on the sides: 9, 16, 25', '9 + 16 = 25', '3² + 4² = 5²', 'c² = a² + b²']),
         ('If a and b are the shorter sides and c is the hypotenuse, then c² = a² + b². It works for 5, 12, 13: 25 + 144 = 169. These sets of whole numbers are called Pythagorean triples. Others are 6, 8, 10 and 8, 15, 17. It works only for right-angled triangles.', 'The rule', ['c² = a² + b²', '5² + 12² = 13²', '6, 8, 10; 8, 15, 17', 'right-angled only'])],
  prac=[('Does 6, 8, 10 satisfy 6² + 8² = 10²? Type yes or no.', 'yes', '36 + 64 = 100.', ['36 + 64 = 100', 'yes']), ('Find 5² + 12².', '169', '25 + 144.', ['169']), ('Is a triangle with sides 4, 5, 6 right-angled? Type yes or no.', 'no', '16 + 25 = 41, not 36.', ['no']), ('Is 8, 15, 17 a Pythagorean triple? Type yes or no.', 'yes', '64 + 225 = 289.', ['yes'])],
  rev=('ul', 'What is the Pythagorean relationship?', ['In a right-angled triangle: <b>c² = a² + b²</b>, where c is the hypotenuse.', 'Example: 3² + 4² = 9 + 16 = 25 = 5².', 'Sets of whole numbers like 3, 4, 5 are called <b>Pythagorean triples</b>.'], False),
  ex=('A triangle has sides 7 cm, 24 cm and 25 cm. Is it right-angled? (3 marks)', '7² + 24² = 49 + 576 = 625 = 25², so yes.'),
  quiz=[('m', 'Which set is a Pythagorean triple?', '5, 12, 13', ['4, 5, 6', '2, 3, 4', '5, 6, 7']), ('m', '3² + 4² =', '25', ['49', '7', '12']), ('t', 'c² = a² + b² works for any triangle.', False)]),
 dict(name='Using the Pythagorean Relationship',
  beats=[('To find the hypotenuse add the squares of the two shorter sides and take the square root. A right-angled triangle has sides 6 cm and 8 cm. c² = 36 + 64 = 100, so c = 10 cm. To find a shorter side, subtract: if c = 13 and a = 5, then b² = 169 − 25 = 144, so b = 12.', 'Finding a side', ['c² = 36 + 64 = 100', 'c = 10 cm', 'b² = 169 − 25 = 144', 'b = 12']),
         ('A ladder 13 m long leans against a wall with its foot 5 m from the wall. How high does it reach? The height h satisfies h² = 13² − 5² = 169 − 25 = 144, so h = 12 m. A footballer walks 30 m north and 40 m east. The distance from the start is √(900 + 1600) = 50 m.', 'In real life', ['ladder 13 m, foot 5 m', 'h² = 169 − 25 = 144', 'h = 12 m', '30 N, 40 E: 50 m away'])],
  prac=[('Find the hypotenuse of a right-angled triangle with shorter sides 9 and 12.', '15', '81 + 144 = 225.', ['15']), ('A right-angled triangle has hypotenuse 17 and one side 8. Find the other side.', '15', '289 − 64 = 225.', ['15']), ('A ladder 10 m long has its foot 6 m from a wall. How high up the wall does it reach (m)?', '8', '100 − 36 = 64.', ['8']), ('Mary walks 24 m east then 7 m north. How far is she from the start (m)?', '25', '576 + 49 = 625.', ['25'])],
  rev=('ul', 'How do we use the Pythagorean relationship?', ['<b>Hypotenuse</b>: add the squares of the shorter sides, then square root.', '<b>Shorter side</b>: subtract the square of the known side from the square of the hypotenuse, then square root.', 'Uses: ladders, ramps, distances and building corners.'], True),
  ex=('A rectangular field is 48 m long and 14 m wide. Find the length of its diagonal. (3 marks)', '48² + 14² = 2304 + 196 = 2500; diagonal = 50 m.'),
  worked=[('Find the hypotenuse of a right-angled triangle with sides 8 cm and 15 cm.', [('c² = 8² + 15²', 'Use c² = a² + b².'), ('c² = 64 + 225 = 289', 'Add the squares.'), ('c = √289 = 17', 'Square root.')], '17 cm'),
          ('A right-angled triangle has hypotenuse 25 cm and one side 7 cm. Find the other side.', [('b² = 25² − 7²', 'Subtract for a shorter side.'), ('b² = 625 − 49 = 576', 'Work out.'), ('b = √576 = 24', 'Square root.')], '24 cm'),
          ('A 5 m ladder reaches 4 m up a wall. How far is its foot from the wall?', [('d² = 5² − 4²', 'Ladder is the hypotenuse.'), ('d² = 25 − 16 = 9', 'Work out.'), ('d = 3', 'Square root.')], '3 m')],
  quiz=[('m', 'The hypotenuse when the sides are 6 and 8 is:', '10', ['14', '48', '2']), ('m', 'If c = 5 and a = 3, then b =', '4', ['2', '8', '16']), ('t', 'To find a shorter side we subtract the squares.', True)])
]
GAME = [('The longest side of a right-angled triangle', 'hypotenuse'), ('A triangle with a 90 degree angle', 'right-angled triangle'), ('Three whole numbers like 3, 4, 5', 'pythagorean triple'), ('The angle of 90 degrees', 'right angle')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
