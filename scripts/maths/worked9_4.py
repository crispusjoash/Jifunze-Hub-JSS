"""Worked examples for Grade 9 Mathematics: 3.4 Time, distance and speed; 3.5 Money; 3.6 Approximations and errors."""
WORKED = {}

# ---------------- 3.4 Time, distance and speed
WORKED[('3-4', 1)] = [
 ('A bus travels 120 km in 2 hours. Find its speed in km/h.', [('Speed = distance ÷ time', 'Formula.'), ('= 120 ÷ 2', 'Substitute.'), ('= 60 km/h', 'Divide.')], '60 km/h'),
 ('Change 72 km/h to m/s.', [('1 km = 1 000 m and 1 hour = 3 600 s', 'The relations.'), ('72 × 1 000 ÷ 3 600', 'Metres per second.'), ('= 20 m/s', 'Calculate.')], '20 m/s'),
 ('A train travels at 20 m/s. (a) Change this to km/h. (b) How long does it take to travel 150 km?', [('(a) 20 × 3 600 ÷ 1 000 = 72 km/h', 'Multiply by 3.6.'), ('(b) Time = distance ÷ speed', 'Rearrange.'), ('= 150 ÷ 72 = 2.08 hours', 'Divide.'), ('= 2 hours 5 minutes', '0.08 × 60 is about 5.')], '72 km/h; about 2 hours 5 minutes')]
WORKED[('3-4', 2)] = [
 ('A car travels 60 km in the first hour and 90 km in the next 2 hours. Find the average speed.', [('Total distance = 60 + 90 = 150 km', 'Add the distances.'), ('Total time = 1 + 2 = 3 hours', 'Add the times.'), ('Average speed = 150 ÷ 3 = 50 km/h', 'Total distance over total time.')], '50 km/h'),
 ('A cyclist rides at 40 km/h for 2 hours and then at 60 km/h for 3 hours. Find the average speed.', [('Distance 1 = 40 × 2 = 80 km', 'First part.'), ('Distance 2 = 60 × 3 = 180 km', 'Second part.'), ('Total = 260 km in 5 hours', 'Add.'), ('Average speed = 260 ÷ 5 = 52 km/h', 'Divide.')], '52 km/h'),
 ('A man drives 60 km to town at 30 km/h and returns at 60 km/h. Find the average speed for the whole journey.', [('Going: 60 ÷ 30 = 2 hours', 'Time out.'), ('Returning: 60 ÷ 60 = 1 hour', 'Time back.'), ('Total distance = 120 km; total time = 3 hours', 'Add.'), ('Average speed = 120 ÷ 3 = 40 km/h', 'Not 45, the simple mean of 30 and 60.')], '40 km/h')]
WORKED[('3-4', 3)] = [
 ('A car moves 100 km north in 2 hours. Find its velocity.', [('Velocity = displacement ÷ time', 'Formula.'), ('= 100 ÷ 2 = 50 km/h', 'Divide.'), ('Add the direction: north', 'Velocity has a direction.')], '50 km/h north'),
 ('A runner runs once round a 400 m track in 80 s and ends where she started. Find her speed and her velocity.', [('Speed = 400 ÷ 80 = 5 m/s', 'Distance over time.'), ('Displacement = 0 m', 'She is back at the start.'), ('Velocity = 0 ÷ 80 = 0 m/s', 'Displacement over time.')], 'Speed 5 m/s; velocity 0 m/s'),
 ('A girl walks 3 km east then 4 km north in 1 hour. Find her average speed and the size of her average velocity.', [('Total distance = 3 + 4 = 7 km, so speed = 7 km/h', 'Distance over time.'), ('Displacement² = 3² + 4² = 25', 'Pythagoras for the straight-line distance.'), ('Displacement = 5 km', 'Square root.'), ('Velocity = 5 km/h', 'Displacement over time.')], 'Speed 7 km/h; velocity 5 km/h')]
