"""Worked examples for Grade 7 Mathematics: strand 2 (Algebra) and strand 3 first half (Pythagoras, Length, Area, Volume and Capacity)."""
from mathboard import F

M = '−'
WORKED = {}

# ---------------------------------------------------------------- 2.1 Algebraic expressions
WORKED[('2-1', 1)] = [
 ('Write an algebraic expression for: (a) 5 more than n (b) 3 times y (c) 4 times m, less 2.', [('(a) 5 more than n → n + 5', '"More than" means add.'), ('(b) 3 times y → 3y', 'A number next to a letter means multiply.'), ('(c) 4 times m → 4m, then take away 2 → 4m − 2', '"Less" means subtract.')], 'n + 5; 3y; 4m − 2'),
 ('A pencil costs Sh x. Write an expression for the cost of 6 pencils and a ruler that costs Sh 20.', [('6 pencils cost 6 × x = 6x', 'Number of items times the price of one.'), ('Add the ruler: 6x + 20', 'Total cost.')], 'Sh (6x + 20)'),
 ('Wanjiru is x years old. Her brother is 4 years older and her mother is three times her age. Write expressions for their ages and for the sum of the three ages.', [('Brother: x + 4', '4 years older means add 4.'), ('Mother: 3x', 'Three times her age.'), ('Sum = x + (x + 4) + 3x', 'Add all three ages.'), ('= 5x + 4', 'Collect like terms: x + x + 3x = 5x.')], 'x + 4; 3x; sum = 5x + 4'),
 ('A taxi charges Sh 100 plus Sh 30 for every kilometre. Write an expression for the fare for k kilometres.', [('Charge for the distance = 30 × k = 30k', 'Rate times distance.'), ('Add the fixed charge: 100 + 30k', 'Fixed charge plus the distance charge.')], 'Fare = Sh (100 + 30k)'),
]
WORKED[('2-1', 2)] = [
 ('Simplify 3a + 5a − 2a.', [('All the terms are like terms (they all have a)', 'Same letter, same power.'), ('3 + 5 − 2 = 6', 'Combine the numbers in front of a.'), ('= 6a', 'Write the answer.')], '6a'),
 ('Simplify 4x + 3y − x + 2y.', [('Group like terms: (4x − x) + (3y + 2y)', 'Collect x terms and y terms separately.'), ('4x − x = 3x', 'Remember x means 1x.'), ('3y + 2y = 5y', 'Add the y terms.'), ('= 3x + 5y', 'Unlike terms cannot be combined further.')], '3x + 5y'),
 ('Simplify 5a + 3b − 2a + b − 4 + 9.', [('a terms: 5a − 2a = 3a', 'Collect the a terms.'), ('b terms: 3b + b = 4b', 'Collect the b terms.'), ('numbers: −4 + 9 = 5', 'Collect the constants.'), ('= 3a + 4b + 5', 'Write the simplified expression.')], '3a + 4b + 5'),
 ('Expand and simplify 2(x + 3) + 3x − 4.', [('Expand: 2(x + 3) = 2x + 6', 'Multiply each term in the bracket by 2.'), ('Now 2x + 6 + 3x − 4', 'Replace the bracket.'), ('x terms: 2x + 3x = 5x; numbers: 6 − 4 = 2', 'Collect like terms.'), ('= 5x + 2', 'Write the answer.')], '5x + 2'),
]
WORKED[('2-1', 3)] = [
 ('A rectangle has length (x + 5) cm and width x cm. Write and simplify an expression for its perimeter.', [('Perimeter = 2 × (length + width)', 'Formula.'), ('= 2 × (x + 5 + x)', 'Substitute.'), ('= 2 × (2x + 5)', 'Collect like terms inside the bracket.'), ('= 4x + 10', 'Multiply each term by 2.')], '(4x + 10) cm'),
 ('A trader buys x oranges at Sh 5 each and y mangoes at Sh 20 each. Write an expression for the total cost, then find it when x = 10 and y = 4.', [('Oranges cost 5x and mangoes cost 20y', 'Price times number.'), ('Total = 5x + 20y', 'Add.'), ('Substitute x = 10 and y = 4: 5 × 10 + 20 × 4', 'Put the numbers in.'), ('= 50 + 80 = 130', 'Work out.')], 'Total = 5x + 20y; Sh 130'),
 ('Find the value of 3a + 2b − 5 when a = 4 and b = 3.', [('Substitute: 3 × 4 + 2 × 3 − 5', 'Replace a by 4 and b by 3.'), ('= 12 + 6 − 5', 'Multiply first.'), ('= 13', 'Add and subtract.')], '13'),
]

