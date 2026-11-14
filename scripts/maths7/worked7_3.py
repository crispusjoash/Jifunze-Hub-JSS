"""Worked examples for Grade 7 Mathematics: Time, Distance and Speed, Temperature, Money, Angles, Geometrical Constructions, Data Handling."""
from mathboard import F

M = '−'
WORKED = {}

# ---------------------------------------------------------------- 3.5 Time, distance and speed
WORKED[('3-5', 1)] = [
 ('Change 2 h 45 min to minutes and 3:25 p.m. to the 24-hour clock.', [('2 h = 2 × 60 = 120 min', '1 hour has 60 minutes.'), ('120 + 45 = 165 min', 'Add the extra minutes.'), ('p.m. times after 12 noon: add 12 hours to the hour', '3 + 12 = 15.'), ('3:25 p.m. = 15:25', 'Write as hours and minutes.')], '165 min; 15:25'),
 ('How long is it from 08:40 to 11:15?', [('From 08:40 to 09:00 is 20 minutes', 'Go to the next whole hour.'), ('From 09:00 to 11:00 is 2 hours', 'Count the whole hours.'), ('From 11:00 to 11:15 is 15 minutes', 'Add the last minutes.'), ('20 min + 2 h + 15 min = 2 h 35 min', 'Add the parts.')], '2 hours 35 minutes'),
 ('Change 3 600 seconds to hours and 2.5 hours to minutes.', [('1 hour = 60 min = 60 × 60 = 3 600 s', 'Seconds in an hour.'), ('3 600 ÷ 3 600 = 1 hour', 'Divide.'), ('2.5 × 60 = 150 minutes', 'Hours to minutes: multiply by 60.')], '1 hour; 150 minutes'),
 ('A film starts at 6:50 p.m. and lasts 1 hour 45 minutes. When does it end?', [('Start in 24-hour time: 18:50', '6 + 12 = 18.'), ('18:50 + 1 h = 19:50', 'Add the hour.'), ('19:50 + 45 min = 20:35', '10 minutes to 20:00, then 35 more.'), ('20:35 = 8:35 p.m.', 'Back to the 12-hour clock.')], '8:35 p.m. (20:35)'),
]
WORKED[('3-5', 2)] = [
 ('A car travels 150 km in 3 hours. Find its speed.', [('Speed = distance ÷ time', 'Formula.'), ('= 150 ÷ 3', 'Substitute.'), ('= 50', 'Work out.')], '50 km/h'),
 ('A runner covers 120 m in 20 seconds. Find the speed in m/s.', [('Speed = distance ÷ time', 'Formula.'), ('= 120 ÷ 20', 'Distance in metres, time in seconds.'), ('= 6', 'Work out.')], '6 m/s'),
 ('A matatu travels at 80 km/h for 2.5 hours. How far does it go?', [('Distance = speed × time', 'Formula.'), ('= 80 × 2.5', 'Substitute.'), ('= 200', 'Work out.')], '200 km'),
 ('A bus travels at 90 km/h. How long does it take to cover 270 km?', [('Time = distance ÷ speed', 'Formula.'), ('= 270 ÷ 90', 'Substitute.'), ('= 3', 'Work out.')], '3 hours'),
]
WORKED[('3-5', 3)] = [
 ('Convert 72 km/h to m/s.', [('72 km = 72 × 1 000 = 72 000 m', 'Kilometres to metres.'), ('1 hour = 3 600 seconds', 'Hours to seconds.'), ('72 000 ÷ 3 600 = 20', 'Divide.')], '20 m/s'),
 ('Convert 15 m/s to km/h.', [('In 1 hour (3 600 s) the distance is 15 × 3 600 = 54 000 m', 'Metres in one hour.'), ('54 000 m = 54 km', 'Metres to kilometres.')], '54 km/h'),
 ('Convert 90 km/h to m/s, and 5 m/s to km/h.', [('km/h to m/s: multiply by 1 000 and divide by 3 600, which is × ' + F(5, 18), 'Shortcut.'), ('90 × ' + F(5, 18) + ' = 25 m/s', '90 ÷ 18 = 5; 5 × 5 = 25.'), ('m/s to km/h: multiply by 3.6', 'Reverse.'), ('5 × 3.6 = 18 km/h', 'Work out.')], '25 m/s and 18 km/h'),
]
WORKED[('3-5', 4)] = [
 ('A bus leaves Nakuru at 7:30 a.m. and travels 240 km at 60 km/h. At what time does it arrive?', [('Time = 240 ÷ 60 = 4 hours', 'Time = distance ÷ speed.'), ('7:30 + 4 h = 11:30', 'Add the time to the start.')], '11:30 a.m.'),
 ('A car travels 120 km in 2 hours and then 180 km in 3 hours. Find its average speed for the whole journey.', [('Total distance = 120 + 180 = 300 km', 'Add the distances.'), ('Total time = 2 + 3 = 5 hours', 'Add the times.'), ('Average speed = 300 ÷ 5', 'Total distance ÷ total time.'), ('= 60', 'Work out.')], '60 km/h'),
 ('A learner walks to school at 4 km/h and takes 30 minutes. How far is the school?', [('30 minutes = 0.5 hour', 'Change the time to hours.'), ('Distance = 4 × 0.5', 'Distance = speed × time.'), ('= 2', 'Work out.')], '2 km'),
 ('A lorry covers 45 km in 45 minutes. Find its speed in km/h.', [('45 min = ' + F(45, 60) + ' h = 0.75 h', 'Change minutes to hours.'), ('Speed = 45 ÷ 0.75', 'Distance ÷ time.'), ('= 60', '0.75 × 60 = 45.')], '60 km/h'),
]

