"""Grade 8 Mathematics scenario problems (real Kenyan stories): 1.4 Squares and roots, 1.5 Ratio, rate and proportion, 2.1 Algebraic expressions, 2.2 Linear equations."""
M = '−'
WORKED = {}

# ---------------------------------------------------------------- 1.4 Squares and square roots
WORKED[('1-4', 1)] = [
 ('A square plot has sides of 3.4 m. Use tables of squares to find its area.', [('Area = side × side = 3.4²', 'Area of a square.'), ('Find row 3.4, column 0 in the table', 'Rows give the first two figures.'), ('3.4² = 11.56', 'Read the value.')], '11.56 m²'),
 ('A square classroom has sides of 7.2 m. Find its area from tables, then use it to find 72².', [('Row 7.2 of the squares table: 7.2² = 51.84', 'Area of the room.'), ('72 = 7.2 × 10', 'Write 72 as 10 times 7.2.'), ('72² = 7.2² × 10² = 51.84 × 100', 'Square both parts.'), ('= 5 184', 'Multiply by 100.')], '51.84 m²; 72² = 5 184'),
 ('A square field has sides of 25 m. Use tables to find its area.', [('25 = 2.5 × 10', 'Write 25 as a number from 1 to 10 times 10.'), ('2.5² = 6.25', 'From the table.'), ('25² = 6.25 × 10² = 6.25 × 100', 'Square both parts.'), ('= 625', 'Multiply.')], '625 m²')]
WORKED[('1-4', 2)] = [
 ('A square plot has an area of 54 m². Use tables of square roots to find the length of its side.', [('Side = √54', 'The side squared gives the area.'), ('54 is between 10 and 100: use that table', 'Choose the right table.'), ('Read row 54: √54 = 7.348', 'Table value.'), ('Side ≈ 7.35 m', 'Round to 2 decimal places.')], '7.35 m'),
 ('A square room has an area of 6.25 m². Find its side using tables.', [('Side = √6.25', 'Root of the area.'), ('6.25 is between 1 and 10: use that table', 'Choose the table.'), ('Row 6.2, column 5: √6.25 = 2.500', 'Read it.')], '2.5 m'),
 ('A square farm has an area of 4 000 m². Find its side. Use √40 = 6.325.', [('4 000 = 40 × 100', 'Split into a table number times 100.'), ('√4 000 = √40 × √100', 'Split the root.'), ('= 6.325 × 10', '√100 = 10.'), ('= 63.25', 'Multiply.')], '63.25 m')]
WORKED[('1-4', 3)] = [
 ('A square tile has an area of 0.25 m². Use a calculator to find its side.', [('Side = √0.25', 'Root of the area.'), ('Press the root key and type 0.25', 'Calculator.'), ('√0.25 = 0.5', 'The display.')], '0.5 m'),
 ('Use a calculator to find (a) 17.6² and (b) the side of a square plot of area 361 m².', [('(a) 17.6² = 17.6 × 17.6', 'Square key.'), ('= 309.76', 'Display.'), ('(b) Side = √361', 'Root of the area.'), ('= 19', 'Display.')], '309.76 and 19 m'),
 ('A square dance floor has an area of 150 m². Find the side to 2 decimal places.', [('Side = √150', 'Root of the area.'), ('Calculator shows 12.2474...', 'Long display.'), ('Side ≈ 12.25 m', 'Round to 2 d.p. (the 3rd digit 7 rounds up).'), ('Check: 12.25² = 150.06', 'Close to 150.')], '12.25 m')]
