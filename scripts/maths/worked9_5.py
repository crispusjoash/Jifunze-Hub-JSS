"""Worked examples for Grade 9 Mathematics, strand 4 (Geometry): 4.1 Coordinates and graphs; 4.2 Scale drawing."""
WORKED = {}

# ---------------- 4.1 Coordinates and graphs
WORKED[('4-1', 1)] = [
 ('Plot the point A(2, 3) on the Cartesian plane.', [('Start at the origin (0, 0)', 'Both axes cross here.'), ('Move 2 units right along the x-axis', 'The first number is x.'), ('Move 3 units up parallel to the y-axis', 'The second number is y.'), ('Mark the point and label it A', 'Done.')], 'A is 2 right and 3 up from the origin'),
 ('Plot B(−1, 4) and C(−3, −2).', [('B: from the origin, 1 left, then 4 up', 'Negative x is to the left.'), ('Mark B', 'Label it.'), ('C: 3 left, then 2 down', 'Negative y is downwards.'), ('Mark C', 'Label it.')], 'B in the top-left, C in the bottom-left'),
 ('Plot P(1, 1), Q(4, 1) and R(4, 3). Join them and name the shape. Find its area.', [('Plot the three points', 'Right 1 up 1, right 4 up 1, right 4 up 3.'), ('PQ is horizontal and QR is vertical', 'They meet at a right angle at Q.'), ('The shape is a right-angled triangle', 'Name it.'), ('Area = ½ × PQ × QR = ½ × 3 × 2 = 3 square units', 'PQ = 3 and QR = 2.')], 'Right-angled triangle of area 3 square units')]
WORKED[('4-1', 2)] = [
 ('Draw the graph of y = 2x + 1 for x from −1 to 2.', [('x = −1: y = 2(−1) + 1 = −1', 'First point.'), ('x = 0: y = 1, x = 1: y = 3, x = 2: y = 5', 'Complete the table.'), ('Plot (−1, −1), (0, 1), (1, 3), (2, 5)', 'On the grid.'), ('Join with a ruler and extend both ends', 'A straight line.')], 'A straight line through (0, 1) with gradient 2'),
 ('Draw y = −x + 3 using a table for x = −1, 0, 1, 2, 3.', [('x = −1: y = 4; x = 0: y = 3; x = 1: y = 2', 'Substitute.'), ('x = 2: y = 1; x = 3: y = 0', 'Continue.'), ('Plot the points (−1, 4) … (3, 0)', 'On the grid.'), ('Join with a ruler', 'It slopes downwards.')], 'A line through (0, 3) and (3, 0)'),
 ('Draw y = ½x − 2 for x = −2, 0, 2, 4.', [('x = −2: y = ½(−2) − 2 = −3', 'First point.'), ('x = 0: y = −2; x = 2: y = −1; x = 4: y = 0', 'Other points.'), ('Plot (−2, −3), (0, −2), (2, −1), (4, 0)', 'Choose even x to avoid fractions.'), ('Join with a ruler', 'Gentle upward slope.')], 'A line through (0, −2) and (4, 0)')]
WORKED[('4-1', 3)] = [
 ('Draw the line y = 3.', [('Every point has y = 3, whatever x is', 'Meaning.'), ('Plot (−2, 3), (0, 3) and (4, 3)', 'Three points.'), ('Join: the line is horizontal', 'Parallel to the x-axis.')], 'A horizontal line 3 units above the x-axis'),
 ('Draw the line x = −2.', [('Every point has x = −2', 'Meaning.'), ('Plot (−2, −3), (−2, 0) and (−2, 4)', 'Three points.'), ('Join: the line is vertical', 'Parallel to the y-axis.')], 'A vertical line 2 units left of the y-axis'),
 ('Draw y = 3 and x = −2 on the same axes and state where they meet.', [('Draw the horizontal line y = 3', 'First line.'), ('Draw the vertical line x = −2', 'Second line.'), ('They cross at x = −2 and y = 3', 'Read the crossing.')], 'They meet at (−2, 3)')]
