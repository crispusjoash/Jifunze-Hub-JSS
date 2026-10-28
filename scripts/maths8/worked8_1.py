"""Worked examples for Grade 8 Mathematics, strand 1 (Numbers). Every topic has three (or more) fully worked examples:
WORKED[(module id, topic number)] = [(question, [(line, explanation) | line ...], answer)]"""
from mathboard import F

M = '−'
WORKED = {}

# ---------------------------------------------------------------- 1.1 Integers
WORKED[('1-1', 1)] = [
 ('Write an integer for each: (a) a loss of Ksh 250 (b) 15 m above sea level (c) 6 degrees below zero.', [('(a) loss is negative → ' + M + '250', 'A loss means money going down, so it is a negative integer.'), ('(b) above sea level is positive → +15', 'Above means up from zero, so the integer is positive.'), ('(c) below zero is negative → ' + M + '6', 'Below zero means colder than zero, so it is negative.')], M + '250, +15 and ' + M + '6'),
 ('Which of these are integers? 7, ' + M + '3, 0.5, 0, ' + M + '12, 2 and a half', [('Integers are whole numbers (no parts)', 'An integer has no fraction or decimal part.'), ('7 is whole → integer', 'Seven is a whole number.'), (M + '3, 0 and ' + M + '12 are whole → integers', 'Negative whole numbers and zero are integers.'), ('0.5 and 2 and a half have parts → not integers', 'A decimal or mixed number is not an integer.')], '7, ' + M + '3, 0 and ' + M + '12'),
 ('A lift starts at floor 0, goes up 5 floors, then down 8 floors. Write each move as an integer and say where it ends.', [('Up 5 floors → +5', 'Going up is positive.'), ('Down 8 floors → ' + M + '8', 'Going down is negative.'), ('Final floor = 0 + 5 + (' + M + '8)', 'Add the moves to the start.'), ('= 5 − 8 = ' + M + '3', 'Five minus eight is negative three.')], 'The lift ends at floor ' + M + '3 (the third basement)'),
]
WORKED[('1-1', 2)] = [
 ('Which is greater, ' + M + '2 or ' + M + '7? Use a number line.', [('Draw a number line from ' + M + '8 to 2', 'Zero in the middle, negatives to the left.'), ('Mark ' + M + '7 and ' + M + '2', 'Place both points.'), (M + '2 is further to the right than ' + M + '7', 'The point further right is greater.'), (M + '2 > ' + M + '7', 'Write it with the greater-than sign.')], M + '2 is greater'),
 ('Write in order, least first: 4, ' + M + '5, 0, ' + M + '2, 3', [('Negatives are less than zero: ' + M + '5 and ' + M + '2', 'Sort the negatives first.'), ('Among negatives, ' + M + '5 is further left than ' + M + '2', 'So ' + M + '5 is less than ' + M + '2.'), ('Then 0, then the positives 3 and 4', 'Zero, then positives in order.'), ('Order: ' + M + '5, ' + M + '2, 0, 3, 4', 'Read the number line from left to right.')], M + '5, ' + M + '2, 0, 3, 4'),
 ('Find the opposite of 9, ' + M + '4 and 0.', [('The opposite is the same distance from 0 on the other side', 'Change the sign.'), ('Opposite of 9 = ' + M + '9', 'Nine steps right becomes nine steps left.'), ('Opposite of ' + M + '4 = 4', 'Four steps left becomes four steps right.'), ('Opposite of 0 = 0', 'Zero has no sign to change.')], M + '9, 4 and 0'),
]
WORKED[('1-1', 3)] = [
 ('Work out 2 + 3 on the number line.', [('Start at 2', 'Mark 2 on the number line.'), ('Adding a positive moves right: move 3 steps right', 'Hop 3 units to the right.'), ('Land on 5', 'The hop ends at 5.')], '2 + 3 = 5'),
 ('Work out 3 + (' + M + '5).', [('Start at 3', 'Mark 3.'), ('Adding a negative moves left: move 5 steps left', 'Hop 5 units to the left.'), ('3 → 2 → 1 → 0 → ' + M + '1 → ' + M + '2', 'Count each hop.')], '3 + (' + M + '5) = ' + M + '2'),
 ('Work out ' + M + '4 + (' + M + '2) and ' + M + '3 + 7.', [('' + M + '4 + (' + M + '2): start at ' + M + '4, move 2 left', 'Adding a negative goes left.'), ('Land on ' + M + '6', 'Count two steps left from ' + M + '4.'), (M + '3 + 7: start at ' + M + '3, move 7 right', 'Adding a positive goes right.'), ('Land on 4', 'Seven steps right from ' + M + '3.')], M + '4 + (' + M + '2) = ' + M + '6 and ' + M + '3 + 7 = 4'),
]
WORKED[('1-1', 4)] = [
 ('Work out 2 − 5 on the number line.', [('Start at 2', 'Mark 2.'), ('Subtracting a positive moves left: 5 steps left', 'Hop 5 units to the left.'), ('Land on ' + M + '3', '2 → 1 → 0 → ' + M + '1 → ' + M + '2 → ' + M + '3.')], '2 − 5 = ' + M + '3'),
 ('Work out 3 − (' + M + '4).', [('Subtracting a negative is the same as adding its opposite', 'Minus a negative becomes plus.'), ('3 − (' + M + '4) = 3 + 4', 'Change the sign of the 4 and add.'), ('= 7', 'Three plus four is seven.')], '3 − (' + M + '4) = 7'),
 ('Work out ' + M + '2 − (' + M + '5) and ' + M + '1 − 3.', [(M + '2 − (' + M + '5) = ' + M + '2 + 5', 'Minus a negative becomes plus.'), ('= 3', 'Start at ' + M + '2, move 5 right to 3.'), (M + '1 − 3: start at ' + M + '1, move 3 left', 'Subtracting a positive goes left.'), ('= ' + M + '4', 'Three steps left of ' + M + '1 is ' + M + '4.')], M + '2 − (' + M + '5) = 3 and ' + M + '1 − 3 = ' + M + '4'),
]
WORKED[('1-1', 5)] = [
 ('Work out 5 − 8 + 4.', [('Work from left to right: first 5 − 8', 'Combined operations go left to right.'), ('5 − 8 = ' + M + '3', 'Eight is more than five, so the answer is negative.'), ('Then ' + M + '3 + 4', 'Use the answer so far.'), ('= 1', 'Start at ' + M + '3, move 4 right to 1.')], '5 − 8 + 4 = 1'),
 ('Work out ' + M + '3 − (' + M + '6) + 2.', [('Change minus a negative to plus: ' + M + '3 + 6 + 2', 'Remove the double sign first.'), ('' + M + '3 + 6 = 3', 'Start at ' + M + '3, move 6 right.'), ('3 + 2 = 5', 'Then add 2.')], M + '3 − (' + M + '6) + 2 = 5'),
 ('The temperature was 4 degrees. It fell by 7 degrees then rose by 2 degrees. Find the final temperature.', [('Write the number sentence: 4 − 7 + 2', 'Fell by 7 is minus 7; rose by 2 is plus 2.'), ('4 − 7 = ' + M + '3', 'Four minus seven is negative three.'), (M + '3 + 2 = ' + M + '1', 'Add 2 to ' + M + '3.')], 'The final temperature is ' + M + '1 degree'),
]

