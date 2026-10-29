"""Grade 7 Mathematics 2.1 Algebraic Expressions (KICD design: 5 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '2-1', 'Algebraic Expressions'
KIQ = ['Why do we use letters to stand for numbers?', 'Where do we use algebraic expressions in real life?']
OUT = [('a', 'Form algebraic expressions from real life situations'), ('b', 'Simplify algebraic expressions by collecting like terms'), ('c', 'Use algebraic expressions in real life')]
GLOSS = [('Variable', 'A letter that stands for a number that can change, such as n or x.'), ('Term', 'A number, a letter, or a number and letters multiplied together, in an expression.'), ('Coefficient', 'The number in front of a letter, such as 5 in 5x.'), ('Like terms', 'Terms with the same letters, such as 3x and 7x.'), ('Expression', 'A group of terms joined by + or −, with no equals sign, such as 3x + 4.'), ('Simplify', 'To write an expression in a shorter way by collecting like terms.')]
T = [
 dict(name='Forming Algebraic Expressions',
  beats=[('Algebra uses letters to stand for numbers we do not know. If a book costs Sh b, then 5 books cost 5 × b, written 5b. An exercise book costing Sh 40 more than a pen costing Sh p costs p + 40. The letters are called variables.', 'Letters for numbers', ['book costs b: 5 books = 5b', 'pen p, book p + 40', 'n + 7: a number plus 7', 'letters are variables']),
         ('We translate words into expressions. "A number n multiplied by 3 then 2 added" is 3n + 2. "Subtract 4 from m" is m − 4. "Half of y" is y/2. Tickets at Sh 200 for x adults and Sh 100 for y children cost 200x + 100y shillings.', 'Words to symbols', ['3n + 2', 'm − 4', 'y/2 is half of y', '200x + 100y'])],
  prac=[('Write an expression for "8 more than a number y". Type it like y+8.', 'y+8', 'More than means add.', ['y + 8']), ('A pencil costs Sh p. Write the cost of 6 pencils. Type it like 6p.', '6p', '6 times p.', ['6p']), ('Mary has n sweets and gives away 3. Write what she has left. Type it like n-3.', 'n-3', 'Subtract.', ['n − 3']), ('A packet has x biscuits. Write the number in 4 packets and 5 loose biscuits. Type it like 4x+5.', '4x+5', '4 packets plus 5.', ['4x + 5'])],
  rev=('ul', 'How do we form algebraic expressions?', ['Use a <b>letter (variable)</b> for the unknown number.', '"More than" and "total" mean <b>+</b>; "less than" and "left" mean <b>−</b>; "times" and "each" mean <b>×</b>.', 'Example: 3 books at Sh b each and a Sh 20 pen cost 3b + 20.'], True),
  ex=('A matatu fare is Sh f. Write an expression for the fare of 4 adults and 2 children paying half fare. (2 marks)', '4f + 2 × (f/2) = 4f + f = 5f.'),
  quiz=[('m', '"5 less than x" is written:', 'x − 5', ['5 − x', '5x', 'x + 5']), ('m', 'Cost of 7 books at Sh b each is:', '7b', ['b + 7', 'b − 7', 'b/7']), ('t', 'In 5x the letter x is called a variable.', True)]),
 dict(name='Simplifying Expressions',
  beats=[('Like terms have the same letter part. In 3x + 5x we add the coefficients: 3 + 5 = 8, so the answer is 8x. In 9y − 4y the answer is 5y. We cannot add unlike terms: 3x + 2y stays as it is, and 4x + 7 stays as it is.', 'Collecting like terms', ['3x + 5x = 8x', '9y − 4y = 5y', '3x + 2y stays', '4x + 7 stays']),
         ('In longer expressions, collect the like terms together. 5a + 3b − 2a + 4b = (5a − 2a) + (3b + 4b) = 3a + 7b. Watch the signs: a term takes the sign in front of it. Also, 2x + 3 + 4x − 1 = 6x + 2.', 'Longer expressions', ['5a + 3b − 2a + 4b', '(5a − 2a) + (3b + 4b)', '= 3a + 7b', '2x + 3 + 4x − 1 = 6x + 2'])],
  prac=[('Simplify 4a + 6a. Type it like 10a.', '10a', '4 + 6 = 10.', ['10a']), ('Simplify 9m − 3m. Type it like 6m.', '6m', '9 − 3.', ['6m']), ('Simplify 7x + 2y − 3x + 5y. Type it like 4x+7y.', '4x+7y', 'x terms: 7x − 3x. y terms: 2y + 5y.', ['4x + 7y']), ('Simplify 6k + 5 + 2k − 3. Type it like 8k+2.', '8k+2', 'k terms: 8k. Numbers: 2.', ['8k + 2'])],
  rev=('ul', 'How do we simplify expressions?', ['<b>Like terms</b> have the same letters; add or subtract their coefficients.', '<b>Unlike terms</b> cannot be combined.', 'Each term keeps the <b>sign in front</b> of it.'], False),
  ex=('Simplify 8p + 3q − 5p + 2q − q. (2 marks)', '3p + 4q.'),
  worked=[('Simplify 5x + 3x − 2x.', [('Add and subtract the coefficients', '5 + 3 − 2 = 6.'), ('= 6x', 'Keep the letter.')], '6x'),
          ('Simplify 4a + 3b + 2a − b.', [('a terms: 4a + 2a = 6a', 'Collect a terms.'), ('b terms: 3b − b = 2b', 'Collect b terms.'), ('= 6a + 2b', 'Write them together.')], '6a + 2b'),
          ('A shopkeeper sells x kg of sugar on Monday, 2x kg on Tuesday and 3x − 4 kg on Wednesday. Write the total in simplest form.', [('x + 2x + (3x − 4)', 'Add the three days.'), ('x terms: x + 2x + 3x = 6x', 'Collect.'), ('= 6x − 4', 'Keep the number.')], '6x − 4 kg')],
  quiz=[('m', '5x + 3x =', '8x', ['8x²', '15x', '8']), ('m', '7a + 2b − 3a =', '4a + 2b', ['6ab', '4a + 5b', '10a']), ('t', '3x + 2y can be written as 5xy.', False)]),
 dict(name='Algebraic Expressions in Real Life',
  beats=[('To use an expression, put a number in for the letter. A taxi charges Sh 100 plus Sh 50 per km, so the fare for k km is 100 + 50k. For 8 km the fare is 100 + 50 × 8 = 100 + 400 = Sh 500. This is called substitution.', 'Substitution', ['fare = 100 + 50k', 'k = 8', '100 + 50 × 8', '= Sh 500']),
         ('Expressions can describe perimeter. A rectangle with length l and width w has perimeter 2l + 2w. If l = 9 cm and w = 4 cm then perimeter = 18 + 8 = 26 cm. A square of side s has perimeter 4s, so when s = 7 the perimeter is 28.', 'Perimeter', ['rectangle: 2l + 2w', 'l = 9, w = 4', '18 + 8 = 26 cm', 'square: 4s']) ],
  prac=[('Find the value of 3x + 2 when x = 4.', '14', '3 × 4 + 2.', ['12 + 2 = 14']), ('Find the value of 5a − 3b when a = 4 and b = 2.', '14', '20 − 6.', ['14']), ('A fare is Sh 60 + 20k. Find the fare for 5 km (shillings).', '160', '60 + 100.', ['160']), ('A rectangle has length 8 cm and width 5 cm. Use 2l + 2w to find its perimeter (cm).', '26', '16 + 10.', ['26'])],
  rev=('ul', 'Where do we use algebraic expressions?', ['In <b>formulae</b> such as perimeter 2l + 2w.', 'In <b>charges</b> such as taxi fare 100 + 50k.', 'To <b>substitute</b>, replace each letter with its number and calculate.'], True),
  ex=('Hall hire is Sh 3 000 plus Sh 150 per guest, g. Write an expression and find the cost for 40 guests. (3 marks)', '3 000 + 150g; 3 000 + 6 000 = Sh 9 000.'),
  quiz=[('m', 'If n = 3, then 4n − 2 =', '10', ['14', '5', '12']), ('m', 'Perimeter of a square of side s is:', '4s', ['s²', '2s', 's + 4']), ('t', 'Substitution means replacing letters with numbers.', True)])
]
GAME = [('A letter that stands for a number', 'variable'), ('Terms with the same letters', 'like terms'), ('The number in front of a letter', 'coefficient'), ('To write in a shorter way by collecting like terms', 'simplify')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