WORKED[('4-1', 4)] = [
 ('Draw y = 2x + 1 quickly using its gradient and y-intercept.', [('Compare with y = mx + c: m = 2 and c = 1', 'Read them.'), ('Mark (0, 1) on the y-axis', 'The start.'), ('Gradient 2 = 2/1: move 1 right and 2 up to (1, 3)', 'Rise over run.'), ('Join and extend', 'Ruler.')], 'Line through (0, 1) and (1, 3)'),
 ('Draw y = −3x + 4 quickly.', [('m = −3 and c = 4', 'Read them.'), ('Mark (0, 4)', 'The y-intercept.'), ('−3 = −3/1: move 1 right and 3 down to (1, 1)', 'Negative means down.'), ('Join and extend', 'Ruler.')], 'Line through (0, 4) and (1, 1)'),
 ('Draw 2y = x + 6 quickly.', [('Divide by 2: y = ½x + 3', 'Make y the subject.'), ('m = ½ and c = 3: mark (0, 3)', 'Start.'), ('Move 2 right and 1 up to (2, 4)', 'Rise 1, run 2.'), ('Join and extend', 'Ruler.')], 'Line through (0, 3) and (2, 4)')]
WORKED[('4-1', 5)] = [
 ('Draw the line through (0, 2) parallel to y = 2x − 1 and write its equation.', [('Parallel lines have the same gradient: m = 2', 'Rule.'), ('It cuts the y-axis at 2, so c = 2', 'Given point.'), ('y = 2x + 2', 'Equation.'), ('Draw through (0, 2) and (1, 4)', 'Plot.')], 'y = 2x + 2'),
 ('Write the equation of the line through (1, 5) parallel to y = 3x + 4.', [('m = 3', 'Same gradient.'), ('y − 5 = 3(x − 1)', 'Point and gradient.'), ('y = 3x + 2', 'Simplify.')], 'y = 3x + 2'),
 ('Find the line through (−2, 1) parallel to 2y = x + 4.', [('y = ½x + 2, so m = ½', 'Make y the subject.'), ('y − 1 = ½(x + 2)', 'Point and gradient.'), ('y = ½x + 2', 'Simplify: ½x + 1 + 1.')], 'y = ½x + 2')]
WORKED[('4-1', 6)] = [
 ('Show that y = 3x + 1 and y = 3x − 5 are parallel.', [('Gradient of the first = 3', 'Read m.'), ('Gradient of the second = 3', 'Read m.'), ('The gradients are equal, so the lines are parallel', 'Rule.')], 'Parallel'),
 ('Show that 3x − y = 5 is parallel to y = 3x + 2.', [('3x − y = 5 gives y = 3x − 5', 'Make y the subject.'), ('Gradient = 3', 'Read m.'), ('Same as 3 in y = 3x + 2, so they are parallel', 'Compare.')], 'Parallel'),
 ('Find k so that y = kx + 2 is parallel to 2y = 6x + 1.', [('2y = 6x + 1 gives y = 3x + ½', 'Divide by 2.'), ('Gradient = 3', 'Read m.'), ('Parallel lines have equal gradients, so k = 3', 'Rule.')], 'k = 3')]
WORKED[('4-1', 7)] = [
 ('Find the line through the origin perpendicular to y = 2x.', [('Gradient of y = 2x is 2', 'Read m.'), ('Perpendicular gradient = −1 ÷ 2 = −½', 'Negative reciprocal.'), ('y = −½x', 'Through the origin, c = 0.')], 'y = −½x'),
 ('Draw the line through (0, 1) perpendicular to y = 3x + 2.', [('m = 3, so the perpendicular has m = −⅓', 'Negative reciprocal.'), ('c = 1, so y = −⅓x + 1', 'It cuts the y-axis at 1.'), ('Plot (0, 1) and move 3 right and 1 down to (3, 0)', 'Rise −1, run 3.')], 'y = −⅓x + 1'),
 ('Find the line through (4, 3) perpendicular to y = −2x + 1.', [('m = −2, so the perpendicular has m = ½', 'Negative reciprocal.'), ('y − 3 = ½(x − 4)', 'Point and gradient.'), ('y = ½x + 1', 'Simplify.')], 'y = ½x + 1')]
