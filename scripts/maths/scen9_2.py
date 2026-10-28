"""Grade 9 Mathematics real-life scenario problems, strand 2 (Algebra): 2.1 matrices, 2.2 straight lines, 2.3 inequalities. Rows of a matrix are separated by a semicolon."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 2.1 Matrices
WORKED[('2-1', 1)] = [
 E('A shop sold sugar, flour and rice on Monday and Tuesday. Monday: 12, 20, 8 packets. Tuesday: 15, 18, 10 packets. Write the sales as a matrix.',
   ['Let each row be one item | Sugar, flour, rice.', 'Let each column be one day | Monday, Tuesday.', 'Sales = (12 15 ; 20 18 ; 8 10) | Rows separated by semicolons.', 'It has 3 rows and 2 columns | A rectangular array.'], '(12 15 ; 20 18 ; 8 10)'),
 E('Matatu fares (Ksh) from town A are 50 to Thika, 80 to Nyeri and 120 to Nakuru. Write the fares as a column matrix.',
   ['One fare for each town | Three numbers.', 'Write them in one column | Column matrix.', 'Fares = (50 ; 80 ; 120) | Rows separated by semicolons.', 'It has 3 rows and 1 column | Order 3 × 1.'], '(50 ; 80 ; 120)'),
 E('Amina scored 70, 65 and 80 in Maths, English and Science in Term 1 and 75, 60 and 85 in Term 2. Write her marks as a matrix with the terms as rows.',
   ['Row 1 is Term 1: 70, 65, 80 | Subjects as columns.', 'Row 2 is Term 2: 75, 60, 85 | Second term.', 'Marks = (70 65 80 ; 75 60 85) | Write the matrix.', 'It has 2 rows and 3 columns | Order 2 × 3.'], '(70 65 80 ; 75 60 85)')]
WORKED[('2-1', 2)] = [
 E('A bus company records the passengers of 4 buses for 5 days in a table of numbers. State the order of the matrix and the number of elements.',
   ['Buses are the rows: 4 | Count rows.', 'Days are the columns: 5 | Count columns.', 'Order = 4 × 5 | Rows first.', 'Elements = 4 × 5 = 20 | Rows times columns.'], 'Order 4 × 5 with 20 elements'),
 E('Marks of 6 pupils in 3 subjects are written with one row per subject. State the order.',
   ['One row for each of the 3 subjects | 3 rows.', 'One column for each of the 6 pupils | 6 columns.', 'Order = 3 × 6 | Rows by columns.', 'The matrix has 18 elements | 3 × 6.'], '3 × 6'),
 E('A matrix has 24 elements and 4 rows. How many columns does it have, and what is its order?',
   ['Elements = rows × columns | Formula.', '24 = 4 × columns | Substitute.', 'Columns = 24 ÷ 4 = 6 | Divide.', 'Order = 4 × 6 | Answer.'], '6 columns; order 4 × 6')]
WORKED[('2-1', 3)] = [
 E('The sales matrix is S = (12 15 ; 20 18 ; 8 10) with rows sugar, flour, rice and columns Monday, Tuesday. Find the flour sales on Tuesday.',
   ['Flour is row 2 | Second item.', 'Tuesday is column 2 | Second day.', 'Element s₂₂ | Row 2, column 2.', 's₂₂ = 18 packets | Read it off.'], '18 packets'),
 E('In the same matrix S, which position holds the rice sales on Monday and what is its value?',
   ['Rice is row 3 | Third item.', 'Monday is column 1 | First day.', 'Position (3, 1) | Row first.', 's₃₁ = 8 packets | Value.'], 'Position (3, 1) with value 8'),
 E('The fare matrix F = (50 70 ; 80 110 ; 120 160) has rows Thika, Nyeri, Nakuru and columns day and night. Find the night fare to Nyeri and the position of 120.',
   ['Nyeri is row 2; night is column 2 | Locate.', 'f₂₂ = 110 | Night fare.', '120 lies in row 3, column 1 | Search the matrix.', 'It is the day fare to Nakuru | Interpret.'], 'Ksh 110; position (3, 1)')]
WORKED[('2-1', 4)] = [
 E('Branch A and Branch B each record sales of 3 items over 2 days. Can the two sales matrices be added?',
   ['Branch A is 3 × 2 | Order of A.', 'Branch B is 3 × 2 | Order of B.', 'The orders are equal | Same rows and columns.', 'So addition is possible | The sum is also 3 × 2.'], 'Yes'),
 E('Stock S is a 2 × 3 matrix and prices P is a 1 × 3 matrix. Can S + P be found?',
   ['S has order 2 × 3 | Order.', 'P has order 1 × 3 | Order.', 'The number of rows differs | 2 and 1.', 'So S + P is not possible | Elements would not match.'], 'No'),
 E('A is 2 × 3 and B is 3 × 4. Can A × B and B × A be found? State the order of any product.',
   ['A × B: columns of A = 3 = rows of B | Compatible.', 'The product has order 2 × 4 | Rows of A by columns of B.', 'B × A: columns of B = 4, rows of A = 2 | Not equal.', 'So B × A is not possible | Answer.'], 'A × B is 2 × 4; B × A is not possible')]
WORKED[('2-1', 5)] = [
 E('Branch A sales are (12 15 ; 20 18) and Branch B sales are (10 8 ; 14 16). Find the total sales.',
   ['Add matching positions | Same order.', 'Row 1: 12 + 10 = 22 and 15 + 8 = 23 | First row.', 'Row 2: 20 + 14 = 34 and 18 + 16 = 34 | Second row.', 'Total = (22 23 ; 34 34) | Answer.'], '(22 23 ; 34 34)'),
 E('The opening stock is (50 40 ; 30 60) and the sales are (12 15 ; 20 18). Find the closing stock.',
   ['Subtract matching positions | Same order.', 'Row 1: 50 − 12 = 38 and 40 − 15 = 25 | First row.', 'Row 2: 30 − 20 = 10 and 60 − 18 = 42 | Second row.', 'Closing stock = (38 25 ; 10 42) | Answer.'], '(38 25 ; 10 42)'),
 E('A matatu carried X passengers each day. X + (3 2 ; 1 4) = (10 7 ; 6 9) gives the totals with the extra passengers. Find X.',
   ['X = (10 7 ; 6 9) − (3 2 ; 1 4) | Subtract from both sides.', 'Row 1: 10 − 3 = 7 and 7 − 2 = 5 | First row.', 'Row 2: 6 − 1 = 5 and 9 − 4 = 5 | Second row.', 'X = (7 5 ; 5 5) | Check: 7 + 3 = 10 and 5 + 2 = 7.'], 'X = (7 5 ; 5 5)')]
WORKED[('2-1', 6)] = [
 E('A trader sells pens at Ksh 50, books at Ksh 80 and rulers at Ksh 100. A customer buys 3 pens, 2 books and 1 ruler. Use matrix multiplication to find the bill.',
   ['Row (50 80 100) × column (3 ; 2 ; 1) | 1 × 3 times 3 × 1.', '50 × 3 + 80 × 2 + 100 × 1 | Row times column.', '= 150 + 160 + 100 | Multiply.', '= 410, so the bill is (410) | Add.'], 'Ksh 410'),
 E('Prices (40 60) are multiplied by the quantity matrix (5 3 ; 2 4) for two shops. Find the cost matrix.',
   ['Order: 1 × 2 times 2 × 2 gives 1 × 2 | Check compatibility.', 'First entry: 40 × 5 + 60 × 2 = 320 | Row times column 1.', 'Second entry: 40 × 3 + 60 × 4 = 360 | Row times column 2.', 'Costs = (320 360) | Answer.'], '(320 360)'),
 E('Find A × B where A = (2 1 ; 3 4) and B = (1 2 ; 0 1). Then multiply A by the identity (1 0 ; 0 1).',
   ['Row 1: 2 × 1 + 1 × 0 = 2 and 2 × 2 + 1 × 1 = 5 | First row.', 'Row 2: 3 × 1 + 4 × 0 = 3 and 3 × 2 + 4 × 1 = 10 | Second row.', 'A × B = (2 5 ; 3 10) | Product.', 'A × identity = A = (2 1 ; 3 4) | The identity leaves A unchanged.'], 'A × B = (2 5 ; 3 10)')]
WORKED[('2-1', 7)] = [
 E('The matrix (4 3 ; 2 5) is used to code a message. Find its determinant.',
   ['Determinant = ad − bc | Formula.', 'a = 4, b = 3, c = 2, d = 5 | Read the elements.', '4 × 5 − 3 × 2 = 20 − 6 | Substitute.', '= 14 | Determinant.'], '14'),
 E('Find the inverse of M = (3 1 ; 5 2).',
   ['Determinant = 3 × 2 − 1 × 5 = 1 | Find it first.', 'Swap a and d: 2 and 3 | Adjoint step 1.', 'Change signs of b and c: −1 and −5 | Adjoint step 2.', 'Inverse = (2 −1 ; −5 3), since 1/1 = 1 | Divide by 1.'], '(2 −1 ; −5 3)'),
 E('2 adult tickets and 1 child ticket cost Ksh 700. 5 adult and 3 child tickets cost Ksh 1 800. Find each price using an inverse matrix.',
   ['Equations: 2x + y = 7, 5x + 3y = 18 (in hundreds) | Set up.', 'Matrix A = (2 1 ; 5 3), det = 6 − 5 = 1 | Determinant.', 'Inverse = (3 −1 ; −5 2) | Swap and change signs.', 'x = 3 × 7 − 18 = 3; y = −5 × 7 + 2 × 18 = 1 | Multiply by (7 ; 18).', 'Adult Ksh 300, child Ksh 100 | Check: 600 + 100 = 700.'], 'Adult Ksh 300; child Ksh 100')]
WORKED[('2-1', 8)] = [
 E('A school records marks for 3 pupils (rows) in Maths and English (columns): (60 70 ; 80 50 ; 90 85). Use a matrix to find the total of each pupil.',
   ['Multiply by the column (1 ; 1) | A 3 × 2 times 2 × 1 gives 3 × 1.', 'Row 1: 60 + 70 = 130 | Pupil 1.', 'Row 2: 80 + 50 = 130; row 3: 90 + 85 = 175 | Others.', 'Totals = (130 ; 130 ; 175) | Answer.'], '(130 ; 130 ; 175)'),
 E('Two weeks of sales (Ksh) are (500 700) and (600 650). Find the two-week total and the average.',
   ['Add: (500 + 600, 700 + 650) | Matching positions.', '= (1 100 1 350) | Total.', 'Average = half of each | Multiply by 1/2.', '= (550 675) | Answer.'], 'Total (1 100 1 350); average (550 675)'),
 E('Explain, with a quick example, why matrices help a supermarket track 200 products over 12 months.',
   ['A matrix of order 200 × 12 stores every figure | One table.', 'Adding two matrices gives the totals of two shops | Same order.', 'Multiplying by prices gives the money values | One step.', 'So one operation replaces 2 400 separate sums | 200 × 12 = 2 400.'], '2 400 sums replaced by one matrix operation')]

# ---------------- 2.2 Equations of a straight line
WORKED[('2-2', 1)] = [
 E('A road in Naivasha rises 5 m over a horizontal distance of 100 m. Find its gradient as a decimal and as a percentage.',
   ['Gradient = rise ÷ run | Formula.', '= 5 ÷ 100 | Substitute.', '= 0.05 | Decimal.', '= 5% | Multiply by 100.'], '0.05 or 5%'),
 E('A wheelchair ramp rises 0.3 m over a horizontal distance of 3.6 m. Find its gradient as a fraction.',
   ['Gradient = 0.3 ÷ 3.6 | Rise over run.', '= 3 ÷ 36 | Multiply top and bottom by 10.', '= 1/12 | Simplify.', 'A gentle slope | Safe for wheelchairs.'], '1/12'),
 E('A matatu climbs 120 m in a distance of 3 km along the horizontal. Find the gradient.',
   ['3 km = 3 000 m | Same units.', 'Gradient = 120 ÷ 3 000 | Rise over run.', '= 0.04 | Divide.', '= 4% | As a percentage.'], '0.04')]
WORKED[('2-2', 2)] = [
 E('Water rises in a tank: at 1 hour the depth is 20 cm and at 4 hours it is 56 cm. Find the gradient and say what it means.',
   ['Points (1, 20) and (4, 56) | Time and depth.', 'm = (56 − 20) ÷ (4 − 1) | Formula.', '= 36 ÷ 3 = 12 | Divide.', 'The depth rises 12 cm every hour | Interpret.'], '12 cm per hour'),
 E('10 kg of maize costs Ksh 800 and 25 kg costs Ksh 1 850. Find the gradient and say what it means.',
   ['Points (10, 800) and (25, 1 850) | Mass and cost.', 'm = (1 850 − 800) ÷ (25 − 10) | Formula.', '= 1 050 ÷ 15 = 70 | Divide.', 'Each extra kg costs Ksh 70 | Interpret.'], 'Ksh 70 per kg'),
 E('The temperature is 15 °C at 2 hours and 3 °C at 8 hours after midnight on a cold night. Find the gradient.',
   ['Points (2, 15) and (8, 3) | Time and temperature.', 'm = (3 − 15) ÷ (8 − 2) | Formula.', '= −12 ÷ 6 = −2 | Divide.', 'It falls 2 °C every hour | Negative gradient.'], '−2 °C per hour')]
WORKED[('2-2', 3)] = [
 E('Hiring a hall for 1 hour costs Ksh 350 and for 3 hours Ksh 550. Find the equation of the cost y against hours x.',
   ['m = (550 − 350) ÷ (3 − 1) = 100 | Gradient.', 'y − 350 = 100(x − 1) | Point and gradient.', 'y = 100x + 250 | Expand.', 'Check: x = 3 gives 550 | Verify.'], 'y = 100x + 250'),
 E('A taxi charges Ksh 410 for 3 km and Ksh 760 for 8 km. Find the equation and the cost for 12 km.',
   ['m = (760 − 410) ÷ (8 − 3) = 70 | Gradient.', 'y − 410 = 70(x − 3) | Point and gradient.', 'y = 70x + 200 | Equation.', 'x = 12: 70 × 12 + 200 = 1 040 | Cost.'], 'y = 70x + 200; Ksh 1 040'),
 E('A cup of tea cools from 80 °C at 0 minutes to 30 °C at 10 minutes. Find the equation of temperature T against time t.',
   ['m = (30 − 80) ÷ (10 − 0) = −5 | Gradient.', 'c = 80 (value at t = 0) | Intercept.', 'T = −5t + 80 | Equation.', 'It reaches 55 °C at t = 5 | Check: −25 + 80.'], 'T = −5t + 80')]
WORKED[('2-2', 4)] = [
 E('An electricity bill rises Ksh 25 for each unit and is Ksh 300 for 4 units. Find the equation of the bill y for x units.',
   ['m = 25 and the point (4, 300) | Given.', 'y − 300 = 25(x − 4) | Point and gradient.', 'y = 25x − 100 + 300 | Expand.', 'y = 25x + 200 | Fixed charge Ksh 200.'], 'y = 25x + 200'),
 E('A candle burns down 2 cm every hour and is 14 cm tall after 3 hours. Find the height h after t hours and its original height.',
   ['m = −2 and the point (3, 14) | Given.', 'h − 14 = −2(t − 3) | Point and gradient.', 'h = −2t + 20 | Expand.', 'At t = 0 the height is 20 cm | Original height.'], 'h = −2t + 20; 20 cm'),
 E('A tank fills at 40 litres per minute and has 300 litres after 5 minutes. Find the equation of volume v at time t.',
   ['m = 40 and the point (5, 300) | Given.', 'v − 300 = 40(t − 5) | Point and gradient.', 'v = 40t + 100 | Expand.', 'It held 100 litres at the start | t = 0.'], 'v = 40t + 100')]
WORKED[('2-2', 5)] = [
 E('A school buys x pens at Ksh 3 and y pencils at Ksh 1, spending Ksh 12 in all: 3x + y = 12. Write y = mx + c and state m and c.',
   ['Subtract 3x from both sides | Isolate y.', 'y = −3x + 12 | Form y = mx + c.', 'm = −3: each pen means 3 fewer pencils | Gradient.', 'c = 12: with no pens, 12 pencils | Intercept.'], 'y = −3x + 12'),
 E('A line is 2y = 10x + 6. Write it as y = mx + c.',
   ['Divide every term by 2 | Make y alone.', 'y = 5x + 3 | Result.', 'm = 5 and c = 3 | Read off.', 'Check: x = 1 gives 2y = 16, y = 8 | 5 + 3.'], 'y = 5x + 3'),
 E('A data plan is 4x − 2y = 8. Write it as y = mx + c and find y when x = 5.',
   ['−2y = −4x + 8 | Subtract 4x.', 'y = 2x − 4 | Divide by −2.', 'm = 2 and c = −4 | Read off.', 'x = 5: y = 2 × 5 − 4 = 6 | Substitute.'], 'y = 2x − 4; y = 6')]
WORKED[('2-2', 6)] = [
 E('An M-Pesa agent earns y = 2x + 500 shillings a day from x transactions. State what 2 and 500 mean and find the earnings for 150 transactions.',
   ['m = 2: Ksh 2 for each transaction | Gradient.', 'c = 500: a fixed daily amount | Intercept.', 'y = 2 × 150 + 500 | Substitute.', '= 800 | Earnings.'], 'Ksh 800'),
 E('A fuel tank holds y = −4x + 60 litres after x hours of driving. When is it empty?',
   ['m = −4: 4 litres used per hour | Gradient.', 'c = 60: full tank at the start | Intercept.', 'Put y = 0: 0 = −4x + 60 | Empty.', 'x = 15 hours | Solve.'], '15 hours'),
 E('Plan A costs y = 3x + 20 and plan B costs y = 5x + 10. For how many units do they cost the same, and how much?',
   ['3x + 20 = 5x + 10 | Equal costs.', '10 = 2x | Subtract 3x and 10.', 'x = 5 | Solve.', 'y = 3 × 5 + 20 = 35 | Cost at 5 units.'], '5 units; Ksh 35')]
WORKED[('2-2', 7)] = [
 E('A tank holds y = −20x + 100 litres after x hours. Find the x and y intercepts and what they mean.',
   ['x = 0: y = 100 | y-intercept: full at the start.', 'y = 0: 0 = −20x + 100 | x-intercept.', 'x = 5 | Solve.', 'The tank is empty after 5 hours | Interpret.'], 'y-intercept 100; x-intercept 5'),
 E('A budget gives 3x + 4y = 60 for x kg of rice and y kg of beans. Find the intercepts.',
   ['x = 0: 4y = 60, y = 15 | y-intercept.', 'y = 0: 3x = 60, x = 20 | x-intercept.', 'Only rice: 20 kg | Interpret.', 'Only beans: 15 kg | Interpret.'], 'x-intercept 20; y-intercept 15'),
 E('Find where the line y = 2x − 8 crosses the axes.',
   ['x = 0: y = −8, point (0, −8) | y-axis.', 'y = 0: 2x = 8 | x-axis.', 'x = 4, point (4, 0) | Solve.', 'Plot the two points and join | Draw the line.'], '(4, 0) and (0, −8)')]
WORKED[('2-2', 8)] = [
 E('Revenue is y = 50x and cost is y = 30x + 400 for x items. Find the break-even number of items.',
   ['50x = 30x + 400 | Revenue equals cost.', '20x = 400 | Subtract 30x.', 'x = 20 items | Solve.', 'Revenue = 1 000 = cost | Check: 30 × 20 + 400.'], '20 items'),
 E('A mobile data plan costs y = 10x + 200 shillings for x GB. How many GB can Njeri buy with Ksh 1 200?',
   ['1 200 = 10x + 200 | Substitute the budget.', '1 000 = 10x | Subtract 200.', 'x = 100 | Divide by 10.', 'She can buy 100 GB | Interpret.'], '100 GB'),
 E('Two matatu companies charge y = 40x + 50 and y = 30x + 90 shillings for x km. Which is cheaper for 5 km and for 20 km?',
   ['x = 5: 250 and 240 | Substitute.', 'The second is cheaper at 5 km | Compare.', 'x = 20: 850 and 690 | Substitute.', 'The second is cheaper at 20 km too | Compare.'], 'The second company in both cases')]

# ---------------- 2.3 Linear inequalities
WORKED[('2-3', 1)] = [
 E('Ann has Ksh 2 000. A notebook costs Ksh 85 and she must keep Ksh 120 for transport. Find the greatest number of notebooks she can buy.',
   ['85n + 120 ≤ 2 000 | Spending is at most her money.', '85n ≤ 1 880 | Subtract 120.', 'n ≤ 22.1 | Divide by 85.', 'n = 22 notebooks | Whole number.'], '22 notebooks'),
 E('A water vendor needs x/3 + 5 > 9 jerricans to meet an order. Solve for x.',
   ['x/3 + 5 > 9 | Start.', 'x/3 > 4 | Subtract 5.', 'x > 12 | Multiply by 3.', 'More than 12 jerricans | Interpret.'], 'x > 12'),
 E('The temperature in a fridge T satisfies 5 − 2T ≥ 11. Solve and explain the sign.',
   ['−2T ≥ 6 | Subtract 5.', 'T ≤ −3 | Divide by −2 and reverse the sign.', 'Check T = −4: 5 + 8 = 13 ≥ 11 | Test a value.', 'The fridge is at −3 °C or colder | Interpret.'], 'T ≤ −3')]
WORKED[('2-3', 2)] = [
 E('A bus fare is Ksh (20 + 3d) for d km. Find the distances for which the fare lies from Ksh 50 to Ksh 120.',
   ['50 ≤ 20 + 3d ≤ 120 | Compound inequality.', '30 ≤ 3d ≤ 100 | Subtract 20 from each part.', '10 ≤ d ≤ 33.3 | Divide each part by 3.', 'Between 10 km and 33.3 km | Interpret.'], '10 ≤ d ≤ 33.3'),
 E('A speed limit sign allows speeds v where 20 < 3v − 10 < 80. Solve it.',
   ['20 < 3v − 10 < 80 | Start.', '30 < 3v < 90 | Add 10 to each part.', '10 < v < 30 | Divide by 3.', 'Speeds between 10 and 30 km/h | Interpret.'], '10 < v < 30'),
 E('A class has n pupils with 2n + 1 > 15 and n − 3 ≤ 9. List the possible whole numbers.',
   ['2n > 14, so n > 7 | First inequality.', 'n ≤ 12 | Second inequality.', '7 < n ≤ 12 | Both together.', 'n = 8, 9, 10, 11, 12 | List.'], '8, 9, 10, 11, 12')]
WORKED[('2-3', 3)] = [
 E('A person can vote if their age x satisfies x ≥ 18. Show this on a number line.',
   ['Draw a line and mark 18 | The boundary.', 'Closed circle at 18 | Age 18 is included.', 'Arrow pointing right | Ages above 18.', 'The line shows 18, 19, 20 ... | Interpret.'], 'Closed circle at 18, arrow to the right'),
 E('A lorry may travel at speeds v ≤ 80 km/h. Show this on a number line.',
   ['Mark 80 on the line | The boundary.', 'Closed circle at 80 | 80 is allowed.', 'Arrow pointing left | Speeds below 80.', 'Include 0 at the left end | Speeds cannot be negative.'], 'Closed circle at 80, arrow to the left'),
 E('A school sells shoe sizes x where 3 < x ≤ 7. Show this on a number line and list whole sizes.',
   ['Open circle at 3 | 3 is not included.', 'Closed circle at 7 | 7 is included.', 'Join the circles with a thick line | All numbers between.', 'Whole sizes: 4, 5, 6, 7 | List.'], 'Open circle at 3, closed circle at 7; sizes 4 to 7')]
WORKED[('2-3', 4)] = [
 E('A trader buys x shirts at Ksh 300 and y trousers at Ksh 500 with at most Ksh 6 000: 300x + 500y ≤ 6 000. Show the region.',
   ['Divide by 100: 3x + 5y ≤ 60 | Simplify.', 'Intercepts (20, 0) and (0, 12) | Set x = 0 and y = 0.', 'Draw a solid line through them | ≤ includes the line.', 'Test (0, 0): 0 ≤ 60 true, shade below | Region.'], 'Solid line; shade towards the origin'),
 E('A shop wants at least 10 items in all: x + y ≥ 10. Show the region for x ≥ 0, y ≥ 0.',
   ['Line x + y = 10 through (10, 0) and (0, 10) | Boundary.', 'Solid line | ≥ includes the line.', 'Test (0, 0): 0 ≥ 10 false | Not that side.', 'Shade the side away from the origin | Region.'], 'Shade above and right of the line x + y = 10'),
 E('A pupil picks whole numbers with x + y ≤ 4, x ≥ 1 and y ≥ 1. List all the points.',
   ['x = 1: y can be 1, 2, 3 | Since y ≤ 3.', 'x = 2: y can be 1, 2 | Since y ≤ 2.', 'x = 3: y can be 1 | Since y ≤ 1.', 'Points: (1,1) (1,2) (1,3) (2,1) (2,2) (3,1) | Six points.'], '6 points')]
WORKED[('2-3', 5)] = [
 E('Kamau saves Ksh 2 500 each month and has Ksh 5 000 now. After how many months will he have at least Ksh 30 000?',
   ['2 500n + 5 000 ≥ 30 000 | Set up.', '2 500n ≥ 25 000 | Subtract 5 000.', 'n ≥ 10 | Divide by 2 500.', 'After 10 months | Interpret.'], '10 months'),
 E('A matatu charges Ksh 80 per passenger and the trip costs Ksh 600. How many passengers give a profit of more than Ksh 1 000?',
   ['80n − 600 > 1 000 | Profit = income − cost.', '80n > 1 600 | Add 600.', 'n > 20 | Divide by 80.', 'At least 21 passengers | Whole number.'], '21 or more passengers'),
 E('A rectangle has length (2x + 3) cm and width 4 cm. Its perimeter must be at most 38 cm. Find x.',
   ['Perimeter = 2(2x + 3 + 4) = 4x + 14 | Expression.', '4x + 14 ≤ 38 | Condition.', '4x ≤ 24 | Subtract 14.', 'x ≤ 6 | Divide by 4.'], 'x ≤ 6')]
WORKED[('2-3', 6)] = [
 E('A data bundle has at most 1 500 MB. Chebet has used 620 MB. Write and solve an inequality for the MB she may still use.',
   ['620 + m ≤ 1 500 | Used plus more is at most the limit.', 'm ≤ 880 | Subtract 620.', 'She may use up to 880 MB | Interpret.', 'Check: 620 + 880 = 1 500 | Verify.'], 'm ≤ 880 MB'),
 E('A ride needs a height h of at least 140 cm. Show h on a number line and say if a child of 138 cm may ride.',
   ['h ≥ 140 | Inequality.', 'Closed circle at 140, arrow right | Number line.', '138 is left of 140 | Not in the region.', 'The child may not ride | Interpret.'], 'No: 138 is less than 140'),
 E('A water tank holds at most 5 000 litres and 1 200 are in it. A pipe adds 400 litres an hour. For how many hours can it run?',
   ['1 200 + 400h ≤ 5 000 | Set up.', '400h ≤ 3 800 | Subtract 1 200.', 'h ≤ 9.5 | Divide by 400.', 'At most 9.5 hours | Interpret.'], '9.5 hours')]
