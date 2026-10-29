"""Grade 7 Mathematics 2.3 Linear Inequalities (KICD design: 8 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '2-3', 'Linear Inequalities'
KIQ = ['Why do we use inequalities?', 'Where do we use inequalities in real life?']
OUT = [('a', 'Apply inequality symbols to complete statements'), ('b', 'Form simple linear inequalities in one unknown'), ('c', 'Illustrate simple inequalities on a number line'), ('d', 'Form and illustrate compound inequalities'), ('e', 'Use linear inequalities in real life')]
GLOSS = [('Inequality', 'A statement that compares two quantities that are not equal, using <, >, ≤ or ≥.'), ('Compound inequality', 'Two inequalities joined together, such as 2 < x ≤ 7.'), ('Number line', 'A straight line with numbers marked on it in order.'), ('Open circle', 'A circle drawn open on a number line to show the end number is not included.'), ('Closed circle', 'A circle drawn filled in on a number line to show the end number is included.')]
T = [
 dict(name='Inequality Symbols',
  beats=[('The symbol < means less than and > means greater than. 3 < 8 and 12 > 5. The symbol ≤ means less than or equal to, and ≥ means greater than or equal to. So x ≤ 4 means x can be 4 or anything smaller. The small end of the symbol points to the smaller number.', 'The four symbols', ['< less than', '> greater than', '≤ less than or equal to', '≥ greater than or equal to']),
         ('To complete a statement put the correct symbol between the numbers. 7 ... 2 is 7 > 2. −3 ... 1 is −3 < 1. A learner is at least 12 years old means age ≥ 12. A bus carries at most 60 people means passengers ≤ 60.', 'Completing statements', ['7 > 2', '−3 < 1', 'at least 12: age ≥ 12', 'at most 60: p ≤ 60'])],
  prac=[('Put the correct symbol: 9 ... 4. Type < or >.', '>', '9 is greater.', ['9 > 4']), ('Put the correct symbol: −5 ... −2. Type < or >.', '<', '−5 is further left.', ['−5 < −2']), ('x ≤ 10. Is x = 10 allowed? Type yes or no.', 'yes', '≤ includes the end value.', ['yes']), ('y ≥ 3. Is y = 2 allowed? Type yes or no.', 'no', 'y must be 3 or more.', ['no'])],
  rev=('tb', 'What do the inequality symbols mean?', ['Symbol', 'Meaning', 'Example'], [['<', 'less than', '3 < 8'], ['>', 'greater than', '9 > 4'], ['≤', 'less than or equal to; at most', 'x ≤ 4'], ['≥', 'greater than or equal to; at least', 'y ≥ 3']], False),
  ex=('Write using symbols: a lift carries at most 8 people; a child pays if aged more than 5. (2 marks)', 'p ≤ 8; a > 5.'),
  quiz=[('m', '"at least 5" is written:', 'x ≥ 5', ['x ≤ 5', 'x < 5', 'x > 5']), ('m', 'Which is true?', '−7 < −3', ['−7 > −3', '−3 < −7', '0 < −1']), ('t', '≤ means less than or equal to.', True)]),
 dict(name='Forming Simple Inequalities',
  beats=[('A simple inequality has one unknown. "A number x is more than 6" gives x > 6. "A number y is not more than 20" gives y ≤ 20. A shopper has Sh 500 and each pen costs Sh 40, so the number of pens p satisfies 40p ≤ 500.', 'From words', ['x more than 6: x > 6', 'y not more than 20: y ≤ 20', '40p ≤ 500', 'pens p, shopping Sh 500']),
         ('We solve inequalities like equations: do the same to both sides. x + 3 > 8 gives x > 5. 2x ≤ 10 gives x ≤ 5. 3x − 2 < 10 gives 3x < 12 and x < 4. Take care: if you multiply or divide by a negative number, the sign turns around.', 'Solving', ['x + 3 > 8 → x > 5', '2x ≤ 10 → x ≤ 5', '3x − 2 < 10 → x < 4', 'negative: flip the sign'])],
  prac=[('Solve x + 4 > 9. Type the answer like x>5.', 'x>5', 'Subtract 4.', ['x > 5']), ('Solve 3x ≤ 18. What is the greatest value of x?', '6', 'Divide by 3.', ['x ≤ 6']), ('Solve 2x − 1 < 7. Type the answer like x<4.', 'x<4', 'Add 1, divide by 2.', ['2x < 8', 'x < 4']), ('Solve x − 5 ≥ 2. What is the smallest value of x?', '7', 'Add 5.', ['x ≥ 7'])],
  rev=('ul', 'How do we form and solve simple inequalities?', ['Translate words: "more than" is <b>></b>, "at most" is <b>≤</b>, "at least" is <b>≥</b>.', 'Solve like an equation: <b>same on both sides</b>.', 'If you multiply or divide by a <b>negative</b> number, <b>reverse the sign</b>.'], False),
  ex=('Form and solve: 5 times a number, minus 3, is less than 22. (3 marks)', '5x − 3 < 22; 5x < 25; x < 5.'),
  quiz=[('m', 'Solve x − 2 > 6.', 'x > 8', ['x < 8', 'x > 4', 'x > 12']), ('m', 'Solve 4x ≤ 20.', 'x ≤ 5', ['x ≥ 5', 'x ≤ 80', 'x ≤ 16']), ('t', 'x + 1 > 4 has the solution x > 3.', True)]),
 dict(name='Inequalities on a Number Line',
  beats=[('We show an inequality on a number line. For x > 3 we draw an open circle at 3 and a line going right, because 3 is not included. For x ≤ 2 we draw a closed circle at 2 and a line going left, because 2 is included.', 'Drawing', ['x > 3: open circle at 3, line →', 'x ≤ 2: closed circle at 2, line ←', 'open: not included', 'closed: included']),
         ('To read a graph, look at the circle and the direction. A closed circle at −1 with a line going right means x ≥ −1. An open circle at 5 with a line going left means x < 5. If x must be a whole number, list the numbers: x < 5 and x ≥ 2 gives 2, 3, 4.', 'Reading', ['closed at −1, line →: x ≥ −1', 'open at 5, line ←: x < 5', 'whole numbers 2, 3, 4', 'always check the circle'])],
  prac=[('For x > 4 on a number line, is the circle at 4 open or closed? Type open or closed.', 'open', '4 is not included.', ['open']), ('For x ≤ 7, which way does the line go? Type left or right.', 'left', 'Smaller numbers.', ['left']), ('A closed circle at 3 with a line going right. Is 3 included? Type yes or no.', 'yes', 'Closed means included.', ['yes']), ('List the whole numbers satisfying 1 < x ≤ 4. Type them like 2,3,4.', '2,3,4', '1 is not included; 4 is.', ['2, 3, 4'])],
  rev=('ul', 'How do we show an inequality on a number line?', ['<b>Open circle</b> for < or > (end not included).', '<b>Closed circle</b> for ≤ or ≥ (end included).', 'The line points <b>right</b> for greater and <b>left</b> for less.'], False),
  ex=('Illustrate x ≥ −2 on a number line and list the integers from −4 to 1 that satisfy it. (3 marks)', 'Closed circle at −2, line to the right; −2, −1, 0, 1.'),
  quiz=[('m', 'x ≥ 5 is shown with:', 'closed circle at 5, line right', ['open circle at 5, line right', 'closed circle at 5, line left', 'open circle at 5, line left']), ('m', 'x < 2 is shown with:', 'open circle at 2, line left', ['closed circle at 2, line left', 'open circle at 2, line right', 'closed circle at 2, line right']), ('t', 'A closed circle shows that the number is included.', True)]),
 dict(name='Compound Inequalities',
  beats=[('A compound inequality has two parts. "x is more than 2 but at most 7" is written 2 < x ≤ 7. It means x is between 2 and 7, not equal to 2 but equal to 7 allowed. The whole numbers are 3, 4, 5, 6, 7.', 'Writing compound inequalities', ['2 < x ≤ 7', 'x > 2 and x ≤ 7', 'whole numbers: 3 to 7', 'x between 2 and 7']),
         ('On the number line draw an open circle at 2, a closed circle at 7 and shade between them. To solve 1 < 2x + 1 ≤ 9, subtract 1 from all parts: 0 < 2x ≤ 8, then divide all by 2: 0 < x ≤ 4.', 'Illustrating and solving', ['open at 2, closed at 7', 'shade between them', '1 < 2x + 1 ≤ 9', '0 < x ≤ 4'])],
  prac=[('How many whole numbers satisfy 1 < x ≤ 6?', '5', '2, 3, 4, 5, 6.', ['5']), ('List the whole numbers satisfying 3 ≤ x < 7. Type them like 3,4.', '3,4,5,6', '3 included, 7 not.', ['3, 4, 5, 6']), ('How many whole numbers satisfy 0 < x ≤ 5?', '5', '1, 2, 3, 4, 5.', ['5']), ('Solve 2 < x + 1 < 6. Type like 1<x<5.', '1<x<5', 'Subtract 1 from all parts.', ['1 < x < 5'])],
  rev=('ul', 'How do we work with compound inequalities?', ['They join <b>two inequalities</b>: 2 < x ≤ 7.', 'On a number line, <b>shade between</b> two circles.', 'To solve, do the same to <b>all three parts</b>.'], False),
  ex=('Solve 3 ≤ 2x − 1 < 9 and list the integers. (4 marks)', '4 ≤ 2x < 10; 2 ≤ x < 5; integers 2, 3, 4.'),
  quiz=[('m', 'The integers satisfying 1 < x ≤ 4 are:', '2, 3, 4', ['1, 2, 3, 4', '1, 2, 3', '2, 3']), ('m', '"x is between 0 and 5, with 5 included" is:', '0 < x ≤ 5', ['0 ≤ x < 5', '0 < x < 5', '0 ≤ x ≤ 5']), ('t', 'In 2 < x ≤ 7 the number 2 is included.', False)]),
 dict(name='Inequalities in Real Life',
  beats=[('Inequalities describe limits. A lift can carry at most 10 people, so p ≤ 10. A child must be at least 6 to join: a ≥ 6. A driver must drive between 50 and 80 km/h on a road: 50 ≤ s ≤ 80. Budgets are inequalities: spend not more than Sh 2 000.', 'Limits', ['lift: p ≤ 10', 'join at age: a ≥ 6', 'speed 50 ≤ s ≤ 80', 'budget: spend ≤ 2 000']),
         ('Solving problems with inequalities: Juma has Sh 800 and a loaf costs Sh 60. The number of loaves n satisfies 60n ≤ 800, so n ≤ 13.3. Since loaves are whole, the most he can buy is 13. A lorry carrying boxes of 40 kg with a limit of 600 kg can carry at most 15 boxes.', 'Solving', ['60n ≤ 800', 'n ≤ 13.3', 'whole loaves: at most 13', '40b ≤ 600: b ≤ 15'])],
  prac=[('A taxi carries at most 14 passengers. What is the greatest number it can carry?', '14', 'At most means 14 or fewer.', ['14']), ('Tickets cost Sh 250. You have Sh 1 800. Most tickets you can buy?', '7', '1 800 ÷ 250 = 7.2.', ['7']), ('A lorry can carry 1 200 kg. Boxes weigh 50 kg each. At most how many boxes?', '24', '1 200 ÷ 50.', ['24']), ('You must be at least 18 to vote. Which can vote: 17, 18 or 19? Type the smallest age that can.', '18', 'At least 18.', ['18'])],
  rev=('ul', 'Where do we use inequalities?', ['<b>Limits</b>: capacity, speed, age and budget.', '<b>Shopping</b> and planning with a fixed amount of money.', 'Give answers that make sense: whole numbers for people and items.'], True),
  ex=('A school has Sh 20 000 to buy desks at Sh 1 800 each. Form an inequality and find the greatest number of desks. (3 marks)', '1 800d ≤ 20 000; d ≤ 11.1; greatest is 11.'),
  quiz=[('m', '"Spend not more than Sh 500" is:', 's ≤ 500', ['s ≥ 500', 's > 500', 's = 500']), ('m', 'A hall holds at most 200. A group of 45 is already in. At most how many more?', '155', ['245', '200', '165']), ('t', 'Inequalities can describe limits such as capacity.', True)])
]
GAME = [('A statement comparing two unequal quantities', 'inequality'), ('A line with numbers marked in order', 'number line'), ('Shows an end number is not included', 'open circle'), ('Two inequalities joined together', 'compound inequality')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
