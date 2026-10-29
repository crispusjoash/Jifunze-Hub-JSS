"""Grade 8 Mathematics 1.3 Decimals (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m8

ID, TITLE = '1-3', 'Decimals'
KIQ = ['How do we work out operations on decimals?', 'How do we use decimals in real life situations?']
OUT = [('a', 'Convert fractions to decimals'), ('b', 'Identify recurring decimals'), ('c', 'Convert recurring decimals into fractions'), ('d', 'Round off decimals to a required number of decimal places'), ('e', 'Express numbers to a required number of significant figures'), ('f', 'Express numbers in standard form'), ('g', 'Carry out combined operations on decimals')]
GLOSS = [('Decimal', 'A number with a decimal point, showing parts smaller than one.'), ('Terminating decimal', 'A decimal that ends, such as 0.25.'), ('Recurring decimal', 'A decimal in which a digit or group of digits repeats forever, such as 0.333...'), ('Decimal place', 'The position of a digit to the right of the decimal point.'), ('Significant figures', 'The digits that carry meaning in a number, counted from the first non-zero digit.'),
         ('Standard form', 'A number written as A × 10 to a power, where A is from 1 up to but not including 10.'), ('Rounding off', 'Replacing a number by a close number that is easier to use.')]
T = [
 dict(name='Converting Fractions to Decimals',
  beats=[('To change a fraction to a decimal, divide the numerator by the denominator. For ' + F(1, 4) + ', divide 1 by 4 to get 0.25. For ' + F(3, 5) + ', divide 3 by 5 to get 0.6. The fraction bar means divide.', 'Divide top by bottom', [F(1, 4) + ' = 1 ÷ 4 = 0.25', F(3, 5) + ' = 3 ÷ 5 = 0.6', F(7, 8) + ' = 7 ÷ 8 = 0.875']),
         ('Another way is to make the denominator 10, 100 or 1000. ' + F(3, 4) + ' becomes ' + F(75, 100) + ', which is 0.75. For mixed numbers, keep the whole number: 2 and ' + F(1, 2) + ' is 2.5. Some fractions give decimals that end; they are terminating decimals.', 'Equivalent fractions', [F(3, 4) + ' = ' + F(75, 100) + ' = 0.75', F(1, 2) + ' = ' + F(5, 10) + ' = 0.5', '2' + F(1, 2) + ' = 2.5'])],
  prac=[('Change 1/4 to a decimal.', '0.25', '1 ÷ 4.', ['0.25']), ('Change 3/8 to a decimal.', '0.375', '3 ÷ 8.', ['0.375']), ('Change 7/20 to a decimal.', '0.35', 'Make the denominator 100.', ['35/100 = 0.35']), ('Change 3 1/5 to a decimal.', '3.2', '1/5 = 0.2.', ['3.2'])],
  rev=('ul', 'How do we convert fractions to decimals?', ['<b>Divide the numerator by the denominator</b>: 3/8 = 3 ÷ 8 = 0.375.', 'Or make the denominator <b>10, 100 or 1000</b>: 3/4 = 75/100 = 0.75.', 'For a <b>mixed number</b>, keep the whole number part.'], False),
  ex=('Convert 5/8 to a decimal. (2 marks)', '5 ÷ 8 = 0.625.'),
  quiz=[('m', '1/2 as a decimal is:', '0.5', ['0.2', '2.0', '0.12']), ('m', '3/4 as a decimal is:', '0.75', ['0.34', '0.43', '7.5']), ('t', 'To change 1/5 to a decimal we divide 1 by 5.', True)]),
 dict(name='Recurring Decimals',
  beats=[('Some fractions give decimals that never end. One third is 0.3333... The digit 3 repeats forever. This is a recurring decimal. We write it with a dot over the repeating digit: 0.3 with a dot. One sixth is 0.1666..., where only 6 repeats.', 'Digits that repeat', [F(1, 3) + ' = 0.333...', F(1, 6) + ' = 0.1666...', F(2, 3) + ' = 0.666...', 'a dot marks the repeating digit']),
         ('Sometimes a group of digits repeats. One seventh is 0.142857142857..., where 142857 repeats, and one eleventh is 0.0909..., where 09 repeats. A decimal that ends, like 0.25, is a terminating decimal. Classify: ' + F(1, 8) + ' terminates, ' + F(1, 9) + ' recurs.', 'Groups that repeat', [F(1, 11) + ' = 0.0909...', 'repeating group: 09', F(1, 8) + ' = 0.125 ends', F(1, 9) + ' = 0.111... recurs'])],
  prac=[('Does 1/3 give a recurring decimal? Type yes or no.', 'yes', '1 ÷ 3 = 0.333...', ['yes']), ('Does 1/4 give a recurring decimal? Type yes or no.', 'no', '1 ÷ 4 = 0.25.', ['no']), ('What digit repeats in 2/3 = 0.666...?', '6', 'Look at the decimal.', ['6']), ('Which digits repeat in 4/11 = 0.363636...? (two digits)', '36', 'The group that repeats.', ['36'])],
  rev=('tb', 'How do we identify recurring decimals?', ['Fraction', 'Decimal', 'Type'], [['1/4', '0.25', 'Terminating'], ['1/3', '0.333...', 'Recurring (3)'], ['1/6', '0.1666...', 'Recurring (6)'], ['4/11', '0.3636...', 'Recurring (36)']], False),
  ex=('State whether 5/6 is a terminating or recurring decimal. (2 marks)', '5 ÷ 6 = 0.8333..., so it is recurring.'),
  quiz=[('m', '0.777... is:', 'a recurring decimal', ['a terminating decimal', 'a whole number', 'a negative']), ('m', '1/5 is a:', 'terminating decimal', ['recurring decimal', 'negative', 'fraction only']), ('t', 'A recurring decimal never ends.', True)]),
 dict(name='Converting Recurring Decimals into Fractions',
  beats=[('To change a recurring decimal to a fraction, let it equal x. For 0.333..., x equals 0.333... Multiply both sides by 10 to get 10x equals 3.333... Subtract: 9x equals 3, so x equals ' + F(3, 9) + ', which is ' + F(1, 3) + '.', 'One digit repeats', ['x = 0.333...', '10x = 3.333...', '10x − x = 3', '9x = 3, x = ' + F(1, 3)]),
         ('If two digits repeat, multiply by 100. For 0.4545..., let x equal 0.4545... Then 100x equals 45.4545... Subtract: 99x equals 45, so x equals ' + F(45, 99) + ' = ' + F(5, 11) + '. Multiply by 10 for one repeating digit, 100 for two.', 'Two digits repeat', ['x = 0.4545...', '100x = 45.4545...', '99x = 45', 'x = ' + F(45, 99) + ' = ' + F(5, 11)])],
  prac=[('Convert 0.666... to a fraction in simplest form.', '2/3', '9x = 6.', ['9x = 6; x = 6/9 = 2/3']), ('Convert 0.777... to a fraction.', '7/9', '9x = 7.', ['7/9']), ('Convert 0.1818... to a fraction in simplest form.', '2/11', '99x = 18.', ['18/99 = 2/11']), ('Convert 0.3636... to a fraction in simplest form.', '4/11', '99x = 36.', ['36/99 = 4/11'])],
  rev=('ol', 'How do we convert a recurring decimal to a fraction?', ['Let <b>x</b> equal the decimal.', 'Multiply by <b>10</b> if one digit repeats, <b>100</b> if two digits repeat.', '<b>Subtract</b> the first line from the second.', 'Solve for x and <b>simplify</b>.'], False),
  ex=('Convert 0.2727... to a fraction in simplest form. (3 marks)', '99x = 27, x = 27/99 = 3/11.'),
  quiz=[('m', '0.111... as a fraction is:', '1/9', ['1/11', '1/10', '11/100']), ('m', 'For 0.4545..., we multiply by:', '100', ['10', '1000', '9']), ('t', '0.999... shows 9x = 9 when one digit repeats.', True)]),
 dict(name='Rounding Off to Decimal Places',
  beats=[('To round to a number of decimal places, look at the next digit. If it is 5 or more, round up. If it is less than 5, leave the last kept digit as it is. 3.4567 to 2 decimal places: the next digit is 6, so round up to 3.46.', 'Decimal places', ['3.4567 to 2 d.p.', 'next digit 6, round up', '= 3.46', '2.314 to 1 d.p. = 2.3']),
         ('Examples. 0.0482 to 2 decimal places is 0.05 because the next digit is 8. 7.995 to 1 decimal place is 8.0, because rounding up the 9 carries over. Always say how many decimal places you used.', 'More examples', ['0.0482 to 2 d.p. = 0.05', '7.995 to 1 d.p. = 8.0', '12.304 to 2 d.p. = 12.30', 'check the next digit'])],
  prac=[('Round 3.4567 to 2 decimal places.', '3.46', 'Next digit is 6.', ['3.46']), ('Round 5.123 to 1 decimal place.', '5.1', 'Next digit is 2.', ['5.1']), ('Round 0.0482 to 2 decimal places.', '0.05', 'Next digit is 8.', ['0.05']), ('Round 9.996 to 2 decimal places.', '10.00', 'Carry over.', ['10.00'])],
  rev=('ol', 'How do we round off a decimal to a required number of decimal places?', ['Count to the <b>required decimal place</b>.', 'Look at the <b>next digit</b>.', 'If it is <b>5 or more</b>, round up; if it is <b>less than 5</b>, keep the digit.', 'Drop the digits after it.'], False),
  ex=('Round 14.2856 to 3 decimal places. (1 mark)', '14.286.'),
  quiz=[('m', '2.678 to 1 d.p. is:', '2.7', ['2.6', '2.68', '3']), ('m', '4.231 to 2 d.p. is:', '4.23', ['4.24', '4.2', '4.3']), ('t', 'We round up when the next digit is 5 or more.', True)]),
 dict(name='Significant Figures',
  beats=[('Significant figures are counted from the first non-zero digit. In 4532, all four digits are significant. In 0.0705, the first zeros are not significant, but the 7, the 0 and the 5 are, so it has three significant figures.', 'Counting', ['4532: 4 sig. figs', '0.0705: 3 sig. figs', 'start at first non-zero', 'zeros between count']),
         ('To round to a number of significant figures, count from the first non-zero digit, then look at the next digit. 4532 to 2 s.f. is 4500. 0.04836 to 2 s.f. is 0.048. 6.0473 to 3 s.f. is 6.05. Use zeros to keep the place value of whole numbers.', 'Rounding', ['4532 to 2 s.f. = 4500', '0.04836 to 2 s.f. = 0.048', '6.0473 to 3 s.f. = 6.05', 'zeros keep place value'])],
  prac=[('Round 4532 to 2 significant figures.', '4500', 'Keep 45; next digit 3.', ['4500']), ('Round 0.04836 to 2 significant figures.', '0.048', 'Start at 4.', ['0.048']), ('Round 7.896 to 3 significant figures.', '7.90', 'Next digit 6.', ['7.90']), ('How many significant figures are in 0.0705?', '3', 'Start at 7.', ['3'])],
  rev=('ul', 'How do we express numbers to a required number of significant figures?', ['Count from the <b>first non-zero digit</b>.', 'Look at the <b>next digit</b>: 5 or more, round up.', 'Fill whole numbers with <b>zeros</b> to keep the place value.', 'Example: 4532 to 2 s.f. = 4500.'], False),
  ex=('Round 0.007294 to 2 significant figures. (1 mark)', '0.0073.'),
  quiz=[('m', '5.678 to 2 s.f. is:', '5.7', ['5.6', '5.68', '6']), ('m', '3 s.f. of 25 314 is:', '25 300', ['25 310', '25 000', '25 400']), ('t', 'In 0.0705 the first two zeros are not significant.', True)]),
 dict(name='Standard Form',
  beats=[('Standard form is a way of writing very large or very small numbers. It is written as A times 10 to a power, where A is at least 1 and less than 10. 5000 is 5 times 10 to the power 3, because 10 cubed is 1000.', 'Large numbers', ['5000 = 5 × 10³', '240 000 = 2.4 × 10⁵', 'move decimal point left', 'power = places moved']),
         ('For small numbers, the power is negative. 0.003 is 3 times 10 to the power −3, because we move the decimal point three places to the right. 0.00046 is 4.6 times 10 to the power −4. To change back, move the point as the power says.', 'Small numbers', ['0.003 = 3 × 10^-3', '0.00046 = 4.6 × 10^-4', 'A is from 1 to less than 10', 'negative power = small number'])],
  prac=[('Write 5000 in standard form. Type as 5x10^3.', ['5x10^3', '5 x 10^3', '5×10^3'], 'Move the point 3 places.', ['5 × 10³']), ('Write 240000 in standard form. Type as 2.4x10^5.', ['2.4x10^5', '2.4 x 10^5', '2.4×10^5'], 'Move the point 5 places.', ['2.4 × 10⁵']), ('Write 0.003 in standard form. Type as 3x10^-3.', ['3x10^-3', '3 x 10^-3', '3×10^-3'], 'Move the point 3 places right.', ['3 × 10⁻³']), ('Write 6.5x10^4 as an ordinary number.', '65000', 'Move the point 4 places.', ['65 000'])],
  rev=('ul', 'How do we express numbers in standard form?', ['Write as <b>A × 10ⁿ</b> where <b>1 ≤ A &lt; 10</b>.', 'Large numbers: <b>positive power</b> (5000 = 5 × 10³).', 'Small numbers: <b>negative power</b> (0.003 = 3 × 10⁻³).', 'Power = number of places the decimal point moves.'], False),
  ex=('Write 720 000 in standard form. (1 mark)', '7.2 × 10⁵.'),
  quiz=[('m', '3 × 10² =', '300', ['32', '3 000', '30']), ('m', '0.0007 in standard form is:', '7 × 10⁻⁴', ['7 × 10⁴', '7 × 10⁻³', '0.7 × 10⁻³']), ('t', 'In standard form A must be less than 10.', True)]),
 dict(name='Combined Operations on Decimals',
  beats=[('Combined operations on decimals follow BODMAS. For 2.5 + 3.2 × 2, multiply first: 3.2 times 2 is 6.4, then add 2.5 to get 8.9. For brackets, work them out first: (2.5 + 3.2) × 2 equals 5.7 times 2, which is 11.4.', 'BODMAS with decimals', ['2.5 + 3.2 × 2', '= 2.5 + 6.4', '= 8.9', '(2.5 + 3.2) × 2 = 11.4']),
         ('Real life. Three exercise books cost Ksh 24.50 each and a pen costs Ksh 15.75. Total cost is 3 × 24.50 + 15.75 = 73.50 + 15.75 = Ksh 89.25. If I pay with a Ksh 100 note, the change is 100 − 89.25 = Ksh 10.75.', 'Shopping', ['3 × 24.50 = 73.50', '73.50 + 15.75 = 89.25', '100 − 89.25 = 10.75', 'change Ksh 10.75'])],
  prac=[('Work out 2.5 + 3.2 × 2.', '8.9', 'Multiply first.', ['2.5 + 6.4 = 8.9']), ('Work out (1.6 + 2.4) × 0.5.', '2', 'Brackets first.', ['4 × 0.5 = 2']), ('Work out 7.5 − 4.2 ÷ 2.', '5.4', 'Divide first.', ['7.5 − 2.1 = 5.4']), ('4 pens at Ksh 12.50 each. Change from Ksh 100?', '50', '4 × 12.50 = 50.', ['100 − 50 = 50'])],
  rev=('ul', 'How do we carry out combined operations on decimals?', ['Follow <b>BODMAS</b>: brackets, of, division, multiplication, addition, subtraction.', 'Line up the <b>decimal points</b> when adding and subtracting.', 'Count the <b>decimal places</b> when multiplying.', 'Check that the answer is <b>reasonable</b>.'], True),
  ex=('Work out 0.6 × 2.5 + 3.4 ÷ 2. (3 marks)', '1.5 + 1.7 = 3.2.'),
  quiz=[('m', '1.2 + 0.8 × 2 =', '2.8', ['4', '2', '3.2']), ('m', '(0.5 + 0.5) × 3.5 =', '3.5', ['4', '1.75', '7']), ('t', 'We line up decimal points when adding decimals.', True)])
]
T = more_m8.extend(ID, T)
GLOSS = GLOSS + more_m8.GLOSS.get(ID, [])
GAME = [('A number with a decimal point', 'decimal'), ('A decimal that never ends in a repeating pattern', 'recurring decimal'), ('Digits counted from the first non-zero digit', 'significant figures'), ('A x 10 to a power with A from 1 to 10', 'standard form')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
