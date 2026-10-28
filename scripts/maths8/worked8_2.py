"""Worked examples for Grade 8 Mathematics: Algebra (2.1, 2.2) and Measurements (3.1, 3.2, 3.3)."""
from mathboard import F

M = '−'
WORKED = {}

# ---------------------------------------------------------------- 2.1 Algebraic expressions
WORKED[('2-1', 1)] = [
 ('A pen costs x shillings. Write an expression for the cost of 6 pens and of 6 pens and a book that costs Ksh 40.', [('6 pens cost 6 × x = 6x', 'Number of pens times the cost of one.'), ('The book costs Ksh 40', 'A number on its own.'), ('Total = 6x + 40', 'Add the cost of the pens and the book.')], '6x and 6x + 40'),
 ('Amina is y years old. Her mother is 25 years older and her brother is 3 years younger. Write their ages.', [('Mother: older means add → y + 25', 'Add 25 to Amina\'s age.'), ('Brother: younger means subtract → y − 3', 'Subtract 3 from Amina\'s age.'), ('Sum of the three ages = y + (y + 25) + (y − 3)', 'Add all three ages.'), ('= 3y + 22', 'Collect like terms.')], 'Mother y + 25; brother y − 3; sum 3y + 22'),
 ('A rectangle has length l and width w. Write its perimeter and find it when l = 8 and w = 5.', [('Perimeter = l + w + l + w = 2l + 2w', 'Add all four sides.'), ('Substitute l = 8, w = 5: 2(8) + 2(5)', 'Replace the letters by numbers.'), ('= 16 + 10', 'Multiply.'), ('= 26', 'Add.')], '2l + 2w = 26 units'),
]
WORKED[('2-1', 2)] = [
 ('Simplify 3x + 5x.', [('The terms are like terms (both have x)', 'Same letter, so they can be added.'), ('Add the coefficients: 3 + 5 = 8', 'Add the numbers in front.'), ('3x + 5x = 8x', 'Keep the letter.')], '8x'),
 ('Simplify 4a + 3b + 2a + 5b.', [('Group the a terms: 4a + 2a = 6a', 'Like terms with a.'), ('Group the b terms: 3b + 5b = 8b', 'Like terms with b.'), ('Write the answer: 6a + 8b', 'a and b cannot be added together.')], '6a + 8b'),
 ('Simplify 7y − 3y + 2 − 5 + 4y.', [('y terms: 7y − 3y + 4y = 8y', 'Add and subtract the coefficients: 7 − 3 + 4 = 8.'), ('Number terms: 2 − 5 = ' + M + '3', 'Combine the numbers.'), ('Write: 8y − 3', 'Join the results.')], '8y − 3'),
]
WORKED[('2-1', 3)] = [
 ('Expand 3(x + 4).', [('Multiply 3 by x: 3 × x = 3x', 'First term inside the bracket.'), ('Multiply 3 by 4: 3 × 4 = 12', 'Second term inside the bracket.'), ('3(x + 4) = 3x + 12', 'Join with the sign.')], '3x + 12'),
 ('Expand 5(2a − 3).', [('5 × 2a = 10a', 'Multiply the first term.'), ('5 × (' + M + '3) = ' + M + '15', 'Positive times negative is negative.'), ('5(2a − 3) = 10a − 15', 'Join the terms.')], '10a − 15'),
 ('Expand and simplify 2(x + 3) + 4(x − 1).', [('2(x + 3) = 2x + 6', 'Expand the first bracket.'), ('4(x − 1) = 4x − 4', 'Expand the second bracket.'), ('Add: 2x + 6 + 4x − 4', 'Put the results together.'), ('Collect like terms: 6x + 2', 'x terms: 2x + 4x = 6x; numbers: 6 − 4 = 2.')], '6x + 2'),
]
WORKED[('2-1', 4)] = [
 ('Find the value of 4x + 5 when x = 3.', [('Replace x by 3: 4(3) + 5', 'Use brackets when substituting.'), ('= 12 + 5', 'Multiply first.'), ('= 17', 'Then add.')], '17'),
 ('Find the value of 3a + 2b when a = 2 and b = 5.', [('Substitute: 3(2) + 2(5)', 'Replace each letter.'), ('= 6 + 10', 'Multiply.'), ('= 16', 'Add.')], '16'),
 ('Find the value of x² + 3x − 1 when x = ' + M + '2.', [('Substitute: (' + M + '2)² + 3(' + M + '2) − 1', 'Use brackets for the negative.'), ('(' + M + '2)² = 4', 'A negative times a negative is positive.'), ('3(' + M + '2) = ' + M + '6', 'Positive times negative.'), ('4 − 6 − 1 = ' + M + '3', 'Add and subtract from left to right.')], M + '3'),
]

