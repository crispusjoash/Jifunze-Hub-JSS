"""Grade 7 Mathematics scenario problems (real Kenyan stories), solved step by step: appended after the direct examples of worked7_*.py, light to tricky."""
from mathboard import F

M = '−'
WORKED = {}

WORKED[('1-1', 3)] = [
 ('The population of a town is 1 456 782. A newspaper gives the population to the nearest ten thousand. What does it print, and how would it be said in words?', [('Ten thousands digit is 5; the next digit is 6', '1 456 782: 1 million, 4 hundred thousands, 5 ten thousands, 6 thousands.'), ('6 is 5 or more, so 5 becomes 6: 1 460 000', 'Round up and put zeros after.'), ('One million, four hundred and sixty thousand', 'Read the rounded number in words.')], '1 460 000'),
]
WORKED[('1-1', 5)] = [
 ('A shop sells 8 cartons of milk. Each carton has 24 packets and each packet costs Sh 55. Find the total sales.', [('Packets sold = 8 × 24', 'Cartons times packets in a carton.'), ('= 192', 'Work out.'), ('Sales = 192 × 55', 'Packets times the price of one.'), ('= 10 560', '192 × 50 = 9 600 and 192 × 5 = 960; add.')], 'Sh 10 560'),
 ('A bus has 14 rows of 4 seats. Three rows are removed to make room for luggage. How many seats are left?', [('Rows left = 14 − 3 = 11', 'Subtract the rows removed.'), ('Seats = 11 × 4', 'Rows times seats in a row.'), ('= 44', 'Work out.')], '44 seats'),
]
WORKED[('1-3', 2)] = [
 ('Wambui ran 2 ' + F(1, 2) + ' km on Monday and 3 ' + F(3, 4) + ' km on Tuesday. How far did she run in all, and how much more did she run on Tuesday?', [('Total = 2 ' + F(1, 2) + ' + 3 ' + F(3, 4), 'Add the two distances.'), ('Whole numbers: 2 + 3 = 5; fractions: ' + F(2, 4) + ' + ' + F(3, 4) + ' = ' + F(5, 4) + ' = 1 ' + F(1, 4), 'Common denominator 4.'), ('Total = 5 + 1 ' + F(1, 4) + ' = 6 ' + F(1, 4), 'Add the parts.'), ('More on Tuesday = 3 ' + F(3, 4) + ' − 2 ' + F(1, 2) + ' = 1 ' + F(1, 4), 'Subtract: 3 − 2 = 1 and ' + F(3, 4) + ' − ' + F(2, 4) + ' = ' + F(1, 4) + '.')], '6 ' + F(1, 4) + ' km; 1 ' + F(1, 4) + ' km more'),
]
WORKED[('1-3', 3)] = [
 ('A recipe needs ' + F(3, 4) + ' cup of flour for one batch of chapati. How much flour is needed for 2 ' + F(1, 2) + ' batches?', [('2 ' + F(1, 2) + ' = ' + F(5, 2), 'Change to an improper fraction.'), ('Flour = ' + F(3, 4) + ' × ' + F(5, 2) + ' = ' + F(15, 8), 'Multiply the tops and the bottoms.'), (F(15, 8) + ' = 1 ' + F(7, 8), 'Change to a mixed number.')], '1 ' + F(7, 8) + ' cups'),
]
WORKED[('1-4', 2)] = [
 ('Petrol costs Sh 195.40 per litre. Find the cost of 8.5 litres.', [('Cost = 195.40 × 8.5', 'Price per litre times litres.'), ('195.40 × 8 = 1 563.2 and 195.40 × 0.5 = 97.7', 'Split 8.5 into 8 and 0.5.'), ('1 563.2 + 97.7 = 1 660.9', 'Add.')], 'Sh 1 660.90'),
]
WORKED[('1-4', 3)] = [
 ('A ribbon 4.8 m long is cut into pieces of 0.6 m. How many pieces are there?', [('Pieces = 4.8 ÷ 0.6', 'Divide the length by one piece.'), ('Multiply both numbers by 10: 48 ÷ 6', 'Make the divisor whole.'), ('= 8', 'Work out.')], '8 pieces'),
]
WORKED[('1-5', 2)] = [
 ('A square plot has an area of 625 m². How much fencing is needed to go all round it?', [('Side = √625', 'The side is the square root of the area.'), ('25 × 25 = 625, so the side is 25 m', 'Check: 25² = 625.'), ('Perimeter = 4 × 25', 'Four equal sides.'), ('= 100', 'Work out.')], '100 m of fencing'),
]
WORKED[('2-1', 1)] = [
 ('Mwangi buys 3 notebooks at Sh n each and a pen at Sh 25. Write an expression for the total cost and find it when n = 60.', [('3 notebooks cost 3 × n = 3n', 'Quantity times price.'), ('Total = 3n + 25', 'Add the pen.'), ('Substitute n = 60: 3 × 60 + 25', 'Replace n.'), ('= 180 + 25 = 205', 'Work out.')], 'Sh (3n + 25); Sh 205'),
]
WORKED[('2-1', 2)] = [
 ('A triangular plot has sides (2x + 3) m, (x + 5) m and (3x − 1) m. Write and simplify an expression for its perimeter.', [('Perimeter = sum of the three sides', 'Add all the sides.'), ('(2x + 3) + (x + 5) + (3x − 1)', 'Write them out.'), ('x terms: 2x + x + 3x = 6x; numbers: 3 + 5 − 1 = 7', 'Collect like terms.'), ('= 6x + 7', 'Simplified.')], '(6x + 7) m'),
]
WORKED[('2-2', 3)] = [
 ('A matatu charges Sh 50 plus Sh 15 for every kilometre. Wanjiru paid Sh 245. How many kilometres did she travel?', [('Let the distance be k km: 50 + 15k = 245', 'Fixed charge plus charge for the distance.'), ('15k = 245 − 50 = 195', 'Subtract 50 from both sides.'), ('k = 195 ÷ 15 = 13', 'Divide by 15.'), ('Check: 50 + 15 × 13 = 245 ✓', 'Check.')], '13 km'),
 ('Two numbers differ by 7 and their sum is 41. Find them.', [('Let the smaller number be x; the larger is x + 7', 'Write both numbers.'), ('x + (x + 7) = 41', 'Their sum.'), ('2x = 34, so x = 17', 'Subtract 7, then divide by 2.'), ('The numbers are 17 and 24', 'Check: 17 + 24 = 41 and 24 − 17 = 7.')], '17 and 24'),
]
WORKED[('3-1', 3)] = [
 ('A cyclist rides 8 km east and then 15 km north. How far is she in a straight line from where she started?', [('East and north make a right angle', 'The two parts of the journey are the shorter sides.'), ('d² = 8² + 15² = 64 + 225 = 289', 'Pythagoras.'), ('d = √289 = 17', '17 × 17 = 289.')], '17 km'),
]
WORKED[('3-3', 2)] = [
 ('A classroom floor is 8 m by 6 m. It is to be covered with square tiles of side 0.5 m. How many tiles are needed?', [('Floor area = 8 × 6 = 48 m²', 'Area of the rectangle.'), ('Tile area = 0.5 × 0.5 = 0.25 m²', 'Area of one tile.'), ('Tiles = 48 ÷ 0.25 = 192', 'Floor area divided by tile area.')], '192 tiles'),
]
WORKED[('3-3', 4)] = [
 ('A circular pond has a radius of 7 m. A path 1 m wide is built round it. Find the area of the path. Use π = 3.14.', [('Outer radius = 7 + 1 = 8 m', 'The path adds 1 m to the radius.'), ('Outer area = 3.14 × 8 × 8 = 200.96 m²', 'πr².'), ('Pond area = 3.14 × 7 × 7 = 153.86 m²', 'Inner area.'), ('Path = 200.96 − 153.86 = 47.1', 'Border = outer − inner.')], '47.1 m²'),
]
WORKED[('3-4', 4)] = [
 ('A fish pond is 6 m long, 4 m wide and 1.5 m deep. How many litres of water does it hold when full?', [('V = 6 × 4 × 1.5 = 36 m³', 'Volume of a cuboid.'), ('1 m³ = 1 000 litres', 'Conversion.'), ('36 × 1 000 = 36 000', 'Multiply.')], '36 000 litres'),
 ('A cylindrical water tank has a radius of 1 m and a height of 2 m. Find its capacity in litres. Use π = 3.14.', [('V = πr²h = 3.14 × 1 × 1 × 2', 'Volume of a cylinder.'), ('= 6.28 m³', 'Work out.'), ('6.28 × 1 000 = 6 280', '1 m³ = 1 000 litres.')], '6 280 litres'),
]
WORKED[('3-5', 3)] = [
 ('A cheetah runs at 28 m/s. Find its speed in km/h.', [('Metres in one hour = 28 × 3 600 = 100 800', '3 600 seconds in an hour.'), ('100 800 m = 100.8 km', 'Metres to kilometres.')], '100.8 km/h'),
]
WORKED[('3-5', 4)] = [
 ('A train leaves Nairobi at 08:30 and arrives in Mombasa at 14:15. The distance is 460 km. Find its average speed.', [('Time taken: 08:30 to 14:15 = 5 h 45 min', '08:30 to 13:30 is 5 h, then 45 min more.'), ('5 h 45 min = 5.75 h', '45 ÷ 60 = 0.75.'), ('Speed = 460 ÷ 5.75', 'Distance ÷ time.'), ('= 80', '5.75 × 80 = 460.')], '80 km/h'),
]
WORKED[('3-6', 1)] = [
 ('A fridge is kept at 4 °C and a freezer at −18 °C. How many degrees colder is the freezer?', [('Difference = 4 − (−18)', 'Higher minus lower.'), ('= 4 + 18', 'Subtract a negative.'), ('= 22', 'Work out.')], '22 °C colder'),
]
WORKED[('3-7', 1)] = [
 ('A mama mboga buys a crate of tomatoes for Sh 1 800 and sells them in 72 heaps at Sh 30 each. Find her profit and the percentage profit.', [('Selling price = 72 × 30 = 2 160', 'Heaps times the price of one.'), ('Profit = 2 160 − 1 800 = 360', 'Selling price minus buying price.'), ('% profit = 360 ÷ 1 800 × 100', 'Based on the buying price.'), ('= 20', 'Work out.')], 'Profit Sh 360; 20%'),
]
WORKED[('3-7', 2)] = [
 ('A shop gives a 15% discount on a school bag marked Sh 3 200. How much does Kamau pay?', [('Discount = 15% of 3 200 = ' + F(15, 100) + ' × 3 200', 'Percentage of the marked price.'), ('= 480', 'Work out.'), ('Price paid = 3 200 − 480', 'Marked price minus discount.'), ('= 2 720', 'Subtract.')], 'Sh 2 720'),
]
WORKED[('3-7', 4)] = [
 ('A shop bill before tax is Sh 2 000. VAT at 16% is added. Find the total to pay.', [('VAT = 16% of 2 000 = ' + F(16, 100) + ' × 2 000', 'Percentage of the price.'), ('= 320', 'Work out.'), ('Total = 2 000 + 320', 'Price plus VAT.'), ('= 2 320', 'Add.')], 'Sh 2 320'),
]
WORKED[('4-1', 1)] = [
 ('At 4:00 the hour hand and the minute hand of a clock point in different directions. What angle is between them?', [('A full turn of the clock is 360° and there are 12 hours', 'Each hour mark is 360 ÷ 12 apart.'), ('360 ÷ 12 = 30° between neighbouring numbers', 'One hour is 30°.'), ('At 4:00 the hands are 4 hours apart: 4 × 30 = 120°', 'The minute hand points at 12 and the hour hand at 4.')], '120°'),
]
WORKED[('4-1', 3)] = [
 ('A roof truss is a triangle with two angles of 40° and 70°. Find the third angle.', [('Angles of a triangle add up to 180°', 'Any triangle.'), ('40 + 70 = 110', 'Add the two known angles.'), ('Third angle = 180 − 110 = 70°', 'Subtract.')], '70°'),
]
WORKED[('5-1', 3)] = [
 ('The bar graph shows eggs collected in a week: Monday 24, Tuesday 30, Wednesday 18, Thursday 36, Friday 28. On which day were most eggs collected and what is the total?', [('Tallest bar: Thursday, 36 eggs', 'Compare the heights.'), ('Total = 24 + 30 + 18 + 36 + 28', 'Add the bars.'), ('= 136', 'Work out.')], 'Thursday; 136 eggs'),
]