WORKED[('4-1', 8)] = [
 ('A line has gradient 4. Find the gradient of a line perpendicular to it.', [('m₁ × m₂ = −1', 'Perpendicular rule.'), ('4 × m₂ = −1', 'Substitute.'), ('m₂ = −¼', 'Divide by 4.')], '−¼'),
 ('Find the gradient of a line perpendicular to 2y = 3x + 1.', [('y = (3/2)x + ½, so m = 3/2', 'Make y the subject.'), ('Perpendicular gradient = −2/3', 'Negative reciprocal.')], '−2/3'),
 ('Show that the lines y = 2x + 3 and 2y + x = 8 are perpendicular.', [('First: m₁ = 2', 'Read it.'), ('Second: 2y = −x + 8, y = −½x + 4, so m₂ = −½', 'Make y the subject.'), ('m₁ × m₂ = 2 × (−½) = −1', 'The product is −1.')], 'The product is −1, so they are perpendicular')]
WORKED[('4-1', 9)] = [
 ('A taxi graph is a straight line from (0, 100) to (10, 600) with x in km and y in shillings. Find the cost per km and the fixed charge.', [('Fixed charge = value at x = 0 = Ksh 100', 'y-intercept.'), ('Gradient = (600 − 100) ÷ (10 − 0)', 'Rise over run.'), ('= 50, so Ksh 50 per km', 'Cost per km.')], 'Fixed charge Ksh 100; Ksh 50 per km'),
 ('Using y = 50x + 100, find the cost of a 7 km trip.', [('Substitute x = 7', 'Put the distance in.'), ('y = 50 × 7 + 100', 'Calculate.'), ('= 450', 'Add.')], 'Ksh 450'),
 ('Using y = 50x + 100, how far can a passenger travel for Ksh 800?', [('Put y = 800: 800 = 50x + 100', 'Substitute.'), ('700 = 50x', 'Subtract 100.'), ('x = 14', 'Divide by 50.')], '14 km')]
WORKED[('4-1', 10)] = [
 ('Solve y = x + 1 and y = −x + 5 by drawing graphs.', [('First line: points (0, 1), (2, 3)', 'Table or intercept.'), ('Second line: points (0, 5), (2, 3)', 'Table or intercept.'), ('Draw both on the same axes', 'Ruler.'), ('They cross at (2, 3), so x = 2 and y = 3', 'Read the crossing.')], 'x = 2, y = 3'),
 ('Solve y = 2x − 1 and y = x + 1 graphically.', [('y = 2x − 1: (0, −1), (1, 1), (2, 3)', 'Points.'), ('y = x + 1: (0, 1), (1, 2), (2, 3)', 'Points.'), ('Both pass through (2, 3)', 'Common point.')], 'x = 2, y = 3'),
 ('Solve x + y = 6 and x − y = 2 graphically.', [('x + y = 6: intercepts (6, 0) and (0, 6)', 'Set x = 0 and y = 0.'), ('x − y = 2: intercepts (2, 0) and (0, −2)', 'Set x = 0 and y = 0.'), ('Draw both lines', 'Ruler.'), ('They cross at (4, 2). Check: 4 + 2 = 6 and 4 − 2 = 2', 'Verify.')], 'x = 4, y = 2')]
WORKED[('4-1', 11)] = [
 ('Make a table of values for y = x² for x from −3 to 3.', [('x = −3: y = 9; x = −2: y = 4; x = −1: y = 1', 'Square each.'), ('x = 0: y = 0', 'Zero.'), ('x = 1: y = 1; x = 2: y = 4; x = 3: y = 9', 'Symmetric.')], 'y = 9, 4, 1, 0, 1, 4, 9'),
 ('Plot the points and draw the curve y = x².', [('Plot (−3, 9), (−2, 4), (−1, 1), (0, 0), (1, 1), (2, 4), (3, 9)', 'On the grid.'), ('Join with a smooth curve, not a ruler', 'It is a curve.'), ('The curve is a U-shape symmetric about the y-axis', 'The parabola.')], 'A U-shaped curve with its lowest point at (0, 0)'),
 ('Use the curve to read y when x = 1.5 and x when y = 6.25.', [('x = 1.5: go up from 1.5 to the curve and across: y = 2.25', 'Read y.'), ('y = 6.25: go across from 6.25 to the curve and down: x = 2.5', 'Read x.'), ('Also x = −2.5 by symmetry', 'Two answers.')], 'y = 2.25; x = 2.5 or −2.5')]