WORKED[('1-4', 4)] = [
 ('A square garden has an area of 144 m². Fencing costs Ksh 150 a metre. Find the cost of fencing all round.', [('Side = √144 = 12 m', 'Root of the area.'), ('Perimeter = 4 × 12 = 48 m', 'Four equal sides.'), ('Cost = 48 × 150', 'Metres times the price.'), ('= 7 200', 'Multiply.')], 'Ksh 7 200'),
 ('Square tiles of side 30 cm cover a 4.5 m by 3.6 m floor. How many tiles are needed?', [('Floor = 4.5 × 3.6 = 16.2 m²', 'Area of the floor.'), ('= 16.2 × 10 000 = 162 000 cm²', '1 m² = 10 000 cm².'), ('One tile = 30² = 900 cm²', 'Square the side.'), ('Tiles = 162 000 ÷ 900 = 180', 'Divide.')], '180 tiles'),
 ('A square shamba has an area of 2.25 hectares. Find its side and the length of fence round it. (1 ha = 10 000 m²)', [('Area = 2.25 × 10 000 = 22 500 m²', 'Change to m².'), ('Side = √22 500 = 150 m', 'Root of the area.'), ('Fence = 4 × 150', 'Perimeter.'), ('= 600 m', 'Multiply.')], 'Side 150 m; fence 600 m')]

# ---------------------------------------------------------------- 1.5 Ratio, rate, proportion, percentage
WORKED[('1-5', 1)] = [
 ('A matatu travels 180 km in 3 hours. Find its average speed in km/h.', [('Speed = distance ÷ time', 'A rate compares two quantities.'), ('= 180 ÷ 3', 'Substitute.'), ('= 60 km/h', 'Divide.')], '60 km/h'),
 ('Mama Mboga buys 5 kg of potatoes for Ksh 400. Find the price per kg and the cost of 12 kg.', [('Price per kg = 400 ÷ 5 = 80', 'Unit rate.'), ('Cost of 12 kg = 12 × 80', 'Multiply the unit rate.'), ('= 960', 'Calculate.')], 'Ksh 80 per kg; Ksh 960'),
 ('A pump delivers 480 litres in 8 minutes. How long will it take to fill a 1 500 litre tank?', [('Rate = 480 ÷ 8 = 60 litres per minute', 'Unit rate.'), ('Time = 1 500 ÷ 60', 'Volume divided by rate.'), ('= 25', 'Divide.')], '25 minutes')]
WORKED[('1-5', 2)] = [
 ('A class has 18 boys and 24 girls. Write the ratio of boys to girls in simplest form.', [('Boys : girls = 18 : 24', 'Write the ratio in order.'), ('Divide both by 6, the HCF of 18 and 24', 'Highest common factor.'), ('= 3 : 4', 'Simplest form.')], '3 : 4'),
 ('A drink mixes 250 ml of juice with 1.5 litres of water. Find the ratio of juice to water.', [('1.5 litres = 1 500 ml', 'Use the same units.'), ('Juice : water = 250 : 1 500', 'Write the ratio.'), ('Divide both by 250', 'Simplify.'), ('= 1 : 6', 'Simplest form.')], '1 : 6'),
 ('Express Ksh 600 to Ksh 1 500 as a ratio and 2 hours to 45 minutes as a ratio.', [('600 : 1 500 = 2 : 5', 'Divide both by 300.'), ('2 hours = 120 minutes', 'Same units.'), ('120 : 45', 'Write the ratio.'), ('= 8 : 3', 'Divide both by 15.')], '2 : 5 and 8 : 3')]
WORKED[('1-5', 3)] = [
 ('Achieng and Brian share a profit of Ksh 7 200 in the ratio 5 : 4. Find each share.', [('Total parts = 5 + 4 = 9', 'Add the ratio parts.'), ('1 part = 7 200 ÷ 9 = 800', 'Value of one part.'), ('Achieng = 5 × 800 = 4 000', 'Her parts.'), ('Brian = 4 × 800 = 3 200', 'His parts.')], 'Ksh 4 000 and Ksh 3 200'),
 ('A farmer divides 120 kg of fertiliser among 3 plots in the ratio 2 : 3 : 5. How much does each plot get?', [('Total parts = 2 + 3 + 5 = 10', 'Add.'), ('1 part = 120 ÷ 10 = 12 kg', 'One part.'), ('Plots: 2 × 12, 3 × 12, 5 × 12', 'Multiply each ratio number.'), ('= 24 kg, 36 kg and 60 kg', 'Check: they add to 120.')], '24 kg, 36 kg and 60 kg'),
 ('The ratio of boys to girls in a school is 3 : 5 and there are 240 learners. If 15 more girls join, find the new ratio.', [('Parts = 3 + 5 = 8, one part = 240 ÷ 8 = 30', 'Find the value of a part.'), ('Boys = 90 and girls = 150', 'Multiply.'), ('New girls = 150 + 15 = 165', 'Add the new girls.'), ('90 : 165 = 6 : 11', 'Divide both by 15.')], '6 : 11')]