# ---------------------------------------------------------------- 1.2 Fractions
WORKED[('1-2', 1)] = [
 ('Find the reciprocal of ' + F(3, 4) + '.', [('The reciprocal is the fraction turned upside down', 'Swap the numerator and the denominator.'), ('Top 3 and bottom 4 swap places', 'Three over four becomes four over three.'), ('Check: ' + F(3, 4) + ' × ' + F(4, 3) + ' = ' + F(12, 12) + ' = 1', 'A number times its reciprocal equals 1.')], F(4, 3)),
 ('Find the reciprocal of 5.', [('Write 5 as a fraction: ' + F(5, 1), 'A whole number is over 1.'), ('Turn it upside down: ' + F(1, 5), 'Swap top and bottom.'), ('Check: 5 × ' + F(1, 5) + ' = 1', 'The product is 1.')], F(1, 5)),
 ('Find the reciprocal of 2 ' + F(1, 3) + '.', [('Change to an improper fraction: 2 ' + F(1, 3) + ' = ' + F(7, 3), '2 × 3 + 1 = 7 over 3.'), ('Turn it upside down: ' + F(3, 7), 'Swap top and bottom.'), ('Check: ' + F(7, 3) + ' × ' + F(3, 7) + ' = 1', 'The product is 1.')], F(3, 7)),
]
WORKED[('1-2', 2)] = [
 ('Work out 6 ÷ ' + F(1, 3) + '.', [('Divide by a fraction = multiply by its reciprocal', 'Turn the second fraction over.'), ('6 ÷ ' + F(1, 3) + ' = 6 × 3', 'The reciprocal of one third is 3.'), ('= 18', 'Six times three is eighteen.')], '18'),
 ('Work out ' + F(2, 3) + ' ÷ ' + F(4, 5) + '.', [('Keep, change, flip: ' + F(2, 3) + ' × ' + F(5, 4), 'Change ÷ to × and flip the second fraction.'), ('= ' + F(10, 12), 'Multiply tops: 2 × 5 = 10; bottoms: 3 × 4 = 12.'), ('Divide top and bottom by 2: ' + F(5, 6), 'Simplify.')], F(5, 6)),
 ('Work out 1 ' + F(1, 2) + ' ÷ ' + F(3, 4) + '.', [('Change to improper fractions: ' + F(3, 2) + ' ÷ ' + F(3, 4), '1 and a half is three halves.'), ('Flip the second: ' + F(3, 2) + ' × ' + F(4, 3), 'Divide becomes multiply by the reciprocal.'), ('= ' + F(12, 6), 'Tops 3 × 4 = 12; bottoms 2 × 3 = 6.'), ('= 2', 'Twelve sixths is 2.')], '2'),
]
WORKED[('1-2', 3)] = [
 ('Work out ' + F(1, 2) + ' + ' + F(1, 3) + ' × ' + F(3, 4) + '.', [('BODMAS: multiply before adding', 'Multiplication comes before addition.'), (F(1, 3) + ' × ' + F(3, 4) + ' = ' + F(3, 12) + ' = ' + F(1, 4), 'Multiply tops and bottoms, then simplify.'), ('Now ' + F(1, 2) + ' + ' + F(1, 4), 'Add the answer to the first fraction.'), (F(2, 4) + ' + ' + F(1, 4) + ' = ' + F(3, 4), 'Use a common denominator of 4.')], F(3, 4)),
 ('Work out ' + F(3, 4) + ' − ' + F(1, 2) + ' ÷ 2.', [('Divide first: ' + F(1, 2) + ' ÷ 2 = ' + F(1, 2) + ' × ' + F(1, 2), 'Dividing by 2 is multiplying by one half.'), ('= ' + F(1, 4), 'One half of one half.'), ('Now ' + F(3, 4) + ' − ' + F(1, 4), 'Subtract.'), ('= ' + F(2, 4) + ' = ' + F(1, 2), 'Simplify.')], F(1, 2)),
 ('Work out (' + F(1, 2) + ' + ' + F(1, 3) + ') × 6.', [('Brackets first: ' + F(1, 2) + ' + ' + F(1, 3), 'Work inside the brackets.'), (F(3, 6) + ' + ' + F(2, 6) + ' = ' + F(5, 6), 'Common denominator 6.'), ('Now ' + F(5, 6) + ' × 6', 'Multiply by 6.'), ('= 5', 'Six sixths cancel: 5 × 6 ÷ 6 = 5.')], '5'),
]
WORKED[('1-2', 4)] = [
 ('A farmer harvests 2 ' + F(1, 2) + ' bags of maize and sells ' + F(2, 5) + ' of it. How many bags are sold and how many are left?', [('Total = 2 ' + F(1, 2) + ' = ' + F(5, 2) + ' bags', 'Change to an improper fraction.'), ('Sold = ' + F(2, 5) + ' × ' + F(5, 2) + ' = ' + F(10, 10) + ' = 1 bag', 'Of means multiply.'), ('Left = ' + F(5, 2) + ' − 1 = ' + F(3, 2), 'Subtract the sold bags.'), ('= 1 ' + F(1, 2) + ' bags', 'Change back to a mixed number.')], '1 bag sold; 1 ' + F(1, 2) + ' bags left'),
 ('How many ' + F(1, 4) + '-litre cups can be filled from 3 litres of milk?', [('Number of cups = 3 ÷ ' + F(1, 4), 'How many quarters are in 3?'), ('= 3 × 4', 'Divide by a fraction: multiply by its reciprocal.'), ('= 12', 'Three times four.')], '12 cups'),
 ('A tank is ' + F(3, 4) + ' full. ' + F(1, 3) + ' of the water is used. What fraction of the tank is left?', [('Used = ' + F(1, 3) + ' × ' + F(3, 4) + ' = ' + F(3, 12) + ' = ' + F(1, 4), 'One third of what is in the tank.'), ('Left = ' + F(3, 4) + ' − ' + F(1, 4), 'Subtract the amount used.'), ('= ' + F(2, 4) + ' = ' + F(1, 2), 'Simplify.')], F(1, 2) + ' of the tank'),
]