# ---------------------------------------------------------------- 3.6 Temperature
WORKED[('3-6', 1)] = [
 ('Nairobi is 18 °C and Mombasa is 31 °C. Which is hotter and by how many degrees?', [('Compare: 31 is greater than 18', 'The higher reading is hotter.'), ('Difference = 31 − 18 = 13', 'Subtract.')], 'Mombasa, by 13 °C'),
 ('The temperature on a mountain at night is −5 °C. In a freezer it is −12 °C. Which is colder and by how much?', [('On a number line −12 is to the left of −5', 'Smaller means colder.'), ('Difference = −5 − (−12) = −5 + 12', 'Subtract a negative.'), ('= 7', 'Work out.')], 'The freezer, by 7 °C'),
 ('The temperatures in a week were 22, 27, 25, 30, 24, 28, 26 (°C). Find the highest, the lowest and the range.', [('Highest = 30 °C', 'Largest value.'), ('Lowest = 22 °C', 'Smallest value.'), ('Range = 30 − 22', 'Highest minus lowest.'), ('= 8', 'Work out.')], 'Highest 30 °C, lowest 22 °C, range 8 °C'),
]
WORKED[('3-6', 2)] = [
 ('A laboratory thermometer has each division worth 2 °C. The liquid is 4 divisions above the 20 °C mark. What is the reading?', [('4 divisions × 2 °C = 8 °C', 'Value of the extra divisions.'), ('20 + 8 = 28', 'Add to the marked value.')], '28 °C'),
 ('A clinical thermometer reads 38.4 °C. Is the temperature normal? (Normal body temperature is about 37 °C.)', [('Normal = 37 °C', 'The healthy value.'), ('38.4 is greater than 37', 'The reading is higher.'), ('38.4 − 37 = 1.4', 'It is 1.4 °C above normal: a fever.')], 'No, it is 1.4 °C above normal'),
 ('Which instrument would you use to measure: (a) the temperature of a sick child (b) the temperature of boiling water in a laboratory (c) the highest and lowest temperature of a day?', [('(a) a clinical thermometer (range about 35 °C to 42 °C)', 'It measures body temperature.'), ('(b) a laboratory thermometer (−10 °C to 110 °C)', 'It reads up to 100 °C and beyond.'), ('(c) a maximum and minimum thermometer', 'It records both extremes of the day.')], 'Clinical; laboratory; maximum-minimum thermometer'),
]
WORKED[('3-6', 3)] = [
 ('Convert 25 °C to kelvin.', [('K = °C + 273', 'The kelvin scale starts at absolute zero, −273 °C.'), ('K = 25 + 273', 'Substitute.'), ('= 298', 'Add.')], '298 K'),
 ('Convert 300 K to degrees Celsius.', [('°C = K − 273', 'Reverse the rule.'), ('= 300 − 273', 'Substitute.'), ('= 27', 'Subtract.')], '27 °C'),
 ('Write the freezing point (0 °C) and the boiling point (100 °C) of water in kelvin. What temperature in °C is 0 K?', [('0 °C = 0 + 273 = 273 K', 'Add 273.'), ('100 °C = 100 + 273 = 373 K', 'Add 273.'), ('0 K = 0 − 273 = −273 °C', 'Absolute zero, the lowest possible temperature.')], '273 K; 373 K; −273 °C'),
]
WORKED[('3-6', 4)] = [
 ('At 6:00 a.m. the temperature was −3 °C and by noon it was 9 °C. By how much did it rise?', [('Rise = 9 − (−3)', 'Final minus start.'), ('= 9 + 3', 'Subtract a negative.'), ('= 12', 'Work out.')], '12 °C'),
 ('A room is at 22 °C. The temperature falls by 7 °C when the air conditioner is on. Find the new temperature in °C and in kelvin.', [('22 − 7 = 15 °C', 'Fall means subtract.'), ('15 + 273 = 288 K', 'Convert to kelvin.')], '15 °C = 288 K'),
 ('The temperature in Nairobi at 3:00 p.m. was 26 °C and at midnight it was 14 °C. Find the average of the two readings.', [('Add: 26 + 14 = 40', 'Total of the two readings.'), ('Divide by 2: 40 ÷ 2 = 20', 'Average.')], '20 °C'),
]