WORKED[('3-4', 4)] = [
 ('A car increases its speed from 0 to 20 m/s in 5 s. Find the acceleration.', [('a = (v − u) ÷ t', 'Formula.'), ('= (20 − 0) ÷ 5', 'Substitute.'), ('= 4 m/s²', 'Divide.')], '4 m/s²'),
 ('A bus moving at 10 m/s reaches 30 m/s in 4 s. Find its acceleration.', [('a = (30 − 10) ÷ 4', 'Substitute.'), ('= 20 ÷ 4', 'Subtract.'), ('= 5 m/s²', 'Divide.')], '5 m/s²'),
 ('A lorry slows from 25 m/s to 5 m/s in 4 s. Find the acceleration.', [('a = (5 − 25) ÷ 4', 'Final minus starting speed.'), ('= −20 ÷ 4 = −5 m/s²', 'Negative.'), ('The deceleration is 5 m/s²', 'A negative acceleration is a deceleration.')], '−5 m/s² (deceleration of 5 m/s²)')]
WORKED[('3-4', 5)] = [
 ('On a distance-time graph a line goes from (0 h, 0 km) to (2 h, 100 km). Find the speed.', [('Speed = gradient = rise ÷ run', 'On this graph the gradient is speed.'), ('= (100 − 0) ÷ (2 − 0)', 'Substitute.'), ('= 50 km/h', 'Divide.')], '50 km/h'),
 ('The graph then stays flat at 100 km from 2 h to 3 h. What is happening?', [('The distance does not change', 'Horizontal line.'), ('Gradient = 0 ÷ 1 = 0', 'No speed.'), ('The traveller is at rest for 1 hour', 'Stationary.')], 'At rest for 1 hour'),
 ('Then the line goes from (3 h, 100 km) to (5 h, 0 km). Describe the motion and find the speed.', [('Distance falls from 100 to 0', 'Coming back.'), ('Gradient = (0 − 100) ÷ (5 − 3) = −50', 'Negative gradient.'), ('Speed = 50 km/h on the return', 'Speed is the size of the gradient.')], 'Returns to the start at 50 km/h')]
WORKED[('3-4', 6)] = [
 ('A velocity-time graph goes from (0 s, 0 m/s) to (5 s, 20 m/s). Find the acceleration.', [('Acceleration = gradient', 'On a velocity-time graph.'), ('= (20 − 0) ÷ (5 − 0)', 'Substitute.'), ('= 4 m/s²', 'Divide.')], '4 m/s²'),
 ('A car moves at a steady 20 m/s for 10 s. Find the distance covered using the graph.', [('The graph is a horizontal line at 20', 'Constant velocity.'), ('Distance = area under the graph = 20 × 10', 'A rectangle.'), ('= 200 m', 'Multiply.')], '200 m'),
 ('A car accelerates from 0 to 20 m/s in 5 s, moves at 20 m/s for 10 s, then slows to rest in 5 s. Find the total distance.', [('The graph is a trapezium', 'Draw it.'), ('Parallel sides = 20 s (whole journey) and 10 s (steady part); height 20', 'Read them.'), ('Area = ½ × (20 + 10) × 20', 'Trapezium formula.'), ('= 300 m', 'Calculate.')], '300 m')]
WORKED[('3-4', 7)] = [
 ('Two trains 300 km apart travel towards each other at 60 km/h and 40 km/h. When do they meet?', [('Closing speed = 60 + 40 = 100 km/h', 'Add when moving towards each other.'), ('Time = distance ÷ closing speed = 300 ÷ 100', 'Formula.'), ('= 3 hours', 'Divide.')], '3 hours'),
 ('A car at 80 km/h chases a lorry at 50 km/h which is 60 km ahead. How long before the car overtakes it?', [('Closing speed = 80 − 50 = 30 km/h', 'Subtract when going the same way.'), ('Time = 60 ÷ 30', 'Gap over closing speed.'), ('= 2 hours', 'Divide.')], '2 hours'),
 ('Town A and town B are 240 km apart. A car leaves A at 9:00 am at 40 km/h towards B. Another leaves B at 10:00 am at 60 km/h towards A. When do they meet?', [('By 10:00 the first car has gone 40 km', 'One hour at 40 km/h.'), ('Gap left = 240 − 40 = 200 km', 'Subtract.'), ('Closing speed = 40 + 60 = 100 km/h, time = 200 ÷ 100 = 2 hours', 'Towards each other.'), ('They meet at 12:00 noon', '10:00 plus 2 hours.')], '12:00 noon')]
