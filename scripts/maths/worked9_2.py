"""Worked examples for Grade 9 Mathematics, strand 2 (Algebra): matrices, straight lines, inequalities."""
WORKED = {}

# ---------------- 2.1 Matrices (matrices are written row by row with rows separated by semicolons)
WORKED[('2-1', 2)] = [
 ('State the order of the matrix with rows (3 5 7) and (2 4 6).', [('Count the rows: 2', 'Rows run across.'), ('Count the columns: 3', 'Columns run down.'), ('Order = rows × columns = 2 × 3', 'Rows are always named first.')], '2 × 3'),
 ('A matrix has rows (1 2), (3 4) and (5 6). State its order and the number of elements.', [('Rows = 3 and columns = 2', 'Count.'), ('Order = 3 × 2', 'Rows by columns.'), ('Elements = 3 × 2 = 6', 'Rows times columns.')], 'Order 3 × 2 with 6 elements'),
 ('A shop records sales of 4 items on 5 days in a table of numbers. State the order of the matrix and name a matrix with the same order.', [('4 items give 4 rows if each item is a row', 'Pick rows and columns.'), ('5 days give 5 columns', 'One column for each day.'), ('Order = 4 × 5', 'Rows by columns.'), ('A matrix with 4 rows and 5 columns has the same order', 'Same order means the same rows and columns.')], '4 × 5')]
WORKED[('2-1', 3)] = [
 ('In A with rows (2 5 8) and (1 4 9), write the element in row 1, column 3.', [('Go to row 1', 'First named number is the row.'), ('Move to column 3', 'Second number is the column.'), ('Element a₁₃ = 8', 'Read it off.')], '8'),
 ('In B with rows (3 7), (6 1) and (9 5), find b₂₁ and b₃₂.', [('b₂₁: row 2, column 1', 'Row first.'), ('Row 2 is (6 1), column 1 gives 6', 'Read.'), ('b₃₂: row 3, column 2', 'Row 3 is (9 5).'), ('Column 2 gives 5', 'Read.')], 'b₂₁ = 6 and b₃₂ = 5'),
 ('In C with rows (4 2 7) and (9 3 5), the element 3 is in which position? What is c₂₃ + c₁₂?', [('3 is in row 2, column 2', 'Find the row and column.'), ('c₂₃ = 5 (row 2, column 3)', 'Read.'), ('c₁₂ = 2 (row 1, column 2)', 'Read.'), ('c₂₃ + c₁₂ = 5 + 2 = 7', 'Add.')], 'Position (2, 2); sum = 7')]
WORKED[('2-1', 4)] = [
 ('Can A (order 2 × 3) be added to B (order 2 × 3)?', [('Orders are 2 × 3 and 2 × 3', 'Compare.'), ('They are the same', 'Same rows and same columns.'), ('So addition is possible', 'Only matrices of the same order can be added.')], 'Yes'),
 ('Can P (2 × 3) be subtracted from Q (3 × 2)?', [('Orders are 2 × 3 and 3 × 2', 'Compare.'), ('The rows and columns differ', 'Not the same order.'), ('So subtraction is not possible', 'Elements would not match up.')], 'No'),
 ('Which pairs can be added: A (2 × 2), B (2 × 3), C (2 × 2), D (3 × 2)? Give the order of each sum.', [('A and C both 2 × 2', 'Same order.'), ('Sum A + C has order 2 × 2', 'The order stays the same.'), ('B (2 × 3) and D (3 × 2) differ', 'Not possible.'), ('A with B or D differ', 'Not possible.')], 'Only A + C, order 2 × 2')]
