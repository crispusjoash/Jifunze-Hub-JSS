"""Grade 9 Mathematics real-life scenario problems: 3.4 Time, distance and speed; 3.5 Money; 3.6 Approximations and errors. Step text is 'line | why'."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 3.4 Time, distance and speed
WORKED[('3-4', 1)] = [
 E('A bus travels from Nairobi to Mombasa, 480 km, in 6 hours. Find its speed in km/h.',
   ['Speed = distance ÷ time | Formula.', '= 480 ÷ 6 | Substitute.', '= 80 | Divide.', 'Speed = 80 km/h | Units.'], '80 km/h'),
 E('An athlete runs 100 m in 10 seconds. Find her speed in m/s and in km/h.',
   ['Speed = 100 ÷ 10 = 10 m/s | Metres per second.', 'In km/h: multiply by 3.6 | 1 m/s = 3.6 km/h.', '10 × 3.6 = 36 | Calculate.', 'Speed = 36 km/h | Units.'], '10 m/s = 36 km/h'),
 E('A train moves at 90 km/h. How long does it take to travel 225 km and what is its speed in m/s?',
   ['Time = distance ÷ speed | Rearrange.', '= 225 ÷ 90 = 2.5 hours | Divide.', '= 2 hours 30 minutes | 0.5 h = 30 min.', 'In m/s: 90 ÷ 3.6 = 25 | Convert.'], '2 h 30 min; 25 m/s')]
WORKED[('3-4', 2)] = [
 E('A matatu travels 40 km in the first hour and 80 km in the next 1½ hours. Find its average speed.',
   ['Total distance = 40 + 80 = 120 km | Add.', 'Total time = 1 + 1.5 = 2.5 hours | Add.', 'Average speed = 120 ÷ 2.5 | Total ÷ total.', '= 48 km/h | Result.'], '48 km/h'),
 E('A cyclist rides 30 km at 15 km/h and then 30 km at 10 km/h. Find the average speed for the whole ride.',
   ['Time 1 = 30 ÷ 15 = 2 hours | First part.', 'Time 2 = 30 ÷ 10 = 3 hours | Second part.', 'Total = 60 km in 5 hours | Add.', 'Average = 60 ÷ 5 = 12 km/h | Not 12.5.'], '12 km/h'),
 E('A runner covers 21 km in 1 h 45 min and the next 21 km in 2 h 15 min. Find her average speed.',
   ['Total distance = 42 km | Add.', 'Total time = 1 h 45 min + 2 h 15 min = 4 h | Add.', 'Average = 42 ÷ 4 | Total ÷ total.', '= 10.5 km/h | Result.'], '10.5 km/h')]
WORKED[('3-4', 3)] = [
 E('A plane flies 600 km east in 2 hours. Find its velocity.',
   ['Velocity = displacement ÷ time | Formula.', '= 600 ÷ 2 | Substitute.', '= 300 km/h | Divide.', 'Direction: east | Velocity has a direction.'], '300 km/h east'),
 E('A boat crosses part of Lake Victoria, 24 km north, in 3 hours and then returns to its starting port in 3 hours. Find the velocity for the whole trip.',
   ['Total displacement = 0 km | It ends where it started.', 'Total time = 6 hours | Add.', 'Velocity = 0 ÷ 6 | Displacement ÷ time.', '= 0 km/h, although the speed is 8 km/h | Compare with speed.'], 'Velocity 0; speed 8 km/h'),
 E('A boy walks 6 km east then 8 km north in 2 hours. Find his average speed and the size of his velocity.',
   ['Speed = (6 + 8) ÷ 2 = 7 km/h | Distance ÷ time.', 'Displacement² = 6² + 8² = 100 | Pythagoras.', 'Displacement = 10 km | Square root.', 'Velocity = 10 ÷ 2 = 5 km/h | Displacement ÷ time.'], 'Speed 7 km/h; velocity 5 km/h')]
WORKED[('3-4', 4)] = [
 E('A car speeds up from rest to 30 m/s in 10 seconds. Find its acceleration.',
   ['a = (v − u) ÷ t | Formula.', '= (30 − 0) ÷ 10 | Substitute.', '= 3 | Divide.', 'a = 3 m/s² | Units.'], '3 m/s²'),
 E('A matatu moving at 20 m/s brakes to rest in 5 seconds. Find the acceleration.',
   ['a = (0 − 20) ÷ 5 | Final minus starting speed.', '= −4 | Divide.', 'a = −4 m/s² | Negative.', 'The deceleration is 4 m/s² | Interpret.'], '−4 m/s²'),
 E('A train increases its speed from 36 km/h to 90 km/h in 30 seconds. Find the acceleration in m/s².',
   ['36 km/h = 10 m/s | Divide by 3.6.', '90 km/h = 25 m/s | Divide by 3.6.', 'a = (25 − 10) ÷ 30 | Formula.', '= 0.5 m/s² | Result.'], '0.5 m/s²')]
WORKED[('3-4', 5)] = [
 E('A boda-boda rider travels 15 km from 8:00 am to 8:30 am. Find his speed from the distance-time graph.',
   ['Points (0 h, 0 km) and (0.5 h, 15 km) | Read the graph.', 'Speed = gradient = 15 ÷ 0.5 | Rise over run.', '= 30 | Divide.', 'Speed = 30 km/h | Units.'], '30 km/h'),
 E('The graph stays flat at 15 km from 8:30 am to 9:00 am. What does it show and what is the speed?',
   ['The distance does not change | Horizontal line.', 'Gradient = 0 ÷ 0.5 = 0 | Speed is zero.', 'He is stopped for 30 minutes | Interpret.', 'Speed = 0 km/h | Units.'], 'Stopped for 30 minutes'),
 E('From 9:00 am to 10:00 am the graph falls from 15 km back to 0. Find the speed and the average speed for the whole 2-hour trip.',
   ['Return gradient = (0 − 15) ÷ 1 = −15 | Falling line.', 'Return speed = 15 km/h | Size of the gradient.', 'Total distance = 15 + 15 = 30 km | There and back.', 'Average speed = 30 ÷ 2 = 15 km/h | Total ÷ total.'], 'Return 15 km/h; average 15 km/h')]
WORKED[('3-4', 6)] = [
 E('A velocity-time graph rises from 0 m/s to 20 m/s in 8 seconds. Find the acceleration.',
   ['Acceleration = gradient | On a velocity-time graph.', '= (20 − 0) ÷ 8 | Rise over run.', '= 2.5 | Divide.', 'a = 2.5 m/s² | Units.'], '2.5 m/s²'),
 E('A motorbike moves at a steady 15 m/s for 12 seconds. Find the distance from the graph.',
   ['The graph is a horizontal line at 15 | Constant velocity.', 'Distance = area = 15 × 12 | A rectangle.', '= 180 | Multiply.', 'Distance = 180 m | Units.'], '180 m'),
 E('A car speeds up from rest to 12 m/s in 4 s, moves at 12 m/s for 6 s, then stops in 2 s. Find the total distance.',
   ['Speeding up: ½ × 4 × 12 = 24 m | Triangle.', 'Steady: 12 × 6 = 72 m | Rectangle.', 'Stopping: ½ × 2 × 12 = 12 m | Triangle.', 'Total = 24 + 72 + 12 = 108 m | Add.'], '108 m')]
WORKED[('3-4', 7)] = [
 E('Two buses 360 km apart travel towards each other at 70 km/h and 50 km/h. When do they meet?',
   ['Closing speed = 70 + 50 = 120 km/h | Towards each other.', 'Time = 360 ÷ 120 | Distance ÷ closing speed.', '= 3 hours | Divide.', 'Each has travelled: 210 km and 150 km | Check: sum 360.'], '3 hours'),
 E('A car at 100 km/h chases a lorry at 60 km/h which is 40 km ahead. How long before it overtakes?',
   ['Closing speed = 100 − 60 = 40 km/h | Same direction.', 'Time = 40 ÷ 40 | Gap ÷ closing speed.', '= 1 hour | Divide.', 'The car has gone 100 km, the lorry 60 km | Check: 60 + 40.'], '1 hour'),
 E('A 150 m long train moving at 20 m/s crosses a 250 m bridge. How long does it take from the front entering to the rear leaving?',
   ['Distance = 150 + 250 = 400 m | Train length plus bridge.', 'Time = distance ÷ speed | Formula.', '= 400 ÷ 20 | Substitute.', '= 20 seconds | Result.'], '20 seconds')]
WORKED[('3-4', 8)] = [
 E('Nairobi is on 37° E, Cairo on 31° E, Accra on 0° and Lagos on 3° E. Which place is furthest east and what is its difference from Accra?',
   ['East longitudes grow larger eastwards | Compare numbers.', 'Order: 0°, 3°, 31°, 37° | Smallest to largest.', 'Nairobi at 37° E is furthest east | Largest.', 'Difference from Accra = 37° − 0° = 37° | Subtract.'], 'Nairobi; 37°'),
 E('Rio de Janeiro is on 43° W and Nairobi on 37° E. Find the difference in longitude.',
   ['They are on opposite sides of 0° | West and east.', 'Add the two longitudes | Rule.', '43 + 37 = 80 | Add.', 'Difference = 80° | Result.'], '80°'),
 E('Kenya lies between 34° E and 42° E. Find the width of Kenya in degrees of longitude and its centre.',
   ['Width = 42 − 34 | Same side, subtract.', '= 8° | Result.', 'Centre = (34 + 42) ÷ 2 | Average.', '= 38° E | Result.'], '8° wide; centre 38° E')]
WORKED[('3-4', 9)] = [
 E('A flight crosses 75° of longitude. How many hours of time difference is that?',
   ['The earth turns 15° in 1 hour | 360 ÷ 24.', 'Time = 75 ÷ 15 | Degrees ÷ 15.', '= 5 hours | Divide.', 'The time differs by 5 hours | Interpret.'], '5 hours'),
 E('Mombasa is on 39.7° E and Nairobi on 36.8° E. Find the difference in local time in minutes.',
   ['Difference = 39.7 − 36.8 = 2.9° | Same side.', '1° = 4 minutes | 60 ÷ 15.', 'Time = 2.9 × 4 | Multiply.', '= 11.6 minutes | Mombasa is ahead.'], '11.6 minutes'),
 E('Two towns have a time difference of 3 hours 30 minutes. Find their difference in longitude.',
   ['3 hours 30 min = 3.5 hours | Convert.', 'Longitude = 3.5 × 15 | Hours × 15.', '= 52.5° | Multiply.', 'Check: 52.5 × 4 = 210 min = 3 h 30 min | Verify.'], '52.5°')]
WORKED[('3-4', 10)] = [
 E('It is 12 noon at 45° E (Kenya time). What is the local time at 30° W?',
   ['Difference = 45 + 30 = 75° | Opposite sides.', 'Time = 75 ÷ 15 = 5 hours | Divide.', '30° W is behind | West is behind.', '12 noon − 5 hours = 7:00 am | Subtract.'], '7:00 am'),
 E('A football match starts at 3:00 pm in Nairobi (45° E). What is the time in London (0°)?',
   ['Difference = 45° | Same side as east.', 'Time = 45 ÷ 15 = 3 hours | Divide.', 'London is behind Nairobi | West is behind.', '3:00 pm − 3 hours = 12:00 noon | Subtract.'], '12:00 noon'),
 E('It is 9:00 am at 15° W. Find the time at 60° E.',
   ['Difference = 15 + 60 = 75° | Opposite sides.', 'Time = 75 ÷ 15 = 5 hours | Divide.', '60° E is ahead | East is ahead.', '9:00 am + 5 hours = 2:00 pm | Add.'], '2:00 pm')]
WORKED[('3-4', 11)] = [
 E('A flight leaves Nairobi at 6:30 am and lands in Mombasa at 7:35 am. Find the flight time and the speed if the distance is 440 km.',
   ['Time = 7:35 − 6:30 = 1 h 5 min | Subtract.', '= 65 ÷ 60 = 1.083 hours | Convert.', 'Speed = 440 ÷ 1.083 | Distance ÷ time.', '= 406 km/h | Result.'], '1 h 5 min; 406 km/h'),
 E('A bus leaves at 7:15 am and must cover 150 km at 50 km/h. At what time does it arrive?',
   ['Time = 150 ÷ 50 = 3 hours | Distance ÷ speed.', 'Arrival = 7:15 am + 3 hours | Add.', '= 10:15 am | Result.', 'Check: 50 × 3 = 150 | Verify.'], '10:15 am'),
 E('A matatu uses 1 litre of diesel per 8 km. Diesel costs Ksh 170 a litre. Find the fuel cost of a 240 km trip.',
   ['Litres = 240 ÷ 8 = 30 | Distance ÷ rate.', 'Cost = 30 × 170 | Litres × price.', '= 5 100 | Multiply.', 'Cost per km = 5 100 ÷ 240 = 21.25 | Extension.'], 'Ksh 5 100')]

# ---------------- 3.5 Money
WORKED[('3-5', 1)] = [
 E('For this example Ksh 1 = 19.5 Tanzanian shillings (TZS). A trader changes Ksh 2 000. How many TZS does he get?',
   ['TZS = Ksh × 19.5 | Multiply by the rate.', '= 2 000 × 19.5 | Substitute.', '= 39 000 | Multiply.', 'He gets TZS 39 000 | Units.'], 'TZS 39 000'),
 E('For this example Ksh 1 = 28 Ugandan shillings (UGX). Find the UGX for Ksh 5 000.',
   ['UGX = 5 000 × 28 | Multiply by the rate.', '= 140 000 | Multiply.', 'She gets UGX 140 000 | Units.', 'Check: 140 000 ÷ 28 = 5 000 | Verify.'], 'UGX 140 000'),
 E('For this example Ksh 1 = 9 Rwandan francs (RWF). A traveller has Ksh 12 000. How many francs does she get?',
   ['RWF = 12 000 × 9 | Multiply.', '= 108 000 | Result.', 'In reverse, RWF 45 000 = 45 000 ÷ 9 | Divide.', '= Ksh 5 000 | Result.'], 'RWF 108 000')]
WORKED[('3-5', 2)] = [
 E('A tourist sells USD 200 to a bureau that buys at Ksh 128 per dollar. How many shillings does she receive?',
   ['Ksh = USD × buying rate | Multiply.', '= 200 × 128 | Substitute.', '= 25 600 | Multiply.', 'She receives Ksh 25 600 | Units.'], 'Ksh 25 600'),
 E('A Kenyan buys USD at the selling rate of Ksh 132 per dollar. How many dollars can he buy with Ksh 26 400?',
   ['USD = Ksh ÷ selling rate | Divide.', '= 26 400 ÷ 132 | Substitute.', '= 200 | Divide.', 'He buys USD 200 | Units.'], 'USD 200'),
 E('Ksh 140 = €1 and Ksh 165 = £1. Convert €500 to pounds.',
   ['€500 to Ksh = 500 × 140 = 70 000 | Via shillings.', 'Ksh to £ = 70 000 ÷ 165 | Divide by the pound rate.', '= 424.24 | Divide.', '£424.24 | Units.'], '£424.24')]
WORKED[('3-5', 3)] = [
 E('A shop imports a laptop worth Ksh 60 000. Import duty is 25%. Find the duty and the total cost.',
   ['Duty = 25/100 × 60 000 | Percentage.', '= 15 000 | Calculate.', 'Total = 60 000 + 15 000 | Add the duty.', '= 75 000 | Result.'], 'Duty Ksh 15 000; total Ksh 75 000'),
 E('An importer paid duty of Ksh 42 000 at 35%. Find the value of the goods.',
   ['35% of value = 42 000 | Set up.', '1% = 42 000 ÷ 35 = 1 200 | One percent.', '100% = 1 200 × 100 | Scale up.', '= 120 000 | Value.'], 'Ksh 120 000'),
 E('A car is valued at Ksh 800 000. Duty is 25% and VAT of 16% is charged on value plus duty. Find the total cost.',
   ['Duty = 25/100 × 800 000 = 200 000 | Duty.', 'Value plus duty = 1 000 000 | Add.', 'VAT = 16/100 × 1 000 000 = 160 000 | VAT.', 'Total = 1 000 000 + 160 000 = 1 160 000 | Add.'], 'Ksh 1 160 000')]
WORKED[('3-5', 4)] = [
 E('Excise duty of 20% is charged on a product with a factory price of Ksh 150. Find the duty.',
   ['Duty = 20/100 × 150 | Percentage.', '= 30 | Calculate.', 'Selling price before VAT = 150 + 30 = 180 | Add.', 'The duty is Ksh 30 | Units.'], 'Ksh 30'),
 E('Excise duty on airtime is 15%. A customer buys airtime worth Ksh 100. How much duty is in it?',
   ['Duty = 15/100 × 100 | Percentage.', '= 15 | Calculate.', 'Cost to customer = 100 + 15 = 115 | Add.', 'The duty is Ksh 15 | Units.'], 'Ksh 15'),
 E('A company paid excise duty of Ksh 7 500 at 15%. Find the value of the goods.',
   ['15% of value = 7 500 | Set up.', '1% = 7 500 ÷ 15 = 500 | One percent.', '100% = 500 × 100 | Scale up.', '= 50 000 | Value.'], 'Ksh 50 000')]
WORKED[('3-5', 5)] = [
 E('A sofa costs Ksh 5 000 before VAT. VAT is 16%. Find the VAT and the price to the customer.',
   ['VAT = 16/100 × 5 000 | Percentage.', '= 800 | Calculate.', 'Price = 5 000 + 800 | Add.', '= 5 800 | Result.'], 'VAT Ksh 800; price Ksh 5 800'),
 E('A receipt shows a total of Ksh 11 600 including 16% VAT. Find the price before VAT and the VAT.',
   ['Total = 116% of the price | 100% + 16%.', '1% = 11 600 ÷ 116 = 100 | One percent.', 'Price = 100 × 100 = 10 000 | 100%.', 'VAT = 11 600 − 10 000 = 1 600 | Difference.'], 'Price Ksh 10 000; VAT Ksh 1 600'),
 E('A restaurant bill is Ksh 2 400 including 16% VAT. How much of it is VAT?',
   ['VAT part = 16/116 of the bill | Fraction of the total.', '= 16/116 × 2 400 | Substitute.', '= 331.03 | Calculate.', 'The VAT is about Ksh 331 | Result.'], 'About Ksh 331')]
WORKED[('3-5', 6)] = [
 E('A farmer buys 6 goats at Ksh 4 500 each. He sells 5 at Ksh 6 000 each and the 6th at Ksh 3 000. Find his profit and percentage profit.',
   ['Cost = 6 × 4 500 = 27 000 | Total cost.', 'Income = 5 × 6 000 + 3 000 = 33 000 | Total income.', 'Profit = 33 000 − 27 000 = 6 000 | Subtract.', '% profit = 6 000 ÷ 27 000 × 100 = 22.2% | Over cost.'], 'Ksh 6 000; 22.2%'),
 E('A jacket is marked Ksh 3 600 with a discount of 15%. Find the discount and the sale price.',
   ['Discount = 15/100 × 3 600 | Percentage.', '= 540 | Calculate.', 'Price = 3 600 − 540 | Subtract.', '= 3 060 | Result.'], 'Discount Ksh 540; price Ksh 3 060'),
 E('An agent sells 8 plots at Ksh 450 000 each and earns 3% commission. Find the commission.',
   ['Total sales = 8 × 450 000 | Multiply.', '= 3 600 000 | Result.', 'Commission = 3/100 × 3 600 000 | Percentage.', '= 108 000 | Result.'], 'Ksh 108 000')]
WORKED[('3-5', 7)] = [
 E('A Sacco lends Ksh 60 000 at 12% simple interest per year for 2 years. Find the interest and the amount to repay.',
   ['I = PRT ÷ 100 | Formula.', '= 60 000 × 12 × 2 ÷ 100 | Substitute.', '= 14 400 | Interest.', 'Repay = 60 000 + 14 400 = 74 400 | Total.'], 'Interest Ksh 14 400; repay Ksh 74 400'),
 E('Ksh 100 000 is placed in a fixed deposit at 8% compound interest per year for 3 years. Find the amount and the interest.',
   ['A = P(1 + R/100)^n | Formula.', '= 100 000 × 1.08^3 | Substitute.', '= 125 971.2 | 1.08³ = 1.259712.', 'Interest = 25 971.20 | Subtract the principal.'], 'Ksh 125 971.20; interest Ksh 25 971.20'),
 E('Compare simple and compound interest on Ksh 40 000 at 10% for 2 years.',
   ['Simple = 40 000 × 10 × 2 ÷ 100 = 8 000 | Simple.', 'Compound amount = 40 000 × 1.1² = 48 400 | Compound.', 'Compound interest = 8 400 | Subtract.', 'Compound is Ksh 400 more | 8 400 − 8 000.'], 'Compound earns Ksh 400 more')]
WORKED[('3-5', 8)] = [
 E('Land bought for Ksh 1 000 000 appreciates 12% each year. Find its value after 2 years.',
   ['Value = 1 000 000 × 1.12² | Multiply by 1.12 each year.', '1.12² = 1.2544 | Square.', '= 1 254 400 | Multiply.', 'Gain = 254 400 | Extension.'], 'Ksh 1 254 400'),
 E('A matatu bought for Ksh 3 000 000 depreciates 20% each year. Find its value after 3 years.',
   ['Value = 3 000 000 × 0.8³ | Multiply by 0.8 each year.', '0.8³ = 0.512 | Cube.', '= 1 536 000 | Multiply.', 'Loss = 1 464 000 | Extension.'], 'Ksh 1 536 000'),
 E('A fridge has a cash price of Ksh 40 000. On hire purchase the deposit is Ksh 10 000 and there are 12 instalments of Ksh 3 000. Find the extra paid, and it as a % of cash.',
   ['Instalments = 12 × 3 000 = 36 000 | Total.', 'HP price = 10 000 + 36 000 = 46 000 | Add the deposit.', 'Extra = 46 000 − 40 000 = 6 000 | Subtract.', '% = 6 000 ÷ 40 000 × 100 = 15% | Over cash.'], 'Ksh 6 000 extra; 15%')]
WORKED[('3-5', 9)] = [
 E('Njeri earns Ksh 30 000. She spends 40% on rent, 25% on food and 10% on transport and saves the rest. Find each amount.',
   ['Rent = 0.40 × 30 000 = 12 000 | 40%.', 'Food = 0.25 × 30 000 = 7 500 | 25%.', 'Transport = 0.10 × 30 000 = 3 000 | 10%.', 'Savings = 30 000 − 22 500 = 7 500 (25%) | The rest.'], 'Savings Ksh 7 500'),
 E('Odhiambo saves Ksh 500 a week. How much does he save in a year of 52 weeks and in 2 years?',
   ['One year = 500 × 52 | Multiply.', '= 26 000 | Result.', 'Two years = 26 000 × 2 | Double.', '= 52 000 | Result.'], 'Ksh 26 000; Ksh 52 000'),
 E('A payslip shows gross pay Ksh 45 000 and deductions of 18% for tax and insurance. Find the net pay.',
   ['Deductions = 18/100 × 45 000 | Percentage.', '= 8 100 | Calculate.', 'Net = 45 000 − 8 100 | Subtract.', '= 36 900 | Result.'], 'Ksh 36 900')]

# ---------------- 3.6 Approximations and errors
WORKED[('3-6', 1)] = [
 E('Kenya\'s population is about 47 564 000. Round it to the nearest million.',
   ['Look at the hundred-thousands digit: 5 | The digit after millions.', '5 or more rounds up | Rule.', '47 becomes 48 | Round up.', '47 564 000 ≈ 48 million | Result.'], '48 million'),
 E('A fuel pump shows 37.46 litres. Round it to 1 decimal place and to the nearest whole litre.',
   ['1 d.p.: look at the second decimal 6 | Round up.', '37.46 ≈ 37.5 | Result.', 'Whole litre: look at the first decimal 4 | Round down.', '37.46 ≈ 37 | Result.'], '37.5 and 37'),
 E('A road is 8 463 m long. Round it to the nearest kilometre and write 0.0476 to 2 significant figures.',
   ['8 463 m = 8.463 km | Convert.', 'First decimal is 4, so round down: 8 km | Nearest km.', '0.0476: significant figures start at 4 | Zeros do not count.', '4 and 7, next digit 6 rounds up: 0.048 | 2 s.f.'], '8 km and 0.048')]
WORKED[('3-6', 2)] = [
 E('Otieno estimates a plot as 50 m long. The actual length is 47.8 m. Find the error.',
   ['Error = |estimate − actual| | Formula.', '= |50 − 47.8| | Substitute.', '= 2.2 | Subtract.', 'Error = 2.2 m | Units.'], '2.2 m'),
 E('A scale shows 24.6 kg to the nearest 0.1 kg. State the range of the true mass.',
   ['Greatest error = half of 0.1 = 0.05 | Half the unit.', 'Lower limit = 24.6 − 0.05 = 24.55 | Subtract.', 'Upper limit = 24.6 + 0.05 = 24.65 | Add.', '24.55 ≤ mass < 24.65 kg | Range.'], '24.55 ≤ mass < 24.65'),
 E('A crowd of 4 650 people is estimated as 5 000. Find the error and say whether it is an over- or under-estimate.',
   ['Error = 5 000 − 4 650 | Estimate minus actual.', '= 350 | Subtract.', 'Estimate is bigger | Over-estimate.', 'The error is 350 people | Units.'], '350 people (over-estimate)')]
WORKED[('3-6', 3)] = [
 E('A crowd of 4 650 is estimated as 5 000. Find the percentage error.',
   ['Error = 350 | Estimate − actual.', '% error = error ÷ actual × 100 | Formula.', '= 350 ÷ 4 650 × 100 | Substitute.', '= 7.53% | Calculate.'], '7.53%'),
 E('A ruler measures a pencil as 12.5 cm with a possible error of 0.05 cm. Find the percentage error.',
   ['% error = 0.05 ÷ 12.5 × 100 | Substitute.', '= 0.4% | Calculate.', 'A very small error | Interpret.', 'The measurement is accurate | Interpret.'], '0.4%'),
 E('A length of 8 cm is measured as 7.6 cm. Find the percentage error.',
   ['Error = 8 − 7.6 = 0.4 | Difference.', '% error = 0.4 ÷ 8 × 100 | Substitute.', '= 5% | Calculate.', 'Divided by the actual value 8 | Rule.'], '5%')]
WORKED[('3-6', 4)] = [
 E('Truncate 6.789 to 2 decimal places and find the error.',
   ['Cut off after 2 decimals: 6.78 | Truncating removes digits.', 'Error = 6.789 − 6.78 | Difference.', '= 0.009 | Subtract.', 'Truncating always rounds down | Interpret.'], '6.78; error 0.009'),
 E('Two items cost Ksh 12.89 and Ksh 7.96. A cashier truncates each to whole shillings and adds. Find the error and the percentage error.',
   ['True sum = 12.89 + 7.96 = 20.85 | Exact.', 'Truncated sum = 12 + 7 = 19 | Whole shillings.', 'Error = 20.85 − 19 = 1.85 | Difference.', '% error = 1.85 ÷ 20.85 × 100 = 8.87% | Percent.'], 'Error Ksh 1.85; 8.87%'),
 E('A plot is 12.8 m by 4.9 m. Truncating to whole metres, find the error in the area and the percentage error.',
   ['True area = 12.8 × 4.9 = 62.72 m² | Exact.', 'Truncated area = 12 × 4 = 48 m² | Whole metres.', 'Error = 62.72 − 48 = 14.72 m² | Difference.', '% error = 14.72 ÷ 62.72 × 100 = 23.5% | Percent.'], 'Error 14.72 m²; 23.5%')]
WORKED[('3-6', 5)] = [
 E('A fence is measured as 100 m but is really 98.6 m. Fencing costs Ksh 450 per metre. How much extra is paid?',
   ['Error = 100 − 98.6 = 1.4 m | Estimate − actual.', 'Extra cost = 1.4 × 450 | Error times rate.', '= 630 | Multiply.', 'Extra Ksh 630 | Units.'], 'Ksh 630'),
 E('A scale reads to the nearest 0.5 kg. Find the greatest error in one reading and in the total of 20 bags.',
   ['Greatest error = ½ × 0.5 = 0.25 kg | Half the unit.', 'For 20 bags = 20 × 0.25 | Errors add up.', '= 5 kg | Multiply.', 'The total may be wrong by up to 5 kg | Interpret.'], '0.25 kg each; 5 kg in total'),
 E('A shopkeeper rounds the bill Ksh 1 234.56 to the nearest Ksh 5. Find the rounded bill and the error.',
   ['Multiples of 5 around it: 1 230 and 1 235 | Neighbours.', '1 234.56 is nearer to 1 235 | Compare.', 'Rounded bill = Ksh 1 235 | Result.', 'Error = 1 235 − 1 234.56 = 0.44 | Difference.'], 'Ksh 1 235; error Ksh 0.44')]
