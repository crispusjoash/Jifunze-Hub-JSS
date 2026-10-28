"""Worked examples for Grade 8 Mathematics: Geometry calculations (4.2 graphs, 4.3 scale drawing) and Data and Probability (5.1, 5.2)."""
from mathboard import F

M = '−'
WORKED = {}

# ---------------------------------------------------------------- 4.2 Coordinates and graphs
WORKED[('4-2', 1)] = [
 ('Plot the point A(3, 2).', [('Start at the origin O(0, 0)', 'Every point is plotted from the origin.'), ('The first number is 3: move 3 units to the right along the x-axis', 'Across first.'), ('The second number is 2: move 2 units up, parallel to the y-axis', 'Then up.'), ('Mark the point and label it A(3, 2)', 'It lies in the first quadrant.')], 'A is 3 right and 2 up'),
 ('Plot the point B(' + M + '2, 3).', [('Start at O(0, 0)', 'Begin at the origin.'), ('First number ' + M + '2: move 2 units to the LEFT', 'Negative x means left.'), ('Second number 3: move 3 units UP', 'Positive y means up.'), ('Mark B(' + M + '2, 3); it is in the second quadrant', 'x negative, y positive.')], 'B is 2 left and 3 up'),
 ('Plot C(' + M + '3, ' + M + '2) and D(2, ' + M + '3).', [('C: from O move 3 left then 2 down', 'Both numbers are negative.'), ('Mark C(' + M + '3, ' + M + '2) in the third quadrant', 'x and y both negative.'), ('D: from O move 2 right then 3 down', 'x positive, y negative.'), ('Mark D(2, ' + M + '3) in the fourth quadrant', 'x positive, y negative.')], 'C in quadrant 3; D in quadrant 4'),
]
WORKED[('4-2', 2)] = [
 ('A point is 4 units across and 1 unit up from O. Write its coordinates.', [('Across (x) = 4', 'Read the horizontal distance first.'), ('Up (y) = 1', 'Then the vertical distance.'), ('Write (x, y) = (4, 1)', 'Put the numbers in brackets.')], '(4, 1)'),
 ('A point is 3 units to the left of O and 2 units up. Write its coordinates and quadrant.', [('Left 3 means x = ' + M + '3', 'Left is negative.'), ('Up 2 means y = 2', 'Up is positive.'), ('Coordinates (' + M + '3, 2)', 'Write (x, y).'), ('x negative and y positive → second quadrant', 'Use the quadrant signs.')], '(' + M + '3, 2); second quadrant'),
 ('In which quadrants are the points P(5, ' + M + '1), Q(' + M + '4, ' + M + '4) and R(0, 3)?', [('P: x positive, y negative → 4th quadrant', 'Signs (+, −).'), ('Q: x and y both negative → 3rd quadrant', 'Signs (−, −).'), ('R: x = 0, so it lies on the y-axis', 'Points on an axis are not in a quadrant.')], 'P: 4th; Q: 3rd; R: on the y-axis'),
]
WORKED[('4-2', 3)] = [
 ('Complete the table for y = 2x + 1 for x = ' + M + '1, 0, 1, 2.', [('x = ' + M + '1: y = 2(' + M + '1) + 1 = ' + M + '2 + 1 = ' + M + '1', 'Substitute x.'), ('x = 0: y = 2(0) + 1 = 1', 'Substitute.'), ('x = 1: y = 2(1) + 1 = 3', 'Substitute.'), ('x = 2: y = 2(2) + 1 = 5', 'Substitute.')], 'y = ' + M + '1, 1, 3, 5'),
 ('Complete the table for y = x + 3 for x = ' + M + '2, 0, 2, 4.', [('x = ' + M + '2: y = ' + M + '2 + 3 = 1', 'Add 3.'), ('x = 0: y = 0 + 3 = 3', 'Add 3.'), ('x = 2: y = 2 + 3 = 5', 'Add 3.'), ('x = 4: y = 4 + 3 = 7', 'Add 3.')], 'y = 1, 3, 5, 7'),
 ('Complete the table for y = 3x − 2 for x = ' + M + '1, 0, 1, 2.', [('x = ' + M + '1: y = 3(' + M + '1) − 2 = ' + M + '3 − 2 = ' + M + '5', 'Substitute.'), ('x = 0: y = 0 − 2 = ' + M + '2', 'Substitute.'), ('x = 1: y = 3 − 2 = 1', 'Substitute.'), ('x = 2: y = 6 − 2 = 4', 'Substitute.')], 'y = ' + M + '5, ' + M + '2, 1, 4'),
]
WORKED[('4-2', 4)] = [
 ('Draw the graph of y = x + 1 for x = 0, 1, 2, 3.', [('Table: (0, 1), (1, 2), (2, 3), (3, 4)', 'y = x + 1 for each x.'), ('Draw axes, mark an equal scale on both', 'Use the same spacing for each unit.'), ('Plot each point', 'Across, then up.'), ('Join with a ruler; extend with arrows; label y = x + 1', 'The points lie on one straight line.')], 'A straight line through (0, 1), (1, 2), (2, 3), (3, 4)'),
 ('Is the point (3, 7) on the line y = 2x + 1?', [('Put x = 3 into y = 2x + 1', 'Substitute the x value.'), ('y = 2(3) + 1 = 7', 'Calculate.'), ('The y value is 7, which matches the point', 'The point fits the equation.')], 'Yes, (3, 7) is on the line'),
 ('Where does the line y = 2x − 3 cross the y-axis?', [('On the y-axis x = 0', 'Every point on the y-axis has x = 0.'), ('y = 2(0) − 3', 'Substitute.'), ('y = ' + M + '3', 'Calculate.')], 'At (0, ' + M + '3)'),
]
WORKED[('4-2', 5)] = [
 ('A taxi charges Ksh 100 plus Ksh 50 per km. Use the graph to read the fare for 3 km.', [('Fare = 100 + 50 × distance', 'The rule behind the line.'), ('At 3 km: 100 + 50 × 3', 'Substitute.'), ('= 100 + 150 = 250', 'Calculate; on the graph go up from 3 km to the line, then across.')], 'Ksh 250'),
 ('A tank fills at 20 litres per minute starting from empty. How many litres are there after 5 minutes? How long to reach 160 litres?', [('Litres = 20 × minutes', 'The rule.'), ('After 5 minutes: 20 × 5 = 100', 'Read up from 5 minutes.'), ('For 160 litres: 160 ÷ 20 = 8', 'Read across from 160 litres.')], '100 litres; 8 minutes'),
 ('A line goes through (0, 100) and (4, 300). Find how much the value rises for each 1 unit across.', [('Rise = 300 − 100 = 200', 'Change in y.'), ('Run = 4 − 0 = 4', 'Change in x.'), ('Rise per 1 across = 200 ÷ 4 = 50', 'Divide.')], 'It rises by 50 for each 1 across')]