WORKED[('2-1', 5)] = [
 ('Add (2 3 ; 1 4) and (5 1 ; 2 0), where rows are separated by a semicolon.', [('Add the elements in the same positions', 'Matching positions.'), ('Row 1: 2 + 5 = 7 and 3 + 1 = 4', 'First row.'), ('Row 2: 1 + 2 = 3 and 4 + 0 = 4', 'Second row.')], '(7 4 ; 3 4)'),
 ('Subtract (6 5 ; 3 8) − (2 1 ; 4 3).', [('Subtract matching elements', 'Position by position.'), ('Row 1: 6 − 2 = 4 and 5 − 1 = 4', 'First row.'), ('Row 2: 3 − 4 = −1 and 8 − 3 = 5', 'Second row.')], '(4 4 ; −1 5)'),
 ('Find X if X + (3 −1 ; 2 5) = (7 4 ; 1 9).', [('X = (7 4 ; 1 9) − (3 −1 ; 2 5)', 'Subtract the known matrix from both sides.'), ('Row 1: 7 − 3 = 4 and 4 − (−1) = 5', 'First row.'), ('Row 2: 1 − 2 = −1 and 9 − 5 = 4', 'Second row.')], 'X = (4 5 ; −1 4)')]
WORKED[('2-1', 6)] = [
 ('Multiply (2 3) by the column (4 ; 5).', [('Row × column: first × first + second × second', 'Multiply along the row and down the column.'), ('2 × 4 + 3 × 5', 'Pair them.'), ('= 8 + 15 = 23', 'Add.')], '(23)'),
 ('Multiply (1 2 ; 3 4) by (5 6 ; 7 8).', [('Row 1 × column 1: 1 × 5 + 2 × 7 = 19', 'Top left.'), ('Row 1 × column 2: 1 × 6 + 2 × 8 = 22', 'Top right.'), ('Row 2 × column 1: 3 × 5 + 4 × 7 = 43', 'Bottom left.'), ('Row 2 × column 2: 3 × 6 + 4 × 8 = 50', 'Bottom right.')], '(19 22 ; 43 50)'),
 ('Multiply (3 1 ; 2 5) by the identity matrix (1 0 ; 0 1).', [('Row 1 × column 1: 3 × 1 + 1 × 0 = 3', 'Top left.'), ('Row 1 × column 2: 3 × 0 + 1 × 1 = 1', 'Top right.'), ('Row 2 × column 1: 2 × 1 + 5 × 0 = 2', 'Bottom left.'), ('Row 2 × column 2: 2 × 0 + 5 × 1 = 5', 'Bottom right.')], '(3 1 ; 2 5), the same matrix')]
WORKED[('2-1', 7)] = [
 ('Find the determinant of (3 2 ; 1 4).', [('For (a b ; c d) the determinant is ad − bc', 'Formula.'), ('a = 3, b = 2, c = 1, d = 4', 'Read the elements.'), ('3 × 4 − 2 × 1 = 12 − 2', 'Substitute.'), ('= 10', 'Determinant.')], '10'),
 ('Find the inverse of (3 2 ; 1 4).', [('Determinant = 3 × 4 − 2 × 1 = 10', 'Find it first.'), ('Swap a and d, change the signs of b and c: (4 −2 ; −1 3)', 'The adjoint.'), ('Divide every element by 10', 'Multiply by 1/10.'), ('Inverse = 1/10 (4 −2 ; −1 3)', 'Write it.')], '1/10 × (4 −2 ; −1 3)'),
 ('Show that (2 1 ; 4 2) has no inverse, then find the inverse of (5 2 ; 7 3).', [('(2 1 ; 4 2): 2 × 2 − 1 × 4 = 0', 'The determinant is zero.'), ('A zero determinant means no inverse', 'It is singular.'), ('(5 2 ; 7 3): 5 × 3 − 2 × 7 = 1', 'The determinant is 1.'), ('Inverse = 1/1 (3 −2 ; −7 5) = (3 −2 ; −7 5)', 'Swap and change signs.')], 'No inverse; the inverse is (3 −2 ; −7 5)')]

