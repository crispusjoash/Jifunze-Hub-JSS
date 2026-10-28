"""Grade 9 Mathematics real-life scenario problems, strand 4 (Geometry) part 1: 4.1 Coordinates and graphs; 4.2 Scale drawing. Step text is 'line | why'."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 4.1 Coordinates and graphs
WORKED[('4-1', 1)] = [
 E('On a school map, the gate is at (0, 0), the library at (4, 3) and the toilets at (−2, 5). Plot the library and toilets and find the gate to library distance.',
   ['Library: 4 right then 3 up | Positive x and y.', 'Toilets: 2 left then 5 up | Negative x.', 'Distance² = 4² + 3² = 25 | Pythagoras on the right-angled triangle.', 'Distance = 5 units | Square root.'], 'Library is 5 units from the gate'),
 E('A kite frame has corners A(1, 1), B(5, 1) and C(5, 4). Plot the points, name the triangle and find its area.',
   ['Plot A, B and C and join them | AB is horizontal, BC is vertical.', 'The right angle is at B | Triangle.', 'AB = 4 and BC = 3 | Count squares.', 'Area = ½ × 4 × 3 = 6 square units | Formula.'], 'Right-angled triangle of area 6'),
 E('A garden has corners P(2, 1), Q(6, 1), R(6, 4) and S(2, 4) with 1 unit = 1 m. Find its perimeter and the cost of fencing at Ksh 300 per metre.',
   ['PQ = 4 and QR = 3 | Count squares.', 'It is a rectangle 4 m by 3 m | Opposite sides equal.', 'Perimeter = 2(4 + 3) = 14 m | Formula.', 'Cost = 14 × 300 = 4 200 | Shillings.'], '14 m; Ksh 4 200')]
WORKED[('4-1', 2)] = [
 E('A taxi charges y = 50x + 100 shillings for x km. Draw the graph for x = 0, 2, 4, 6 and read the cost for 5 km.',
   ['x = 0: y = 100 | First point.', 'x = 2: 200; x = 4: 300; x = 6: 400 | Complete the table.', 'Plot the four points and join | Ruler.', 'At x = 5 the line reads 350 | Cost Ksh 350.'], 'Ksh 350'),
 E('A water tank empties by y = 100 − 4x litres after x minutes. Draw the graph and find when it is empty.',
   ['x = 0: 100; x = 5: 80; x = 10: 60 | Table.', 'Plot (0, 100), (5, 80), (10, 60) and join | Falling line.', 'Empty when y = 0: 4x = 100 | Solve.', 'x = 25 minutes | Where the line meets the x-axis.'], '25 minutes'),
 E('To convert Celsius to Fahrenheit use y = 1.8x + 32. Draw the graph for x = 0, 10, 20 and read y for 25 °C.',
   ['x = 0: 32; x = 10: 50; x = 20: 68 | Table.', 'Plot the three points and join | Straight line.', 'At x = 25: 1.8 × 25 + 32 | Check by calculation.', '= 77 °F | The graph reads 77.'], '77 °F')]
WORKED[('4-1', 3)] = [
 E('A graph shows a bus travelling at a steady 80 km/h. Draw the speed graph y = 80 for 0 ≤ x ≤ 5 hours.',
   ['Every point has y = 80 | Speed is the same.', 'Plot (0, 80), (2, 80) and (5, 80) | Three points.', 'Join: a horizontal line | Parallel to the x-axis.', 'The bus never speeds up or slows down | Interpret.'], 'Horizontal line at 80'),
 E('A farm boundary runs along x = 5 on a plan. Draw it for y from 0 to 6.',
   ['Every point has x = 5 | Same x.', 'Plot (5, 0), (5, 3) and (5, 6) | Three points.', 'Join: a vertical line | Parallel to the y-axis.', 'It cannot be written as y = mx + c | Gradient undefined.'], 'Vertical line through x = 5'),
 E('A plot is bounded by x = 0, y = 0, x = 4 and y = 3. Draw these lines, find the corner and the area.',
   ['x = 0 and y = 0 are the axes | Two sides.', 'x = 4 is vertical and y = 3 horizontal | Other sides.', 'They meet at (4, 3) | Corner.', 'Area = 4 × 3 = 12 square units | Rectangle.'], 'Corner (4, 3); area 12')]
WORKED[('4-1', 4)] = [
 E('A matatu fare is y = 20x + 50. Draw it using the gradient and the y-intercept.',
   ['m = 20 and c = 50 | Read from y = mx + c.', 'Start at (0, 50) | The y-intercept.', 'Move 1 right and 20 up to (1, 70) | Rise over run.', 'Join and extend | Ruler.'], 'Line through (0, 50) and (1, 70)'),
 E('Oil cools by y = −5x + 40 degrees after x minutes. Draw it quickly.',
   ['m = −5 and c = 40 | Read them.', 'Start at (0, 40) | Intercept.', 'Move 1 right and 5 down to (1, 35) | Negative gradient.', 'The line reaches 0 at x = 8 | Check: −40 + 40.'], 'Line through (0, 40) and (1, 35)'),
 E('Draw 3y = 2x + 6 using its gradient and intercept.',
   ['Divide by 3: y = (2/3)x + 2 | Make y the subject.', 'm = 2/3 and c = 2 | Read them.', 'Start at (0, 2); move 3 right and 2 up to (3, 4) | Rise 2, run 3.', 'Join and extend | Ruler.'], 'Line through (0, 2) and (3, 4)')]
WORKED[('4-1', 5)] = [
 E('Road A is y = 2x + 1. Road B is parallel and passes through (0, 5). Write the equation of road B and the vertical gap between the roads.',
   ['Parallel lines have equal gradients: m = 2 | Rule.', 'c = 5 from the point (0, 5) | Intercept.', 'Road B: y = 2x + 5 | Equation.', 'Gap = 5 − 1 = 4 units | Difference of intercepts.'], 'y = 2x + 5; gap 4'),
 E('A railway line passes through (3, 2) parallel to y = −x + 4. Find its equation.',
   ['m = −1 | Same gradient.', 'y − 2 = −1(x − 3) | Point and gradient.', 'y = −x + 3 + 2 | Expand.', 'y = −x + 5 | Result.'], 'y = −x + 5'),
 E('A pipeline y = ½x + 3 has a second parallel pipeline through (4, 7). Find the second equation.',
   ['m = ½ | Same gradient.', 'y − 7 = ½(x − 4) | Point and gradient.', 'y = ½x − 2 + 7 | Expand.', 'y = ½x + 5 | Check: x = 4 gives 7.'], 'y = ½x + 5')]
WORKED[('4-1', 6)] = [
 E('Show that y = 4x + 1 and 8x − 2y = 6 are parallel.',
   ['First: m = 4 | Read it.', 'Second: −2y = −8x + 6 | Subtract 8x.', 'y = 4x − 3, so m = 4 | Divide by −2.', 'Equal gradients: parallel | Rule.'], 'Parallel'),
 E('Find k so that y = (k + 1)x + 3 is parallel to y = 5x − 2.',
   ['Gradients must be equal | Parallel lines.', 'k + 1 = 5 | Set equal.', 'k = 4 | Solve.', 'Check: y = 5x + 3 | Verify.'], 'k = 4'),
 E('Two fences 3y = 6x + 9 and y = 2x − 7 are on a plan. Are they parallel? Find the gap between them along the y-axis.',
   ['First: y = 2x + 3 | Divide by 3.', 'Second: y = 2x − 7 | Given.', 'Both have m = 2, so they are parallel | Compare.', 'Gap = 3 − (−7) = 10 units | Difference of intercepts.'], 'Parallel; gap 10 units')]
WORKED[('4-1', 7)] = [
 E('A path passes through the origin perpendicular to y = 3x. Find its equation.',
   ['m₁ = 3 | Given line.', 'm₂ = −1 ÷ 3 = −1/3 | Negative reciprocal.', 'c = 0 | Through the origin.', 'y = −x/3 | Equation.'], 'y = −x/3'),
 E('A road through (6, 2) is perpendicular to y = 2x − 1. Find its equation.',
   ['m₁ = 2, so m₂ = −½ | Negative reciprocal.', 'y − 2 = −½(x − 6) | Point and gradient.', 'y = −½x + 3 + 2 | Expand.', 'y = −½x + 5 | Result.'], 'y = −½x + 5'),
 E('A path from (0, 4) is perpendicular to y = −¾x + 1. Find its equation and one more point on it.',
   ['m₁ = −3/4, so m₂ = 4/3 | Negative reciprocal.', 'c = 4 | Point (0, 4).', 'y = (4/3)x + 4 | Equation.', 'x = 3 gives y = 8, point (3, 8) | One more point.'], 'y = (4/3)x + 4')]
WORKED[('4-1', 8)] = [
 E('A line has gradient 5. Find the gradient of a line perpendicular to it.',
   ['m₁ × m₂ = −1 | Rule.', '5 × m₂ = −1 | Substitute.', 'm₂ = −1/5 | Divide.', 'Check: 5 × (−1/5) = −1 | Verify.'], '−1/5'),
 E('Show that 2y = x + 6 and y = −2x + 1 are perpendicular.',
   ['First: y = ½x + 3, m₁ = ½ | Divide by 2.', 'Second: m₂ = −2 | Read it.', 'm₁ × m₂ = ½ × (−2) = −1 | Product.', 'The product is −1: perpendicular | Rule.'], 'Perpendicular'),
 E('Find k so that y = kx + 1 is perpendicular to 3y + 2x = 6.',
   ['3y = −2x + 6, y = −(2/3)x + 2 | Make y the subject.', 'm = −2/3 | Gradient.', 'k × (−2/3) = −1 | Perpendicular rule.', 'k = 3/2 | Solve.'], 'k = 3/2')]
WORKED[('4-1', 9)] = [
 E('A car\'s fuel is y = 60 − 8x litres after x hours. Find the fuel used per hour and when the tank is empty.',
   ['m = −8: 8 litres used each hour | Gradient.', 'c = 60: full tank | Intercept.', 'Empty: 0 = 60 − 8x | Set y = 0.', 'x = 7.5 hours | Solve.'], '8 litres per hour; 7.5 hours'),
 E('A bouncy castle costs C = 1 500 + 200h shillings for h hours. Find the cost for 6 hours and the hours for Ksh 3 500.',
   ['h = 6: 1 500 + 200 × 6 = 2 700 | Substitute.', '3 500 = 1 500 + 200h | Put C = 3 500.', '2 000 = 200h | Subtract 1 500.', 'h = 10 hours | Divide.'], 'Ksh 2 700; 10 hours'),
 E('A pond has depth y = 120 − 4x cm after x days of drought. Find the depth after 12 days and when it dries up.',
   ['x = 12: 120 − 48 = 72 | Substitute.', 'Depth is 72 cm after 12 days | Interpret.', 'Dry: 0 = 120 − 4x | Set y = 0.', 'x = 30 days | Solve.'], '72 cm; 30 days')]
WORKED[('4-1', 10)] = [
 E('Taxi A charges y = 50x + 100 and taxi B charges y = 70x for x km. Solve by graph to find when they cost the same.',
   ['A: (0, 100), (4, 300) | Two points.', 'B: (0, 0), (4, 280) | Two points.', 'Draw both lines | Ruler.', 'They cross at (5, 350): 5 km, Ksh 350 | Read the crossing.'], '5 km and Ksh 350'),
 E('Solve y = 2x + 1 and y = 4x − 3 by drawing graphs.',
   ['First: (0, 1), (2, 5) | Points.', 'Second: (0, −3), (2, 5) | Points.', 'Both lines pass through (2, 5) | Common point.', 'x = 2 and y = 5 | Check: 4 + 1 = 5 and 8 − 3 = 5.'], 'x = 2, y = 5'),
 E('A woman buys x apples and y mangoes: x + y = 10 and 2x + 5y = 35 (shillings). Solve by graph.',
   ['x + y = 10: (10, 0), (0, 10) | Intercepts.', '2x + 5y = 35: (17.5, 0), (0, 7) | Intercepts.', 'The lines cross at (5, 5) | Read the graph.', 'Check: 5 + 5 = 10; 10 + 25 = 35 | Verify.'], '5 apples and 5 mangoes')]
WORKED[('4-1', 11)] = [
 E('A square plot has side x metres and area y = x². Make a table for x = 0 to 5 and read the area for a side of 3.5 m.',
   ['x = 0, 1, 2, 3, 4, 5 | Sides.', 'y = 0, 1, 4, 9, 16, 25 | Squares.', 'Plot and join with a smooth curve | Not a ruler.', 'At x = 3.5 the curve reads 12.25 | Area 12.25 m².'], '12.25 m²'),
 E('From the curve y = x², find the side of a square plot of area 20 m².',
   ['Go across from y = 20 to the curve | Read the graph.', 'Go down to the x-axis | Read x.', 'x ≈ 4.5 | Read value.', 'Check: 4.5² = 20.25 | Close to 20.'], 'About 4.5 m'),
 E('A stone falls d = 5t² metres in t seconds. Make a table for t = 0 to 3 and find the distance after 2 s.',
   ['t = 0, 1, 2, 3 | Times.', 'd = 0, 5, 20, 45 | 5 × t².', 'Plot (t, d) and draw a smooth curve | Curve.', 'At t = 2, d = 20 m | Reading.'], '20 m')]
WORKED[('4-1', 12)] = [
 E('Speeds go up to 100 km/h on a graph with a y-axis 10 cm long. Choose a scale and say where 75 km/h is.',
   ['100 km/h ÷ 10 cm = 10 km/h per cm | Scale.', '1 cm represents 10 km/h | Easy to read.', '75 ÷ 10 = 7.5 cm | Position of 75.', 'Mark 7.5 cm from the origin | Plot.'], '1 cm : 10 km/h; 75 km/h at 7.5 cm'),
 E('A time axis from 0 to 12 hours is drawn 12 cm long. What does a point 8.5 cm from the origin show?',
   ['12 hours ÷ 12 cm = 1 hour per cm | Scale.', '8.5 cm × 1 hour per cm | Multiply.', '= 8.5 hours | Result.', 'That is 8 hours 30 minutes | Convert.'], '8.5 hours'),
 E('A cost axis from 0 to Ksh 5 000 is 10 cm long. Find the scale and the cost shown at 6.4 cm.',
   ['5 000 ÷ 10 = 500 | Shillings per cm.', 'Scale 1 cm : Ksh 500 | State it.', '6.4 × 500 | Multiply.', '= Ksh 3 200 | Result.'], 'Ksh 3 200')]

# ---------------- 4.2 Scale drawing
WORKED[('4-2', 1)] = [
 E('A surveyor writes N40°E and S60°W in his notebook. Write them as true bearings.',
   ['N40°E: 40° east of north | Start at north.', 'True bearing = 040° | Three figures.', 'S60°W: 180° + 60° | West of south.', 'True bearing = 240° | Add to 180°.'], '040° and 240°'),
 E('Write the true bearings of north-west and south-east.',
   ['North = 000°, east = 090° | Quarter turns.', 'South-east is half way between 090° and 180° | 135°.', 'North-west is half way between 270° and 360° | 315°.', 'SE = 135°, NW = 315° | Answers.'], '135° and 315°'),
 E('A pilot reads the bearing 225°. Write it as a compass bearing.',
   ['225° is between 180° and 270° | South-west.', '225° − 180° = 45° | Past south.', 'S45°W | Compass bearing.', 'It is the same as south-west | Check.'], 'S45°W')]
WORKED[('4-2', 2)] = [
 E('Shop B is 5 km east and 5 km south of shop A. Find the bearing of B from A.',
   ['Sketch with north at A | Draw it.', 'South-east lies between 090° and 180° | Region.', 'Equal distances give 45° from south | Isosceles.', 'Bearing = 180° − 45° = 135° | Result.'], '135°'),
 E('Village B is 3 km east and 4 km north of village A. Find the bearing of B from A.',
   ['tan θ = 3 ÷ 4 = 0.75 | Opposite over adjacent from north.', 'θ = 36.9° | Calculator.', 'The angle is measured from north | East of north.', 'Bearing = 037° | To the nearest degree.'], '037°'),
 E('Q is 6 km south and 6 km west of P. Find the bearing of Q from P.',
   ['South-west | Both south and west.', 'Midway between 180° and 270° | 45° each side.', '180° + 45° = 225° | Result.', 'Bearing = 225° | Three figures.'], '225°')]
WORKED[('4-2', 3)] = [
 E('Scale 1 cm : 5 km. Locate a ship P that is 25 km from port O on a bearing of 060°.',
   ['25 ÷ 5 = 5 cm | Convert.', 'Draw a north line at O | Reference.', 'Measure 60° clockwise with a protractor | Mark it.', 'Draw 5 cm along it and label P | Done.'], 'P is 5 cm from O on 060°'),
 E('Scale 1 cm : 5 km. An airstrip is 40 km from a camp on a bearing of 300°. Locate it.',
   ['40 ÷ 5 = 8 cm | Convert.', 'Draw a north line at the camp | Reference.', 'Measure 300° clockwise from north | Mark.', 'Draw 8 cm along it | Done.'], '8 cm on 300°'),
 E('Scale 1 cm : 5 km. B is 20 km from A on 120°. C is 15 km from B on 030°. Locate B and C.',
   ['AB = 20 ÷ 5 = 4 cm on 120° | First leg.', 'Draw a new north line at B | Bearings start at each point.', 'BC = 15 ÷ 5 = 3 cm on 030° | Second leg.', 'Join AC to find its length and bearing | Closing line.'], 'AB = 4 cm and BC = 3 cm')]
WORKED[('4-2', 4)] = [
 E('Change N35°W to a true bearing.',
   ['West of north is measured back from 360° | Rule.', '360° − 35° | Subtract.', '= 325° | Result.', 'True bearing = 325° | Three figures.'], '325°'),
 E('Change the bearing 205° to a compass bearing.',
   ['205° is between 180° and 270° | South-west.', '205° − 180° = 25° | West of south.', 'S25°W | Compass bearing.', 'Check: 180° + 25° = 205° | Verify.'], 'S25°W'),
 E('Change 100° to a compass bearing and N70°E to a true bearing.',
   ['100° is between 90° and 180° | South-east.', '180° − 100° = 80° | East of south.', '100° = S80°E | Compass bearing.', 'N70°E = 070° | Angle from north.'], 'S80°E and 070°')]
WORKED[('4-2', 5)] = [
 E('The bearing of B from A is 072°. Find the bearing of A from B.',
   ['072° is less than 180° | So add 180°.', '072° + 180° | Back bearing.', '= 252° | Result.', 'Check: the two bearings differ by 180° | Verify.'], '252°'),
 E('The bearing of Q from P is 305°. Find the bearing of P from Q.',
   ['305° is more than 180° | So subtract 180°.', '305° − 180° | Back bearing.', '= 125° | Result.', 'Check: 125° + 180° = 305° | Verify.'], '125°'),
 E('The bearing of B from A is 040° and of C from B is 130°. Find angle ABC.',
   ['Bearing of A from B = 040° + 180° = 220° | Back bearing.', 'At B the line BA is at 220° and BC at 130° | Both from B.', 'Angle ABC = 220° − 130° | Difference.', '= 90° | A right angle.'], '90°')]
WORKED[('4-2', 6)] = [
 E('A ship sails 8 km on a bearing of 040° and then 6 km on 130°. Use the scale 1 cm : 2 km to find how far it is from the start and on what bearing.',
   ['AB = 4 cm on 040°; BC = 3 cm on 130° | Draw both legs.', 'Angle ABC = 220° − 130° = 90° | Back bearing.', 'AC = √(4² + 3²) = 5 cm | Measure or calculate.', 'Distance = 5 × 2 = 10 km | Scale up.', 'Bearing = 040° + 36.9° = 077° | tan⁻¹(6/8) added to 040°.'], '10 km on a bearing of 077°'),
 E('A boat leaves port P and sails 20 km on 090° then 15 km on 180°. Use 1 cm : 5 km to find its distance and bearing from P.',
   ['PA = 4 cm east; AB = 3 cm south | Draw it.', 'The legs meet at 90° | East then south.', 'PB = 5 cm = 25 km | Pythagoras: 3-4-5.', 'Bearing = 090° + tan⁻¹(15/20) = 127° | Angle past east.'], '25 km on 127°'),
 E('A hiker walks 3 km on 000° then 4 km on 090°. Find his distance and bearing from the camp.',
   ['Draw 3 cm north then 4 cm east at 1 cm : 1 km | Scale.', 'Distance = √(3² + 4²) = 5 km | Pythagoras.', 'tan θ = 4 ÷ 3, θ = 53.1° | Angle from north.', 'Bearing of the hiker from camp = 053° | Result.'], '5 km on a bearing of 053°')]
WORKED[('4-2', 7)] = [
 E('A tree is 10 m tall. From a point 15 m from its base, find the angle of elevation of the top.',
   ['tan θ = opposite ÷ adjacent = 10 ÷ 15 | Tangent.', '= 0.667 | Divide.', 'θ = tan⁻¹ 0.667 | Inverse tangent.', '= 33.7° | Calculator.'], '33.7°'),
 E('A kite is flown with a string whose end is 8 m from the holder and 6 m above the ground. Find the angle of elevation.',
   ['tan θ = 6 ÷ 8 = 0.75 | Opposite over adjacent.', 'θ = tan⁻¹ 0.75 | Inverse.', '= 36.9° | Calculator.', 'The angle is above the horizontal | Elevation.'], '36.9°'),
 E('A flagpole is 12 m tall and a learner stands 20 m away. Find the angle of elevation of the top.',
   ['tan θ = 12 ÷ 20 = 0.6 | Tangent.', 'θ = tan⁻¹ 0.6 | Inverse.', '= 31.0° | Calculator.', 'Check: tan 31° ≈ 0.6 | Verify.'], '31.0°')]
WORKED[('4-2', 8)] = [
 E('From a point 40 m from the foot of a tower the angle of elevation of its top is 32°. Find the tower height.',
   ['tan 32° = height ÷ 40 | Opposite over adjacent.', 'Height = 40 × tan 32° | Rearrange.', '= 40 × 0.6249 | tan 32° = 0.6249.', '= 25.0 m | Result.'], '25.0 m'),
 E('The angle of elevation of the top of a 60 m cliff from a boat is 35°. Find the distance of the boat from the cliff foot.',
   ['tan 35° = 60 ÷ distance | Opposite over adjacent.', 'Distance = 60 ÷ tan 35° | Rearrange.', '= 60 ÷ 0.7002 | tan 35° = 0.7002.', '= 85.7 m | Result.'], '85.7 m'),
 E('A learner with eyes 1.6 m above the ground stands 22 m from a building and sees its top at an elevation of 50°. Find the height of the building.',
   ['Height above the eyes = 22 × tan 50° | Opposite = adjacent × tan.', '= 22 × 1.1918 = 26.2 m | Calculate.', 'Total = 26.2 + 1.6 | Add the eye height.', '= 27.8 m | Result.'], '27.8 m')]
WORKED[('4-2', 9)] = [
 E('A lighthouse is 45 m high. A boat is 60 m from its foot. Find the angle of depression of the boat from the top.',
   ['tan θ = 45 ÷ 60 | Height over distance.', '= 0.75 | Divide.', 'θ = tan⁻¹ 0.75 | Inverse.', '= 36.9° | Calculator.'], '36.9°'),
 E('A pilot at a height of 300 m sees a runway 800 m away horizontally. Find the angle of depression.',
   ['tan θ = 300 ÷ 800 = 0.375 | Tangent.', 'θ = tan⁻¹ 0.375 | Inverse.', '= 20.6° | Calculator.', 'Measured below the horizontal | Depression.'], '20.6°'),
 E('From a balcony 20 m high a car is seen 20 m from the building. Find the angle of depression and the angle of elevation of the balcony from the car.',
   ['tan θ = 20 ÷ 20 = 1 | Equal sides.', 'θ = 45° | Depression.', 'Alternate angles are equal | Parallel horizontals.', 'Elevation from the car is also 45° | Result.'], '45° and 45°')]
WORKED[('4-2', 10)] = [
 E('The angle of depression of a boat from a cliff top 50 m high is 30°. Find its distance from the cliff foot.',
   ['tan 30° = 50 ÷ distance | Alternate angle in the triangle.', 'Distance = 50 ÷ tan 30° | Rearrange.', '= 50 ÷ 0.5774 | tan 30° = 0.5774.', '= 86.6 m | Result.'], '86.6 m'),
 E('A helicopter 120 m above the ground sees a car at an angle of depression of 25°. Find the horizontal distance to the car.',
   ['tan 25° = 120 ÷ distance | Set up.', 'Distance = 120 ÷ 0.4663 | Rearrange.', '= 257.3 m | Calculate.', 'About 257 m | Rounded.'], '257 m'),
 E('From the top of an 80 m tower the angle of depression of a car is 40°. How far is the car from the tower?',
   ['tan 40° = 80 ÷ distance | Set up.', 'Distance = 80 ÷ 0.8391 | Rearrange.', '= 95.3 m | Calculate.', 'About 95 m | Rounded.'], '95.3 m')]
WORKED[('4-2', 11)] = [
 E('A plan uses the scale 1 : 500. A boundary measures 7.2 cm on the plan. Find its real length.',
   ['1 cm on the plan = 500 cm on the ground | Scale.', '7.2 × 500 = 3 600 cm | Multiply.', '3 600 ÷ 100 = 36 m | Convert.', 'Boundary = 36 m | Units.'], '36 m'),
 E('A field is 45 m long. On a plan with the scale 1 cm : 5 m, how long is it?',
   ['Length = 45 ÷ 5 | Divide by the scale.', '= 9 cm | Result.', 'Check: 9 × 5 = 45 | Verify.', 'Draw a line 9 cm long | Plan.'], '9 cm'),
 E('A plot measures 24 cm² on a plan of scale 1 : 1 000. Find the real area in m².',
   ['1 cm = 1 000 cm = 10 m | Scale.', '1 cm² = 10 × 10 = 100 m² | Square the scale.', 'Area = 24 × 100 | Multiply.', '= 2 400 m² | Result.'], '2 400 m²')]
WORKED[('4-2', 12)] = [
 E('A field book shows a baseline of 50 m with an offset of 24 m at the end. Find the area of this triangular part.',
   ['Area = ½ × base × height | Triangle.', '= ½ × 50 × 24 | Substitute.', '= 25 × 24 | Half of 50.', '= 600 m² | Result.'], '600 m²'),
 E('Offsets of 15 m and 25 m are taken 30 m apart along a baseline. Find the area between them.',
   ['Trapezium | Two parallel offsets.', 'Area = ½ × (15 + 25) × 30 | Formula.', '= ½ × 40 × 30 | Add.', '= 600 m² | Result.'], '600 m²'),
 E('Baseline AD is 80 m. Offsets: 0 at A, 20 at 20 m, 30 at 50 m and 0 at D. Find the area of the field on that side.',
   ['Triangle at A: ½ × 20 × 20 = 200 m² | First part.', 'Trapezium: ½ × (20 + 30) × 30 = 750 m² | The gap is 50 − 20 = 30.', 'Triangle at D: ½ × 30 × 30 = 450 m² | Last 30 m.', 'Total = 200 + 750 + 450 = 1 400 m² | Add.'], '1 400 m²')]
WORKED[('4-2', 13)] = [
 E('A road is 6.4 cm long on a map of scale 1 : 50 000. Find its real length in km.',
   ['6.4 × 50 000 = 320 000 cm | Multiply.', '320 000 ÷ 100 = 3 200 m | To metres.', '3 200 ÷ 1 000 = 3.2 km | To km.', 'The road is 3.2 km long | Result.'], '3.2 km'),
 E('A matatu goes along the 3.2 km road at 40 km/h. How long does it take in minutes?',
   ['Time = distance ÷ speed | Formula.', '= 3.2 ÷ 40 = 0.08 hours | Divide.', '0.08 × 60 | Hours to minutes.', '= 4.8 minutes | Result.'], '4.8 minutes'),
 E('A classroom is 8 m by 6 m. Draw it to the scale 1 : 100. Find the sizes on the plan.',
   ['1 cm represents 100 cm = 1 m | Scale.', '8 m becomes 8 cm | Length.', '6 m becomes 6 cm | Width.', 'Draw a rectangle 8 cm by 6 cm | Plan.'], '8 cm by 6 cm')]