# ---------------------------------------------------------------- 4.3 Scale drawing
WORKED[('4-3', 1)] = [
 ('The scale is 1 cm to 5 m. What real length does 3 cm on the drawing stand for?', [('1 cm stands for 5 m', 'Read the scale.'), ('3 cm stand for 3 × 5', 'Multiply by the number of cm.'), ('= 15', 'Calculate.')], '15 m'),
 ('A room 10 m long is drawn 2 cm long. Write the scale as 1 cm to ? m.', [('Real length ÷ drawing length', 'Divide to find what 1 cm stands for.'), ('10 ÷ 2 = 5', 'Calculate.'), ('So 1 cm stands for 5 m', 'Write the scale.')], '1 cm : 5 m'),
 ('The scale is 1 cm to 2 km. A road is drawn 6 cm long. How long is the real road?', [('1 cm = 2 km', 'Read the scale.'), ('6 cm = 6 × 2', 'Multiply.'), ('= 12', 'Calculate.')], '12 km'),
]
WORKED[('4-3', 2)] = [
 ('Write the scale 1 cm to 5 m as a ratio 1 : n.', [('Change 5 m to cm: 5 × 100 = 500 cm', 'Both sides must use the same unit.'), ('1 cm : 500 cm', 'Write both in cm.'), ('= 1 : 500', 'Drop the units.')], '1 : 500'),
 ('Write the scale 1 cm to 2 km as a ratio.', [('2 km = 2 × 1000 m = 2000 m', 'Change km to m.'), ('2000 m = 2000 × 100 = 200 000 cm', 'Change m to cm.'), ('1 cm : 200 000 cm = 1 : 200 000', 'Write the ratio.')], '1 : 200 000'),
 ('Write the scale 1 : 20 000 as 1 cm to ? m.', [('1 cm stands for 20 000 cm', 'Read the ratio.'), ('20 000 ÷ 100 = 200', 'Change cm to m.'), ('So 1 cm stands for 200 m', 'Write the scale.')], '1 cm : 200 m'),
]
WORKED[('4-3', 3)] = [
 ('The scale is 1 cm to 5 km. Two towns are 8 cm apart on the map. Find the real distance.', [('Real distance = map distance × scale', 'Multiply.'), ('8 × 5', 'Substitute.'), ('= 40', 'Calculate.')], '40 km'),
 ('A field is 60 m long. Find its length on a drawing with the scale 1 cm to 10 m.', [('Drawing length = real length ÷ scale', 'Divide.'), ('60 ÷ 10', 'Substitute.'), ('= 6', 'Calculate.')], '6 cm'),
 ('On a map with scale 1 : 50 000, two villages are 6 cm apart. Find the real distance in km.', [('6 × 50 000 = 300 000 cm', 'Multiply by the ratio.'), ('300 000 ÷ 100 = 3000 m', 'Change cm to m.'), ('3000 ÷ 1000 = 3 km', 'Change m to km.')], '3 km'),
]
WORKED[('4-3', 4)] = [
 ('A room 8 m by 6 m is drawn with scale 1 cm to 2 m. Find the drawing lengths.', [('Length: 8 ÷ 2 = 4 cm', 'Divide by the scale.'), ('Width: 6 ÷ 2 = 3 cm', 'Divide by the scale.'), ('Draw a rectangle 4 cm by 3 cm', 'Use a ruler.')], '4 cm by 3 cm'),
 ('A door 1 m wide is drawn on the same plan (1 cm to 2 m). Find its drawing width.', [('1 ÷ 2 = 0.5', 'Divide by the scale.'), ('The door gap is 0.5 cm', 'Use the ruler to mark 5 mm.')], '0.5 cm'),
 ('A field 100 m by 50 m is drawn with scale 1 cm to 10 m. Find the drawing sizes and the drawn perimeter.', [('100 ÷ 10 = 10 cm and 50 ÷ 10 = 5 cm', 'Divide each side.'), ('Drawing perimeter = 2(10 + 5)', 'Add the four sides.'), ('= 30', 'Calculate.')], '10 cm by 5 cm; drawn perimeter 30 cm'),
]
WORKED[('4-3', 5)] = [
 ('A road measures 7 cm on a map with scale 1 cm to 5 km. Find the real length.', [('7 × 5', 'Multiply by the scale.'), ('= 35', 'Calculate.')], '35 km'),
 ('A school is 4 cm from the market on a map with scale 1 cm to 2 km. Find the real distance.', [('4 × 2', 'Multiply by the scale.'), ('= 8', 'Calculate.')], '8 km'),
 ('A driver travels 60 km. How long is that on a map with scale 1 cm to 5 km?', [('60 ÷ 5', 'Divide by the scale.'), ('= 12', 'Calculate.')], '12 cm'),
]