# ---------------- 2.2 Equations of a straight line
WORKED[('2-2', 1)] = [
 ('A road rises 3 m for every 12 m along the ground. Find its gradient.', [('Gradient = vertical change ÷ horizontal change', 'Rise over run.'), ('= 3 ÷ 12', 'Substitute.'), ('= 1/4', 'Simplify.')], '1/4'),
 ('A roof rises 2.4 m over a horizontal distance of 4 m. Find its gradient as a decimal.', [('Gradient = rise ÷ run', 'Formula.'), ('= 2.4 ÷ 4', 'Substitute.'), ('= 0.6', 'Divide.')], '0.6'),
 ('A ladder reaches 6 m up a wall and its foot is 2 m from the wall. Find the gradient of the ladder.', [('Vertical change = 6 m', 'Rise.'), ('Horizontal change = 2 m', 'Run.'), ('Gradient = 6 ÷ 2', 'Rise over run.'), ('= 3', 'Divide.')], '3')]
WORKED[('2-2', 2)] = [
 ('Find the gradient of the line through A(1, 2) and B(3, 8).', [('m = (y₂ − y₁) ÷ (x₂ − x₁)', 'Formula.'), ('= (8 − 2) ÷ (3 − 1)', 'Substitute.'), ('= 6 ÷ 2 = 3', 'Divide.')], '3'),
 ('Find the gradient of the line through P(−2, 5) and Q(4, −1).', [('m = (−1 − 5) ÷ (4 − (−2))', 'Substitute, careful with signs.'), ('= −6 ÷ 6', 'Simplify the top and bottom.'), ('= −1', 'Divide. A downward slope is negative.')], '−1'),
 ('A line passes through (−3, −4) and (5, 0). Find its gradient and say whether it slopes up or down.', [('m = (0 − (−4)) ÷ (5 − (−3))', 'Substitute.'), ('= 4 ÷ 8', 'Simplify.'), ('= 1/2', 'Positive, so the line slopes upwards.')], '1/2, sloping upwards')]
WORKED[('2-2', 3)] = [
 ('Find the equation of the line through (1, 2) and (3, 8).', [('Gradient m = (8 − 2) ÷ (3 − 1) = 3', 'First the gradient.'), ('y − 2 = 3(x − 1)', 'Use y − y₁ = m(x − x₁).'), ('y − 2 = 3x − 3', 'Expand.'), ('y = 3x − 1', 'Add 2.')], 'y = 3x − 1'),
 ('Find the equation of the line through (0, 4) and (2, 0).', [('m = (0 − 4) ÷ (2 − 0) = −2', 'Gradient.'), ('The line crosses the y-axis at (0, 4), so c = 4', 'Read the intercept.'), ('y = −2x + 4', 'Use y = mx + c.')], 'y = −2x + 4'),
 ('Find the equation of the line through (−1, 3) and (3, 11).', [('m = (11 − 3) ÷ (3 − (−1)) = 8 ÷ 4 = 2', 'Gradient.'), ('y − 3 = 2(x − (−1))', 'Use the first point.'), ('y − 3 = 2x + 2', 'Expand.'), ('y = 2x + 5', 'Add 3. Check with (3, 11): 2(3) + 5 = 11.')], 'y = 2x + 5')]
WORKED[('2-2', 4)] = [
 ('Find the equation of the line with gradient 2 passing through (1, 5).', [('y − 5 = 2(x − 1)', 'y − y₁ = m(x − x₁).'), ('y − 5 = 2x − 2', 'Expand.'), ('y = 2x + 3', 'Add 5.')], 'y = 2x + 3'),
 ('Find the equation of the line with gradient −3 through (2, 1).', [('y − 1 = −3(x − 2)', 'Substitute.'), ('y − 1 = −3x + 6', 'Expand.'), ('y = −3x + 7', 'Add 1.')], 'y = −3x + 7'),
 ('A line has gradient 1/2 and passes through (4, −3). Find its equation.', [('y − (−3) = 1/2 (x − 4)', 'Substitute.'), ('y + 3 = 1/2 x − 2', 'Expand.'), ('y = 1/2 x − 5', 'Subtract 3. Check (4, −3): 2 − 5 = −3.')], 'y = 1/2 x − 5')]