WORKED[('1-5', 4)] = [
 ('5 kg of maize flour costs Ksh 600. Find the cost of 8 kg.', [('More flour costs more: direct proportion', 'Reason first.'), ('1 kg costs 600 ÷ 5 = 120', 'Unit cost.'), ('8 kg costs 8 × 120', 'Multiply.'), ('= 960', 'Calculate.')], 'Ksh 960'),
 ('6 workers build a wall in 12 days. How long will 9 workers take at the same rate?', [('More workers need fewer days: inverse proportion', 'Reason first.'), ('Work = 6 × 12 = 72 worker-days', 'The total work.'), ('Days = 72 ÷ 9', 'Share it among 9 workers.'), ('= 8', 'Divide.')], '8 days'),
 ('A bus takes 5 hours from Nairobi to Kisumu at 80 km/h. How long will it take at 100 km/h?', [('Faster speed means less time: inverse', 'Reason first.'), ('Distance = 80 × 5 = 400 km', 'The fixed quantity.'), ('Time = 400 ÷ 100', 'Distance over the new speed.'), ('= 4', 'Divide.')], '4 hours')]
WORKED[('1-5', 5)] = [
 ('A shirt costs Ksh 800. Its price increases by 15%. Find the new price.', [('Increase = 15/100 × 800', 'Percentage of the old price.'), ('= 120', 'Calculate.'), ('New price = 800 + 120', 'Add the increase.'), ('= 920', 'Result.')], 'Ksh 920'),
 ('A phone costs Ksh 24 000. It is reduced by 12.5%. Find the new price.', [('Decrease = 12.5/100 × 24 000', 'Percentage of the old price.'), ('= 3 000', 'Calculate.'), ('New price = 24 000 − 3 000', 'Subtract.'), ('= 21 000', 'Result.')], 'Ksh 21 000'),
 ('Rent rises from Ksh 15 000 to Ksh 16 500. Find the percentage increase.', [('Increase = 16 500 − 15 000 = 1 500', 'Actual change.'), ('% increase = change ÷ original × 100', 'Formula.'), ('= 1 500 ÷ 15 000 × 100', 'Substitute.'), ('= 10%', 'Calculate.')], '10%')]

# ---------------------------------------------------------------- 2.1 Algebraic expressions
WORKED[('2-1', 1)] = [
 ('A matatu fare is f shillings per person. 14 passengers board and the driver spends Ksh 500 on fuel. Write the profit.', [('Money collected = 14 × f = 14f', 'Passengers times the fare.'), ('Fuel cost = 500', 'A number on its own.'), ('Profit = 14f − 500', 'Money in minus money out.')], '14f − 500'),
 ('A bunch of sukuma wiki costs b shillings. Mary buys 5 bunches and pays with Ksh 100. Write her change and find it when b = 15.', [('Cost of 5 bunches = 5b', 'Five times the price.'), ('Change = 100 − 5b', 'Money paid minus the cost.'), ('When b = 15: 100 − 5 × 15 = 100 − 75', 'Substitute.'), ('= 25', 'Subtract.')], '100 − 5b; Ksh 25'),
 ('A rectangular shamba has width x metres and length 6 m more than the width. Write its perimeter and find it when x = 10.', [('Length = x + 6', '6 m more than the width.'), ('Perimeter = 2(x + 6) + 2x', 'Two lengths and two widths.'), ('= 2x + 12 + 2x = 4x + 12', 'Expand and collect.'), ('x = 10: 4(10) + 12 = 52', 'Substitute.')], '4x + 12; 52 m')]