# ---------------------------------------------------------------- 1.3 Decimals
WORKED[('1-3', 1)] = [
 ('Change ' + F(3, 8) + ' to a decimal.', [('Divide the top by the bottom: 3 ÷ 8', 'A fraction bar means divide.'), ('8 into 30 goes 3 times (24), remainder 6 → 0.3', 'Long division, first digit.'), ('8 into 60 goes 7 times (56), remainder 4 → 0.37', 'Second digit.'), ('8 into 40 goes 5 times (40), remainder 0 → 0.375', 'Third digit; the remainder is 0, so it ends.')], '0.375'),
 ('Change ' + F(7, 20) + ' to a decimal by making the denominator 100.', [('20 × 5 = 100, so multiply top and bottom by 5', 'Make an equivalent fraction.'), (F(7, 20) + ' = ' + F(35, 100), '7 × 5 = 35.'), ('= 0.35', 'Hundredths: 35 hundredths is 0.35.')], '0.35'),
 ('Change 3 ' + F(1, 5) + ' to a decimal.', [('Keep the whole number 3', 'Only the fraction part changes.'), (F(1, 5) + ' = 1 ÷ 5 = 0.2', 'Divide 1 by 5.'), ('3 + 0.2 = 3.2', 'Join the whole number and the decimal.')], '3.2'),
]
WORKED[('1-3', 2)] = [
 ('Show that ' + F(1, 3) + ' is a recurring decimal.', [('Divide 1 by 3', 'Long division.'), ('3 into 10 goes 3 (9), remainder 1 → 0.3', 'First digit.'), ('The remainder is 1 again, so the next digit is 3 again', 'The same remainder returns.'), ('0.333... never ends; 3 repeats', 'Write it with a dot over the 3.')], F(1, 3) + ' = 0.333... recurring'),
 ('Write ' + F(5, 6) + ' as a decimal and name the repeating digit.', [('5 ÷ 6: 6 into 50 goes 8 (48), remainder 2 → 0.8', 'First digit.'), ('6 into 20 goes 3 (18), remainder 2 → 0.83', 'Second digit.'), ('The remainder 2 repeats, so 3 repeats', 'Same remainder again.')], '0.8333... : the digit 3 repeats'),
 ('Is ' + F(4, 11) + ' terminating or recurring? Find the repeating group.', [('4 ÷ 11: 11 into 40 goes 3 (33), remainder 7 → 0.3', 'First digit.'), ('11 into 70 goes 6 (66), remainder 4 → 0.36', 'Second digit.'), ('Remainder 4 is back where we started', 'The pattern repeats.'), ('So 36 repeats: 0.3636...', 'Group of two digits.')], 'Recurring; the group 36 repeats'),
]
WORKED[('1-3', 3)] = [
 ('Convert 0.666... to a fraction.', [('Let x = 0.666...', 'Give the number a name.'), ('One digit repeats, so 10x = 6.666...', 'Multiply by 10.'), ('10x − x = 6.666... − 0.666...', 'Subtract to remove the repeating part.'), ('9x = 6, so x = ' + F(6, 9) + ' = ' + F(2, 3), 'Divide by 9 and simplify.')], F(2, 3)),
 ('Convert 0.4545... to a fraction.', [('Let x = 0.4545...', 'Name the number.'), ('Two digits repeat, so 100x = 45.4545...', 'Multiply by 100.'), ('100x − x = 45', 'Subtract.'), ('99x = 45, so x = ' + F(45, 99) + ' = ' + F(5, 11), 'Divide by 99 and simplify by 9.')], F(5, 11)),
 ('Convert 0.2777... to a fraction.', [('Let x = 0.2777...', 'Name the number.'), ('10x = 2.777... and 100x = 27.777...', 'Make two lines with the same repeating tail.'), ('100x − 10x = 27.777... − 2.777... = 25', 'Subtract.'), ('90x = 25, x = ' + F(25, 90) + ' = ' + F(5, 18), 'Divide by 90 and simplify by 5.')], F(5, 18)),
]
WORKED[('1-3', 4)] = [
 ('Round 3.4567 to 2 decimal places.', [('Count 2 places after the point: 3.45|67', 'Mark where to stop.'), ('The next digit is 6, which is 5 or more', 'Look at the next digit.'), ('Round up: 5 becomes 6 → 3.46', 'Add 1 to the last kept digit.')], '3.46'),
 ('Round 5.123 to 1 decimal place.', [('Keep one place: 5.1|23', 'Mark where to stop.'), ('The next digit is 2, less than 5', 'Look at the next digit.'), ('Leave the 1 as it is → 5.1', 'Drop the rest.')], '5.1'),
 ('Round 9.996 to 2 decimal places.', [('Keep two places: 9.99|6', 'Mark where to stop.'), ('The next digit is 6, so round up', 'Five or more rounds up.'), ('9.99 + 0.01 = 10.00', 'The 9s carry over.')], '10.00'),
]
WORKED[('1-3', 5)] = [
 ('Round 4532 to 2 significant figures.', [('Count from the first non-zero digit: 4, 5', 'Two significant figures are 4 and 5.'), ('The next digit is 3, less than 5', 'Do not round up.'), ('Fill the rest with zeros → 4500', 'Keep the place value.')], '4500'),
 ('Round 0.04836 to 2 significant figures.', [('The first non-zero digit is 4', 'Zeros at the start do not count.'), ('Two figures: 4 and 8 → 0.048|36', 'Mark where to stop.'), ('The next digit is 3, so leave it → 0.048', 'Do not round up.')], '0.048'),
 ('Round 7.896 to 3 significant figures.', [('Three figures: 7, 8, 9 → 7.89|6', 'Mark where to stop.'), ('The next digit is 6, so round up', 'Five or more rounds up.'), ('7.89 + 0.01 = 7.90', 'Keep the zero to show 3 significant figures.')], '7.90'),
]
WORKED[('1-3', 6)] = [
 ('Write 5000 in standard form.', [('Move the point so that A is between 1 and 10: 5.000', 'A must be at least 1 and less than 10.'), ('The point moved 3 places to the left', 'Count the places moved.'), ('5000 = 5 × 10^3', 'The power equals the number of places.')], '5 × 10^3'),
 ('Write 240 000 in standard form.', [('Place the point after the first digit: 2.40000', 'A = 2.4.'), ('The point moved 5 places left', 'Count the places.'), ('240 000 = 2.4 × 10^5', 'Power 5.')], '2.4 × 10^5'),
 ('Write 0.003 in standard form.', [('Move the point right until A is between 1 and 10: 3.', 'Move past the zeros.'), ('The point moved 3 places to the right', 'Count the places.'), ('0.003 = 3 × 10^{-3}', 'Moving right gives a negative power.')], '3 × 10^{-3}'),
]
WORKED[('1-3', 7)] = [
 ('Work out 2.5 + 3.2 × 2.', [('BODMAS: multiply first', 'Multiplication before addition.'), ('3.2 × 2 = 6.4', 'Multiply.'), ('2.5 + 6.4', 'Now add.'), ('= 8.9', 'Line up the decimal points.')], '8.9'),
 ('Work out (1.6 + 2.4) × 0.5.', [('Brackets first: 1.6 + 2.4 = 4.0', 'Add inside the brackets.'), ('4 × 0.5', 'Multiply.'), ('= 2', 'Half of 4.')], '2'),
 ('Four pens at Ksh 12.50 each and a book at Ksh 35.75 are paid for with Ksh 100. Find the change.', [('Pens: 4 × 12.50 = 50.00', 'Multiply.'), ('Total: 50.00 + 35.75 = 85.75', 'Add the book.'), ('Change: 100 − 85.75 = 14.25', 'Subtract from the money given.')], 'Ksh 14.25'),
]