# ---------------------------------------------------------------- 3.7 Money
WORKED[('3-7', 1)] = [
 ('A shopkeeper buys a shirt for Sh 800 and sells it for Sh 950. Find the profit and the percentage profit.', [('Profit = selling price − buying price = 950 − 800', 'Selling is more than buying, so there is a profit.'), ('= 150', 'Subtract.'), ('% profit = profit ÷ buying price × 100 = 150 ÷ 800 × 100', 'Percentage profit is based on the buying price.'), ('= 18.75', 'Work out.')], 'Profit Sh 150; 18.75%'),
 ('A radio bought at Sh 2 500 is sold for Sh 2 000. Find the loss and the percentage loss.', [('Loss = buying price − selling price = 2 500 − 2 000', 'Selling is less than buying, so there is a loss.'), ('= 500', 'Subtract.'), ('% loss = 500 ÷ 2 500 × 100', 'Based on the buying price.'), ('= 20', 'Work out.')], 'Loss Sh 500; 20%'),
 ('A trader buys a bag of maize for Sh 1 200. At what price must she sell it to make a 25% profit?', [('Profit = 25% of 1 200 = ' + F(25, 100) + ' × 1 200', 'Find the profit amount.'), ('= 300', 'Work out.'), ('Selling price = 1 200 + 300', 'Buying price plus profit.'), ('= 1 500', 'Add.')], 'Sh 1 500'),
]
WORKED[('3-7', 2)] = [
 ('A jacket is marked at Sh 1 500. A discount of 20% is given. Find the discount and the price paid.', [('Discount = 20% of 1 500 = ' + F(20, 100) + ' × 1 500', 'Percentage of the marked price.'), ('= 300', 'Work out.'), ('Price paid = 1 500 − 300', 'Marked price minus discount.'), ('= 1 200', 'Subtract.')], 'Discount Sh 300; Sh 1 200'),
 ('A radio marked at Sh 2 400 is sold for Sh 1 920. Find the discount and the percentage discount.', [('Discount = 2 400 − 1 920', 'Marked minus selling price.'), ('= 480', 'Subtract.'), ('% discount = 480 ÷ 2 400 × 100', 'Based on the marked price.'), ('= 20', 'Work out.')], 'Sh 480; 20%'),
 ('A pair of shoes costs Sh 1 200. Wambui is given a discount of Sh 150. Find the percentage discount.', [('% discount = discount ÷ marked price × 100', 'Formula.'), ('= 150 ÷ 1 200 × 100', 'Substitute.'), ('= 12.5', 'Work out.')], '12.5%'),
]
WORKED[('3-7', 3)] = [
 ('A salesperson earns 5% commission on sales of Sh 240 000. Find the commission.', [('Commission = 5% of 240 000 = ' + F(5, 100) + ' × 240 000', 'Percentage of the sales.'), ('= 12 000', 'Work out.')], 'Sh 12 000'),
 ('An agent earned Sh 8 000 commission on sales of Sh 160 000. Find the percentage commission.', [('% commission = commission ÷ sales × 100', 'Formula.'), ('= 8 000 ÷ 160 000 × 100', 'Substitute.'), ('= 5', 'Work out.')], '5%'),
 ('A sales agent is paid a basic salary of Sh 15 000 plus 4% commission on sales. Find the pay for a month when sales were Sh 300 000.', [('Commission = 4% of 300 000 = ' + F(4, 100) + ' × 300 000', 'Percentage of the sales.'), ('= 12 000', 'Work out.'), ('Total pay = 15 000 + 12 000', 'Basic salary plus commission.'), ('= 27 000', 'Add.')], 'Sh 27 000'),
]
WORKED[('3-7', 4)] = [
 ('An electricity bill charges Sh 20 per unit and a fixed charge of Sh 500. Find the bill for 150 units.', [('Units cost = 150 × 20 = 3 000', 'Units times the rate.'), ('Add the fixed charge: 3 000 + 500', 'Fixed charge is added once.'), ('= 3 500', 'Total.')], 'Sh 3 500'),
 ('A water bill charges Sh 80 per cubic metre and a sewer charge of Sh 260. Find the bill for 18 m³.', [('Water = 18 × 80 = 1 440', 'Cubic metres times the rate.'), ('Add the sewer charge: 1 440 + 260', 'Add the second item.'), ('= 1 700', 'Total.')], 'Sh 1 700'),
 ('A post office charges Sh 50 for the first 20 g of a parcel and Sh 20 for each additional 20 g or part of it. Find the charge for a parcel of 90 g.', [('Weight beyond the first 20 g = 90 − 20 = 70 g', 'Subtract the first 20 g.'), ('70 ÷ 20 = 3.5, so 4 additional parts', 'A part counts as a whole one: round up.'), ('Charge = 50 + 4 × 20', 'First 20 g plus the extras.'), ('= 130', 'Work out.')], 'Sh 130'),
 ('Prepare a bill for: 3 exercise books at Sh 45 each, 2 pens at Sh 20 each and 1 ruler at Sh 30.', [('3 × 45 = 135', 'Books.'), ('2 × 20 = 40', 'Pens.'), ('1 × 30 = 30', 'Ruler.'), ('Total = 135 + 40 + 30 = 205', 'Add the amounts.')], 'Total Sh 205'),
]
WORKED[('3-7', 5)] = [
 ('Njeri has Sh 12 400 on her mobile money account. She sends Sh 5 000 to her mother and the charge is Sh 60. Find her balance.', [('Total taken = 5 000 + 60', 'The amount sent plus the charge.'), ('= 5 060', 'Add.'), ('Balance = 12 400 − 5 060', 'Take it from the account.'), ('= 7 340', 'Subtract.')], 'Sh 7 340'),
 ('A mobile money agent charges Sh 50 to withdraw Sh 3 000. Njeri has Sh 20 000 on the account. How much is left after the withdrawal?', [('Taken from the account = 3 000 + 50 = 3 050', 'Amount plus charge.'), ('20 000 − 3 050', 'Subtract from the balance.'), ('= 16 950', 'Work out.')], 'Sh 16 950'),
 ('Otieno buys airtime worth Sh 250 and pays a bill of Sh 1 850 from his mobile money account, which had Sh 4 000. The transaction charge is Sh 11 for the bill and nothing for airtime. Find the balance.', [('Airtime: 250', 'No charge.'), ('Bill and charge: 1 850 + 11 = 1 861', 'The charge is added to the bill.'), ('Total spent = 250 + 1 861 = 2 111', 'Add.'), ('Balance = 4 000 − 2 111 = 1 889', 'Subtract.')], 'Sh 1 889'),
]