# ---------------------------------------------------------------- 2.2 Linear equations
WORKED[('2-2', 1)] = [
 ('I think of a number, multiply it by 3 and add 4. The result is 19. Form an equation.', [('Let the number be n', 'Use a letter for the unknown.'), ('Multiply by 3: 3n', 'First operation.'), ('Add 4: 3n + 4', 'Second operation.'), ('The result is 19: 3n + 4 = 19', 'Write the equation.')], '3n + 4 = 19'),
 ('The sum of three consecutive whole numbers is 36. Form an equation.', [('Let the smallest number be x', 'Consecutive numbers go up by 1.'), ('The others are x + 1 and x + 2', 'Next two numbers.'), ('x + (x + 1) + (x + 2) = 36', 'Their sum is 36.'), ('3x + 3 = 36', 'Collect like terms.')], '3x + 3 = 36'),
 ('Mary had Sh x. After spending Sh 150 she had Sh 275 left. Form an equation.', [('Money at the start: x', 'Unknown.'), ('Spent Sh 150: x − 150', 'Subtract what was spent.'), ('She has Sh 275 left: x − 150 = 275', 'Write the equation.')], 'x − 150 = 275'),
]
WORKED[('2-2', 2)] = [
 ('Solve x + 7 = 15.', [('Subtract 7 from both sides', 'The inverse of adding 7 is subtracting 7.'), ('x + 7 − 7 = 15 − 7', 'Keep the equation balanced.'), ('x = 8', 'Work out.'), ('Check: 8 + 7 = 15 ✓', 'Put the answer back.')], 'x = 8'),
 ('Solve 3x − 5 = 16.', [('Add 5 to both sides: 3x = 21', 'Undo the − 5 first.'), ('Divide both sides by 3', 'Undo the × 3.'), ('x = 7', '21 ÷ 3 = 7.'), ('Check: 3 × 7 − 5 = 16 ✓', 'Check.')], 'x = 7'),
 ('Solve ' + F('x', 4) + ' + 3 = 8.', [('Subtract 3 from both sides: ' + F('x', 4) + ' = 5', 'Undo the + 3.'), ('Multiply both sides by 4', 'Undo the ÷ 4.'), ('x = 20', '5 × 4 = 20.'), ('Check: 20 ÷ 4 + 3 = 8 ✓', 'Check.')], 'x = 20'),
 ('Solve 5x + 2 = 3x + 10.', [('Subtract 3x from both sides: 2x + 2 = 10', 'Collect the x terms on one side.'), ('Subtract 2 from both sides: 2x = 8', 'Collect the numbers on the other side.'), ('Divide by 2: x = 4', '8 ÷ 2 = 4.'), ('Check: 5 × 4 + 2 = 22 and 3 × 4 + 10 = 22 ✓', 'Both sides are equal.')], 'x = 4'),
]
WORKED[('2-2', 3)] = [
 ('A rectangle has length (x + 4) cm and width x cm. Its perimeter is 48 cm. Find x and the length and width.', [('Perimeter: 2 × (x + 4 + x) = 48', 'Write the equation.'), ('2 × (2x + 4) = 48 → 4x + 8 = 48', 'Expand.'), ('4x = 40, so x = 10', 'Subtract 8, then divide by 4.'), ('Width = 10 cm and length = 10 + 4 = 14 cm', 'Check: 2 × (14 + 10) = 48 ✓.')], 'Width 10 cm, length 14 cm'),
 ('Two exercise books and a pen cost Sh 110. The pen costs Sh 30. Find the price of one book.', [('Let one book cost Sh n: 2n + 30 = 110', 'Write the equation.'), ('Subtract 30: 2n = 80', 'Undo the + 30.'), ('Divide by 2: n = 40', 'Undo the × 2.')], 'Sh 40'),
 ('Juma is x years old. His father is 4 times his age. Together they are 50 years old. Find their ages.', [('x + 4x = 50', 'Sum of the ages.'), ('5x = 50', 'Collect like terms.'), ('x = 10', 'Divide by 5.'), ('Father = 4 × 10 = 40 years', 'Check: 10 + 40 = 50 ✓.')], 'Juma 10 years, his father 40 years'),
 ('A tailor cuts 3 equal pieces from a cloth of 12 m and has 4.5 m left. Find the length of each piece.', [('Let each piece be x m: 12 − 3x = 4.5', 'Cloth cut off is 3x.'), ('12 − 4.5 = 3x', 'Move 3x to the right and 4.5 to the left.'), ('7.5 = 3x, so x = 2.5', 'Divide by 3.')], '2.5 m'),
]