# ---------------------------------------------------------------- 2.2 Linear equations
WORKED[('2-2', 1)] = [
 ('Solve x + 5 = 12.', [('Subtract 5 from both sides', 'Do the same to both sides to keep the balance.'), ('x + 5 − 5 = 12 − 5', 'Write the working.'), ('x = 7', 'Simplify.'), ('Check: 7 + 5 = 12 ✓', 'Substitute the answer back.')], 'x = 7'),
 ('Solve 3x − 4 = 11.', [('Add 4 to both sides: 3x = 15', 'Remove the −4.'), ('Divide both sides by 3: x = 5', 'Remove the 3 that multiplies x.'), ('Check: 3(5) − 4 = 11 ✓', 'Substitute back.')], 'x = 5'),
 ('Solve 5x − 3 = 2x + 9.', [('Subtract 2x from both sides: 3x − 3 = 9', 'Collect the x terms on one side.'), ('Add 3 to both sides: 3x = 12', 'Collect the numbers on the other side.'), ('Divide by 3: x = 4', 'Find x.'), ('Check: 5(4) − 3 = 17 and 2(4) + 9 = 17 ✓', 'Both sides are equal.')], 'x = 4'),
]
WORKED[('2-2', 2)] = [
 ('I think of a number, multiply it by 3 and add 4. The answer is 19. Find the number.', [('Let the number be x', 'Use a letter for the unknown.'), ('Form the equation: 3x + 4 = 19', 'Translate the words.'), ('3x = 15', 'Subtract 4.'), ('x = 5', 'Divide by 3.')], 'The number is 5'),
 ('A mother is 3 times as old as her son. Together they are 48 years old. Find their ages.', [('Son = x, mother = 3x', 'Define the letters.'), ('x + 3x = 48', 'Form the equation.'), ('4x = 48, so x = 12', 'Collect and divide by 4.'), ('Mother = 3 × 12 = 36', 'Find the second age.')], 'Son 12 years, mother 36 years'),
 ('A pen costs x and a book costs x + 20. Together they cost Ksh 70. Find the price of each.', [('Equation: x + (x + 20) = 70', 'Add the two prices.'), ('2x + 20 = 70', 'Collect like terms.'), ('2x = 50, so x = 25', 'Subtract 20 and divide by 2.'), ('Book = 25 + 20 = 45', 'Find the book price.')], 'Pen Ksh 25, book Ksh 45'),
]
WORKED[('2-2', 3)] = [
 ('Solve x + y = 7 and x − y = 3.', [('Add the two equations: 2x = 10', 'The y terms cancel (+y and −y).'), ('x = 5', 'Divide by 2.'), ('Put x = 5 in x + y = 7: 5 + y = 7', 'Substitute.'), ('y = 2', 'Subtract 5.'), ('Check in x − y = 3: 5 − 2 = 3 ✓', 'Check in the other equation.')], 'x = 5, y = 2'),
 ('Solve 2x + y = 11 and x + y = 7.', [('Subtract the second equation from the first: x = 4', 'The y terms cancel: 2x − x = x and 11 − 7 = 4.'), ('Put x = 4 in x + y = 7: 4 + y = 7', 'Substitute.'), ('y = 3', 'Subtract 4.'), ('Check: 2(4) + 3 = 11 ✓', 'Check in the first equation.')], 'x = 4, y = 3'),
 ('Solve 3x + 2y = 12 and x + 2y = 8.', [('Subtract: 2x = 4', '3x − x = 2x and 12 − 8 = 4; the 2y cancels.'), ('x = 2', 'Divide by 2.'), ('Put x = 2 in x + 2y = 8: 2 + 2y = 8', 'Substitute.'), ('2y = 6, so y = 3', 'Subtract 2 and divide by 2.'), ('Check: 3(2) + 2(3) = 12 ✓', 'Check.')], 'x = 2, y = 3'),
]
WORKED[('2-2', 4)] = [
 ('Two books and one pen cost Ksh 110; one book and one pen cost Ksh 70. Find the price of each.', [('Let book = b and pen = p', 'Define letters.'), ('2b + p = 110 and b + p = 70', 'Form two equations.'), ('Subtract: b = 40', 'The p terms cancel.'), ('b + p = 70 → 40 + p = 70, p = 30', 'Substitute.')], 'Book Ksh 40, pen Ksh 30'),
 ('A taxi charges Ksh 100 plus Ksh 50 per km. Find the distance for a fare of Ksh 400.', [('Fare = 100 + 50k', 'Fixed charge plus rate times distance.'), ('100 + 50k = 400', 'Put in the fare.'), ('50k = 300', 'Subtract 100.'), ('k = 6', 'Divide by 50.')], '6 km'),
 ('A rectangle has perimeter 36 cm and length 10 cm. Find its width.', [('Perimeter = 2(l + w)', 'Formula.'), ('2(10 + w) = 36', 'Substitute.'), ('10 + w = 18', 'Divide by 2.'), ('w = 8', 'Subtract 10.')], '8 cm'),
]