# ---------------------------------------------------------------- 1.4 Squares and square roots
WORKED[('1-4', 1)] = [
 ('Find the square of 8 and of 12.', [('Square = number × itself', 'Multiply the number by itself.'), ('8² = 8 × 8 = 64', 'Eight times eight.'), ('12² = 12 × 12 = 144', 'Twelve times twelve.')], '64 and 144'),
 ('Find 3.4² using a table of squares.', [('Find 3.4 in the first column', 'Read down the n column.'), ('Read across to the n² column', 'Same row.'), ('3.4² = 11.56', 'Check: 3.4 × 3.4 = 11.56.')], '11.56'),
 ('Find 0.5².', [('0.5 × 0.5', 'Multiply the number by itself.'), ('5 × 5 = 25', 'Ignore the point first.'), ('Two decimal places altogether → 0.25', 'Put the point back.')], '0.25'),
]
WORKED[('1-4', 2)] = [
 ('Find √81.', [('Which number times itself is 81?', 'The root undoes the square.'), ('9 × 9 = 81', 'Test 9.'), ('√81 = 9', 'Write the root.')], '9'),
 ('Find √169.', [('13 × 13 = 169', 'Test 13: 13 × 13 = 130 + 39 = 169.'), ('√169 = 13', 'Write the root.')], '13'),
 ('Use tables to find √5 to 2 decimal places. The table gives 2.236.', [('Read √5 from the table: 2.236', 'Find 5 in the n column.'), ('Third decimal is 6, so round up', 'Rounding to 2 d.p.'), ('2.24', 'Two decimal places.')], '2.24'),
]
WORKED[('1-4', 3)] = [
 ('Use a calculator to find 23².', [('Press 2 3', 'Enter the number.'), ('Press the x² key', 'The square key.'), ('The screen shows 529', 'Check: 23 × 23 = 529.')], '529'),
 ('Use a calculator to find √1296.', [('Press the √ key then 1 2 9 6', 'Enter the number.'), ('Press = and read 36', 'The answer.'), ('Check: 36 × 36 = 1296', 'Verify by squaring.')], '36'),
 ('Find √7 to 2 decimal places.', [('Press √ then 7 → 2.6457513...', 'The calculator shows many digits.'), ('The third decimal is 5, so round up', 'Rounding to 2 d.p.'), ('2.65', 'Check: 2.65² = 7.02, close to 7.')], '2.65'),
]
WORKED[('1-4', 4)] = [
 ('A square has side 7 m. Find its area.', [('Area of a square = side²', 'Side times side.'), ('7 × 7 = 49', 'Multiply.')], '49 m²'),
 ('The area of a square plot is 81 m². Find its side.', [('Side = √area', 'The root undoes the square.'), ('√81 = 9', '9 × 9 = 81.')], '9 m'),
 ('A square field has area 400 m². Find the length of fence needed to go round it.', [('Side = √400 = 20 m', '20 × 20 = 400.'), ('Perimeter = 4 × side', 'The fence goes round all four sides.'), ('4 × 20 = 80', 'Multiply.')], '80 m of fence'),
]