# ---------------------------------------------------------------- 2.3 Linear inequalities
WORKED[('2-3', 1)] = [
 ('Put the correct symbol (<, > or =) in each: (a) 5 … 9 (b) 15 … 8 (c) 3 + 4 … 7.', [('(a) 5 is less than 9 → 5 < 9', 'The small end of < points at the smaller number.'), ('(b) 15 is greater than 8 → 15 > 8', 'The open end of > faces the larger number.'), ('(c) 3 + 4 = 7 → equal', 'Both sides have the same value.')], '5 < 9; 15 > 8; 3 + 4 = 7'),
 ('Write each statement with a symbol: (a) x is at most 10 (b) the age a of a voter is at least 18 (c) y is greater than 4.', [('(a) at most 10 means 10 or less → x ≤ 10', '≤ means less than or equal to.'), ('(b) at least 18 means 18 or more → a ≥ 18', '≥ means greater than or equal to.'), ('(c) greater than 4 → y > 4', '4 itself is not included.')], 'x ≤ 10; a ≥ 18; y > 4'),
 ('Which of the numbers 3, 5, 8, 10 satisfy x ≥ 5?', [('x ≥ 5 means 5 or any number larger than 5', 'The symbol includes 5.'), ('3 is less than 5 → no', 'Check each number.'), ('5, 8 and 10 are 5 or more → yes', 'They satisfy it.')], '5, 8 and 10'),
]
WORKED[('2-3', 2)] = [
 ('A bus carries at most 60 passengers. Write an inequality for the number p of passengers.', [('"At most 60" means 60 or fewer', 'The largest possible value is 60.'), ('p ≤ 60', 'Use ≤.')], 'p ≤ 60'),
 ('Twice a number n, plus 3, is greater than 15. Form an inequality and solve it.', [('2n + 3 > 15', 'Write the statement as an inequality.'), ('Subtract 3 from both sides: 2n > 12', 'Do the same to both sides, as in an equation.'), ('Divide both sides by 2: n > 6', 'Positive divisor, so the symbol stays the same.')], 'n > 6'),
 ('Solve x − 4 ≤ 9.', [('Add 4 to both sides', 'Undo the − 4.'), ('x ≤ 13', '9 + 4 = 13.')], 'x ≤ 13'),
 ('Wekesa has Sh x. He needs at least Sh 500 to pay his fees. Write an inequality, and state whether Sh 450 is enough.', [('At least 500 means 500 or more: x ≥ 500', 'Use ≥.'), ('450 is less than 500, so it does not satisfy x ≥ 500', 'Test the value.')], 'x ≥ 500; Sh 450 is not enough'),
]
WORKED[('2-3', 3)] = [
 ('Show x > 3 on a number line.', [('Draw a number line from 0 to 8', 'Mark equal spaces.'), ('Put an open circle at 3', '3 is not included because the symbol is >.'), ('Draw an arrow from the circle to the right', 'Numbers greater than 3 are to the right.')], 'Open circle at 3 with an arrow to the right'),
 ('Show x ≤ 2 on a number line.', [('Draw a number line from −2 to 5', 'Mark equal spaces.'), ('Put a closed (filled) circle at 2', '2 is included because the symbol is ≤.'), ('Draw an arrow from the circle to the left', 'Numbers less than 2 are to the left.')], 'Closed circle at 2 with an arrow to the left'),
 ('List the integers that satisfy −2 ≤ x < 3 and show them on a number line.', [('x is from −2 up to, but not including, 3', '≤ includes −2, < leaves out 3.'), ('Integers: −2, −1, 0, 1, 2', 'List the whole numbers in the range.'), ('Closed circle at −2, open circle at 3, line between them', 'Draw it.')], '−2, −1, 0, 1, 2'),
]
WORKED[('2-3', 4)] = [
 ('Write 2 < x ≤ 6 in words and list the integers that satisfy it.', [('x is greater than 2 and at most 6', 'Read from the left: 2 is not included, 6 is.'), ('Integers: 3, 4, 5, 6', 'Start just above 2, end at 6.')], '3, 4, 5, 6'),
 ('Combine x > 1 and x < 5 into one statement and show it on a number line.', [('x is greater than 1 and also less than 5', 'Both must be true.'), ('1 < x < 5', 'Write as one statement.'), ('Open circles at 1 and 5, shade the line between them', 'Neither end is included.')], '1 < x < 5'),
 ('Solve 5 < 2x + 1 < 11 and list the integer values of x.', [('Subtract 1 from every part: 4 < 2x < 10', 'Do the same to all three parts.'), ('Divide every part by 2: 2 < x < 5', 'Positive divisor.'), ('Integers: 3 and 4', '2 and 5 are not included.')], '2 < x < 5; integers 3 and 4'),
]
WORKED[('2-3', 5)] = [
 ('Tickets to a show cost Sh 150 each. Wanjiku has Sh 1 000. Form an inequality and find the greatest number of tickets she can buy.', [('Let n be the number of tickets: 150n ≤ 1 000', 'The cost cannot be more than Sh 1 000.'), ('n ≤ 1 000 ÷ 150 = 6.67', 'Divide both sides by 150.'), ('n must be a whole number, so n ≤ 6', 'We cannot buy part of a ticket.')], '6 tickets'),
 ('A lift can carry at most 800 kg. Four men of mass 70 kg, 85 kg, 90 kg and 75 kg get in. Write an inequality for the mass m kg of a fifth person who can still get in.', [('Mass of the four men = 70 + 85 + 90 + 75 = 320 kg', 'Add the masses.'), ('320 + m ≤ 800', 'The total must be at most 800.'), ('m ≤ 480', 'Subtract 320 from both sides.')], 'm ≤ 480'),
 ('A mobile phone plan needs at least Sh 20 airtime per week for 4 weeks. Write and solve the inequality for the least airtime a in Sh.', [('a ≥ 20 × 4', 'Total airtime over the 4 weeks.'), ('a ≥ 80', 'Work out.')], 'At least Sh 80'),
]