WORKED[('2-1', 2)] = [
 ('A shop sold 4 loaves (l) and 3 packets of milk (m) on Monday and 2 loaves and 5 packets on Tuesday. Write the total sold.', [('Monday: 4l + 3m', 'Write each day.'), ('Tuesday: 2l + 5m', 'Write each day.'), ('Loaves: 4l + 2l = 6l', 'Collect the like terms l.'), ('Packets: 3m + 5m = 8m, so total = 6l + 8m', 'Collect the like terms m.')], '6l + 8m'),
 ('Simplify 5x + 3y − 2x + 4y.', [('Group the x terms: 5x − 2x = 3x', 'Like terms.'), ('Group the y terms: 3y + 4y = 7y', 'Like terms.'), ('Result: 3x + 7y', 'Unlike terms stay separate.')], '3x + 7y'),
 ('Two farms spend 7a − 3b + 4 and 2a − 5b − 1 shillings. Simplify the total spent.', [('Add: (7a − 3b + 4) + (2a − 5b − 1)', 'Write the sum.'), ('a terms: 7a + 2a = 9a', 'Collect.'), ('b terms: ' + M + '3b − 5b = ' + M + '8b', 'Collect.'), ('Numbers: 4 − 1 = 3, so 9a − 8b + 3', 'Collect.')], '9a − 8b + 3')]
WORKED[('2-1', 3)] = [
 ('A tailor charges 3(x + 4) shillings for three dresses, each costing x plus Ksh 4 for buttons. Expand it.', [('3(x + 4)', 'Multiply every term in the bracket.'), ('3 × x = 3x', 'First term.'), ('3 × 4 = 12', 'Second term.'), ('3(x + 4) = 3x + 12', 'Join them.')], '3x + 12'),
 ('A rectangle has width 4 m and length (2x − 3) m. Write the area without brackets.', [('Area = 4(2x − 3)', 'Width times length.'), ('4 × 2x = 8x', 'First term.'), ('4 × ' + M + '3 = ' + M + '12', 'Second term.'), ('Area = 8x − 12', 'Join.')], '8x − 12 m²'),
 ('Expand and simplify 5(2y + 3) − 3(y − 4).', [('5(2y + 3) = 10y + 15', 'First bracket.'), ('' + M + '3(y − 4) = ' + M + '3y + 12', 'Minus times minus is plus.'), ('10y + 15 − 3y + 12', 'Join.'), ('= 7y + 27', 'Collect like terms.')], '7y + 27')]
WORKED[('2-1', 4)] = [
 ('The cost of hiring a tent is C = 50n + 200 shillings for n days. Find the cost for 3 days.', [('Replace n by 3', 'Substitute.'), ('C = 50 × 3 + 200', 'Multiply first.'), ('= 150 + 200', 'Then add.'), ('= 350', 'Result.')], 'Ksh 350'),
 ('The perimeter of a rectangle is P = 2l + 2w. Find P when l = 12 m and w = 7.5 m.', [('P = 2 × 12 + 2 × 7.5', 'Substitute.'), ('= 24 + 15', 'Multiply.'), ('= 39', 'Add.')], '39 m'),
 ('A game gives a score S = 3a² − 2b. Find S when a = 4 and b = 5.', [('S = 3 × 4² − 2 × 5', 'Substitute.'), ('4² = 16, so 3 × 16 = 48', 'Powers first, then multiply.'), ('2 × 5 = 10', 'Multiply.'), ('S = 48 − 10 = 38', 'Subtract.')], '38')]

# ---------------------------------------------------------------- 2.2 Linear equations
WORKED[('2-2', 1)] = [
 ('Solve x + 7 = 15.', [('x + 7 = 15', 'Start.'), ('x = 15 − 7', 'Subtract 7 from both sides.'), ('x = 8', 'Check: 8 + 7 = 15.')], 'x = 8'),
 ('Solve 3x − 5 = 16.', [('3x = 16 + 5', 'Add 5 to both sides.'), ('3x = 21', 'Simplify.'), ('x = 7', 'Divide both sides by 3. Check: 21 − 5 = 16.')], 'x = 7'),
 ('Solve 5(x − 2) = 3x + 6.', [('5x − 10 = 3x + 6', 'Expand the bracket.'), ('5x − 3x = 6 + 10', 'Collect x terms on one side.'), ('2x = 16', 'Simplify.'), ('x = 8', 'Divide by 2. Check: 5 × 6 = 30 = 24 + 6.')], 'x = 8')]
