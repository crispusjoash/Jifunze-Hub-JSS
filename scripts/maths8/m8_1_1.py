"""Grade 8 Mathematics 1.1 Integers (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m8

ID, TITLE = '1-1', 'Integers'
KIQ = ['Where do we use integers in real life situations?', 'How do we carry out operations of integers?']
OUT = [('a', 'Identify integers in different situations'), ('b', 'Represent integers on a number line'), ('c', 'Add integers on the number line'), ('d', 'Subtract integers on the number line'), ('e', 'Carry out combined operations of addition and subtraction of integers')]
GLOSS = [('Integer', 'A whole number that may be positive, negative or zero.'), ('Positive integer', 'An integer greater than zero, such as 1, 2, 3.'), ('Negative integer', 'An integer less than zero, such as −1, −2, −3.'), ('Zero', 'The integer that is neither positive nor negative.'), ('Number line', 'A line on which numbers are shown in order at equal spaces.'),
         ('Opposite', 'Two integers the same distance from zero on opposite sides, such as 4 and −4.'), ('Combined operations', 'A calculation with both additions and subtractions, worked from left to right.')]
M = '−'
T = [
 dict(name='Identifying Integers',
  beats=[('Integers are whole numbers that can be positive, negative or zero. Going up three floors is +3, going down two floors is −2, and staying where you are is 0. Temperatures below zero, debts and depths are negative integers.', 'What are integers?', ['positive: 1, 2, 3, 4 ...', 'negative: ' + M + '1, ' + M + '2, ' + M + '3 ...', 'zero: 0 is neither', 'up 3 floors = +3', 'down 2 floors = ' + M + '2']),
         ('Think of real situations. A profit of 500 shillings is positive and a loss of 200 shillings is negative. A temperature of 5 degrees below zero is −5. A height of 40 metres above sea level is +40 and a depth of 30 metres below sea level is −30.', 'Integers in life', ['profit Ksh 500 = +500', 'loss Ksh 200 = ' + M + '200', '5 degrees below zero = ' + M + '5', '30 m below sea level = ' + M + '30'])],
  prac=[('Write the integer for "a loss of Ksh 300".', M + '300', 'A loss is negative.', [M + '300']), ('Write the integer for "12 metres above sea level".', '12', 'Above is positive.', ['+12 or 12']), ('Write the integer for "8 degrees below zero".', M + '8', 'Below zero is negative.', [M + '8']), ('Which is not an integer: 4, −7, 0.5 or 0? (type the number)', '0.5', 'Integers are whole numbers.', ['0.5 is a decimal'])],
  rev=('ul', 'Where do we use integers in real life situations?', ['<b>Temperature</b> above and below zero.', '<b>Money</b>: profit is positive, loss and debt are negative.', '<b>Height and depth</b>: above and below sea level, floors up and down.'], True),
  ex=('Write the integer for a fall in temperature of 4 degrees. (1 mark)', M + '4.'),
  quiz=[('m', 'Which of these is a negative integer?', M + '6', ['6', '0', '2.5']), ('m', 'A loss of Ksh 50 is written as:', M + '50', ['50', '+50', '0']), ('t', 'Zero is a positive integer.', False)]),
 dict(name='Number Line and Comparing Integers',
  beats=[('On a number line, zero is in the middle. Positive integers are to the right and negative integers are to the left. The further right a number is, the greater it is. So 2 is greater than −3, and −1 is greater than −5.', 'The number line', ['right of 0: positive', 'left of 0: negative', 'further right = greater', '2 > ' + M + '3', M + '1 > ' + M + '5'], [NL(-6, 6, marks=[{'v': -3, 'c': OR, 't': M + '3'}, {'v': 2, 'c': GR, 't': '2'}], y=410, x=140, w=1000)]),
         ('To arrange integers in order, from least to greatest, list them from the left of the number line to the right. Example: 3, −4, 0, −1 becomes −4, −1, 0, 3. Opposites like 4 and −4 are the same distance from zero.', 'Ordering integers', ['3, ' + M + '4, 0, ' + M + '1', 'least to greatest:', M + '4, ' + M + '1, 0, 3', 'opposite of 4 is ' + M + '4'])],
  prac=[('Which is greater: −2 or −7? (type the number)', M + '2', 'Further right is greater.', [M + '2 > ' + M + '7']), ('Write in order, least first: 3, −4, 0, −1 (separate with commas)', M + '4, ' + M + '1, 0, 3', 'Left to right.', [M + '4, ' + M + '1, 0, 3']), ('What is the opposite of −9?', '9', 'Same distance from zero.', ['9']), ('Which is the least: 5, −8, −2, 0? (type the number)', M + '8', 'Furthest left.', [M + '8'])],
  rev=('ul', 'How do we represent integers on a number line?', ['<b>Zero</b> in the middle, <b>positive</b> to the right, <b>negative</b> to the left.', 'Mark equal spaces; the <b>further right</b>, the greater the integer.', 'To order integers, read the number line from <b>left to right</b>.'], False),
  ex=('Arrange from the least: 2, −5, 0, −3. (2 marks)', M + '5, ' + M + '3, 0, 2.'),
  quiz=[('m', 'Which integer is the greatest?', '1', [M + '1', M + '4', M + '10']), ('m', 'Arranged from least: 4, −2, 0 is:', M + '2, 0, 4', ['0, 4, ' + M + '2', '4, 0, ' + M + '2', M + '2, 4, 0']), ('t', '−3 is greater than −1.', False)]),
 dict(name='Adding Integers',
  beats=[('To add on the number line, start at the first number. Adding a positive integer means moving to the right. Adding a negative integer means moving to the left. For 2 + 3, start at 2 and move 3 steps right to reach 5.', 'Adding on the line', ['2 + 3: start at 2', 'move 3 right', '= 5', M + '2 + 5 = 3'], [NL(-6, 6, marks=[{'v': 2, 'c': OR, 't': '2'}, {'v': 5, 'c': GR, 't': '5'}], hops=[{'a': 2, 'b': 5, 'c': OR}], y=410, x=140, w=1000)]),
         ('Adding a negative integer moves left. For 3 + (−5), start at 3 and move 5 steps left to reach −2. Adding a negative is the same as subtracting its opposite. For −4 + (−2), start at −4 and move 2 left to reach −6.', 'Adding negatives', ['3 + (' + M + '5) = ' + M + '2', M + '4 + (' + M + '2) = ' + M + '6', M + '3 + 7 = 4', 'add a negative: move left'])],
  prac=[('Work out 4 + (−6).', M + '2', 'Start at 4, move 6 left.', ['4 − 6 = ' + M + '2']), ('Work out −3 + 8.', '5', 'Start at −3, move 8 right.', ['5']), ('Work out −5 + (−4).', M + '9', 'Move 4 left from −5.', [M + '9']), ('Work out −7 + 7.', '0', 'Opposites add to zero.', ['0'])],
  rev=('ul', 'How do we add integers on the number line?', ['Start at the <b>first number</b>.', 'Adding a <b>positive</b>: move <b>right</b>.', 'Adding a <b>negative</b>: move <b>left</b>.', 'An integer and its <b>opposite</b> add to <b>0</b>.'], False),
  ex=('Work out −6 + 9. (1 mark)', '3.'),
  quiz=[('m', '2 + (−5) =', M + '3', ['3', '7', M + '7']), ('m', '−4 + 4 =', '0', ['8', M + '8', '4']), ('t', 'Adding a negative integer moves to the left.', True)]),
 dict(name='Subtracting Integers',
  beats=[('Subtracting a positive integer moves left on the number line. For 2 − 5, start at 2 and move 5 steps left to reach −3. For −1 − 3, start at −1 and move 3 steps left to reach −4.', 'Subtracting positives', ['2 − 5 = ' + M + '3', M + '1 − 3 = ' + M + '4', 'subtract a positive:', 'move left'], [NL(-6, 6, marks=[{'v': 2, 'c': OR, 't': '2'}, {'v': -3, 'c': GR, 't': M + '3'}], hops=[{'a': 2, 'b': -3, 'c': OR}], y=410, x=140, w=1000)]),
         ('Subtracting a negative integer moves right, because it is the same as adding the opposite. 3 − (−4) is the same as 3 + 4, which is 7. And −2 − (−5) is the same as −2 + 5, which is 3.', 'Subtracting negatives', ['3 − (' + M + '4) = 3 + 4 = 7', M + '2 − (' + M + '5) = ' + M + '2 + 5 = 3', 'minus a negative becomes plus', 'move right'])],
  prac=[('Work out 3 − 8.', M + '5', 'Move 8 left.', [M + '5']), ('Work out 4 − (−3).', '7', 'Same as 4 + 3.', ['7']), ('Work out −2 − (−6).', '4', '−2 + 6.', ['4']), ('Work out −5 − 2.', M + '7', 'Move left 2.', [M + '7'])],
  rev=('ul', 'How do we subtract integers on the number line?', ['Subtracting a <b>positive</b>: move <b>left</b>.', 'Subtracting a <b>negative</b>: <b>change to adding</b> the opposite, move <b>right</b>.', 'Examples: 2 − 5 = −3; 3 − (−4) = 7.'], False),
  ex=('Work out 5 − (−2). (1 mark)', '7.'),
  quiz=[('m', '6 − (−2) =', '8', ['4', M + '8', M + '4']), ('m', '−1 − 4 =', M + '5', ['5', '3', M + '3']), ('t', 'Subtracting a negative integer is like adding a positive.', True)]),
 dict(name='Combined Operations of Addition and Subtraction',
  beats=[('When a calculation has both additions and subtractions, work from left to right. For 5 − 8 + 4, first 5 − 8 is −3, then −3 + 4 is 1. You can follow the moves on a number line step by step.', 'Left to right', ['5 − 8 + 4', '= ' + M + '3 + 4', '= 1']),
         ('Handle negatives carefully. For −3 − (−6) + 2, change the minus-negative to plus: −3 + 6 + 2, which is 5. Real example: the temperature was 4 degrees, fell by 7, then rose by 2: 4 − 7 + 2 = −1 degree.', 'With negatives', [M + '3 − (' + M + '6) + 2', '= ' + M + '3 + 6 + 2', '= 5', '4 − 7 + 2 = ' + M + '1'])],
  prac=[('Work out 6 − 9 + 5.', '2', 'Left to right.', ['6 − 9 = −3, −3 + 5 = 2']), ('Work out −4 + 7 − 5.', M + '2', 'Left to right.', [M + '2']), ('Work out −2 − (−5) + 1.', '4', 'Change minus-negative to plus.', ['−2 + 5 + 1 = 4']), ('The temperature was 3 degrees, fell by 6 then rose by 2. What is it now?', M + '1', '3 − 6 + 2.', [M + '1'])],
  rev=('ul', 'How do we carry out operations of integers in real life situations?', ['Write a <b>number sentence</b> for the situation.', 'Work <b>from left to right</b>.', 'Change <b>minus a negative</b> to <b>plus</b>.', 'Example: 4 − 7 + 2 = −1 degree.'], True),
  ex=('Work out 7 − 10 + 6 − (−2). (2 marks)', '5.'),
  quiz=[('m', '8 − 12 + 3 =', M + '1', ['1', '7', M + '7']), ('m', '−5 + 2 − (−4) =', '1', [M + '1', '3', M + '7']), ('t', 'Combined operations are worked from left to right.', True)])
]
T = more_m8.extend(ID, T)
GLOSS = GLOSS + [g for g in more_m8.GLOSS.get(ID, []) if g[0] not in ('Like signs','Unlike signs','Undefined','BODMAS')]
GAME = [('A whole number that may be positive, negative or zero', 'integer'), ('The integer that is neither positive nor negative', 'zero'), ('A line on which numbers are shown in order', 'number line'), ('An integer less than zero', 'negative integer')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