# ---------------------------------------------------------------- 3.1 Pythagorean relationship
WORKED[('3-1', 1)] = [
 ('In triangle ABC the right angle is at B. Name the hypotenuse and the other two sides.', [('The hypotenuse is opposite the right angle', 'The right angle is at B.'), ('The side opposite B is AC → hypotenuse = AC', 'It is the longest side.'), ('The other two sides are AB and BC', 'They form the right angle.')], 'Hypotenuse AC; the other sides AB and BC'),
 ('A right-angled triangle has sides 3 cm, 4 cm and 5 cm. Which is the hypotenuse? Why?', [('The hypotenuse is the longest side', 'It is always opposite the right angle.'), ('5 is the largest of 3, 4 and 5', 'Compare the lengths.')], 'The 5 cm side'),
 ('Triangle PQR has the right angle at Q. PQ = 6 cm and QR = 8 cm. Which side is the hypotenuse and which are the shorter sides?', [('The right angle is at Q, so the hypotenuse is opposite Q', 'It joins P and R.'), ('Hypotenuse = PR', 'Longest side.'), ('PQ and QR are the shorter sides', 'They meet at the right angle.')], 'Hypotenuse PR; shorter sides PQ and QR'),
]
WORKED[('3-1', 2)] = [
 ('Show that a triangle with sides 3 cm, 4 cm and 5 cm is right-angled.', [('Square the shorter sides: 3² = 9 and 4² = 16', 'Square each short side.'), ('Add: 9 + 16 = 25', 'The sum of the squares of the two shorter sides.'), ('Square the longest side: 5² = 25', 'Hypotenuse squared.'), ('25 = 25, so a² + b² = c², and the triangle is right-angled', 'The relationship holds.')], 'Right-angled'),
 ('Is a triangle with sides 6 cm, 8 cm and 10 cm right-angled?', [('6² + 8² = 36 + 64 = 100', 'Sum of squares of the shorter sides.'), ('10² = 100', 'Square of the longest side.'), ('They are equal, so it is right-angled', 'Pythagoras holds.')], 'Yes'),
 ('Is a triangle with sides 5 cm, 7 cm and 9 cm right-angled?', [('5² + 7² = 25 + 49 = 74', 'Sum of squares of the shorter sides.'), ('9² = 81', 'Square of the longest side.'), ('74 ≠ 81, so it is not right-angled', 'The relationship fails.')], 'No'),
]
WORKED[('3-1', 3)] = [
 ('Find the hypotenuse of a right-angled triangle with shorter sides 6 cm and 8 cm.', [('c² = a² + b²', 'Pythagoras.'), ('c² = 6² + 8² = 36 + 64', 'Substitute.'), ('c² = 100', 'Add.'), ('c = √100 = 10', 'Take the square root.')], '10 cm'),
 ('A right-angled triangle has hypotenuse 13 cm and one shorter side 5 cm. Find the other side.', [('b² = c² − a²', 'Rearrange: the shorter side squared is hypotenuse squared minus the other squared.'), ('b² = 13² − 5² = 169 − 25', 'Substitute.'), ('b² = 144', 'Subtract.'), ('b = √144 = 12', 'Square root.')], '12 cm'),
 ('A ladder 2.5 m long leans against a wall. Its foot is 0.7 m from the wall. How high up the wall does it reach?', [('The ladder is the hypotenuse: c = 2.5 m, foot a = 0.7 m', 'The wall and the ground form the right angle.'), ('h² = 2.5² − 0.7² = 6.25 − 0.49', 'Substitute.'), ('h² = 5.76', 'Subtract.'), ('h = √5.76 = 2.4', '2.4 × 2.4 = 5.76.')], '2.4 m'),
 ('A rectangular field is 120 m long and 50 m wide. Find the length of the diagonal path across it.', [('The diagonal is the hypotenuse of a right-angled triangle with sides 120 and 50', 'The corner is a right angle.'), ('d² = 120² + 50² = 14 400 + 2 500', 'Substitute.'), ('d² = 16 900', 'Add.'), ('d = √16 900 = 130', '130 × 130 = 16 900.')], '130 m'),
]