# ---------------------------------------------------------------- 4.1 Angles
WORKED[('4-1', 1)] = [
 ('A straight line has angles x and 65° on one side. Find x.', [('Angles on a straight line add up to 180°', 'A straight line is half a turn.'), ('x + 65 = 180', 'Write the equation.'), ('x = 180 − 65 = 115', 'Subtract.')], '115°'),
 ('Four angles round a point are 90°, 120°, 100° and x. Find x.', [('Angles at a point add up to 360°', 'A full turn.'), ('90 + 120 + 100 + x = 360', 'Write the equation.'), ('310 + x = 360', 'Add the known angles.'), ('x = 50', 'Subtract.')], '50°'),
 ('Two straight lines cross. One angle is (3x + 10)° and the angle vertically opposite it is (5x − 30)°. Find x and the angle.', [('Vertically opposite angles are equal', 'They face each other.'), ('3x + 10 = 5x − 30', 'Write the equation.'), ('40 = 2x, so x = 20', 'Collect terms and divide.'), ('Angle = 3 × 20 + 10 = 70°', 'Substitute.')], 'x = 20; angle 70°'),
]
WORKED[('4-1', 2)] = [
 ('Two parallel lines are cut by a transversal. One angle is 65°. Find its corresponding angle, its alternate angle and the co-interior angle.', [('Corresponding angles are equal: 65°', 'They are in matching positions (F shape).'), ('Alternate angles are equal: 65°', 'They are on opposite sides of the transversal (Z shape).'), ('Co-interior angles add up to 180°: 180 − 65 = 115°', 'They are between the lines on the same side (C shape).')], '65°, 65° and 115°'),
 ('Two parallel lines are cut by a transversal. Co-interior angles are 3x° and (2x + 20)°. Find x and the two angles.', [('Co-interior angles add up to 180°', 'Parallel lines.'), ('3x + 2x + 20 = 180', 'Write the equation.'), ('5x = 160, so x = 32', 'Subtract 20 and divide by 5.'), ('Angles: 3 × 32 = 96° and 2 × 32 + 20 = 84°', 'Check: 96 + 84 = 180 ✓.')], 'x = 32; 96° and 84°'),
 ('Corresponding angles on parallel lines are (2x + 10)° and 70°. Find x.', [('Corresponding angles are equal', 'The lines are parallel.'), ('2x + 10 = 70', 'Write the equation.'), ('2x = 60, so x = 30', 'Subtract 10 and divide by 2.')], 'x = 30'),
]
WORKED[('4-1', 3)] = [
 ('In a parallelogram ABCD angle A = 70°. Find angles B, C and D.', [('Opposite angles are equal: C = A = 70°', 'In a parallelogram.'), ('Adjacent angles add up to 180°: B = 180 − 70 = 110°', 'Co-interior angles between parallel sides.'), ('D = B = 110°', 'The other opposite pair.'), ('Check: 70 + 110 + 70 + 110 = 360°', 'Angles in a quadrilateral.')], 'B = 110°, C = 70°, D = 110°'),
 ('In a parallelogram two adjacent angles are 3x° and (2x + 20)°. Find x and the angles.', [('Adjacent angles add up to 180°', 'Between parallel sides.'), ('3x + 2x + 20 = 180', 'Write the equation.'), ('5x = 160, so x = 32', 'Solve.'), ('96° and 84°', 'Substitute: 3 × 32 and 2 × 32 + 20.')], 'x = 32; 96° and 84°'),
 ('In a rhombus ABCD angle A = 80°. The diagonal AC bisects angle A. Find angle BAC and angle B.', [('A diagonal of a rhombus bisects the angle: angle BAC = 80 ÷ 2 = 40°', 'Halve the angle.'), ('Angle B = 180 − 80 = 100°', 'Adjacent angles add up to 180°.')], 'BAC = 40°; B = 100°'),
]
WORKED[('4-1', 4)] = [
 ('Find the sum of the interior angles of a hexagon.', [('Sum = (n − 2) × 180°', 'Formula for n sides.'), ('= (6 − 2) × 180', 'A hexagon has 6 sides.'), ('= 4 × 180 = 720', 'Work out.')], '720°'),
 ('Find one interior angle and one exterior angle of a regular pentagon.', [('Sum of interior angles = (5 − 2) × 180 = 540°', 'Formula.'), ('One interior angle = 540 ÷ 5 = 108°', 'Divide by the 5 equal angles.'), ('Exterior angle = 180 − 108 = 72°', 'Interior and exterior angles are on a straight line.'), ('Check: 360 ÷ 5 = 72°', 'Exterior angles add up to 360°.')], 'Interior 108°, exterior 72°'),
 ('Each exterior angle of a regular polygon is 40°. How many sides has it?', [('Exterior angles add up to 360°', 'For any polygon.'), ('Number of sides = 360 ÷ 40', 'All exterior angles are equal.'), ('= 9', 'Work out.')], '9 sides'),
 ('Find one interior angle of a regular octagon.', [('Sum of interior angles = (8 − 2) × 180 = 1 080°', 'Formula.'), ('One angle = 1 080 ÷ 8', 'Eight equal angles.'), ('= 135', 'Work out.')], '135°'),
]