WORKED[('3-4', 9)] = [
 ('The earth turns 360° in 24 hours. How many degrees does it turn in 1 hour?', [('360 ÷ 24', 'Degrees per hour.'), ('= 15°', 'Divide.'), ('So every 15° of longitude is 1 hour', 'The key link.')], '15° = 1 hour'),
 ('Find the time difference between longitudes 30° E and 60° W.', [('Total difference = 30 + 60 = 90°', 'They are on opposite sides of 0°, so add.'), ('Time = 90 ÷ 15', 'Degrees divided by 15.'), ('= 6 hours', 'Calculate.')], '6 hours'),
 ('Two towns on the same latitude have a time difference of 2 hours 20 minutes. Find the difference in longitude.', [('2 hours 20 minutes = 2⅓ hours', 'Change to hours.'), ('Difference = 2⅓ × 15°', 'Multiply by 15.'), ('= 35°', 'Calculate.')], '35°')]
WORKED[('3-4', 10)] = [
 ('When it is 12 noon at Greenwich (0°), what is the local time at 45° E?', [('Time difference = 45 ÷ 15 = 3 hours', 'Degrees divided by 15.'), ('East is ahead of Greenwich', 'The sun rises in the east first.'), ('12 noon + 3 hours = 3:00 pm', 'Add.')], '3:00 pm'),
 ('It is 12 noon at 45° E. Find the local time at 15° W.', [('Difference = 45 + 15 = 60°', 'Opposite sides of 0°.'), ('Time = 60 ÷ 15 = 4 hours', 'Divide.'), ('15° W is behind, so 12 noon − 4 h = 8:00 am', 'West is behind.')], '8:00 am'),
 ('It is 6:00 pm at 60° E. Find the time at 30° W.', [('Difference = 60 + 30 = 90°', 'Opposite sides.'), ('Time = 90 ÷ 15 = 6 hours', 'Divide.'), ('West is behind: 6:00 pm − 6 h = 12 noon', 'Subtract.')], '12:00 noon')]

# ---------------- 3.5 Money
WORKED[('3-5', 2)] = [
 ('Change 50 US dollars to Kenya shillings at 1 USD = Ksh 130.', [('Ksh = 50 × 130', 'Multiply by the rate.'), ('= 6 500', 'Calculate.')], 'Ksh 6 500'),
 ('Change Ksh 13 000 to US dollars at 1 USD = Ksh 130.', [('USD = 13 000 ÷ 130', 'Divide by the rate.'), ('= 100', 'Calculate.')], 'USD 100'),
 ('1 pound = Ksh 165 and 1 USD = Ksh 130. Change 100 pounds to US dollars.', [('Pounds to shillings: 100 × 165 = 16 500', 'Go through the shilling.'), ('Shillings to dollars: 16 500 ÷ 130', 'Divide by the dollar rate.'), ('= 126.92', 'Calculate to 2 decimal places.')], 'USD 126.92')]
WORKED[('3-5', 3)] = [
 ('Import duty of 25% is charged on goods worth Ksh 80 000. Find the duty.', [('Duty = 25/100 × 80 000', 'Percentage of the value.'), ('= 20 000', 'Calculate.')], 'Ksh 20 000'),
 ('A car is valued at Ksh 1 200 000. Import duty is 35%. Find the total cost after duty.', [('Duty = 35/100 × 1 200 000 = 420 000', 'Find the duty.'), ('Total = 1 200 000 + 420 000', 'Add.'), ('= 1 620 000', 'Calculate.')], 'Ksh 1 620 000'),
 ('Duty of Ksh 45 000 was paid at 15%. Find the value of the goods.', [('15% of value = 45 000', 'Set up.'), ('1% = 45 000 ÷ 15 = 3 000', 'Find one percent.'), ('100% = 3 000 × 100 = 300 000', 'Scale up.')], 'Ksh 300 000')]
WORKED[('3-5', 4)] = [
 ('Excise duty of 20% is charged on goods worth Ksh 5 000. Find the duty.', [('20/100 × 5 000', 'Percentage.'), ('= 1 000', 'Calculate.')], 'Ksh 1 000'),
 ('A bottle of soda costs Ksh 50 with excise duty of 10% on the price. Find the duty on 200 bottles.', [('Duty on one bottle = 10/100 × 50 = 5', 'One bottle.'), ('200 × 5 = 1 000', 'Multiply.')], 'Ksh 1 000'),
 ('Excise duty of Ksh 3 600 was charged at 18% on a product. Find its price before duty.', [('18% of price = 3 600', 'Set up.'), ('1% = 3 600 ÷ 18 = 200', 'One percent.'), ('100% = 200 × 100 = 20 000', 'Scale.')], 'Ksh 20 000')]