# ---------------------------------------------------------------- 3.2 Length
WORKED[('3-2', 1)] = [
 ('Convert 3.5 km to metres and 4 500 cm to metres.', [('1 km = 1 000 m, so multiply by 1 000', 'Going to a smaller unit: multiply.'), ('3.5 × 1 000 = 3 500 m', 'Move the point 3 places right.'), ('1 m = 100 cm, so divide by 100', 'Going to a larger unit: divide.'), ('4 500 ÷ 100 = 45 m', 'Move the point 2 places left.')], '3 500 m and 45 m'),
 ('Express 2 m 35 cm in centimetres and in millimetres.', [('2 m = 2 × 100 = 200 cm', 'Change the metres to centimetres.'), ('200 + 35 = 235 cm', 'Add the extra centimetres.'), ('1 cm = 10 mm, so 235 × 10 = 2 350 mm', 'Multiply by 10.')], '235 cm and 2 350 mm'),
 ('Express 8 750 m in kilometres and metres.', [('8 750 ÷ 1 000 = 8.75 km', 'Divide by 1 000.'), ('0.75 km = 750 m', 'The decimal part is 750 m.'), ('So 8 750 m = 8 km 750 m', 'Write as km and m.')], '8.75 km = 8 km 750 m'),
]
WORKED[('3-2', 2)] = [
 ('Work out 3 m 45 cm + 2 m 80 cm.', [('Add the centimetres: 45 + 80 = 125 cm', 'Add each unit separately.'), ('125 cm = 1 m 25 cm', 'Carry over: 100 cm = 1 m.'), ('Add the metres: 3 + 2 + 1 = 6 m', 'Include the carried metre.'), ('Total 6 m 25 cm', 'Write the answer.')], '6 m 25 cm'),
 ('Work out 5 km 200 m − 2 km 750 m.', [('200 m is less than 750 m: change 1 km to 1 000 m', 'Borrow from the km.'), ('5 km 200 m = 4 km 1 200 m', 'Rewrite.'), ('1 200 − 750 = 450 m and 4 − 2 = 2 km', 'Subtract each unit.')], '2 km 450 m'),
 ('A tailor needs 2 m 35 cm of cloth for one dress. How much cloth does she need for 4 dresses?', [('4 × 2 m = 8 m and 4 × 35 cm = 140 cm', 'Multiply each unit.'), ('140 cm = 1 m 40 cm', 'Convert the centimetres.'), ('8 m + 1 m 40 cm = 9 m 40 cm', 'Add.')], '9 m 40 cm'),
 ('A rope 7 m 50 cm long is cut into 5 equal pieces. Find the length of each piece.', [('7 m 50 cm = 750 cm', 'Change to one unit.'), ('750 ÷ 5 = 150 cm', 'Divide.'), ('150 cm = 1 m 50 cm', 'Change back.')], '1 m 50 cm'),
]
WORKED[('3-2', 3)] = [
 ('Find the perimeter of a rectangle 12 cm long and 8 cm wide.', [('Perimeter = 2 × (length + width)', 'Add all four sides.'), ('= 2 × (12 + 8)', 'Substitute.'), ('= 2 × 20 = 40', 'Work out.')], '40 cm'),
 ('Find the perimeter of a trapezium with parallel sides 10 cm and 6 cm and slanting sides 5 cm and 5 cm.', [('Perimeter = sum of all sides', 'Add the lengths round the edge.'), ('10 + 6 + 5 + 5', 'List the four sides.'), ('= 26', 'Add.')], '26 cm'),
 ('A rectangular field 120 m by 80 m is to be fenced. Fencing costs Sh 50 per metre. Find the cost.', [('Perimeter = 2 × (120 + 80) = 400 m', 'The length of fencing.'), ('Cost = 400 × 50', 'Length times cost per metre.'), ('= 20 000', 'Work out.')], 'Sh 20 000'),
 ('The perimeter of a square is 36 cm. Find the length of its side.', [('Perimeter = 4 × side', 'Four equal sides.'), ('Side = 36 ÷ 4', 'Divide.'), ('= 9', 'Work out.')], '9 cm'),
]
WORKED[('3-2', 4)] = [
 ('Find the circumference of a circle of diameter 14 cm. Use π = 22/7.', [('C = πd', 'Circumference from the diameter.'), ('C = ' + F(22, 7) + ' × 14', 'Substitute.'), ('= 22 × 2 = 44', '14 ÷ 7 = 2.')], '44 cm'),
 ('Find the circumference of a circle of radius 21 cm. Use π = 22/7.', [('C = 2πr', 'Circumference from the radius.'), ('C = 2 × ' + F(22, 7) + ' × 21', 'Substitute.'), ('= 2 × 22 × 3 = 132', '21 ÷ 7 = 3.')], '132 cm'),
 ('A bicycle wheel has a diameter of 70 cm. How far does it travel in one turn, and how many turns does it make in 1.1 km? Use π = 22/7.', [('One turn = C = ' + F(22, 7) + ' × 70 = 220 cm', 'Distance in one turn is the circumference.'), ('1.1 km = 1 100 m = 110 000 cm', 'Same unit.'), ('Turns = 110 000 ÷ 220', 'Total distance divided by distance per turn.'), ('= 500', 'Work out.')], '220 cm; 500 turns'),
 ('Find the perimeter of a semicircle of radius 7 cm. Use π = 22/7.', [('Curved part = half of 2πr = πr = ' + F(22, 7) + ' × 7 = 22 cm', 'Half the circumference.'), ('Straight edge = diameter = 14 cm', 'The flat side.'), ('Perimeter = 22 + 14', 'Add the curve and the straight edge.'), ('= 36', 'Work out.')], '36 cm'),
]