# ---------------------------------------------------------------- 3.1 Circles (pi = 22/7 or 3.14)
WORKED[('3-1', 1)] = [
 ('The radius of a circle is 7 cm. Find its diameter.', [('Diameter = 2 × radius', 'The diameter goes through the centre.'), ('2 × 7 = 14', 'Multiply.')], '14 cm'),
 ('The diameter of a circle is 20 cm. Find the radius.', [('Radius = diameter ÷ 2', 'Half of the diameter.'), ('20 ÷ 2 = 10', 'Divide.')], '10 cm'),
 ('A circle has radius 4.5 cm. Find its diameter and the longest chord.', [('Diameter = 2 × 4.5 = 9 cm', 'Multiply the radius by 2.'), ('The longest chord is the diameter', 'A chord through the centre is the longest.')], 'Diameter 9 cm; longest chord 9 cm'),
]
WORKED[('3-1', 2)] = [
 ('Find the circumference of a circle with diameter 14 cm. Use π = 22/7.', [('C = π × d', 'Formula for circumference.'), ('C = ' + F(22, 7) + ' × 14', 'Substitute.'), ('= 22 × 2', '14 ÷ 7 = 2.'), ('= 44', 'Multiply.')], '44 cm'),
 ('Find the circumference of a circle of radius 5 cm. Use π = 3.14.', [('C = 2πr', 'Use radius.'), ('C = 2 × 3.14 × 5', 'Substitute.'), ('= 6.28 × 5', 'Multiply.'), ('= 31.4', 'Multiply.')], '31.4 cm'),
 ('A circle has circumference 88 cm. Find its diameter. Use π = 22/7.', [('C = πd, so d = C ÷ π', 'Rearrange.'), ('d = 88 ÷ ' + F(22, 7), 'Substitute.'), ('= 88 × ' + F(7, 22), 'Divide by a fraction: multiply by its reciprocal.'), ('= 4 × 7 = 28', 'Calculate.')], '28 cm'),
]
WORKED[('3-1', 3)] = [
 ('Find the arc length of a semicircle of diameter 14 cm. Use π = 22/7.', [('Circumference = ' + F(22, 7) + ' × 14 = 44', 'Full circle first.'), ('Arc of a semicircle = 44 ÷ 2', 'Half the circumference.'), ('= 22', 'Divide.')], '22 cm'),
 ('Find the perimeter of the semicircle of diameter 14 cm.', [('Arc = 22 cm', 'From the last example.'), ('Add the straight edge (the diameter) = 14 cm', 'Perimeter includes the straight edge.'), ('22 + 14 = 36', 'Add.')], '36 cm'),
 ('Find the perimeter of a semicircle of diameter 28 cm. Use π = 22/7.', [('Arc = ½ × ' + F(22, 7) + ' × 28', 'Half of πd.'), ('= ½ × 88 = 44', 'Calculate.'), ('Perimeter = 44 + 28', 'Arc plus diameter.'), ('= 72', 'Add.')], '72 cm'),
]
WORKED[('3-1', 4)] = [
 ('A wheel has diameter 70 cm. How far does it move in one turn? Use π = 22/7.', [('One turn = one circumference', 'The wheel rolls its circumference.'), ('C = ' + F(22, 7) + ' × 70', 'Substitute.'), ('= 22 × 10 = 220', '70 ÷ 7 = 10.')], '220 cm'),
 ('The wheel above turns 100 times. How many metres does it move?', [('Distance = 100 × 220 cm', 'Turns times the distance of one turn.'), ('= 22 000 cm', 'Multiply.'), ('Change to metres: 22 000 ÷ 100 = 220', '100 cm = 1 m.')], '220 m'),
 ('A circular flower bed has radius 3.5 m. Find the fence needed. Use π = 22/7.', [('Fence = circumference = 2πr', 'The fence goes round the bed.'), ('= 2 × ' + F(22, 7) + ' × 3.5', 'Substitute.'), ('= 44 × 0.5', '3.5 ÷ 7 = 0.5.'), ('= 22', 'Multiply.')], '22 m'),
]

