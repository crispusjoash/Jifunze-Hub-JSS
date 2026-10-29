"""Grade 7 Mathematics 1.4 Decimals (KICD design: 6 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '1-4', 'Decimals'
KIQ = ['Where do we use decimals in real life?']
OUT = [('a', 'Identify the place value and total value of digits in decimals'), ('b', 'Multiply decimals by whole numbers and by decimals'), ('c', 'Divide decimals by whole numbers and by decimals'), ('d', 'Use decimals in real life situations')]
GLOSS = [('Decimal', 'A number with a decimal point, such as 3.25.'), ('Decimal place', 'A position to the right of the decimal point: tenths, hundredths, thousandths.'), ('Tenths', 'The first place after the decimal point.'), ('Hundredths', 'The second place after the decimal point.'), ('Decimal point', 'The dot that separates whole numbers from the parts.')]
T = [
 dict(name='Place Value in Decimals',
  beats=[('After the decimal point the places are tenths, hundredths and thousandths. In 6.384 the digit 3 is in the tenths place, 8 is in the hundredths place and 4 is in the thousandths place. So the place value of 8 is one hundredth, which is 0.01.', 'Decimal places', ['6 . 3 8 4', '3: tenths = 0.1', '8: hundredths = 0.01', '4: thousandths = 0.001']),
         ('The total value is the digit times its place value. In 6.384 the total value of 3 is 3 × 0.1 = 0.3, of 8 is 8 × 0.01 = 0.08 and of 4 is 4 × 0.001 = 0.004. Adding all the total values gives 6 + 0.3 + 0.08 + 0.004 = 6.384.', 'Total value', ['3 × 0.1 = 0.3', '8 × 0.01 = 0.08', '4 × 0.001 = 0.004', '6 + 0.3 + 0.08 + 0.004'])],
  prac=[('What is the place value of 5 in 2.158?', '0.01', '5 is in the hundredths place.', ['0.01']), ('Find the total value of 7 in 4.073.', '0.07', '7 × 0.01.', ['0.07']), ('Find the total value of 9 in 12.009.', '0.009', '9 × 0.001.', ['0.009']), ('Find the total value of 6 in 36.42.', '6', '6 is in the ones place.', ['6'])],
  rev=('ul', 'How do we find place value and total value in decimals?', ['After the point: <b>tenths, hundredths, thousandths</b>.', '<b>Total value</b> = digit × place value.', 'Example: in 6.384 the 8 has place value 0.01 and total value 0.08.'], False),
  ex=('Write the total value of the digit 4 in 7.246. (1 mark)', '0.04.'),
  quiz=[('m', 'The digit 3 in 5.732 is in the:', 'hundredths place', ['tenths place', 'thousandths place', 'ones place']), ('m', 'The total value of 5 in 0.45 is:', '0.05', ['0.5', '5', '0.005']), ('t', 'The first place after the decimal point is tenths.', True)]),
 dict(name='Multiplying Decimals',
  beats=[('To multiply a decimal by a whole number, multiply as if there were no decimal point, then put the point back so the answer has the same number of decimal places. 2.4 × 3: 24 × 3 = 72, one decimal place, so 7.2. Also 0.35 × 4 = 1.40 = 1.4.', 'By a whole number', ['2.4 × 3', '24 × 3 = 72', 'one decimal place', '= 7.2']),
         ('To multiply two decimals, ignore the points, multiply, then count the decimal places in both numbers together. 1.5 × 0.4: 15 × 4 = 60. There are 1 + 1 = 2 decimal places, so the answer is 0.60 = 0.6. Estimate to check: 1.5 × 0.4 is about 2 × 0.4 = 0.8.', 'By a decimal', ['1.5 × 0.4', '15 × 4 = 60', '2 decimal places', '= 0.60 = 0.6'])],
  prac=[('Work out 3.2 × 5.', '16', '32 × 5 = 160; one place.', ['16']), ('Work out 0.6 × 0.7.', '0.42', '6 × 7 = 42; two places.', ['0.42']), ('Work out 2.5 × 1.2.', '3', '25 × 12 = 300; two places.', ['3']), ('Work out 4.5 × 0.02.', '0.09', '45 × 2 = 90; three places.', ['0.09'])],
  rev=('ul', 'How do we multiply decimals?', ['<b>Ignore the points</b> and multiply the numbers.', '<b>Count the decimal places</b> in both numbers.', 'Put the point so the answer has the <b>same total number of places</b>.'], False),
  ex=('Work out 3.6 × 0.25. (2 marks)', '0.9.'),
  worked=[('Work out 2.3 × 4.', [('23 × 4 = 92', 'Ignore the point.'), ('2.3 has one decimal place', 'Count places.'), ('= 9.2', 'Put the point back.')], '9.2'),
          ('Work out 0.8 × 0.15.', [('8 × 15 = 120', 'Ignore the points.'), ('1 + 2 = 3 decimal places', 'Count places in both.'), ('= 0.120 = 0.12', 'Put the point back.')], '0.12'),
          ('One metre of cloth costs Sh 125.50. Find the cost of 4 metres.', [('125.50 × 4', 'Cost of one × number.'), ('12550 × 4 = 50200', 'Ignore the point.'), ('= 502.00', 'Two decimal places.')], 'Sh 502')],
  quiz=[('m', '0.5 × 0.2 =', '0.1', ['1', '0.01', '10']), ('m', '1.2 × 3 =', '3.6', ['36', '0.36', '4.2']), ('t', '0.3 × 0.3 = 0.9', False)]),
 dict(name='Dividing Decimals',
  beats=[('To divide a decimal by a whole number, divide as usual and put the point in the answer straight above the point in the number. 7.5 ÷ 5: 75 ÷ 5 = 15, so the answer is 1.5. Check by multiplying: 1.5 × 5 = 7.5.', 'By a whole number', ['7.5 ÷ 5', '75 ÷ 5 = 15', 'point above the point', '= 1.5']),
         ('To divide by a decimal, multiply both numbers by 10, 100 and so on until the divisor is a whole number. 2.4 ÷ 0.06: multiply both by 100 to get 240 ÷ 6 = 40. And 0.9 ÷ 0.3 = 9 ÷ 3 = 3.', 'By a decimal', ['2.4 ÷ 0.06', '× 100 both: 240 ÷ 6', '= 40', '0.9 ÷ 0.3 = 3'])],
  prac=[('Work out 8.4 ÷ 4.', '2.1', '84 ÷ 4 = 21.', ['2.1']), ('Work out 0.72 ÷ 9.', '0.08', '72 ÷ 9 = 8.', ['0.08']), ('Work out 4.5 ÷ 0.5.', '9', '45 ÷ 5.', ['9']), ('Work out 1.35 ÷ 0.15.', '9', '135 ÷ 15.', ['9'])],
  rev=('ul', 'How do we divide decimals?', ['By a whole number: divide and keep the <b>point in line</b>.', 'By a decimal: multiply <b>both numbers</b> by 10, 100... to make the divisor a whole number.', '<b>Check</b> by multiplying the answer by the divisor.'], False),
  ex=('Work out 3.6 ÷ 0.12. (2 marks)', '360 ÷ 12 = 30.'),
  quiz=[('m', '6.3 ÷ 3 =', '2.1', ['21', '0.21', '3.3']), ('m', '2 ÷ 0.5 =', '4', ['1', '0.25', '2.5']), ('t', 'To divide by 0.1 we multiply both numbers by 10.', True)]),
 dict(name='Decimals in Real Life',
  beats=[('Decimals are used with money, measuring and weighing. A shopkeeper sells 2.5 kg of rice at Sh 130 per kg. The cost is 2.5 × 130 = Sh 325. Fuel is sold in litres with decimals, for example 12.4 litres.', 'Money and measures', ['2.5 kg at Sh 130 per kg', '2.5 × 130 = 325', 'cost = Sh 325', 'fuel: 12.4 litres']),
         ('Sharing also uses decimals. A rope 7.2 m long is cut into 6 equal pieces. Each piece is 7.2 ÷ 6 = 1.2 m. If 4 pieces each 1.2 m are used, the length used is 4 × 1.2 = 4.8 m, leaving 2.4 m.', 'Sharing and cutting', ['7.2 ÷ 6 = 1.2 m', '4 × 1.2 = 4.8 m', '7.2 − 4.8 = 2.4 m left', 'check each step'])],
  prac=[('Milk costs Sh 62.50 per litre. Find the cost of 4 litres (shillings).', '250', '62.5 × 4.', ['250']), ('A 9.6 m ribbon is cut into 8 equal pieces. Find the length of one piece in metres.', '1.2', '9.6 ÷ 8.', ['1.2']), ('A bag of flour has mass 2.25 kg. Find the mass of 6 bags in kg.', '13.5', '2.25 × 6.', ['13.5']), ('Sh 45.50 is shared equally among 5 children. How much does each get (shillings)?', '9.1', '45.5 ÷ 5.', ['9.1'])],
  rev=('ul', 'Where do we use decimals in real life?', ['<b>Money</b>: prices such as Sh 62.50.', '<b>Measuring and weighing</b>: 2.5 kg, 7.2 m, 12.4 litres.', '<b>Sharing and cutting</b> things into equal parts.'], True),
  ex=('A car uses 8.5 litres of fuel for every 100 km. How much fuel does it use for 300 km? (2 marks)', '8.5 × 3 = 25.5 litres.'),
  quiz=[('m', '5 books cost Sh 12.50 each. The total is:', 'Sh 62.50', ['Sh 17.50', 'Sh 6.25', 'Sh 625']), ('m', '10.5 ÷ 3 =', '3.5', ['35', '7.5', '0.35']), ('t', 'Decimals are used in prices.', True)])
]
GAME = [('A number with a decimal point', 'decimal'), ('The first place after the decimal point', 'tenths'), ('The second place after the decimal point', 'hundredths'), ('The dot in 3.25', 'decimal point')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