# ---------------------------------------------------------------- 3.3 Area
WORKED[('3-3', 1)] = [
 ('Change 2.5 ha to m² and 80 000 m² to hectares.', [('1 ha = 10 000 m²', 'Definition.'), ('2.5 × 10 000 = 25 000 m²', 'Multiply to get the smaller unit.'), ('80 000 ÷ 10 000 = 8 ha', 'Divide to get the larger unit.')], '25 000 m² and 8 ha'),
 ('Change 3 m² to cm² and 450 000 cm² to m².', [('1 m = 100 cm, so 1 m² = 100 × 100 = 10 000 cm²', 'Area units multiply the length factor twice.'), ('3 × 10 000 = 30 000 cm²', 'Multiply.'), ('450 000 ÷ 10 000 = 45 m²', 'Divide.')], '30 000 cm² and 45 m²'),
 ('A farm is 6 hectares. How many square metres is this? A plot is 2 acres: roughly how many m² is it (1 acre ≈ 4 047 m²)?', [('6 × 10 000 = 60 000 m²', 'Hectares to square metres.'), ('2 × 4 047 = 8 094 m²', 'Acres to square metres.')], '60 000 m² and about 8 094 m²'),
]
WORKED[('3-3', 2)] = [
 ('Find the area of a rectangle 15 m by 9 m.', [('Area = length × width', 'Formula.'), ('= 15 × 9', 'Substitute.'), ('= 135', 'Work out.')], '135 m²'),
 ('Find the area of a rhombus with base 10 cm and perpendicular height 8 cm.', [('A rhombus is a parallelogram: area = base × height', 'Formula.'), ('= 10 × 8', 'Substitute.'), ('= 80', 'Work out.')], '80 cm²'),
 ('Find the area of a parallelogram with base 14 cm and height 8 cm.', [('Area = base × height', 'Formula.'), ('= 14 × 8', 'Use the perpendicular height, not the slanted side.'), ('= 112', 'Work out.')], '112 cm²'),
 ('A trapezium-shaped plot has parallel sides 30 m and 20 m and the distance between them is 16 m. Find its area.', [('Area = ½ (a + b) × h', 'Formula.'), ('= ½ × (30 + 20) × 16', 'Substitute.'), ('= ½ × 50 × 16 = 25 × 16', 'Half of 50 is 25.'), ('= 400', 'Work out.')], '400 m²'),
]
WORKED[('3-3', 3)] = [
 ('Find the area of a circle of radius 7 cm. Use π = 22/7.', [('A = πr²', 'Formula.'), ('= ' + F(22, 7) + ' × 7 × 7', 'Substitute.'), ('= 22 × 7 = 154', 'Cancel one 7.')], '154 cm²'),
 ('Find the area of a circle of diameter 20 cm. Use π = 3.14.', [('Radius = 20 ÷ 2 = 10 cm', 'Halve the diameter first.'), ('A = 3.14 × 10 × 10', 'Substitute.'), ('= 314', 'Work out.')], '314 cm²'),
 ('A circular flower bed has a diameter of 14 m. Find its area. Use π = 22/7.', [('Radius = 7 m', 'Half of 14.'), ('A = ' + F(22, 7) + ' × 7 × 7', 'Substitute.'), ('= 154', 'Work out.')], '154 m²'),
 ('Find the area of a circle of radius 21 cm. Use π = 22/7.', [('A = ' + F(22, 7) + ' × 21 × 21', 'Substitute.'), ('= 22 × 3 × 21', '21 ÷ 7 = 3.'), ('= 1 386', '22 × 63 = 1 386.')], '1 386 cm²'),
]
WORKED[('3-3', 4)] = [
 ('A lawn 20 m by 15 m has a path 2 m wide all round it, outside the lawn. Find the area of the path.', [('Outer rectangle: (20 + 4) by (15 + 4) = 24 by 19', 'The path adds 2 m on each side.'), ('Outer area = 24 × 19 = 456 m²', 'Multiply.'), ('Lawn area = 20 × 15 = 300 m²', 'Inner area.'), ('Path = 456 − 300 = 156', 'Border = outer − inner.')], '156 m²'),
 ('A rectangle 8 cm by 5 cm has a rectangular hole 3 cm by 2 cm cut out. Find the area that remains.', [('Whole rectangle = 8 × 5 = 40 cm²', 'Area before cutting.'), ('Hole = 3 × 2 = 6 cm²', 'Area removed.'), ('Remaining = 40 − 6 = 34', 'Subtract.')], '34 cm²'),
 ('Find the area of a shape made of a rectangle 10 cm by 6 cm with a semicircle of diameter 6 cm on one of the 6 cm sides. Use π = 3.14.', [('Rectangle = 10 × 6 = 60 cm²', 'First part.'), ('Semicircle radius = 3 cm; area = ½ × 3.14 × 3 × 3', 'Half of πr².'), ('= 14.13 cm²', '3.14 × 9 = 28.26; half is 14.13.'), ('Total = 60 + 14.13 = 74.13', 'Add the parts.')], '74.13 cm²'),
]