# ---------------------------------------------------------------- 3.2 Area
WORKED[('3-2', 1)] = [
 ('Find the area of a circle of radius 7 cm. Use π = 22/7.', [('A = πr²', 'Formula for the area of a circle.'), ('A = ' + F(22, 7) + ' × 7 × 7', 'Substitute.'), ('= 22 × 7', 'Cancel one 7.'), ('= 154', 'Multiply.')], '154 cm²'),
 ('Find the area of a circle of diameter 10 cm. Use π = 3.14.', [('Radius = 10 ÷ 2 = 5', 'Halve the diameter first.'), ('A = 3.14 × 5 × 5', 'Substitute.'), ('= 3.14 × 25', 'Square the radius.'), ('= 78.5', 'Multiply.')], '78.5 cm²'),
 ('A circle has area 154 cm². Find its radius. Use π = 22/7.', [('πr² = 154', 'Write the formula.'), ('r² = 154 × ' + F(7, 22), 'Divide by 22/7.'), ('r² = 49', '154 × 7 ÷ 22 = 49.'), ('r = √49 = 7', 'Square root.')], '7 cm'),
]
WORKED[('3-2', 2)] = [
 ('Find the area of a semicircle of radius 14 cm. Use π = 22/7.', [('Circle area = ' + F(22, 7) + ' × 14 × 14', 'Area of the whole circle.'), ('= 22 × 2 × 14 = 616', 'Calculate.'), ('Semicircle = 616 ÷ 2', 'Half of the circle.'), ('= 308', 'Divide.')], '308 cm²'),
 ('A rectangle 14 cm by 10 cm has a semicircle on a 14 cm side. Find the total area. Use π = 22/7.', [('Rectangle = 14 × 10 = 140', 'Length times width.'), ('Semicircle radius = 7 cm', 'Half of the 14 cm side.'), ('Semicircle area = ½ × ' + F(22, 7) + ' × 7 × 7 = 77', 'Half of 154.'), ('Total = 140 + 77', 'Add the two areas.'), ('= 217', 'Add.')], '217 cm²'),
 ('A circle of radius 7 cm is cut out of a square of side 14 cm. Find the area left. Use π = 22/7.', [('Square = 14 × 14 = 196', 'Area of the square.'), ('Circle = ' + F(22, 7) + ' × 7 × 7 = 154', 'Area of the circle.'), ('Area left = 196 − 154', 'Subtract the cut-out part.'), ('= 42', 'Subtract.')], '42 cm²'),
]
WORKED[('3-2', 3)] = [
 ('Find the surface area of a cube of edge 5 cm.', [('A cube has 6 equal square faces', 'Count the faces.'), ('One face = 5 × 5 = 25', 'Area of a square.'), ('Surface area = 6 × 25', 'Six faces.'), ('= 150', 'Multiply.')], '150 cm²'),
 ('Find the surface area of a cuboid 6 cm by 4 cm by 3 cm.', [('Top and bottom: 2 × (6 × 4) = 48', 'Two faces of 6 by 4.'), ('Front and back: 2 × (6 × 3) = 36', 'Two faces of 6 by 3.'), ('Two sides: 2 × (4 × 3) = 24', 'Two faces of 4 by 3.'), ('Total = 48 + 36 + 24 = 108', 'Add the three pairs.')], '108 cm²'),
 ('Find the surface area of a cuboid 10 cm by 5 cm by 2 cm.', [('Use 2(lw + lh + wh)', 'Formula for a cuboid.'), ('lw = 10 × 5 = 50; lh = 10 × 2 = 20; wh = 5 × 2 = 10', 'Three different faces.'), ('Sum = 50 + 20 + 10 = 80', 'Add them.'), ('2 × 80 = 160', 'Double.')], '160 cm²'),
]
WORKED[('3-2', 4)] = [
 ('Find the curved surface area of a cylinder with r = 7 cm and h = 10 cm. Use π = 22/7.', [('Curved area = 2πrh', 'Formula.'), ('= 2 × ' + F(22, 7) + ' × 7 × 10', 'Substitute.'), ('= 2 × 22 × 10', 'Cancel the 7.'), ('= 440', 'Multiply.')], '440 cm²'),
 ('Find the total surface area of the cylinder above (closed).', [('Two circles: 2 × πr² = 2 × 154 = 308', 'Top and bottom.'), ('Curved surface = 440', 'From the last example.'), ('Total = 308 + 440 = 748', 'Add.')], '748 cm²'),
 ('A cylinder open at the top has r = 7 cm and h = 3 cm. Find its surface area. Use π = 22/7.', [('Base circle = πr² = 154', 'Only one circle.'), ('Curved = 2πrh = 2 × ' + F(22, 7) + ' × 7 × 3 = 132', 'Curved surface.'), ('Total = 154 + 132 = 286', 'Add.')], '286 cm²'),
]
WORKED[('3-2', 5)] = [
 ('A cube of edge 2 m is painted on 5 faces. A tin of paint covers 10 m². How many tins are needed?', [('One face = 2 × 2 = 4 m²', 'Area of a face.'), ('5 faces = 5 × 4 = 20 m²', 'Area to paint.'), ('Tins = 20 ÷ 10 = 2', 'Divide by the area one tin covers.')], '2 tins'),
 ('A closed box is 50 cm by 40 cm by 30 cm. Find the cardboard needed.', [('lw = 50 × 40 = 2000; lh = 50 × 30 = 1500; wh = 40 × 30 = 1200', 'Three different faces.'), ('Sum = 2000 + 1500 + 1200 = 4700', 'Add.'), ('Cardboard = 2 × 4700 = 9400', 'Double.')], '9 400 cm²'),
 ('A tin can with r = 7 cm and h = 10 cm has a label round it. Find the area of the label. Use π = 22/7.', [('The label covers the curved surface', 'Not the top and bottom.'), ('2πrh = 2 × ' + F(22, 7) + ' × 7 × 10', 'Substitute.'), ('= 440', 'Calculate.')], '440 cm²'),
]