# ---------------------------------------------------------------- 4.2 Geometrical constructions (the questions are worded so that the drawing boards can show them)
WORKED[('4-2', 1)] = [
 ('Draw an angle of 70° using a protractor and a ruler.', [('Draw a base line and mark the vertex O', 'Use a ruler.'), ('Place the centre of the protractor on O and its zero line on the base', 'Line them up carefully.'), ('Read from the 0 on the base line up to 70° and make a mark', 'Use the scale that starts at 0 on your arm.'), ('Join O to the mark and label the angle 70°', 'The angle is drawn.')], 'The 70° angle is drawn'),
 ('Draw an angle of 125° using a protractor and say what kind of angle it is.', [('Draw a base line and mark the vertex O', 'Use a ruler.'), ('Place the protractor and read 125° from the 0 on the base', 'The scale 0 to 180 is used.'), ('Mark the point and join it to O', 'Use a ruler.'), ('125° is between 90° and 180°, so it is obtuse', 'Name the angle.')], 'Obtuse angle of 125°'),
 ('Draw an angle of 40° using a protractor and a ruler, then measure it again to check.', [('Draw a base line and mark the vertex O', 'Use a ruler.'), ('Mark 40° with the protractor', 'Centre on O, zero on the base.'), ('Join O to the mark and label the angle', 'Draw the arm.'), ('Measure the angle again: it reads 40°', 'Checking is good practice.')], 'The 40° angle is drawn'),
]
WORKED[('4-2', 2)] = [
 ('Bisect an angle of 80° using a ruler and compasses.', [('Draw the angle and put the compass point on the vertex; draw an arc across both arms', 'The arc marks two points at equal distance.'), ('With the same width, draw arcs from each of the two marks so they cross', 'Equal arcs give the crossing point.'), ('Join the vertex to the crossing with a ruler', 'This is the bisector.'), ('Each half is 80 ÷ 2 = 40°', 'Check with a protractor.')], 'Two angles of 40°'),
 ('Construct an angle of 60° and bisect it to get 30°.', [('Draw a line and an arc from one end; the same width from where the arc cuts the line', 'Two equal arcs make an equilateral triangle.'), ('Join the end to where the arcs cross: this is 60°', 'All angles of an equilateral triangle are 60°.'), ('Bisect the 60° angle', 'Use the bisector steps.'), ('Each half is 30°', '60 ÷ 2 = 30.')], '60° and 30°'),
 ('Construct an angle of 90° and bisect it to get 45°.', [('Draw a line with a point P on it; cut the line on both sides of P with equal arcs', 'Equal distances from P.'), ('Draw bigger arcs from these two points so they cross above P', 'The crossing is above the line.'), ('Join P to the crossing: a 90° angle', 'This is the perpendicular.'), ('Bisect the 90° angle to get 45°', '90 ÷ 2 = 45.')], '90° and 45°'),
]
WORKED[('4-2', 3)] = [
 ('Construct an angle of 120° using a ruler and compasses only.', [('Draw a line AB and a long arc from A', 'The arc cuts AB at C.'), ('With the same width, from C mark the arc at D', 'This is 60°.'), ('With the same width, from D mark the arc at E', 'This is another 60°.'), ('Join A to E', '60 + 60 = 120.')], 'Angle EAB = 120°'),
 ('Construct an angle of 105° using a ruler and compasses only.', [('Step 60° and 120° round an arc from A', 'Same width throughout.'), ('Bisect between 60° and 120° to get 90°', 'Halfway between them.'), ('Bisect between 90° and 120°', 'Equal arcs from the marks on the arc.'), ('Join A to the crossing: 105°', '(90 + 120) ÷ 2 = 105.')], '105° = 90° + 15°'),
 ('Construct an angle of 75° using a ruler and compasses only.', [('Step 60° and 120° round an arc from A', 'Same width throughout.'), ('Bisect between 60° and 120° to get 90°', 'Halfway between them.'), ('Bisect between 60° and 90°', 'Equal arcs from the marks on the arc.'), ('Join A to the crossing: 75°', '(60 + 90) ÷ 2 = 75.')], '75° = 60° + 15°'),
 ('Construct an angle of 7.5° using a ruler and compasses only.', [('Construct 60° from a line AB', 'Two equal arcs.'), ('Bisect 60° to get 30°', '60 ÷ 2 = 30.'), ('Bisect 30° to get 15°', '30 ÷ 2 = 15.'), ('Bisect 15° to get 7.5°', '15 ÷ 2 = 7.5.')], '7.5° = 60° ÷ 2 ÷ 2 ÷ 2'),
 ('A sloping shelf support needs an angle of 22.5°. Construct it using a ruler and compasses only.', [('Step 60° and 120°, and bisect them to get 90°', 'Halfway between them.'), ('Bisect 90° to get 45°', '90 ÷ 2 = 45.'), ('Bisect 45° to get 22.5°', '45 ÷ 2 = 22.5.'), ('Check with a protractor', 'It should read 22.5°.')], '22.5° = 90° ÷ 2 ÷ 2'),
]
WORKED[('4-2', 4)] = [
 ('Construct a triangle with sides 6 cm, 4 cm and 5 cm.', [('Draw the base of 6 cm with a ruler', 'Label the ends A and B.'), ('Set the compasses to 4 cm, put the point on A and draw an arc', 'The third corner is 4 cm from A.'), ('Set the compasses to 5 cm, put the point on B and draw an arc across the first', 'The third corner is 5 cm from B.'), ('Join the crossing C to A and to B', 'The triangle is complete.')], 'Triangle ABC with AB = 6 cm, AC = 4 cm, BC = 5 cm'),
 ('Construct an equilateral triangle of sides 5 cm.', [('Draw a base of 5 cm', 'Label the ends A and B.'), ('With the compasses at 5 cm draw arcs from A and from B', 'The arcs cross above the base.'), ('Join the crossing to A and B', 'Three equal sides.'), ('Measure each angle: 60°', 'Check.')], 'Equilateral triangle with three 60° angles'),
 ('Construct a triangle ABC with AB = 6 cm and AC = 4 cm and the angle at A equal to 60°.', [('Draw AB of 6 cm', 'Use a ruler.'), ('At A construct an angle of 60°', 'Two equal arcs, as before.'), ('Along the new arm mark AC = 4 cm with the compasses', 'Measure from A.'), ('Join C to B', 'The triangle is complete.')], 'Triangle with two sides and the angle between them'),
]
WORKED[('4-2', 5)] = [
 ('Draw a circle of radius 3.5 cm and mark a diameter.', [('Mark the centre O with a pencil', 'The centre is the fixed point.'), ('Open the compasses to 3.5 cm using the ruler', 'The radius.'), ('Put the point on O and turn the pencil round', 'Keep the opening the same.'), ('Draw a line through O to both sides of the circle: the diameter is 7 cm', 'Diameter = 2 × radius.')], 'Circle of radius 3.5 cm with diameter 7 cm'),
 ('Draw two concentric circles with radii 2 cm and 4 cm.', [('Mark one centre O', 'Both circles share this centre.'), ('Draw a circle of radius 2 cm', 'Set the compasses at 2 cm.'), ('Open the compasses to 4 cm without moving the point and draw a second circle', 'Same centre, larger radius.'), ('The ring between them is 4 − 2 = 2 cm wide', 'Concentric circles have the same centre.')], 'Two circles with the same centre'),
 ('Construct a regular hexagon of side 3 cm.', [('Draw a circle of radius 3 cm', 'The radius of a regular hexagon equals its side.'), ('Mark A on the circle; keep the opening 3 cm and step round the circle', 'Mark B, C, D, E and F.'), ('Join the six points in order', 'The hexagon is complete.'), ('Each side is 3 cm and the perimeter is 6 × 3 = 18 cm', 'Six equal sides.')], 'Regular hexagon with perimeter 18 cm'),
]

