"""Grade 7 Mathematics 2.2 Linear Equations (KICD design: 6 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '2-2', 'Linear Equations'
KIQ = ['Why do we form and solve linear equations?', 'Where do we use linear equations in real life?']
OUT = [('a', 'Form linear equations in one unknown'), ('b', 'Solve linear equations in one unknown'), ('c', 'Apply linear equations to real life situations')]
GLOSS = [('Equation', 'A statement that two expressions are equal, with an equals sign.'), ('Unknown', 'The letter whose value we want to find.'), ('Solve', 'To find the value of the unknown that makes the equation true.'), ('Inverse operation', 'The operation that undoes another: add and subtract, multiply and divide.'), ('Balance', 'Doing the same to both sides of an equation keeps it balanced.')]
T = [
 dict(name='Forming Linear Equations',
  beats=[('An equation says two things are equal. On a beam balance, a 5 kg mass and a bag of mass x kg balance 12 kg. We write x + 5 = 12. The letter x is the unknown. A linear equation has the unknown to the power 1 only.', 'Equation from a balance', ['bag x + 5 kg = 12 kg', 'x + 5 = 12', 'x is the unknown', 'balance: both sides equal']),
         ('We can form equations from sentences. "Three times a number, plus 4, is 19" gives 3n + 4 = 19. "Wanjiku has x sweets; after buying 6 more she has 15" gives x + 6 = 15. Choose a letter, write each part in symbols and use = for "is" or "gives".', 'From sentences', ['3n + 4 = 19', 'x + 6 = 15', 'is, gives, equals: =', 'one unknown letter'])],
  prac=[('A number n plus 9 is 25. Which equation? Type n+9=25 or n-9=25.', 'n+9=25', 'Plus means add.', ['n + 9 = 25']), ('Five times a number m is 40. Type the equation like 5m=40.', '5m=40', '5 times m.', ['5m = 40']), ('Halima had y shillings, spent 50 and has 120. Type the equation like y-50=120.', 'y-50=120', 'Spent means subtract.', ['y − 50 = 120']), ('Twice a number plus 3 is 17. Type the equation like 2x+3=17.', '2x+3=17', 'Twice x is 2x.', ['2x + 3 = 17'])],
  rev=('ul', 'How do we form linear equations?', ['Choose a <b>letter</b> for the unknown.', 'Write each part in <b>symbols</b>.', 'Use <b>=</b> for "is", "gives" or "balances".'], False),
  ex=('A tailor uses 3 m of cloth for each dress and has 4 m left after making d dresses from 22 m. Form an equation. (2 marks)', '3d + 4 = 22.'),
  quiz=[('m', '"A number x increased by 6 is 20" is:', 'x + 6 = 20', ['6x = 20', 'x − 6 = 20', 'x + 20 = 6']), ('m', 'In 3x + 1 = 10 the unknown is:', 'x', ['3', '1', '10']), ('t', 'An equation has an equals sign.', True)]),
 dict(name='Solving Linear Equations',
  beats=[('To solve an equation, keep it balanced: whatever we do to one side we do to the other. Use the inverse operation. For x + 5 = 12, subtract 5 from both sides: x = 7. For x − 4 = 9, add 4: x = 13. Check by putting the answer back: 7 + 5 = 12.', 'Add and subtract', ['x + 5 = 12', 'subtract 5 both sides', 'x = 7', 'check: 7 + 5 = 12']),
         ('For 3x = 21, divide both sides by 3 to get x = 7. For x/4 = 5, multiply both sides by 4 to get x = 20. For two steps like 2x + 3 = 15: subtract 3 to get 2x = 12, then divide by 2 to get x = 6.', 'Multiply, divide, two steps', ['3x = 21 → x = 7', 'x/4 = 5 → x = 20', '2x + 3 = 15', '2x = 12, x = 6'])],
  prac=[('Solve x + 8 = 15.', '7', 'Subtract 8.', ['x = 7']), ('Solve 4x = 36.', '9', 'Divide by 4.', ['x = 9']), ('Solve 2x − 5 = 11.', '8', 'Add 5, then divide by 2.', ['2x = 16', 'x = 8']), ('Solve x/3 + 2 = 6.', '12', 'Subtract 2, then multiply by 3.', ['x/3 = 4', 'x = 12'])],
  rev=('ol', 'How do we solve a linear equation?', ['Do the <b>same to both sides</b>.', 'Use the <b>inverse operation</b>.', 'Remove the added or subtracted number <b>first</b>, then divide or multiply.', '<b>Check</b> by substituting the answer.'], False),
  ex=('Solve 5x − 7 = 18. (3 marks)', '5x = 25; x = 5.'),
  worked=[('Solve x + 9 = 20.', [('x + 9 − 9 = 20 − 9', 'Subtract 9 from both sides.'), ('x = 11', 'Simplify.'), ('Check: 11 + 9 = 20', 'It balances.')], 'x = 11'),
          ('Solve 3x + 4 = 19.', [('3x = 19 − 4', 'Subtract 4 from both sides.'), ('3x = 15', 'Simplify.'), ('x = 15 ÷ 3', 'Divide both sides by 3.'), ('x = 5', 'The answer.')], 'x = 5'),
          ('Solve 4x − 6 = 2x + 8.', [('4x − 2x = 8 + 6', 'Collect x terms on one side.'), ('2x = 14', 'Simplify.'), ('x = 7', 'Divide by 2.')], 'x = 7')],
  quiz=[('m', 'Solve x − 6 = 10.', 'x = 16', ['x = 4', 'x = 60', 'x = 6']), ('m', 'Solve 5x = 45.', 'x = 9', ['x = 40', 'x = 50', 'x = 225']), ('t', 'To solve x + 3 = 8 we subtract 3 from both sides.', True)]),
 dict(name='Linear Equations in Real Life',
  beats=[('Read the problem, choose a letter, form the equation, solve, then answer in words. A boy buys 3 exercise books at the same price and pays with Sh 100. He gets Sh 25 change. Let the price be b: 100 − 3b = 25, so 3b = 75 and b = Sh 25.', 'Shopping problem', ['3 books, pays Sh 100', 'change Sh 25', '100 − 3b = 25', 'b = Sh 25']),
         ('Ages and sharing also give equations. Achieng is 4 years older than Baraka and their ages add to 28. Let Baraka be x. Then x + (x + 4) = 28, so 2x + 4 = 28, 2x = 24 and x = 12. Baraka is 12 and Achieng is 16.', 'Age problem', ['Baraka x, Achieng x + 4', 'x + x + 4 = 28', '2x = 24', 'x = 12, Achieng 16'])],
  prac=[('A number doubled and then increased by 7 gives 25. Find the number.', '9', '2x + 7 = 25.', ['2x = 18', 'x = 9']), ('Three bags of rice weigh 45 kg altogether. Find the mass of one bag (kg).', '15', '3x = 45.', ['x = 15']), ('Otieno has Sh x. After earning Sh 150 he has Sh 420. Find x.', '270', 'x + 150 = 420.', ['x = 270']), ('A rectangle has width 5 cm and perimeter 30 cm. Find its length (cm).', '10', '2l + 10 = 30.', ['2l = 20', 'l = 10'])],
  rev=('ol', 'How do we use linear equations to solve problems?', ['<b>Read</b> the problem and choose a letter.', '<b>Form</b> the equation.', '<b>Solve</b> it.', '<b>Answer</b> in words and check.'], True),
  ex=('Kamau is 5 times as old as his son. In 10 years the sum of their ages is 80. Find the sons age now. (4 marks)', 'Let the son be x: x + 5x + 20 = 80; 6x = 60; x = 10.'),
  quiz=[('m', 'Three times a number is 27. The number is:', '9', ['24', '81', '30']), ('m', 'If 2x + 5 = 17 then x =', '6', ['11', '22', '5']), ('t', 'We should check an answer by substituting it back.', True)])
]
GAME = [('A statement that two expressions are equal', 'equation'), ('The letter whose value we want to find', 'unknown'), ('To find the value that makes it true', 'solve'), ('The operation that undoes another', 'inverse operation')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