WORKED[('3-5', 5)] = [
 ('A television costs Ksh 20 000 before VAT. VAT is 16%. Find the VAT and the selling price.', [('VAT = 16/100 × 20 000 = 3 200', 'Percentage.'), ('Price = 20 000 + 3 200', 'Add the VAT.'), ('= 23 200', 'Total.')], 'VAT Ksh 3 200; price Ksh 23 200'),
 ('A fridge costs Ksh 34 800 including VAT of 16%. Find the price without VAT.', [('Price with VAT = 116% of original', '100% + 16%.'), ('116% = 34 800, so 1% = 300', 'Find one percent.'), ('100% = 300 × 100 = 30 000', 'Original price.')], 'Ksh 30 000'),
 ('A phone costs Ksh 25 000 before VAT. A 10% discount is given and then VAT at 16% is added. Find the final price.', [('Discount = 10/100 × 25 000 = 2 500', 'Discount first.'), ('Price after discount = 22 500', 'Subtract.'), ('VAT = 16/100 × 22 500 = 3 600', 'VAT on the reduced price.'), ('Final = 22 500 + 3 600 = 26 100', 'Add.')], 'Ksh 26 100')]
WORKED[('3-5', 6)] = [
 ('A shopkeeper buys an item for Ksh 800 and sells it for Ksh 1 000. Find the percentage profit.', [('Profit = 1 000 − 800 = 200', 'Selling minus buying.'), ('% profit = profit ÷ cost × 100', 'Formula.'), ('= 200 ÷ 800 × 100 = 25%', 'Calculate.')], '25% profit'),
 ('A pair of shoes marked Ksh 2 500 is sold at a discount of 12%. Find the selling price.', [('Discount = 12/100 × 2 500 = 300', 'Find the discount.'), ('Price = 2 500 − 300', 'Subtract.'), ('= 2 200', 'Result.')], 'Ksh 2 200'),
 ('A salesman earns a salary of Ksh 12 000 and 4% commission on sales of Ksh 350 000. Find his total pay.', [('Commission = 4/100 × 350 000', 'Percentage of sales.'), ('= 14 000', 'Calculate.'), ('Total = 12 000 + 14 000 = 26 000', 'Add the salary.')], 'Ksh 26 000')]
WORKED[('3-5', 7)] = [
 ('Find the simple interest on Ksh 10 000 at 8% per year for 3 years.', [('I = PRT ÷ 100', 'Formula.'), ('= 10 000 × 8 × 3 ÷ 100', 'Substitute.'), ('= 2 400', 'Calculate.')], 'Ksh 2 400'),
 ('Find the compound interest on Ksh 20 000 at 10% per year for 2 years.', [('Amount = P × (1 + R/100)^n', 'Formula.'), ('= 20 000 × 1.1²', 'Substitute.'), ('= 20 000 × 1.21 = 24 200', 'Calculate.'), ('Interest = 24 200 − 20 000 = 4 200', 'Subtract the principal.')], 'Ksh 4 200'),
 ('Compare simple and compound interest on Ksh 5 000 at 12% per year for 2 years.', [('Simple = 5 000 × 12 × 2 ÷ 100 = 1 200', 'Simple interest.'), ('Amount (compound) = 5 000 × 1.12² = 6 272', 'Compound amount.'), ('Compound interest = 6 272 − 5 000 = 1 272', 'Subtract.'), ('Difference = 1 272 − 1 200 = 72', 'Compound earns more.')], 'Compound gives Ksh 72 more')]
WORKED[('3-5', 8)] = [
 ('A plot of land worth Ksh 400 000 appreciates by 10% each year. Find its value after 2 years.', [('Value = 400 000 × 1.1²', 'Appreciation multiplies by 1.1 each year.'), ('= 400 000 × 1.21', 'Square 1.1.'), ('= 484 000', 'Multiply.')], 'Ksh 484 000'),
 ('A car bought at Ksh 800 000 depreciates by 15% each year. Find its value after 2 years.', [('Value = 800 000 × 0.85²', 'Depreciation multiplies by 0.85 each year.'), ('= 800 000 × 0.7225', 'Square 0.85.'), ('= 578 000', 'Multiply.')], 'Ksh 578 000'),
 ('A cooker has cash price Ksh 60 000. On hire purchase a deposit of Ksh 12 000 is paid and 12 monthly instalments of Ksh 5 000. Find the hire purchase price and how much more it is than the cash price.', [('Instalments = 12 × 5 000 = 60 000', 'Total of the monthly payments.'), ('Hire purchase price = 12 000 + 60 000 = 72 000', 'Add the deposit.'), ('Extra = 72 000 − 60 000 = 12 000', 'Compare with cash.')], 'Ksh 72 000; Ksh 12 000 more')]