# ---------------------------------------------------------------- 5.1 Data presentation and interpretation
WORKED[('5-1', 1)] = [
 ('The frequency table shows mango 4, orange 3, banana 2, apple 1. Find the total number of learners and the most popular fruit.', [('Total = 4 + 3 + 2 + 1', 'Add the frequencies.'), ('= 10', 'Calculate.'), ('Highest frequency is 4 (mango)', 'Compare the numbers.')], '10 learners; mango is the most popular'),
 ('Tally marks: A |||| ||, B |||| , C ||| . Write the frequencies and the total.', [('Count each group: |||| || = 7', 'Five and two.'), ('|||| = 4 and ||| = 3', 'Count the others.'), ('Total = 7 + 4 + 3 = 14', 'Add.')], 'A 7, B 4, C 3; total 14'),
 ('In a survey, 6 chose football, 5 chose netball and 9 chose athletics. How many more chose athletics than football?', [('Athletics = 9, football = 6', 'Read the frequencies.'), ('9 − 6 = 3', 'Subtract.')], '3 more learners'),
]
WORKED[('5-1', 2)] = [
 ('Bars show mango 8, orange 6, banana 4, apple 2. How many more learners chose mango than apple? Find the total.', [('Mango − apple = 8 − 2', 'Subtract the bar heights.'), ('= 6', 'Calculate.'), ('Total = 8 + 6 + 4 + 2 = 20', 'Add all the bars.')], '6 more; 20 learners in all'),
 ('In a pictogram one picture stands for 4 learners. Football has 5 pictures. How many learners is that?', [('1 picture = 4 learners', 'Read the key.'), ('5 pictures = 5 × 4', 'Multiply.'), ('= 20', 'Calculate.')], '20 learners'),
 ('In a pictogram 1 picture = 10 books. Class A has 3 and a half pictures. How many books?', [('3 pictures = 3 × 10 = 30', 'Whole pictures.'), ('Half a picture = 5', 'Half of 10.'), ('Total = 30 + 5 = 35', 'Add.')], '35 books'),
]
WORKED[('5-1', 3)] = [
 ('Rainfall: Jan 20 mm, Feb 35 mm, Mar 25 mm, Apr 45 mm. Which month had the most rain and what is the difference between Feb and Jan?', [('Largest value: 45 mm in April', 'Compare the values.'), ('Feb − Jan = 35 − 20', 'Subtract.'), ('= 15', 'Calculate.')], 'April; 15 mm'),
 ('Find the total rainfall from the table above and the increase from Mar to Apr.', [('Total = 20 + 35 + 25 + 45', 'Add the four months.'), ('= 125', 'Calculate.'), ('Apr − Mar = 45 − 25 = 20', 'Subtract.')], 'Total 125 mm; increase 20 mm'),
 ('Temperatures: 6 am 14°, 12 noon 26°, 6 pm 20°. Say when it was hottest and by how much it rose from 6 am to noon.', [('Highest value 26° at noon', 'Compare.'), ('Rise = 26 − 14', 'Subtract.'), ('= 12', 'Calculate.')], 'Noon; it rose 12 degrees'),
]
WORKED[('5-1', 4)] = [
 ('Find the mean of 6, 8, 7, 9 and 10.', [('Add the values: 6 + 8 + 7 + 9 + 10 = 40', 'Find the sum.'), ('Count the values: 5', 'Number of values.'), ('Mean = 40 ÷ 5 = 8', 'Sum divided by number.')], '8'),
 ('The mean of 4 numbers is 7. Three of them are 5, 8 and 9. Find the fourth.', [('Total = mean × number of values = 4 × 7 = 28', 'Find the total.'), ('Sum of the three = 5 + 8 + 9 = 22', 'Add the known numbers.'), ('Fourth = 28 − 22 = 6', 'Subtract.')], '6'),
 ('A learner scored 12, 15, 18, 14 and 16. Find the mean.', [('Sum = 12 + 15 + 18 + 14 + 16 = 75', 'Add.'), ('Mean = 75 ÷ 5', 'Divide by 5.'), ('= 15', 'Calculate.')], '15'),
]
WORKED[('5-1', 5)] = [
 ('Find the mode of 3, 5, 4, 5, 6, 5, 7.', [('Count each number: 5 appears 3 times', 'Tally the values.'), ('All the others appear once', 'Check the rest.'), ('Mode = the value that occurs most = 5', 'The most frequent.')], '5'),
 ('Find the median of 3, 9, 5, 1, 7.', [('Arrange in order: 1, 3, 5, 7, 9', 'Order from least to greatest.'), ('There are 5 values; the middle one is the 3rd', 'Find the middle position.'), ('Median = 5', 'Read the middle value.')], '5'),
 ('Find the median of 2, 4, 6, 8.', [('Already in order: 2, 4, 6, 8', 'Check the order.'), ('Four values: the middle two are 4 and 6', 'Even number of values.'), ('Median = (4 + 6) ÷ 2 = 5', 'Mean of the two middle values.')], '5'),
]