WORKED[('4-1', 12)] = [
 ('Choose a scale to plot values of y from 0 to 500 on a 10 cm axis.', [('Range = 500 on 10 cm', 'The data span.'), ('500 ÷ 10 = 50', 'Value per cm.'), ('Scale: 1 cm represents 50 units', 'Easy to read.')], '1 cm to 50 units'),
 ('A graph has x from 0 to 8 across 16 cm. Choose the x scale and say where x = 5 is.', [('16 ÷ 8 = 2 cm per unit', 'Divide the length by the range.'), ('x = 5 is at 5 × 2 = 10 cm', 'Multiply.')], '2 cm to 1 unit; x = 5 at 10 cm'),
 ('On a graph with scale 1 cm : 20 km on the y-axis, a point is 7.5 cm up. Find the value.', [('Value = 7.5 × 20', 'Distance times scale.'), ('= 150 km', 'Calculate.')], '150 km')]

# ---------------- 4.2 Scale drawing
WORKED[('4-2', 1)] = [
 ('Change the compass bearing N30°E to a true bearing.', [('N30°E is 30° east of north', 'Start at north.'), ('True bearings are measured clockwise from north', 'Rule.'), ('Bearing = 030°', 'Three figures.')], '030°'),
 ('Change S40°E to a true bearing.', [('Start at north and turn clockwise to south: 180°', 'South is 180°.'), ('S40°E is 40° before south on the east side', 'East of south.'), ('Bearing = 180° − 40° = 140°', 'Subtract.')], '140°'),
 ('Write the true bearing of (a) due east (b) due west.', [('North = 000°, east = 090°', 'Quarter turn clockwise.'), ('South = 180°, west = 270°', 'Three quarters of a turn.')], 'East 090°, west 270°')]
WORKED[('4-2', 2)] = [
 ('Town B is 6 km east and 6 km north of A. Find the bearing of B from A.', [('Draw a sketch with north at A', 'North line first.'), ('East = north, so the angle from north is 45°', 'Equal distances.'), ('Bearing = 045°', 'Three figures.')], '045°'),
 ('B is 5 km due south of A. Find the bearing of B from A.', [('Due south is half a turn from north', '180°.'), ('Bearing = 180°', 'Result.')], '180°'),
 ('Q is 4 km west and 4 km south of P. Find the bearing of Q from P.', [('South-west lies midway between south (180°) and west (270°)', 'Reason.'), ('Bearing = 180° + 45° = 225°', 'Add 45°.')], '225°')]
WORKED[('4-2', 3)] = [
 ('Use a scale of 1 cm : 10 km. Fix a point P 40 km from O on a bearing of 060°.', [('Scale distance = 40 ÷ 10 = 4 cm', 'Convert.'), ('Draw a north line at O', 'Reference.'), ('Measure 60° clockwise from north with a protractor', 'Mark it.'), ('Draw a 4 cm line along it and label P', 'Done.')], 'P at 4 cm from O on 060°'),
 ('From P on the map, Q is 30 km on a bearing of 150°. Fix Q using the same scale.', [('Distance = 30 ÷ 10 = 3 cm', 'Convert.'), ('Draw a new north line at P', 'Bearings start from the point you stand at.'), ('Measure 150° clockwise from north', 'Mark.'), ('Draw 3 cm and label Q', 'Done.')], 'Q at 3 cm from P on 150°'),
 ('A village is 15 km from a school on a bearing of 270°. Scale 1 cm : 5 km. Find the map distance and direction.', [('15 ÷ 5 = 3 cm', 'Convert.'), ('270° is due west', 'Direction.'), ('Draw 3 cm to the left of the school', 'Result.')], '3 cm due west')]
WORKED[('4-2', 4)] = [
 ('Change to true bearings: (a) N30°E (b) S25°W (c) N50°W.', [('(a) N30°E = 030°', 'East of north: the angle itself.'), ('(b) S25°W = 180° + 25° = 205°', 'West of south: add to 180°.'), ('(c) N50°W = 360° − 50° = 310°', 'West of north: subtract from 360°.')], '030°, 205° and 310°'),
 ('Change to compass bearings: (a) 140° (b) 250°.', [('(a) 140° is between 90° and 180°: 180° − 140° = 40°, so S40°E', 'South-east.'), ('(b) 250° is between 180° and 270°: 250° − 180° = 70°, so S70°W', 'South-west.')], 'S40°E and S70°W'),
 ('Change 330° to a compass bearing and N65°E to a true bearing.', [('330° is between 270° and 360°: 360° − 330° = 30°, so N30°W', 'North-west.'), ('N65°E = 065°', 'Angle from north.')], 'N30°W and 065°')]