# ---------------- 3.6 Approximations and errors
WORKED[('3-6', 1)] = [
 ('Round 4 536 to the nearest hundred.', [('Look at the tens digit: 3', 'The digit after the hundreds.'), ('3 is less than 5, so round down', 'Rule.'), ('4 536 ≈ 4 500', 'Result.')], '4 500'),
 ('Round 0.04752 to 2 significant figures.', [('The first significant figure is 4', 'Zeros at the front do not count.'), ('The 2 s.f. are 4 and 7; the next digit is 5', 'Check the next digit.'), ('5 rounds up: 0.048', 'Result.')], '0.048'),
 ('Round 3.14159 to 3 decimal places and 3 significant figures.', [('3 d.p.: 3.141 and the next digit is 5', 'Look at the 4th decimal place.'), ('Round up: 3.142', 'Result for 3 d.p.'), ('3 s.f. is 3.14', 'Next digit 1, round down.')], '3.142 and 3.14')]
WORKED[('3-6', 2)] = [
 ('Mary estimates a length as 50 cm. It is actually 48.6 cm. Find the absolute error.', [('Error = |estimate − actual|', 'Formula.'), ('= |50 − 48.6|', 'Substitute.'), ('= 1.4 cm', 'Calculate.')], '1.4 cm'),
 ('A mass of 7.5 kg is estimated as 8 kg. Find the error.', [('Error = 8 − 7.5', 'Difference.'), ('= 0.5 kg', 'Calculate.')], '0.5 kg'),
 ('A length is measured as 12.4 cm to the nearest 0.1 cm. State the greatest possible error and the range of the true length.', [('Greatest error = half of 0.1 = 0.05 cm', 'Half the unit of measurement.'), ('Lower limit = 12.4 − 0.05 = 12.35', 'Subtract.'), ('Upper limit = 12.4 + 0.05 = 12.45', 'Add.')], 'Error 0.05 cm; 12.35 cm ≤ length < 12.45 cm')]
WORKED[('3-6', 3)] = [
 ('An estimate of 50 is made for an actual value of 48. Find the percentage error.', [('Error = 50 − 48 = 2', 'Absolute error.'), ('% error = error ÷ actual × 100', 'Formula.'), ('= 2 ÷ 48 × 100 = 4.17%', 'Calculate.')], '4.17%'),
 ('A length is measured as 2.5 m with an error of 0.05 m. Find the percentage error.', [('% error = 0.05 ÷ 2.5 × 100', 'Substitute.'), ('= 2%', 'Calculate.')], '2%'),
 ('A crowd of 120 people is estimated as 126. Find the percentage error and say whether it is an over- or under-estimate.', [('Error = 126 − 120 = 6', 'Difference.'), ('% error = 6 ÷ 120 × 100 = 5%', 'Calculate.'), ('The estimate is bigger than the actual value', 'Over-estimate.')], '5%, an over-estimate')]
WORKED[('3-6', 4)] = [
 ('Truncate 3.78 to 1 decimal place and find the error.', [('Cut off after 1 decimal place: 3.7', 'Truncating just removes digits.'), ('Error = 3.78 − 3.7', 'Difference.'), ('= 0.08', 'Calculate.')], '3.7; error 0.08'),
 ('Add 4.67 and 2.38 after truncating each to 1 decimal place. Find the error in the sum.', [('True sum = 4.67 + 2.38 = 7.05', 'Exact.'), ('Truncated: 4.6 + 2.3 = 6.9', 'Truncate then add.'), ('Error = 7.05 − 6.9 = 0.15', 'Difference.')], 'Sum 6.9; error 0.15'),
 ('Multiply 3.8 by 2.7 after truncating each to a whole number. Find the error and the percentage error.', [('True product = 3.8 × 2.7 = 10.26', 'Exact.'), ('Truncated: 3 × 2 = 6', 'Whole numbers.'), ('Error = 10.26 − 6 = 4.26', 'Difference.'), ('% error = 4.26 ÷ 10.26 × 100 = 41.5%', 'Large, because errors multiply.')], 'Error 4.26; 41.5%')]