# ---------------------------------------------------------------- 3.3 Money
WORKED[('3-3', 1)] = [
 ('A trader buys a radio at Ksh 1 500 and sells it at Ksh 1 800. Find the profit.', [('Selling price is more than buying price → profit', 'Compare the prices.'), ('Profit = SP − BP', 'Formula.'), ('= 1800 − 1500 = 300', 'Subtract.')], 'Profit Ksh 300'),
 ('A farmer buys a goat at Ksh 4 000 and sells it at Ksh 3 500. Find the loss.', [('Selling price is less than buying price → loss', 'Compare.'), ('Loss = BP − SP', 'Formula.'), ('= 4000 − 3500 = 500', 'Subtract.')], 'Loss Ksh 500'),
 ('A trader buys 10 mangoes at Ksh 20 each and sells all for Ksh 250. Find the profit or loss.', [('Buying price = 10 × 20 = 200', 'Total cost.'), ('Selling price = 250', 'Money received.'), ('250 − 200 = 50, so profit', 'Subtract.')], 'Profit Ksh 50'),
]
WORKED[('3-3', 2)] = [
 ('A radio bought at Ksh 1 500 is sold at Ksh 1 800. Find the percentage profit.', [('Profit = 1800 − 1500 = 300', 'Find the profit.'), ('% profit = ' + F(300, 1500) + ' × 100', 'Divide by the buying price.'), ('= 20', 'Calculate.')], '20%'),
 ('A goat bought at Ksh 4 000 is sold at Ksh 3 500. Find the percentage loss.', [('Loss = 4000 − 3500 = 500', 'Find the loss.'), ('% loss = ' + F(500, 4000) + ' × 100', 'Divide by the buying price.'), ('= 12.5', 'Calculate.')], '12.5%'),
 ('An item bought at Ksh 800 is sold at a 10% loss. Find the selling price.', [('Loss = 10% of 800 = ' + F(10, 100) + ' × 800 = 80', 'Find the loss.'), ('SP = BP − loss = 800 − 80', 'Subtract.'), ('= 720', 'Subtract.')], 'Ksh 720'),
]
WORKED[('3-3', 3)] = [
 ('A pair of shoes marked Ksh 2 000 has a 15% discount. Find the selling price.', [('Discount = 15% of 2000 = ' + F(15, 100) + ' × 2000 = 300', 'Find the discount.'), ('SP = marked price − discount', 'Subtract.'), ('= 2000 − 300 = 1700', 'Calculate.')], 'Ksh 1 700'),
 ('A jacket marked Ksh 1 200 is sold at Ksh 1 020. Find the percentage discount.', [('Discount = 1200 − 1020 = 180', 'Find the discount.'), ('% discount = ' + F(180, 1200) + ' × 100', 'Divide by the marked price.'), ('= 15', 'Calculate.')], '15%'),
 ('A radio marked Ksh 5 000 has a 20% discount. Find the selling price.', [('Discount = ' + F(20, 100) + ' × 5000 = 1000', 'Find the discount.'), ('SP = 5000 − 1000', 'Subtract.'), ('= 4000', 'Subtract.')], 'Ksh 4 000'),
]
WORKED[('3-3', 4)] = [
 ('An agent earns 5% commission on sales of Ksh 80 000. Find the commission.', [('Commission = rate × sales', 'Formula.'), (F(5, 100) + ' × 80000', 'Substitute.'), ('= 4000', 'Calculate.')], 'Ksh 4 000'),
 ('A salesman has a basic salary of Ksh 15 000 and 4% commission on sales of Ksh 250 000. Find his total earnings.', [('Commission = ' + F(4, 100) + ' × 250000 = 10000', 'Find the commission.'), ('Total = basic salary + commission', 'Add.'), ('= 15000 + 10000 = 25000', 'Add.')], 'Ksh 25 000'),
 ('An agent earned Ksh 6 000 at 3% commission. Find the value of the sales.', [('3% of sales = 6000', 'Write what we know.'), ('Sales = 6000 ÷ 0.03', 'Divide by the rate.'), ('= 200000', 'Calculate.')], 'Ksh 200 000'),
]
WORKED[('3-3', 5)] = [
 ('A family uses 20 units of water at Ksh 80 per unit. Find the bill.', [('Bill = units × cost per unit', 'Formula.'), ('20 × 80', 'Substitute.'), ('= 1600', 'Multiply.')], 'Ksh 1 600'),
 ('An electricity bill has a fixed charge of Ksh 150 and 40 units at Ksh 25 each. Find the total.', [('Units cost = 40 × 25 = 1000', 'Cost of the units.'), ('Add the fixed charge', 'Fixed charge is extra.'), ('1000 + 150 = 1150', 'Add.')], 'Ksh 1 150'),
 ('A bill is Ksh 900 for 30 units. Find the cost per unit.', [('Cost per unit = bill ÷ units', 'Divide.'), ('900 ÷ 30 = 30', 'Calculate.')], 'Ksh 30 per unit'),
]