# ---------------------------------------------------------------- 1.5 Rates, ratios, proportion, percentages
WORKED[('1-5', 1)] = [
 ('A car travels 150 km in 3 hours. Find its speed in km per hour.', [('Rate = distance ÷ time', 'Per hour means for one hour.'), ('150 ÷ 3 = 50', 'Divide.')], '50 km/h'),
 ('A worker earns Ksh 3 600 in 6 days. Find the rate per day.', [('Rate = money ÷ days', 'Find the pay for one day.'), ('3600 ÷ 6 = 600', 'Divide.')], 'Ksh 600 per day'),
 ('2 kg of rice cost Ksh 360 and 3 kg of beans cost Ksh 480. Which is cheaper per kg?', [('Rice: 360 ÷ 2 = 180', 'Price of 1 kg of rice.'), ('Beans: 480 ÷ 3 = 160', 'Price of 1 kg of beans.'), ('160 < 180', 'Compare the rates.')], 'Beans are cheaper (Ksh 160 per kg)'),
]
WORKED[('1-5', 2)] = [
 ('Simplify the ratio 12 : 18.', [('Find a number that divides both: 6', 'The highest common factor.'), ('12 ÷ 6 = 2 and 18 ÷ 6 = 3', 'Divide both parts.')], '2 : 3'),
 ('Write 50 cm : 2 m as a ratio in simplest form.', [('Change to the same units: 2 m = 200 cm', 'The parts must have the same units.'), ('50 : 200', 'Write the ratio.'), ('Divide by 50 → 1 : 4', 'Simplify.')], '1 : 4'),
 ('Find the missing number: 3 : 4 = 9 : ?', [('3 × 3 = 9, so multiply 4 by 3 as well', 'Find the multiplier.'), ('4 × 3 = 12', 'Apply it to the second part.')], '12'),
]
WORKED[('1-5', 3)] = [
 ('Share Ksh 600 in the ratio 2 : 3.', [('Total parts = 2 + 3 = 5', 'Add the parts.'), ('One part = 600 ÷ 5 = 120', 'Divide the amount.'), ('Shares: 2 × 120 = 240 and 3 × 120 = 360', 'Multiply each part.'), ('Check: 240 + 360 = 600', 'The shares add to the whole.')], 'Ksh 240 and Ksh 360'),
 ('Share 45 kg of maize in the ratio 4 : 5.', [('Total parts = 4 + 5 = 9', 'Add the parts.'), ('One part = 45 ÷ 9 = 5 kg', 'Divide.'), ('Shares: 4 × 5 = 20 kg and 5 × 5 = 25 kg', 'Multiply.'), ('Check: 20 + 25 = 45', 'Add.')], '20 kg and 25 kg'),
 ('Share Ksh 1 200 in the ratio 1 : 2 : 3.', [('Total parts = 1 + 2 + 3 = 6', 'Add the parts.'), ('One part = 1200 ÷ 6 = 200', 'Divide.'), ('Shares: 200, 400 and 600', '1, 2 and 3 parts.'), ('Check: 200 + 400 + 600 = 1200', 'Add.')], 'Ksh 200, Ksh 400 and Ksh 600'),
]
WORKED[('1-5', 4)] = [
 ('5 pens cost Ksh 100. Find the cost of 8 pens. (direct proportion)', [('One pen = 100 ÷ 5 = Ksh 20', 'Divide to find one.'), ('8 pens = 8 × 20', 'Multiply to find eight.'), ('= 160', 'Multiply.')], 'Ksh 160'),
 ('4 workers build a wall in 6 days. How long will 8 workers take? (inverse proportion)', [('Total work = 4 × 6 = 24 worker-days', 'Multiply workers by days.'), ('Days for 8 workers = 24 ÷ 8', 'Divide the work by the new workers.'), ('= 3', 'Divide.')], '3 days'),
 ('A car uses 12 litres for 120 km. How many litres for 200 km?', [('Litres per km = 12 ÷ 120 = 0.1', 'Find one km.'), ('200 × 0.1', 'Multiply.'), ('= 20', 'Multiply.')], '20 litres'),
]
WORKED[('1-5', 5)] = [
 ('Find 20% of Ksh 500 and increase Ksh 500 by 20%.', [('20% = ' + F(20, 100), 'Write the percentage as a fraction.'), (F(20, 100) + ' × 500 = 100', 'Multiply.'), ('Increase: 500 + 100 = 600', 'Add to the original.')], '20% of 500 = 100; new amount Ksh 600'),
 ('A price falls from Ksh 500 to Ksh 450. Find the percentage decrease.', [('Decrease = 500 − 450 = 50', 'Find the change.'), ('% decrease = ' + F(50, 500) + ' × 100', 'Divide by the original amount.'), ('= 10%', 'Calculate.')], '10%'),
 ('A shirt marked Ksh 800 is reduced by 25%. Find the new price.', [('25% of 800 = ' + F(25, 100) + ' × 800 = 200', 'Find the reduction.'), ('New price = 800 − 200', 'Subtract.'), ('= 600', 'Subtract.')], 'Ksh 600'),
]
