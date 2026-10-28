"""Grade 8 Mathematics 2.2 Linear Equations (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *

ID, TITLE = '2-2', 'Linear Equations'
KIQ = ['How do we use linear equations in real life situations?']
OUT = [('a', 'Solve linear equations in one unknown'), ('b', 'Form linear equations from real life situations and solve them'), ('c', 'Solve simultaneous linear equations by elimination'), ('d', 'Apply linear equations in real life situations')]
GLOSS = [('Equation', 'A statement that two expressions are equal, with an equals sign.'), ('Unknown', 'The letter whose value we want to find.'), ('Linear equation', 'An equation in which the unknown has power 1, such as 2x + 3 = 11.'), ('Solution', 'The value of the unknown that makes the equation true.'), ('Inverse operation', 'The operation that undoes another: + and −, × and ÷.'),
         ('Simultaneous equations', 'Two equations with two unknowns that are solved together.'), ('Elimination', 'Adding or subtracting equations to remove one unknown.')]
T = [
 dict(name='Solving Linear Equations',
  beats=[('An equation is like a balance. Whatever we do to one side we must do to the other. To solve x + 5 = 12, subtract 5 from both sides. Then x equals 7. Check: 7 plus 5 is 12, so the answer is correct.', 'Keep the balance', ['x + 5 = 12', 'subtract 5 from both sides', 'x = 7', 'check: 7 + 5 = 12']),
         ('Use the inverse operation. To solve 3x − 4 = 11, add 4 to both sides: 3x = 15. Then divide both sides by 3: x = 5. When the unknown is on both sides, collect it on one side: 5x − 3 = 2x + 9 becomes 3x = 12, so x = 4.', 'Two steps', ['3x − 4 = 11', '3x = 15', 'x = 5', '5x − 3 = 2x + 9, x = 4'])],
  prac=[('Solve x + 5 = 12.', '7', 'Subtract 5.', ['x = 7']), ('Solve 3x − 4 = 11.', '5', 'Add 4, divide by 3.', ['x = 5']), ('Solve 5x − 3 = 2x + 9.', '4', 'Collect x terms.', ['3x = 12; x = 4']), ('Solve x/4 = 6.', '24', 'Multiply by 4.', ['24'])],
  rev=('ol', 'How do we solve linear equations in one unknown?', ['Do the <b>same</b> thing to <b>both sides</b>.', 'Use <b>inverse operations</b> to get the unknown alone.', 'Collect the unknown terms on <b>one side</b>.', '<b>Check</b> by substituting your answer.'], False),
  ex=('Solve 4x + 3 = 2x + 11. (3 marks)', '2x = 8, x = 4.'),
  quiz=[('m', 'Solve x − 6 = 10:', 'x = 16', ['x = 4', 'x = 60', 'x = −4']), ('m', 'Solve 2x = 18:', 'x = 9', ['x = 36', 'x = 16', 'x = 20']), ('t', 'We do the same operation on both sides of an equation.', True)]),
 dict(name='Forming and Solving Equations',
  beats=[('Many problems can be written as equations. Let the unknown be x. "I think of a number, multiply by 3 and add 4. The answer is 19." Write 3x + 4 = 19. Subtract 4: 3x = 15. Divide by 3: x = 5. The number is 5.', 'Number puzzles', ['3x + 4 = 19', '3x = 15', 'x = 5', 'the number is 5']),
         ('Another problem. A mother is 3 times as old as her son. Together they are 48 years. Let the son be x. Then x + 3x = 48, so 4x = 48 and x = 12. The son is 12 years and the mother is 36 years.', 'Ages', ['son x, mother 3x', 'x + 3x = 48', '4x = 48, x = 12', 'mother = 36'])],
  prac=[('A number is multiplied by 3 and 4 is added to give 19. Find the number.', '5', '3x + 4 = 19.', ['x = 5']), ('A mother is 3 times as old as her son. Together they are 48. How old is the son?', '12', 'x + 3x = 48.', ['12']), ('The sum of x and x + 5 is 21. Find x.', '8', '2x + 5 = 21.', ['x = 8']), ('A pen costs x and a book costs x + 20. Together they cost 70. Find x.', '25', '2x + 20 = 70.', ['x = 25'])],
  rev=('ol', 'How do we form linear equations from real life situations?', ['Let a <b>letter</b> stand for the unknown.', 'Write the information as an <b>equation</b>.', '<b>Solve</b> the equation.', 'Answer in <b>words</b> and check.'], False),
  ex=('The sum of three consecutive numbers is 33. Form an equation and find the numbers. (3 marks)', 'x + (x + 1) + (x + 2) = 33; 3x + 3 = 33; x = 10; numbers 10, 11, 12.'),
  quiz=[('m', 'Twice a number plus 3 is 11. The number is:', '4', ['5', '7', '8']), ('m', 'x + (x + 2) = 14 gives x =', '6', ['7', '5', '8']), ('t', 'Word problems can be written as equations.', True)]),
 dict(name='Simultaneous Equations by Elimination',
  beats=[('Simultaneous equations have two unknowns, x and y. To solve by elimination, make the coefficients of one letter the same and add or subtract the equations to remove it. For x + y = 7 and x − y = 3, add them: 2x = 10 so x = 5.', 'Eliminate y', ['x + y = 7', 'x − y = 3', 'add: 2x = 10, x = 5', '5 + y = 7, y = 2']),
         ('Sometimes you must multiply first. For 2x + y = 11 and x + y = 7, subtract the second from the first: x = 4. Then 4 + y = 7 gives y = 3. Check in both equations: 2(4) + 3 = 11 and 4 + 3 = 7. Both are true.', 'Subtract to eliminate', ['2x + y = 11', 'x + y = 7', 'subtract: x = 4', 'y = 3'])],
  prac=[('Solve x + y = 7 and x − y = 3. Give x.', '5', 'Add the equations.', ['x = 5']), ('Solve x + y = 7 and x − y = 3. Give y.', '2', '5 + y = 7.', ['y = 2']), ('Solve 2x + y = 11 and x + y = 7. Give x.', '4', 'Subtract.', ['x = 4']), ('Solve 3x + 2y = 12 and x + 2y = 8. Give y.', '3', 'Subtract: 2x = 4, x = 2.', ['x = 2; y = 3'])],
  rev=('ol', 'How do we solve simultaneous equations by elimination?', ['Make the coefficients of one letter <b>equal</b>.', '<b>Add</b> (if signs differ) or <b>subtract</b> (if signs are the same) to eliminate it.', 'Solve for the remaining letter.', '<b>Substitute</b> to find the other letter and check.'], False),
  ex=('Solve x + y = 10 and x − y = 4. (3 marks)', 'Add: 2x = 14, x = 7; y = 3.'),
  quiz=[('m', 'If x + y = 9 and x − y = 1, then x =', '5', ['4', '8', '10']), ('m', 'To eliminate y in x + y = 6 and x − y = 2 we:', 'add', ['multiply only', 'divide', 'ignore']), ('t', 'Simultaneous equations have two unknowns.', True)]),
 dict(name='Applying Linear Equations',
  beats=[('Linear equations help in daily life. At a shop, 2 exercise books and 1 pen cost Ksh 110, and 1 book and 1 pen cost Ksh 70. Let book be b and pen be p. Subtract: b = 40, so a pen costs Ksh 30. Check: 2(40) + 30 = 110.', 'Shop prices', ['2b + p = 110', 'b + p = 70', 'subtract: b = 40', 'p = 30']),
         ('Another example. A taxi charges a fixed fee of Ksh 100 plus Ksh 50 per kilometre. The fare for a trip is 100 + 50k. A fare of Ksh 400 gives 100 + 50k = 400, so 50k = 300 and k = 6 kilometres. Equations help us plan and decide.', 'Taxi fare', ['fare = 100 + 50k', '100 + 50k = 400', '50k = 300', 'k = 6 km'])],
  prac=[('2 books and 1 pen cost Ksh 110; 1 book and 1 pen cost Ksh 70. Find the cost of a book in Ksh.', '40', 'Subtract.', ['40']), ('Taxi fare = 100 + 50k. Find k when the fare is Ksh 400.', '6', '50k = 300.', ['6']), ('Mary has Ksh 20 more than Jane. Together they have Ksh 100. How much has Jane?', '40', 'x + x + 20 = 100.', ['40']), ('A rectangle has perimeter 36 cm and length 10 cm. Find its width in cm.', '8', '2(10 + w) = 36.', ['8'])],
  rev=('ul', 'How do we use linear equations in real life situations?', ['In <b>shopping</b>: finding prices of items from totals.', 'In <b>transport and wages</b>: fare = fixed charge + rate × distance.', 'In <b>measurement</b>: finding unknown lengths from perimeter.', 'Always <b>define the letters</b>, form the equation, solve and <b>check</b>.'], True),
  ex=('3 pens and 2 books cost Ksh 190; 1 pen and 2 books cost Ksh 130. Find the cost of one pen. (3 marks)', 'Subtract: 2 pens = 60, one pen costs Ksh 30.'),
  quiz=[('m', 'A fare is Ksh 100 + Ksh 50 per km. For 4 km the fare is:', 'Ksh 300', ['Ksh 200', 'Ksh 250', 'Ksh 350']), ('m', 'If 2 books cost Ksh 80, one book costs:', 'Ksh 40', ['Ksh 160', 'Ksh 20', 'Ksh 80']), ('t', 'We should check the answer in the original problem.', True)])
]
GAME = [('A statement that two expressions are equal', 'equation'), ('The letter whose value we find', 'unknown'), ('The value that makes an equation true', 'solution'), ('Two equations with two unknowns', 'simultaneous equations')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