WORKED[('2-2', 2)] = [
 ('Atieno has Ksh 250 more than Brian. Together they have Ksh 1 450. How much does each have?', [('Let Brian have x. Atieno has x + 250', 'Choose a letter.'), ('x + x + 250 = 1 450', 'Form the equation.'), ('2x = 1 200, so x = 600', 'Solve.'), ('Brian: Ksh 600; Atieno: 600 + 250 = 850', 'Check: 600 + 850 = 1 450.')], 'Brian Ksh 600; Atieno Ksh 850'),
 ('A rectangle is 8 m longer than it is wide and its perimeter is 56 m. Find its width and length.', [('Width w, length w + 8', 'Choose a letter.'), ('2(w + w + 8) = 56', 'Perimeter equation.'), ('4w + 16 = 56, so 4w = 40', 'Expand and solve.'), ('w = 10 and length = 18', 'Check: 2(10 + 18) = 56.')], 'Width 10 m; length 18 m'),
 ('A mother is 3 times as old as her son. In 5 years the sum of their ages will be 62. Find their ages now.', [('Son = x, mother = 3x', 'Choose a letter.'), ('(x + 5) + (3x + 5) = 62', 'Each is 5 years older.'), ('4x + 10 = 62, so 4x = 52', 'Solve.'), ('x = 13; mother = 39', 'Check: 18 + 44 = 62.')], 'Son 13 years; mother 39 years')]
WORKED[('2-2', 3)] = [
 ('2 mandazi and 1 tea cost Ksh 50. 3 mandazi and 1 tea cost Ksh 65. Find the price of each.', [('2m + t = 50 and 3m + t = 65', 'Form two equations.'), ('Subtract: (3m + t) − (2m + t) = 65 − 50', 'The t terms cancel.'), ('m = 15', 'Price of a mandazi.'), ('2(15) + t = 50, so t = 20', 'Substitute back.')], 'Mandazi Ksh 15; tea Ksh 20'),
 ('3 pens and 2 books cost Ksh 190. 1 pen and 2 books cost Ksh 130. Find the price of a pen and a book.', [('3p + 2b = 190 and p + 2b = 130', 'Two equations.'), ('Subtract: 2p = 60', 'The b terms cancel.'), ('p = 30', 'Divide by 2.'), ('30 + 2b = 130, so b = 50', 'Substitute back.')], 'Pen Ksh 30; book Ksh 50'),
 ('2 adult and 3 child tickets cost Ksh 1 300. 4 adult and 1 child ticket cost Ksh 1 400. Find each price.', [('2a + 3c = 1 300 and 4a + c = 1 400', 'Two equations.'), ('Multiply the second by 3: 12a + 3c = 4 200', 'Make the c terms equal.'), ('Subtract the first: 10a = 2 900', 'The c terms cancel.'), ('a = 290; 580 + 3c = 1 300, so c = 240', 'Substitute back.')], 'Adult Ksh 290; child Ksh 240')]
WORKED[('2-2', 4)] = [
 ('A boda boda charges Ksh 30 plus Ksh 20 per km. A trip cost Ksh 150. How far was it?', [('30 + 20k = 150', 'Form the equation.'), ('20k = 120', 'Subtract 30.'), ('k = 6', 'Divide by 20.')], '6 km'),
 ('A farmer fences 3 sides of a rectangular plot using 70 m of wire. The length is twice the width. Find the width and length.', [('Two widths and one length: 2w + l = 70', 'Three sides are fenced.'), ('l = 2w, so 2w + 2w = 70', 'Substitute.'), ('4w = 70, so w = 17.5', 'Solve.'), ('l = 35', 'Check: 35 + 35 = 70.')], 'Width 17.5 m; length 35 m'),
 ('A school trip costs Ksh 12 000 for the bus plus Ksh 150 for each learner\'s lunch. The budget is Ksh 33 000. How many learners can go?', [('12 000 + 150n = 33 000', 'Form the equation.'), ('150n = 21 000', 'Subtract 12 000.'), ('n = 140', 'Divide by 150.')], '140 learners')]