# ---------------------------------------------------------------- 3.4 Volume and capacity
WORKED[('3-4', 1)] = [
 ('Change 3.5 m³ to cm³.', [('1 m = 100 cm, so 1 m³ = 100 × 100 × 100 = 1 000 000 cm³', 'Cube the length factor.'), ('3.5 × 1 000 000', 'Multiply.'), ('= 3 500 000', 'Work out.')], '3 500 000 cm³'),
 ('Change 4 500 000 cm³ to m³.', [('1 m³ = 1 000 000 cm³', 'Conversion factor.'), ('4 500 000 ÷ 1 000 000', 'Divide to get the larger unit.'), ('= 4.5', 'Work out.')], '4.5 m³'),
 ('Change 2 400 mm³ to cm³.', [('1 cm = 10 mm, so 1 cm³ = 10 × 10 × 10 = 1 000 mm³', 'Cube the length factor.'), ('2 400 ÷ 1 000 = 2.4', 'Divide.')], '2.4 cm³'),
]
WORKED[('3-4', 2)] = [
 ('Find the volume of a cuboid 5 cm long, 4 cm wide and 3 cm high.', [('V = l × w × h', 'Formula.'), ('= 5 × 4 × 3', 'Substitute.'), ('= 60', 'Work out.')], '60 cm³'),
 ('Find the volume of a cube of side 6 cm.', [('V = s × s × s', 'A cube has equal edges.'), ('= 6 × 6 × 6', 'Substitute.'), ('= 216', 'Work out.')], '216 cm³'),
 ('Find the volume of a cylinder of radius 7 cm and height 10 cm. Use π = 22/7.', [('V = πr²h', 'Area of the circle times the height.'), ('= ' + F(22, 7) + ' × 7 × 7 × 10', 'Substitute.'), ('= 22 × 7 × 10 = 1 540', 'Cancel one 7.')], '1 540 cm³'),
 ('A cuboid has a volume of 240 cm³. Its length is 8 cm and its width is 5 cm. Find its height.', [('V = l × w × h, so 240 = 8 × 5 × h', 'Substitute.'), ('240 = 40h', '8 × 5 = 40.'), ('h = 240 ÷ 40 = 6', 'Divide.')], '6 cm'),
]
WORKED[('3-4', 3)] = [
 ('A tank measures 50 cm by 40 cm by 30 cm. Find its volume in cm³ and its capacity in litres.', [('V = 50 × 40 × 30 = 60 000 cm³', 'Multiply.'), ('1 litre = 1 000 cm³', 'Relation between volume and capacity.'), ('60 000 ÷ 1 000 = 60', 'Divide.')], '60 000 cm³ = 60 litres'),
 ('Change 2.5 litres to cm³ and 8 000 cm³ to litres.', [('2.5 × 1 000 = 2 500 cm³', 'Litres to cm³.'), ('8 000 ÷ 1 000 = 8 litres', 'cm³ to litres.')], '2 500 cm³ and 8 litres'),
 ('1 m³ of water is how many litres? A tank holds 2.4 m³; how many litres is that?', [('1 m³ = 1 000 000 cm³ and 1 litre = 1 000 cm³', 'Use both relations.'), ('1 m³ = 1 000 000 ÷ 1 000 = 1 000 litres', 'Divide.'), ('2.4 × 1 000 = 2 400 litres', 'Multiply.')], '1 000 litres; 2 400 litres'),
]
WORKED[('3-4', 4)] = [
 ('A rectangular tank is 2 m long, 1.5 m wide and 1 m deep. How many litres of water does it hold when full?', [('V = 2 × 1.5 × 1 = 3 m³', 'Volume in cubic metres.'), ('1 m³ = 1 000 litres', 'Conversion.'), ('3 × 1 000 = 3 000', 'Multiply.')], '3 000 litres'),
 ('A cylindrical tin has a radius of 14 cm and a height of 20 cm. Find its capacity in litres. Use π = 22/7.', [('V = ' + F(22, 7) + ' × 14 × 14 × 20', 'Substitute.'), ('= 22 × 2 × 14 × 20 = 12 320 cm³', '14 ÷ 7 = 2.'), ('12 320 ÷ 1 000 = 12.32', 'Change cm³ to litres.')], '12.32 litres'),
 ('How many 250 ml cups can be filled from a 5-litre jug?', [('5 litres = 5 000 ml', '1 litre = 1 000 ml.'), ('5 000 ÷ 250', 'Divide the total by one cup.'), ('= 20', 'Work out.')], '20 cups'),
 ('A water tank holds 4 500 litres. A tap fills it at 30 litres per minute. How long does it take to fill an empty tank?', [('Time = 4 500 ÷ 30', 'Total divided by the rate.'), ('= 150 minutes', 'Work out.'), ('150 min = 2 h 30 min', '60 minutes in an hour.')], '2 hours 30 minutes'),
]
