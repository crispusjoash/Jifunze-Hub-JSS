"""Grade 8 Mathematics 1.2 Fractions (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m8

ID, TITLE = '1-2', 'Fractions'
KIQ = ['How do we use fractions in real life situations?']
OUT = [('a', 'Work out the reciprocal of fractions'), ('b', 'Divide fractions using reciprocals'), ('c', 'Use the correct order of operations (BODMAS) with fractions'), ('d', 'Carry out combined operations on fractions in real life situations')]
GLOSS = [('Fraction', 'A part of a whole, written as numerator over denominator.'), ('Reciprocal', 'The fraction turned upside down; a number times its reciprocal is 1.'), ('Numerator', 'The top number of a fraction.'), ('Denominator', 'The bottom number of a fraction.'), ('Mixed number', 'A whole number and a fraction together, such as 2 and 1/2.'),
         ('BODMAS', 'The order of operations: Brackets, Of, Division, Multiplication, Addition, Subtraction.'), ('Improper fraction', 'A fraction whose numerator is greater than or equal to its denominator.')]
T = [
 dict(name='Reciprocal of Fractions',
  beats=[('The reciprocal of a fraction is found by turning it upside down. The reciprocal of ' + F(2, 3) + ' is ' + F(3, 2) + '. When a number is multiplied by its reciprocal, the answer is always 1. For example ' + F(2, 3) + ' times ' + F(3, 2) + ' equals 1.', 'Reciprocals', ['reciprocal of ' + F(2, 3) + ' is ' + F(3, 2), 'reciprocal of ' + F(1, 5) + ' is 5', F(2, 3) + ' × ' + F(3, 2) + ' = 1']),
         ('A whole number is a fraction with denominator 1, so the reciprocal of 4 is ' + F(1, 4) + '. For a mixed number, first change it to an improper fraction. 2 and a half is ' + F(5, 2) + ', so its reciprocal is ' + F(2, 5) + '. Zero has no reciprocal.', 'Whole and mixed numbers', ['4 = ' + F(4, 1) + ', reciprocal ' + F(1, 4), '2' + F(1, 2) + ' = ' + F(5, 2), 'reciprocal = ' + F(2, 5), '0 has no reciprocal'])],
  prac=[('Find the reciprocal of 3/4 (write as a fraction).', '4/3', 'Turn it upside down.', ['4/3']), ('Find the reciprocal of 5.', '1/5', '5 = 5/1.', ['1/5']), ('Find the reciprocal of 1 1/2 (write as a fraction).', '2/3', '1 1/2 = 3/2.', ['3/2 turned over = 2/3']), ('What is 2/7 × 7/2?', '1', 'A number times its reciprocal.', ['1'])],
  rev=('ul', 'How do we work out the reciprocal of a fraction?', ['<b>Turn the fraction upside down</b>: the reciprocal of 2/3 is 3/2.', 'A number × its reciprocal = <b>1</b>.', 'Write a whole number over 1; change a <b>mixed number</b> to an improper fraction first.', '<b>Zero</b> has no reciprocal.'], False),
  ex=('Find the reciprocal of 2 1/3. (2 marks)', '2 1/3 = 7/3, so the reciprocal is 3/7.'),
  quiz=[('m', 'The reciprocal of 3/5 is:', '5/3', ['3/5', '5/5', '3/3']), ('m', 'The reciprocal of 8 is:', '1/8', ['8', '0', '1/80']), ('t', 'Zero has a reciprocal.', False)]),
 dict(name='Dividing Fractions',
  beats=[('To divide by a fraction, multiply by its reciprocal. Dividing by ' + F(1, 2) + ' is the same as multiplying by 2. So 3 divided by ' + F(1, 2) + ' is 3 times 2, which is 6. There are six halves in 3.', 'Divide = multiply by reciprocal', ['3 ÷ ' + F(1, 2), '= 3 × 2', '= 6']),
         ('Example. ' + F(2, 3) + ' ÷ ' + F(4, 5) + '. Keep the first fraction, change divide to multiply and turn the second fraction upside down. That gives ' + F(2, 3) + ' × ' + F(5, 4) + ' = ' + F(10, 12) + ', which simplifies to ' + F(5, 6) + '.', 'Fraction divided by fraction', [F(2, 3) + ' ÷ ' + F(4, 5), '= ' + F(2, 3) + ' × ' + F(5, 4), '= ' + F(10, 12), '= ' + F(5, 6)])],
  prac=[('Work out 4 ÷ 1/2.', '8', '4 × 2.', ['8']), ('Work out 1/2 ÷ 1/4.', '2', '1/2 × 4/1.', ['4/2 = 2']), ('Work out 2/3 ÷ 4/5 (fraction in simplest form).', '5/6', '2/3 × 5/4.', ['10/12 = 5/6']), ('Work out 3/4 ÷ 3.', '1/4', '3/4 × 1/3.', ['3/12 = 1/4'])],
  rev=('ul', 'How do we divide fractions?', ['<b>Keep</b> the first fraction.', 'Change ÷ to <b>×</b>.', 'Use the <b>reciprocal</b> of the second fraction.', 'Multiply and <b>simplify</b>: 2/3 ÷ 4/5 = 2/3 × 5/4 = 5/6.'], False),
  ex=('Work out 3/8 ÷ 9/16. (2 marks)', '3/8 × 16/9 = 48/72 = 2/3.'),
  quiz=[('m', '6 ÷ 1/3 =', '18', ['2', '9', '1/18']), ('m', '1/2 ÷ 1/4 =', '2', ['1/8', '1/2', '4']), ('t', 'Dividing by a fraction means multiplying by its reciprocal.', True)]),
 dict(name='Order of Operations with Fractions',
  beats=[('The order of operations is BODMAS: Brackets first, then Of, then Division and Multiplication, then Addition and Subtraction. With fractions we follow the same order. Division and multiplication come before addition and subtraction.', 'BODMAS', ['B: brackets', 'O: of', 'D and M: divide, multiply', 'A and S: add, subtract']),
         ('Example. ' + F(1, 2) + ' + ' + F(1, 3) + ' × ' + F(3, 4) + '. Multiply first: ' + F(1, 3) + ' × ' + F(3, 4) + ' = ' + F(1, 4) + '. Then add: ' + F(1, 2) + ' + ' + F(1, 4) + ' = ' + F(3, 4) + '. With brackets, ' + F(1, 2) + ' + ' + F(1, 3) + ' is done first.', 'Multiply before adding', [F(1, 2) + ' + ' + F(1, 3) + ' × ' + F(3, 4), '= ' + F(1, 2) + ' + ' + F(1, 4), '= ' + F(3, 4)])],
  prac=[('Work out 1/2 + 1/3 × 3/4 (fraction).', '3/4', 'Multiply first.', ['1/3 × 3/4 = 1/4; 1/2 + 1/4 = 3/4']), ('Work out 3/4 − 1/2 ÷ 2 (fraction).', '1/2', 'Divide first.', ['1/2 ÷ 2 = 1/4; 3/4 − 1/4 = 1/2']), ('Work out (1/2 + 1/3) × 6 (whole number).', '5', 'Brackets first.', ['5/6 × 6 = 5']), ('Work out 2/3 of 9 (whole number).', '6', 'Of means multiply.', ['6'])],
  rev=('tb', 'What is the correct order of operations (BODMAS) in fractions?', ['Letter', 'Meaning'], [['B', 'Brackets first'], ['O', 'Of (means multiply)'], ['D, M', 'Divide and multiply, left to right'], ['A, S', 'Add and subtract, left to right']], False),
  ex=('Work out 1/2 + 1/3 × 3/4. (2 marks)', '3/4.'),
  quiz=[('m', 'In 1/2 + 1/4 × 2, which is done first?', '1/4 × 2', ['1/2 + 1/4', 'neither', 'the whole']), ('m', '(1/2 + 1/2) × 3/4 =', '3/4', ['3/2', '1', '1/4']), ('t', 'Brackets are worked out first.', True)]),
 dict(name='Combined Operations on Fractions in Real Life',
  beats=[('Fractions appear in shopping, farming and sharing. A farmer harvests 2 and a half bags of maize and sells ' + F(2, 5) + ' of it. To find the amount sold, multiply: ' + F(5, 2) + ' × ' + F(2, 5) + ' = 1 bag. The rest is 2 and a half minus 1, which is 1 and a half bags.', 'Harvest', [F(5, 2) + ' × ' + F(2, 5) + ' = 1 bag sold', '2' + F(1, 2) + ' − 1 = 1' + F(1, 2), 'left: 1' + F(1, 2) + ' bags']),
         ('Another example. A tank is ' + F(3, 4) + ' full. Water is used to empty ' + F(1, 3) + ' of the full tank: ' + F(3, 4) + ' × ' + F(1, 3) + ' = ' + F(1, 4) + '. What remains is ' + F(3, 4) + ' − ' + F(1, 4) + ' = ' + F(1, 2) + ' of the tank. Read the question, write the operation, then follow BODMAS.', 'A water tank', [F(3, 4) + ' × ' + F(1, 3) + ' = ' + F(1, 4), F(3, 4) + ' − ' + F(1, 4) + ' = ' + F(1, 2), 'remaining ' + F(1, 2) + ' of tank'])],
  prac=[('A farmer has 3/4 of a sack and sells 2/3 of it. What fraction of a sack was sold?', '1/2', '3/4 × 2/3.', ['6/12 = 1/2']), ('Mary had 1/2 of a cake. She ate 1/4 of the whole cake. What fraction is left?', '1/4', '1/2 − 1/4.', ['1/4']), ('How many 1/4-litre cups can be filled from 3 litres?', '12', '3 ÷ 1/4.', ['3 × 4 = 12']), ('Work out 1/2 of 3/4 of 16 (whole number).', '6', '3/4 of 16 = 12; half is 6.', ['6'])],
  rev=('ul', 'How do we use fractions in real life situations?', ['Read the problem and decide the <b>operation</b>: of = multiply, share = divide.', 'Write the <b>number sentence</b> and follow <b>BODMAS</b>.', 'Give the answer in <b>simplest form</b> with the right units.', 'Example: 3 ÷ 1/4 = 12 quarter-litre cups.'], True),
  ex=('A tank is 3/4 full. 1/3 of the water is used. What fraction of the tank is left? (3 marks)', 'Used: 3/4 × 1/3 = 1/4. Left: 3/4 − 1/4 = 1/2 of the tank.'),
  quiz=[('m', 'How many halves are in 5?', '10', ['2', '5', '25']), ('m', '2/5 of 20 is:', '8', ['4', '10', '50']), ('t', 'In fraction problems, "of" means multiply.', True)])
]
T = more_m8.extend(ID, T)
GLOSS = GLOSS + more_m8.GLOSS.get(ID, [])
GAME = [('The fraction turned upside down', 'reciprocal'), ('The top number of a fraction', 'numerator'), ('The bottom number of a fraction', 'denominator'), ('The order of operations', 'bodmas')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