WORKED[('2-2', 5)] = [
 ('Write 2y = 6x + 4 in the form y = mx + c and state m and c.', [('Divide every term by 2', 'Make the coefficient of y equal to 1.'), ('y = 3x + 2', 'Result.'), ('m = 3 and c = 2', 'Gradient and y-intercept.')], 'y = 3x + 2; m = 3, c = 2'),
 ('Write 3x + y = 7 in the form y = mx + c.', [('Subtract 3x from both sides', 'Isolate y.'), ('y = −3x + 7', 'Result.'), ('m = −3 and c = 7', 'Read off.')], 'y = −3x + 7'),
 ('Write 4x − 2y = 10 in the form y = mx + c.', [('Subtract 4x: −2y = −4x + 10', 'Move the x term.'), ('Divide by −2: y = 2x − 5', 'Divide every term, signs change.'), ('m = 2 and c = −5', 'Read off.')], 'y = 2x − 5')]
WORKED[('2-2', 6)] = [
 ('The cost C (Ksh) of hiring a hall is C = 500n + 2 000 for n hours. State what 500 and 2 000 mean.', [('Compare with y = mx + c', 'Match the parts.'), ('m = 500: the cost rises by Ksh 500 per hour', 'The gradient is the rate.'), ('c = 2 000: the fixed charge before any hours', 'The starting value.')], 'Rate Ksh 500 per hour; fixed charge Ksh 2 000'),
 ('Using C = 500n + 2 000, find the cost of 6 hours.', [('Substitute n = 6', 'Put the hours in.'), ('C = 500 × 6 + 2 000', 'Multiply first.'), ('= 3 000 + 2 000 = 5 000', 'Add.')], 'Ksh 5 000'),
 ('A taxi charges y = 60x + 100 shillings for x km. How far can a passenger go for Ksh 700?', [('Put y = 700: 700 = 60x + 100', 'Substitute the cost.'), ('600 = 60x', 'Subtract 100.'), ('x = 10', 'Divide by 60.')], '10 km')]
WORKED[('2-2', 7)] = [
 ('Find the x and y intercepts of y = 2x + 6.', [('y-intercept: put x = 0, then y = 6', 'Where the line crosses the y-axis.'), ('x-intercept: put y = 0, so 0 = 2x + 6', 'Where it crosses the x-axis.'), ('2x = −6, so x = −3', 'Solve.')], 'x-intercept −3, y-intercept 6'),
 ('Find the intercepts of 3x + 4y = 12.', [('x = 0: 4y = 12, so y = 3', 'y-intercept.'), ('y = 0: 3x = 12, so x = 4', 'x-intercept.'), ('The line passes through (4, 0) and (0, 3)', 'Two points to draw it.')], 'x-intercept 4, y-intercept 3'),
 ('Find the intercepts of 2y − 5x = 10.', [('x = 0: 2y = 10, so y = 5', 'y-intercept.'), ('y = 0: −5x = 10', 'Substitute y = 0.'), ('x = −2', 'Divide by −5.')], 'x-intercept −2, y-intercept 5')]

# ---------------- 2.3 Linear inequalities
WORKED[('2-3', 1)] = [
 ('Solve x + 5 > 9.', [('x + 5 > 9', 'Start.'), ('x > 9 − 5', 'Subtract 5 from both sides.'), ('x > 4', 'Solution.')], 'x > 4'),
 ('Solve 3x − 2 ≤ 10.', [('3x ≤ 10 + 2', 'Add 2.'), ('3x ≤ 12', 'Simplify.'), ('x ≤ 4', 'Divide by 3, the sign stays.')], 'x ≤ 4'),
 ('Solve 5 − 2x < 11.', [('−2x < 11 − 5', 'Subtract 5.'), ('−2x < 6', 'Simplify.'), ('x > −3', 'Divide by −2, so the sign turns around.')], 'x > −3')]