WORKED[('4-2', 5)] = [
 ('The bearing of B from A is 050°. Find the bearing of A from B.', [('Back bearing = bearing + 180° when the bearing is less than 180°', 'Rule.'), ('050° + 180° = 230°', 'Add.')], '230°'),
 ('The bearing of Q from P is 250°. Find the bearing of P from Q.', [('250° is more than 180°, so subtract 180°', 'Rule.'), ('250° − 180° = 070°', 'Result.')], '070°'),
 ('The bearing of B from A is 125° and the bearing of C from B is 210°. Find angle ABC.', [('Bearing of A from B = 125° + 180° = 305°', 'Back bearing.'), ('At B the line BA is at 305° and BC is at 210°', 'Both bearings from B.'), ('Angle ABC = 305° − 210° = 95°', 'Difference.')], '95°')]
WORKED[('4-2', 6)] = [
 ('A hiker walks 5 km on a bearing of 090° from camp. Scale 1 cm : 1 km. Show how to draw her position.', [('Draw a north line at the camp', 'Reference line.'), ('Measure 90° clockwise and mark it', 'Due east.'), ('Draw a 5 cm line and label the end H', 'Scale gives 5 cm.')], 'H is 5 cm east of the camp'),
 ('A ship sails 40 km on 060° and then 30 km on 150°. Using 1 cm : 10 km, find how far it is from the start.', [('Draw a north line at O; measure 60° and draw 4 cm to A', 'First leg.'), ('Draw a north line at A; measure 150° and draw 3 cm to B', 'Second leg.'), ('Join OB and measure it: 5 cm', 'Closing line.'), ('Distance = 5 × 10 = 50 km', 'Multiply by the scale.')], '50 km'),
 ('In the same journey use the drawing to find the bearing of the starting point from B.', [('Bearing of B from O = angle from north to OB', 'Measure with a protractor.'), ('Angle OAB = 90° (the legs are 90° apart)', 'Reasoning check.'), ('Back bearing = bearing of OB + 180°', 'Rule.')], 'Measured bearing of B from O plus 180°')]
WORKED[('4-2', 7)] = [
 ('A pole is 12 m high and you stand 16 m from it. Find the angle of elevation of its top. (Ignore your height.)', [('tan θ = opposite ÷ adjacent = 12 ÷ 16', 'Use the tangent.'), ('tan θ = 0.75', 'Divide.'), ('θ = tan⁻¹ 0.75 = 36.9°', 'Calculator.')], '36.9°'),
 ('A tree is 8 m tall and its shadow is 8 m long. Find the angle of elevation of the sun.', [('tan θ = 8 ÷ 8 = 1', 'Equal sides.'), ('θ = 45°', 'tan⁻¹ 1.')], '45°'),
 ('A kite is 6 m above the ground and its string touches the ground 10 m from the holder. Find the angle of elevation.', [('tan θ = 6 ÷ 10 = 0.6', 'Opposite over adjacent.'), ('θ = tan⁻¹ 0.6', 'Inverse tangent.'), ('= 31.0°', 'Calculator.')], '31.0°')]
WORKED[('4-2', 8)] = [
 ('From a point 20 m from the foot of a tower the angle of elevation of the top is 35°. Find the height.', [('tan 35° = height ÷ 20', 'Opposite over adjacent.'), ('Height = 20 × tan 35°', 'Rearrange.'), ('= 20 × 0.7002 = 14.0 m', 'Calculate.')], '14.0 m'),
 ('Eyes are 1.5 m above the ground, 30 m from a tree, with the angle of elevation of its top 40°. Find the height of the tree.', [('Height above the eyes = 30 × tan 40°', 'Opposite = adjacent × tan.'), ('= 30 × 0.8391 = 25.17 m', 'Calculate.'), ('Total height = 25.17 + 1.5 = 26.67 m', 'Add the eye height.')], '26.7 m'),
 ('The top of a 50 m cliff has an angle of elevation of 25° from a boat. Find the distance of the boat from the foot of the cliff.', [('tan 25° = 50 ÷ distance', 'Opposite over adjacent.'), ('Distance = 50 ÷ tan 25°', 'Rearrange.'), ('= 50 ÷ 0.4663 = 107.2 m', 'Calculate.')], '107.2 m')]
