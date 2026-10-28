"""Grade 8 Mathematics 2.1 Algebraic Expressions (KICD design: 9 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *

ID, TITLE = '2-1', 'Algebraic Expressions'
KIQ = ['How do we use algebraic expressions in real life situations?']
OUT = [('a', 'Form algebraic expressions from real life situations'), ('b', 'Simplify algebraic expressions by collecting like terms'), ('c', 'Expand algebraic expressions with brackets'), ('d', 'Evaluate algebraic expressions by substitution')]
GLOSS = [('Variable', 'A letter that stands for a number that can change, such as x.'), ('Term', 'A number, a letter, or numbers and letters multiplied together, such as 3x.'), ('Coefficient', 'The number multiplying the letter in a term; in 3x it is 3.'), ('Like terms', 'Terms with the same letter part, such as 3x and 5x.'), ('Algebraic expression', 'A combination of terms joined by + or −, such as 3x + 2.'),
         ('Expand', 'To remove brackets by multiplying each term inside.'), ('Substitute', 'To replace a letter by a number.'), ('Simplify', 'To write an expression in a shorter form.')]
T = [
 dict(name='Forming Algebraic Expressions',
  beats=[('A letter can stand for a number we do not know yet. If a pen costs x shillings, then 5 pens cost 5x shillings. A book that costs Ksh 20 more than a pen costs x plus 20. This is how we form algebraic expressions from words.', 'Words to algebra', ['pen costs x shillings', '5 pens: 5x', 'book Ksh 20 more: x + 20', 'x is the variable']),
         ('More examples. Age: if Amina is y years old, her mother who is 25 years older is y + 25 years old. Half of a number n is n divided by 2. Three less than a number m is m − 3. The perimeter of a square of side s is 4s.', 'More examples', ['Amina y years; mother y + 25', 'half of n: n ÷ 2', '3 less than m: m − 3', 'square perimeter: 4s'])],
  prac=[('A pen costs x shillings. Write the cost of 6 pens (e.g. 6x).', ['6x'], 'Number times cost.', ['6x']), ('Amina is y years. Her brother is 3 years younger. Write his age.', ['y-3', 'y−3'], 'Subtract 3.', ['y − 3']), ('Write "5 more than a number n".', ['n+5', '5+n'], 'Add 5.', ['n + 5']), ('A rectangle has perimeter 2l + 2w. Find the perimeter when l = 5 and w = 3.', '16', '2×5 + 2×3.', ['10 + 6 = 16'])],
  rev=('ul', 'How do we form algebraic expressions from real life situations?', ['Choose a <b>letter</b> (variable) for the unknown number.', 'Translate the words: <b>more than</b> is +, <b>less than</b> is −, <b>times</b> is ×.', 'Example: 5 pens at x shillings each = <b>5x</b>.'], False),
  ex=('A book costs Ksh 30 more than a pen costing x shillings. Write the cost of 2 books. (2 marks)', '2(x + 30) = 2x + 60.'),
  quiz=[('m', '3 less than a number m is:', 'm − 3', ['3 − m', 'm + 3', '3m']), ('m', 'The cost of 4 books at Ksh b each is:', '4b', ['b + 4', 'b − 4', '4 + b']), ('t', 'A variable is a letter that stands for a number.', True)]),
 dict(name='Simplifying by Collecting Like Terms',
  beats=[('Like terms have the same letter part. 3x and 5x are like terms, but 3x and 5y are not. To add like terms, add their coefficients. 3x + 5x = 8x. To subtract, subtract the coefficients: 9y − 4y = 5y.', 'Like terms', ['3x + 5x = 8x', '9y − 4y = 5y', '3x + 5y cannot be added', 'coefficient = number in front']),
         ('Collect like terms together. For 4a + 3b + 2a + 5b, group the a terms and the b terms: 4a + 2a is 6a and 3b + 5b is 8b. So the answer is 6a + 8b. Numbers on their own are also like terms: 5 + 2x + 3 = 2x + 8.', 'Collecting', ['4a + 3b + 2a + 5b', '= (4a + 2a) + (3b + 5b)', '= 6a + 8b', '5 + 2x + 3 = 2x + 8'])],
  prac=[('Simplify 3x + 5x.', ['8x'], 'Add coefficients.', ['8x']), ('Simplify 4a + 3b + 2a + 5b.', ['6a+8b', '8b+6a'], 'Group like terms.', ['6a + 8b']), ('Simplify 7y − 3y + 2.', ['4y+2', '2+4y'], 'y terms first.', ['4y + 2']), ('Simplify 5m + 2n − 3m + n.', ['2m+3n', '3n+2m'], 'm terms and n terms.', ['2m + 3n'])],
  rev=('ul', 'How do we simplify algebraic expressions?', ['<b>Like terms</b> have the same letter part.', '<b>Add or subtract the coefficients</b>: 3x + 5x = 8x.', 'Different letters <b>cannot</b> be combined: 3x + 5y stays.', 'Group like terms: 4a + 3b + 2a + 5b = <b>6a + 8b</b>.'], False),
  ex=('Simplify 6p + 2q − 4p + 5q. (2 marks)', '2p + 7q.'),
  quiz=[('m', '2a + 7a =', '9a', ['9a²', '14a', '5a']), ('m', '5x + 3y − 2x =', '3x + 3y', ['6xy', '10xy', '3x − 3y']), ('t', '3x and 3y are like terms.', False)]),
 dict(name='Expanding Brackets',
  beats=[('To expand brackets, multiply the number outside by every term inside. 3 times the bracket x plus 4 is 3 times x plus 3 times 4, which is 3x + 12. Think of 3 packets, each with x pens and 4 sweets.', 'Multiply each term', ['3(x + 4)', '= 3 × x + 3 × 4', '= 3x + 12', 'multiply every term inside']),
         ('Take care with minus signs. 2(a − 5) = 2a − 10. And −3(x + 2) = −3x − 6, because −3 times 2 is −6. After expanding, collect like terms: 2(x + 3) + 4x = 2x + 6 + 4x = 6x + 6.', 'Signs and simplifying', ['2(a − 5) = 2a − 10', '−3(x + 2) = −3x − 6', '2(x + 3) + 4x', '= 6x + 6'])],
  prac=[('Expand 3(x + 4).', ['3x+12'], 'Multiply both terms.', ['3x + 12']), ('Expand 5(2a − 3).', ['10a-15', '10a−15'], '5 × 2a and 5 × 3.', ['10a − 15']), ('Expand and simplify 2(x + 3) + 4x.', ['6x+6'], 'Expand then collect.', ['6x + 6']), ('Expand −2(y + 5).', ['-2y-10', '−2y−10'], '−2 × y and −2 × 5.', ['−2y − 10'])],
  rev=('ol', 'How do we expand algebraic expressions with brackets?', ['<b>Multiply</b> the term outside by <b>every</b> term inside the bracket.', 'Watch the <b>signs</b>: −3(x + 2) = −3x − 6.', '<b>Collect like terms</b> afterwards.'], False),
  ex=('Expand and simplify 3(x + 2) + 2(x − 1). (3 marks)', '3x + 6 + 2x − 2 = 5x + 4.'),
  quiz=[('m', '4(a + 2) =', '4a + 8', ['4a + 2', 'a + 8', '4a + 6']), ('m', '2(3x − 1) =', '6x − 2', ['6x − 1', '5x − 2', '6x + 2']), ('t', 'We multiply every term inside the bracket.', True)]),
 dict(name='Substitution',
  beats=[('To evaluate an expression, replace the letter by its value and work out. If x equals 3, then 4x + 5 is 4 times 3 plus 5, which is 17. Write the number in brackets when you substitute, especially for negatives.', 'Replace the letter', ['x = 3', '4x + 5 = 4(3) + 5', '= 12 + 5', '= 17']),
         ('Example with two letters. If a = 2 and b = 5, then 3a + 2b = 3(2) + 2(5) = 6 + 10 = 16. With a negative: if x = −2, then x² + 3 = (−2)² + 3 = 4 + 3 = 7. Use BODMAS when you evaluate.', 'Two letters and negatives', ['a = 2, b = 5: 3a + 2b', '= 6 + 10 = 16', 'x = ' + chr(0x2212) + '2: x² + 3', '= 4 + 3 = 7'])],
  prac=[('Find 4x + 5 when x = 3.', '17', '4(3) + 5.', ['17']), ('Find 3a + 2b when a = 2 and b = 5.', '16', '6 + 10.', ['16']), ('Find 10 − 2y when y = 4.', '2', '10 − 8.', ['2']), ('Find x² + 3 when x = −2.', '7', '(−2)² = 4.', ['7'])],
  rev=('ul', 'How do we evaluate algebraic expressions by substitution?', ['<b>Replace each letter</b> by its value, using brackets.', 'Work out using <b>BODMAS</b>.', 'Example: 4x + 5 with x = 3 gives <b>17</b>.'], True),
  ex=('Find 2x² − 3 when x = 4. (2 marks)', '2(16) − 3 = 29.'),
  quiz=[('m', 'If x = 5, then 2x + 1 =', '11', ['10', '12', '7']), ('m', 'If a = 3, then a² =', '9', ['6', '3', '12']), ('t', 'To substitute we replace a letter by a number.', True)])
]
GAME = [('A letter that stands for a number', 'variable'), ('Terms with the same letter part', 'like terms'), ('To remove brackets by multiplying', 'expand'), ('To replace a letter by a number', 'substitute')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