# ---------------------------------------------------------------- 5.2 Probability
WORKED[('5-2', 1)] = [
 ('List the outcomes when a coin is tossed twice.', [('First toss H or T; second toss H or T', 'Each toss has two outcomes.'), ('If the first is H: HH, HT', 'Combine.'), ('If the first is T: TH, TT', 'Combine.')], 'HH, HT, TH, TT (4 outcomes)'),
 ('A die is rolled. List the outcomes for "an even number".', [('A die has faces 1, 2, 3, 4, 5, 6', 'All outcomes.'), ('Even numbers are 2, 4, 6', 'Pick the even ones.')], '2, 4, 6'),
 ('A bag has 2 red and 1 blue ball. List the possible colours and say how many outcomes in total.', [('Colours: red and blue', 'Possible results.'), ('Balls: R1, R2, B', 'Each ball is an outcome.'), ('Total outcomes = 3', 'Count them.')], 'Colours red and blue; 3 equally likely balls'),
]
WORKED[('5-2', 2)] = [
 ('A coin is tossed 20 times and gives 12 heads. Find the relative frequency of heads.', [('Relative frequency = times it happens ÷ number of trials', 'Formula.'), ('12 ÷ 20', 'Substitute.'), ('= 0.6', 'Calculate.')], '0.6'),
 ('A die is rolled 30 times and a 6 appears 6 times. Find the relative frequency of a 6.', [(F(6, 30), 'Times ÷ trials.'), ('Simplify by 6: ' + F(1, 5), 'Divide top and bottom by 6.'), ('= 0.2', 'As a decimal.')], F(1, 5) + ' = 0.2'),
 ('About how many heads do we expect in 100 tosses of a fair coin?', [('P(head) = ' + F(1, 2), 'One of the two outcomes.'), ('Expected = ' + F(1, 2) + ' × 100', 'Probability times trials.'), ('= 50', 'Calculate.')], 'About 50 heads'),
]
WORKED[('5-2', 3)] = [
 ('A fair die is rolled. Find P(5) and P(even number).', [('Total outcomes = 6', 'Faces 1 to 6.'), ('P(5) = ' + F(1, 6), 'One favourable outcome.'), ('Even: 2, 4, 6 → 3 outcomes', 'Count the favourable outcomes.'), ('P(even) = ' + F(3, 6) + ' = ' + F(1, 2), 'Simplify.')], 'P(5) = ' + F(1, 6) + '; P(even) = ' + F(1, 2)),
 ('A bag has 3 red and 2 blue balls. Find P(red) as a fraction, decimal and percentage.', [('Total balls = 3 + 2 = 5', 'Total outcomes.'), ('P(red) = ' + F(3, 5), 'Favourable over total.'), ('Decimal: 3 ÷ 5 = 0.6', 'Divide.'), ('Percentage: 0.6 × 100 = 60%', 'Multiply by 100.')], F(3, 5) + ' = 0.6 = 60%'),
 ('A bag has 4 red, 3 green and 3 blue balls. Find P(green) and P(not green).', [('Total = 4 + 3 + 3 = 10', 'Count the balls.'), ('P(green) = ' + F(3, 10), 'Favourable over total.'), ('P(not green) = 1 − ' + F(3, 10), 'The probabilities add up to 1.'), ('= ' + F(7, 10), 'Subtract.')], 'P(green) = 0.3; P(not green) = 0.7'),
]
WORKED[('5-2', 4)] = [
 ('A fair die is rolled. State whether the event is certain, likely, unlikely or impossible: (a) a 7 (b) a number less than 7.', [('(a) No face shows 7 → P = 0', 'It cannot happen.'), ('(a) is impossible', 'Probability 0.'), ('(b) every face is less than 7 → P = 1', 'It always happens.'), ('(b) is certain', 'Probability 1.')], '(a) impossible; (b) certain'),
 ('Put these in order from least likely to most likely: P = 0.9, 0, 0.5, 1, 0.1.', [('Order the numbers: 0, 0.1, 0.5, 0.9, 1', 'Smaller probability means less likely.'), ('0 is impossible, 1 is certain', 'The ends of the scale.')], '0, 0.1, 0.5, 0.9, 1'),
 ('The chance of rain tomorrow is 0.7. Describe the event and find the chance of no rain.', [('0.7 is close to 1 → likely', 'Use the probability scale.'), ('P(no rain) = 1 − 0.7', 'The two chances add up to 1.'), ('= 0.3', 'Subtract.')], 'Likely; P(no rain) = 0.3'),
]
WORKED[('5-2', 5)] = [
 ('The forecast says 40% chance of rain. Write this as a decimal and find the chance of no rain.', [('40% = 40 ÷ 100 = 0.4', 'Change to a decimal.'), ('P(no rain) = 1 − 0.4', 'Complement.'), ('= 0.6', 'Subtract.')], '0.4; 0.6'),
 ('P(win) = ' + F(1, 5) + '. Find P(not win) and the number of wins expected in 50 games.', [('P(not win) = 1 − ' + F(1, 5) + ' = ' + F(4, 5), 'Complement.'), ('Expected wins = ' + F(1, 5) + ' × 50', 'Probability times games.'), ('= 10', 'Calculate.')], 'P(not win) = ' + F(4, 5) + '; about 10 wins'),
 ('A bag has 3 red and 7 blue balls. Find P(not red) as a decimal.', [('Total = 10', 'Count the balls.'), ('P(red) = 0.3', '3 ÷ 10.'), ('P(not red) = 1 − 0.3 = 0.7', 'Complement.')], '0.7'),
]
