"""Grade 7 Mathematics 1.3 Fractions (KICD design: 9 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '1-3', 'Fractions'
KIQ = ['Why do we compare, add, subtract, multiply and divide fractions?', 'Where do we use fractions in real life?']
OUT = [('a', 'Compare and order fractions'), ('b', 'Add and subtract fractions'), ('c', 'Multiply fractions by whole numbers, fractions and mixed numbers'), ('d', 'Find reciprocals and divide fractions'), ('e', 'Work with fraction sequences in real life')]
GLOSS = [('Fraction', 'A part of a whole, written as numerator over denominator.'), ('Numerator', 'The top number of a fraction: how many parts are taken.'), ('Denominator', 'The bottom number of a fraction: how many equal parts make the whole.'), ('Mixed number', 'A whole number and a fraction together, such as 2 1/2.'), ('Reciprocal', 'A fraction turned upside down; a number times its reciprocal is 1.'), ('Equivalent fractions', 'Fractions that have the same value, such as 1/2 and 2/4.')]
T = [
 dict(name='Comparing and Ordering Fractions',
  beats=[('To compare fractions with the same denominator, the one with the larger numerator is bigger: 5/8 is bigger than 3/8. With different denominators, first change them to equivalent fractions with a common denominator. To compare 2/3 and 3/4, use 12: 2/3 = 8/12 and 3/4 = 9/12, so 3/4 is bigger.', 'Comparing', ['same denominator: compare tops', '2/3 = 8/12', '3/4 = 9/12', '3/4 > 2/3']),
         ('To arrange fractions in order, write them with the LCM of the denominators. Arrange 1/2, 3/5 and 7/10 in increasing order. The LCM of 2, 5, 10 is 10, so they become 5/10, 6/10, 7/10. The order is 1/2, 3/5, 7/10. Decreasing order is the reverse.', 'Ordering', ['LCM of 2, 5, 10 is 10', '5/10, 6/10, 7/10', 'increasing: 1/2, 3/5, 7/10', 'decreasing: reverse'])],
  prac=[('Which is bigger, 3/5 or 2/3? Type 3/5 or 2/3.', '2/3', '9/15 and 10/15.', ['3/5 = 9/15', '2/3 = 10/15', '2/3']), ('Write 3/4 with denominator 20. Type the numerator.', '15', '3/4 = ?/20; 4 × 5 = 20.', ['3 × 5 = 15']), ('Which is smallest, 1/2, 3/8 or 5/6? Type the fraction.', '3/8', 'Use 24: 12/24, 9/24, 20/24.', ['3/8']), ('Which is largest, 4/7, 5/9 or 1/2? Type the fraction.', '5/9', 'Compare using 126.', ['5/9'])],
  rev=('ul', 'How do we compare and order fractions?', ['Same denominator: the <b>larger numerator</b> is bigger.', 'Different denominators: find a <b>common denominator</b> (the LCM).', 'Then compare numerators. Reverse the list for decreasing order.'], False),
  ex=('Arrange 3/4, 5/6 and 2/3 in decreasing order. (3 marks)', '5/6, 3/4, 2/3 (as 10/12, 9/12, 8/12).'),
  quiz=[('m', 'Which is greater?', '3/4', ['2/3', '1/2', '5/8']), ('m', 'The LCM of the denominators of 1/3 and 1/4 is:', '12', ['7', '1', '24']), ('t', '5/8 is bigger than 3/8.', True)]),
 dict(name='Adding and Subtracting Fractions',
  beats=[('To add or subtract fractions, write them with a common denominator, then add or subtract the numerators and keep the denominator. 1/3 + 1/4 = 4/12 + 3/12 = 7/12. And 3/4 − 1/6 = 9/12 − 2/12 = 7/12.', 'Same denominator first', ['1/3 + 1/4', '= 4/12 + 3/12', '= 7/12', '3/4 − 1/6 = 7/12']),
         ('For mixed numbers, change them to improper fractions or work on the whole parts and fractions separately. 2 1/2 + 1 3/4: wholes 2 + 1 = 3; fractions 1/2 + 3/4 = 5/4 = 1 1/4; total 4 1/4. Always write the answer in its simplest form.', 'Mixed numbers', ['2 1/2 + 1 3/4', 'wholes: 2 + 1 = 3', 'fractions: 1/2 + 3/4 = 1 1/4', 'total = 4 1/4'])],
  prac=[('Work out 2/5 + 1/10. Type the answer as a fraction in simplest form.', '1/2', '4/10 + 1/10 = 5/10.', ['5/10 = 1/2']), ('Work out 5/6 − 1/3. Type the answer in simplest form.', '1/2', '5/6 − 2/6 = 3/6.', ['3/6 = 1/2']), ('Work out 1/2 + 1/3. Type the answer.', '5/6', '3/6 + 2/6.', ['5/6']), ('Work out 3 1/2 − 1 1/4. Type the answer as a mixed number like 2 1/4.', '2 1/4', '3 2/4 − 1 1/4.', ['2 1/4'])],
  rev=('ul', 'How do we add and subtract fractions?', ['Change to a <b>common denominator</b>.', '<b>Add or subtract the numerators</b>; keep the denominator.', 'Give the answer in <b>simplest form</b>; mixed numbers: work wholes and fractions.'], False),
  ex=('Work out 3/4 + 2/3 − 1/2. (3 marks)', '9/12 + 8/12 − 6/12 = 11/12.'),
  worked=[('Work out 2/3 + 3/5.', [('LCM of 3 and 5 is 15', 'Common denominator.'), ('2/3 = 10/15 and 3/5 = 9/15', 'Make equivalent fractions.'), ('10/15 + 9/15 = 19/15', 'Add the numerators.'), ('= 1 4/15', 'Change to a mixed number.')], '1 4/15'),
          ('A tank was 3/4 full. 1/6 of the tank was used. What fraction is left?', [('3/4 − 1/6', 'Subtract the part used.'), ('= 9/12 − 2/12', 'Common denominator 12.'), ('= 7/12', 'Subtract the numerators.')], '7/12'),
          ('Work out 3 1/2 + 2 2/3.', [('Wholes: 3 + 2 = 5', 'Add the wholes.'), ('1/2 + 2/3 = 3/6 + 4/6 = 7/6', 'Add the fractions.'), ('7/6 = 1 1/6', 'Change to mixed.'), ('5 + 1 1/6 = 6 1/6', 'Add together.')], '6 1/6')],
  quiz=[('m', '1/4 + 2/4 =', '3/4', ['3/8', '2/8', '1/2']), ('m', '7/8 − 3/8 =', '1/2', ['4/16', '10/8', '1/4']), ('t', 'To add fractions we add the denominators.', False)]),
 dict(name='Multiplying Fractions',
  beats=[('To multiply a fraction by a whole number, multiply the numerator by the whole number: 3/5 × 4 = 12/5 = 2 2/5. To multiply two fractions, multiply the numerators together and the denominators together: 2/3 × 3/4 = 6/12 = 1/2. Cancel common factors first to make it easier.', 'Whole numbers and fractions', ['3/5 × 4 = 12/5', '= 2 2/5', '2/3 × 3/4 = 6/12', '= 1/2']),
         ('For mixed numbers, change to improper fractions first. 1 1/2 × 2 2/3: 1 1/2 = 3/2 and 2 2/3 = 8/3. Then 3/2 × 8/3 = 24/6 = 4. A fraction "of" a quantity means multiply: 2/5 of 30 is 2/5 × 30 = 12.', 'Mixed numbers', ['1 1/2 = 3/2', '2 2/3 = 8/3', '3/2 × 8/3 = 4', '2/5 of 30 = 12'])],
  prac=[('Work out 2/3 × 9.', '6', '2 × 9 ÷ 3.', ['18/3 = 6']), ('Work out 3/4 × 2/5. Type the answer in simplest form.', '3/10', '6/20.', ['6/20 = 3/10']), ('Find 3/8 of 40.', '15', '3/8 × 40.', ['15']), ('Work out 1 1/2 × 4.', '6', '3/2 × 4.', ['6'])],
  rev=('ul', 'How do we multiply fractions?', ['Fraction × whole: multiply the <b>numerator</b> by the whole number.', 'Fraction × fraction: <b>numerators together, denominators together</b>.', 'Mixed numbers: change to <b>improper fractions</b> first. "Of" means ×.'], False),
  ex=('Work out 2 1/4 × 1 1/3. (3 marks)', '9/4 × 4/3 = 3.'),
  quiz=[('m', '1/2 × 1/3 =', '1/6', ['2/5', '1/5', '5/6']), ('m', '3/4 of 20 is:', '15', ['5', '12', '24']), ('t', 'Mixed numbers are changed to improper fractions before multiplying.', True)]),
 dict(name='Reciprocals and Dividing Fractions',
  beats=[('The reciprocal of a fraction is the fraction turned upside down. The reciprocal of 3/4 is 4/3, of 5 is 1/5, and of 2 1/2 (which is 5/2) is 2/5. A number times its reciprocal is 1.', 'Reciprocals', ['reciprocal of 3/4 is 4/3', 'reciprocal of 5 is 1/5', 'reciprocal of 5/2 is 2/5', 'number × reciprocal = 1']),
         ('To divide by a fraction, multiply by its reciprocal. 3/4 ÷ 2/5 = 3/4 × 5/2 = 15/8 = 1 7/8. To divide by a whole number, multiply by 1 over it: 3/5 ÷ 3 = 3/5 × 1/3 = 1/5. To divide a whole number by a fraction: 6 ÷ 2/3 = 6 × 3/2 = 9.', 'Dividing', ['3/4 ÷ 2/5 = 3/4 × 5/2', '= 15/8 = 1 7/8', '3/5 ÷ 3 = 1/5', '6 ÷ 2/3 = 9'])],
  prac=[('What is the reciprocal of 7/9? Type the fraction.', '9/7', 'Turn it upside down.', ['9/7']), ('Work out 6 ÷ 3/4.', '8', '6 × 4/3.', ['6 × 4/3 = 8']), ('Work out 1/2 ÷ 1/4.', '2', '1/2 × 4.', ['2']), ('Work out 3/4 ÷ 3. Type the answer in simplest form.', '1/4', '3/4 × 1/3.', ['1/4'])],
  rev=('ul', 'How do we divide fractions?', ['The <b>reciprocal</b> is the fraction turned upside down.', 'To divide by a fraction, <b>multiply by its reciprocal</b>.', 'Whole ÷ fraction: write the whole number over 1 first.'], True),
  ex=('Work out 2 1/2 ÷ 5/6. (3 marks)', '5/2 × 6/5 = 3.'),
  quiz=[('m', 'The reciprocal of 2/5 is:', '5/2', ['2/5', '−2/5', '5/10']), ('m', '4 ÷ 1/2 =', '8', ['2', '1/8', '4 1/2']), ('t', 'Dividing by 1/3 is the same as multiplying by 3.', True)]),
 dict(name='Fractions in Sequences and Real Life',
  beats=[('A fraction sequence follows a rule. In 1/2, 1, 1 1/2, 2 we add 1/2 each time, so the next term is 2 1/2. In 1, 1/2, 1/4, 1/8 we multiply by 1/2 each time, so the next term is 1/16. We can create our own sequence by choosing a start and a rule.', 'Fraction sequences', ['1/2, 1, 1 1/2, 2: add 1/2', 'next: 2 1/2', '1, 1/2, 1/4, 1/8: × 1/2', 'next: 1/16']),
         ('Fractions appear in sharing and measuring. A farmer plants 1/3 of a shamba with maize and 1/4 with beans. Together that is 1/3 + 1/4 = 7/12, so 5/12 is left. If the shamba is 120 m², the maize part is 1/3 of 120 = 40 m².', 'In real life', ['1/3 maize, 1/4 beans', '1/3 + 1/4 = 7/12', 'left: 5/12', '1/3 of 120 = 40 m²'])],
  prac=[('What is the next term in 1/3, 2/3, 1, 1 1/3?', '1 2/3', 'Add 1/3.', ['1 2/3']), ('What is the next term in 3, 1 1/2, 3/4?', '3/8', 'Multiply by 1/2.', ['3/8']), ('Wanjiru spent 2/5 of her Sh 500 on food. How much did she spend (shillings)?', '200', '2/5 × 500.', ['200']), ('A rope 12 m long is cut into pieces of 3/4 m. How many pieces?', '16', '12 ÷ 3/4.', ['12 × 4/3 = 16'])],
  rev=('ul', 'Where do we use fractions?', ['<b>Sequences</b> follow a rule such as add 1/2 or multiply by 1/2.', 'Fractions show <b>parts of a whole</b> in land, money, time and food.', 'To find a fraction of a quantity, <b>multiply</b>.'], True),
  ex=('A tank holds 240 litres. 3/8 is used in the morning and 1/4 in the evening. How many litres are left? (4 marks)', 'Used 3/8 + 1/4 = 5/8 of 240 = 150; left 90 litres.'),
  quiz=[('m', 'In the sequence 1/4, 1/2, 3/4, the next term is:', '1', ['1 1/4', '7/8', '2']), ('m', '1/3 of Sh 60 is:', 'Sh 20', ['Sh 180', 'Sh 3', 'Sh 30']), ('t', 'A sequence can be made by multiplying by 1/2 each time.', True)])
]
GAME = [('The top number of a fraction', 'numerator'), ('The bottom number of a fraction', 'denominator'), ('A fraction turned upside down', 'reciprocal'), ('Fractions with the same value', 'equivalent fractions')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