WORKED[('2-3', 2)] = [
 ('Solve the compound inequality 2 < x + 1 < 6.', [('Subtract 1 from every part', 'Do the same to all three parts.'), ('2 − 1 < x < 6 − 1', 'Work out each.'), ('1 < x < 5', 'Solution.')], '1 < x < 5'),
 ('Solve −3 ≤ 2x + 1 < 9.', [('Subtract 1: −4 ≤ 2x < 8', 'Remove the 1 from the middle.'), ('Divide by 2: −2 ≤ x < 4', 'Divide every part.')], '−2 ≤ x < 4'),
 ('Solve the pair 3x − 1 > 5 and x + 4 ≤ 9 together and list the integers.', [('3x > 6, so x > 2', 'First inequality.'), ('x ≤ 5', 'Second inequality.'), ('2 < x ≤ 5', 'Both together.'), ('Integers: 3, 4, 5', 'Whole numbers in the range.')], '2 < x ≤ 5; integers 3, 4, 5')]
WORKED[('2-3', 3)] = [
 ('Show x > 2 on a number line.', [('Draw a line and mark 2', 'Start at the boundary.'), ('Open circle at 2', 'x is not equal to 2.'), ('Draw a line with an arrow to the right', 'Numbers greater than 2.')], 'Open circle at 2 with an arrow to the right'),
 ('Show x ≤ −1 on a number line.', [('Mark −1', 'Boundary.'), ('Closed (filled) circle at −1', 'x can be equal to −1.'), ('Draw a line with an arrow to the left', 'Numbers smaller than −1.')], 'Closed circle at −1 with an arrow to the left'),
 ('Show −2 < x ≤ 3 on a number line.', [('Mark −2 and 3', 'Both boundaries.'), ('Open circle at −2', 'Not included.'), ('Closed circle at 3', 'Included.'), ('Join the two circles with a thick line', 'All numbers in between.')], 'Open circle at −2, closed circle at 3, joined')]
WORKED[('2-3', 4)] = [
 ('Show the region y > 2 on the Cartesian plane.', [('Draw the boundary line y = 2', 'Replace the sign with equals.'), ('Use a broken line', '> does not include the line.'), ('Shade above the line', 'y is greater than 2.')], 'Broken line y = 2 with the region above shaded'),
 ('Show y ≤ x + 1.', [('Boundary y = x + 1 through (0, 1) and (−1, 0)', 'Two points.'), ('Solid line', '≤ includes the line.'), ('Test (0, 0): 0 ≤ 1 is true', 'Choose a test point.'), ('Shade the side containing (0, 0)', 'That is the wanted region.')], 'Solid line with the region below shaded'),
 ('Show x + y < 4 and y > 0 together.', [('Line x + y = 4 through (4, 0) and (0, 4), broken', 'First boundary.'), ('Test (0, 0): 0 < 4 is true, shade the side with the origin', 'First region.'), ('y > 0: broken line on the x-axis, shade above', 'Second region.'), ('The wanted region is where the shadings overlap', 'Both true.')], 'The overlap below x + y = 4 and above the x-axis')]
WORKED[('2-3', 5)] = [
 ('A bus carries at most 50 passengers. 18 are on board. How many more can get on?', [('Let n be the number who can get on', 'Choose a letter.'), ('18 + n ≤ 50', 'At most means less than or equal.'), ('n ≤ 32', 'Subtract 18.')], 'At most 32 more'),
 ('Ann has Ksh 500. A pen costs Ksh 40 and she must keep Ksh 100. How many pens can she buy at most?', [('40p + 100 ≤ 500', 'Money spent plus money kept.'), ('40p ≤ 400', 'Subtract 100.'), ('p ≤ 10', 'Divide by 40.')], '10 pens'),
 ('A rectangle has length (x + 4) cm and width 3 cm. Its perimeter must be less than 30 cm. Find x.', [('Perimeter = 2(x + 4 + 3) = 2x + 14', 'Write the perimeter.'), ('2x + 14 < 30', 'Condition.'), ('2x < 16', 'Subtract 14.'), ('x < 8', 'Divide by 2.')], 'x < 8')]