# ---------------------------------------------------------------- 5.1 Data handling
WORKED[('5-1', 1)] = [
 ('The marks of 20 learners in a quiz are: 5, 7, 6, 5, 8, 7, 5, 6, 7, 7, 8, 5, 6, 7, 5, 8, 6, 7, 7, 6. Make a frequency table.', [('List the different marks: 5, 6, 7, 8', 'The first column of the table.'), ('Tally each mark as you read through the data', 'One stroke for each, a gate for five.'), ('Count the tally: 5 → 5, 6 → 5, 7 → 7, 8 → 3', 'The frequency of each mark.'), ('Check: 5 + 5 + 7 + 3 = 20', 'The total frequency equals the number of learners.')], 'Frequencies: 5 → 5, 6 → 5, 7 → 7, 8 → 3'),
 ('Using the table above, which mark was most common and how many learners scored more than 6?', [('The largest frequency is 7, for the mark 7', 'This is the mode.'), ('Marks above 6 are 7 and 8', 'Pick the rows.'), ('7 + 3 = 10 learners', 'Add their frequencies.')], 'Mark 7; 10 learners'),
 ('Twelve learners were asked how they come to school: walk, bus, walk, bicycle, walk, bus, walk, walk, bicycle, bus, walk, walk. Make a frequency table.', [('Ways: walk, bus, bicycle', 'List the different answers.'), ('Walk: 7, bus: 3, bicycle: 2', 'Count each.'), ('Check: 7 + 3 + 2 = 12', 'Total equals the number of learners.')], 'Walk 7, bus 3, bicycle 2'),
]
WORKED[('5-1', 2)] = [
 ('A shop sold 30 books on Monday, 45 on Tuesday and 20 on Wednesday. Show this in a pictograph where one symbol stands for 10 books.', [('Choose the key: 1 symbol = 10 books', 'Pick a scale that divides all the numbers.'), ('Monday: 30 ÷ 10 = 3 symbols', 'Divide by the key.'), ('Tuesday: 45 ÷ 10 = 4 and a half symbols', 'Half a symbol stands for 5 books.'), ('Wednesday: 20 ÷ 10 = 2 symbols', 'Draw the symbols in rows with a title and a key.')], 'Mon 3, Tue 4½, Wed 2 symbols'),
 ('Choose a suitable key and the number of symbols for 120, 80 and 200 trees planted by three classes.', [('All numbers divide by 40', 'The key must divide each number.'), ('Key: 1 symbol = 40 trees', 'Choose it.'), ('120 → 3 symbols, 80 → 2 symbols, 200 → 5 symbols', 'Divide each by 40.')], '3, 2 and 5 symbols'),
 ('In a pictograph, one star stands for 6 mangoes. Odhiambo has 5 stars and Njoki has 3 stars. How many mangoes do they have altogether?', [('Odhiambo: 5 × 6 = 30', 'Symbols times the key.'), ('Njoki: 3 × 6 = 18', 'Symbols times the key.'), ('Total = 30 + 18 = 48', 'Add.')], '48 mangoes'),
]
WORKED[('5-1', 3)] = [
 ('A bar graph shows the favourite fruit of 40 learners: mango 12, banana 8, orange 15, apple 5. Which fruit is most popular and what is the difference between the most and the least popular?', [('Most popular: orange (15, the tallest bar)', 'Compare the heights.'), ('Least popular: apple (5, the shortest bar)', 'Find the shortest bar.'), ('Difference = 15 − 5 = 10', 'Subtract.'), ('Check the total: 12 + 8 + 15 + 5 = 40', 'The bars add up to the number of learners.')], 'Orange; the difference is 10'),
 ('Choose a scale for a bar graph of the numbers 12, 8, 15 and 5 if the graph paper has 10 squares up.', [('The largest value is 15', 'The scale must fit it.'), ('Use 2 learners for each square: 15 needs 7½ squares', 'An even scale makes reading easy.'), ('Bars: 12 → 6 squares, 8 → 4 squares, 15 → 7½ squares, 5 → 2½ squares', 'Divide each value by 2.')], '1 square = 2 learners'),
 ('The table shows the number of goals scored by a team in 5 matches: 2, 0, 3, 1, 4. How would you draw a bar graph, and what is the total number of goals?', [('Draw the axes: matches along the bottom, goals up the side', 'Label both axes.'), ('Scale: 1 square = 1 goal, bars of height 2, 0, 3, 1 and 4', 'Draw bars of equal width with gaps between.'), ('Total goals = 2 + 0 + 3 + 1 + 4', 'Add the bars.'), ('= 10', 'Work out.')], 'Total 10 goals'),
]
WORKED[('5-1', 4)] = [
 ('A family spends Sh 36 000 a month: food Sh 12 000, rent Sh 9 000, school fees Sh 6 000, other Sh 9 000. Find the angle for each item in a pie chart.', [('Angle = amount ÷ total × 360°', 'The whole circle is 360°.'), ('Food: 12 000 ÷ 36 000 × 360 = 120°', 'One third of the circle.'), ('Rent: 9 000 ÷ 36 000 × 360 = 90°', 'A quarter.'), ('Fees: 6 000 ÷ 36 000 × 360 = 60°; other: 90°', 'Work out the rest.'), ('Check: 120 + 90 + 60 + 90 = 360°', 'The angles add up to 360°.')], 'Food 120°, rent 90°, fees 60°, other 90°'),
 ('In a pie chart of 200 learners, the sector for football has an angle of 72°. How many learners chose football?', [('Fraction = 72 ÷ 360 = ' + F(1, 5), 'The sector as a fraction of the circle.'), ('Learners = ' + F(1, 5) + ' × 200', 'Fraction of the total.'), ('= 40', 'Work out.')], '40 learners'),
 ('The pie chart for 90 learners has sectors for maths 100°, science 140° and English 120°. How many learners are in each?', [('Maths: 100 ÷ 360 × 90 = 25', 'Angle ÷ 360 × total.'), ('Science: 140 ÷ 360 × 90 = 35', 'Work out.'), ('English: 120 ÷ 360 × 90 = 30', 'Work out.'), ('Check: 25 + 35 + 30 = 90 ✓ and 100 + 140 + 120 = 360 ✓', 'Both totals agree.')], 'Maths 25, science 35, English 30'),
]
WORKED[('5-1', 5)] = [
 ('The temperature at a station was 18 °C at 6 a.m., 22 °C at 9 a.m., 27 °C at noon and 25 °C at 3 p.m. Describe how you would draw a line graph and say when it was warmest.', [('Draw time along the bottom and temperature up the side', 'Label both axes with units.'), ('Plot the points (6, 18), (9, 22), (12, 27), (15, 25)', 'Mark each reading.'), ('Join the points with straight lines', 'A line graph shows change over time.'), ('The highest point is at noon: 27 °C', 'Read the peak.')], 'Warmest at noon, 27 °C'),
 ('A cyclist leaves home at 8:00 a.m. He is 20 km away at 9:00 a.m., rests until 9:30 a.m., then is 40 km away at 10:30 a.m. Find his speed in the first hour and during his last stage.', [('First hour: 20 km in 1 h → 20 ÷ 1 = 20 km/h', 'Speed = distance ÷ time.'), ('9:00 to 9:30 the graph is flat: he is resting', 'Distance does not change.'), ('Last stage: 40 − 20 = 20 km in 1 h → 20 km/h', '9:30 to 10:30 is 1 hour.')], '20 km/h and 20 km/h; a 30-minute rest'),
 ('Using the cyclist\'s journey above, find his average speed for the whole trip from 8:00 a.m. to 10:30 a.m.', [('Total distance = 40 km', 'He is 40 km from home at the end.'), ('Total time = 2 h 30 min = 2.5 h', 'Include the rest.'), ('Average speed = 40 ÷ 2.5', 'Total distance ÷ total time.'), ('= 16', 'Work out.')], '16 km/h'),
]