WORKED[('4-2', 9)] = [
 ('A person on a 40 m cliff sees a boat 30 m from the foot of the cliff. Find the angle of depression of the boat.', [('tan θ = 40 ÷ 30', 'Height over distance.'), ('= 1.333', 'Divide.'), ('θ = tan⁻¹ 1.333 = 53.1°', 'Calculator.')], '53.1°'),
 ('Explain why the angle of depression from the cliff equals the angle of elevation from the boat.', [('Both are measured from horizontal lines', 'Draw the two horizontals.'), ('The horizontals are parallel, so these are alternate angles', 'Parallel lines.'), ('Alternate angles are equal', 'Rule.')], 'They are alternate angles, so equal'),
 ('From a 30 m tower the angle of depression of a car is 30°. Find the angle of elevation of the tower top from the car.', [('Angle of elevation = angle of depression', 'Alternate angles.'), ('= 30°', 'Result.')], '30°')]
WORKED[('4-2', 10)] = [
 ('The angle of depression of a boat from a 50 m cliff top is 30°. Find its distance from the foot of the cliff.', [('tan 30° = 50 ÷ distance', 'Alternate angle in the triangle.'), ('Distance = 50 ÷ 0.5774', 'Rearrange.'), ('= 86.6 m', 'Calculate.')], '86.6 m'),
 ('From a 40 m tower a car is seen at an angle of depression of 45°. How far is the car from the tower?', [('tan 45° = 40 ÷ distance and tan 45° = 1', 'Set up.'), ('Distance = 40 m', 'Equal to the height.')], '40 m'),
 ('From a 60 m lighthouse two boats are seen at depression angles 45° and 30° in the same direction. Find the distance between them.', [('Boat 1: distance = 60 ÷ tan 45° = 60 m', 'Nearer boat.'), ('Boat 2: distance = 60 ÷ tan 30° = 103.9 m', 'Farther boat.'), ('Difference = 103.9 − 60 = 43.9 m', 'Subtract.')], '43.9 m')]
WORKED[('4-2', 11)] = [
 ('A plan uses the scale 1 : 500. A line of 4.2 cm on the plan is how long on the ground?', [('1 cm on the plan = 500 cm on the ground', 'Meaning of the scale.'), ('4.2 × 500 = 2 100 cm', 'Multiply.'), ('= 21 m', 'Divide by 100.')], '21 m'),
 ('A field is 300 m long. How long is it on a plan of scale 1 : 2 000?', [('300 m = 30 000 cm', 'Same units.'), ('30 000 ÷ 2 000 = 15', 'Divide by the scale.'), ('= 15 cm', 'On the plan.')], '15 cm'),
 ('A map has the scale 1 cm : 5 m. A plot covers 8 cm² on the map. Find its real area.', [('1 cm² on the map = 5 × 5 = 25 m²', 'Areas use the square of the scale.'), ('Area = 8 × 25', 'Multiply.'), ('= 200 m²', 'Calculate.')], '200 m²')]
WORKED[('4-2', 12)] = [
 ('A field book shows a baseline of 60 m with an offset of 40 m at the end. Find the area of this triangular part.', [('Area = ½ × base × height', 'Triangle.'), ('= ½ × 60 × 40', 'Substitute.'), ('= 1 200 m²', 'Calculate.')], '1 200 m²'),
 ('Two offsets 30 m and 50 m are 40 m apart along the baseline. Find the area of the trapezium between them.', [('Area = ½ × (sum of parallel sides) × distance apart', 'Trapezium.'), ('= ½ × (30 + 50) × 40', 'Substitute.'), ('= 1 600 m²', 'Calculate.')], '1 600 m²'),
 ('Baseline AD = 100 m. Offsets: 0 m at A, 40 m at 30 m, 60 m at 70 m and 0 m at D. Find the area of the field.', [('Triangle at A: ½ × 30 × 40 = 600 m²', 'First part.'), ('Trapezium: ½ × (40 + 60) × 40 = 2 000 m²', 'Distance between the offsets is 70 − 30 = 40.'), ('Triangle at D: ½ × 30 × 60 = 900 m²', 'Last part, 100 − 70 = 30.'), ('Total = 600 + 2 000 + 900 = 3 500 m²', 'Add.')], '3 500 m²')]
