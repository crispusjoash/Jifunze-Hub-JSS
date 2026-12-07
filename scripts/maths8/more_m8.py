"""Grade 8 Mathematics, Numbers strand: extra concepts merged into the module specs
(checked against the rationalised Grade 8 notes; wording and worked answers are our own).
EXTRA[(module, topic number)] holds extra beats, revision sections, worked examples, practice and quiz items;
GLOSS[module] holds extra glossary terms; extend(ID, T) merges them into the topic list of a module spec."""
import copy

M = '−'

EXTRA = {
 # ---------------------------------------------------------------- 1.1 Integers
 ('1-1', 1): dict(
  beats=[("Integers are whole numbers, their negatives and zero. The positive integers 1, 2, 3, … are also called natural numbers. Climbing up the stairs is positive, climbing down is negative, and standing on the ground floor is zero.",
          'Integers in action', ['natural numbers: 1, 2, 3, …', 'up the stairs: +', 'down the stairs: ' + M, 'ground floor: 0'])],
  quiz=[('m', 'Positive integers are also called:', 'natural numbers', ['negative numbers', 'fractions', 'decimals']),
        ('t', 'Zero is neither a positive nor a negative integer.', True)]),
 ('1-1', 5): dict(
  beats=[("Multiplying integers. Two numbers with like signs give a positive answer, and two numbers with unlike signs give a negative answer. Anything multiplied by zero is zero.",
          'Multiplying integers', [M + '6 × 5 = ' + M + '30', '7 × (' + M + '4) = ' + M + '28', '(' + M + '3) × (' + M + '3) = 9', '(' + M + '2) × (' + M + '9) = 18']),
         ("Dividing integers. Division is the inverse of multiplication, so the same sign rules apply: like signs give positive and unlike signs give negative. Zero divided by a number is 0, but dividing by zero is undefined: it has no answer.",
          'Dividing integers', [M + '12 ÷ 3 = ' + M + '4', '20 ÷ (' + M + '5) = ' + M + '4', M + '18 ÷ (' + M + '6) = 3', '8 ÷ 0 is undefined']),
         ("BODMAS gives the order of operations: Brackets, Of, Division, Multiplication, Addition, Subtraction. Work out brackets first, then division and multiplication, then add and subtract from left to right.",
          'BODMAS with integers', ['6 × 3 ' + M + ' 4 ÷ 2 + 5 + (2 ' + M + ' 1)', 'brackets: (2 ' + M + ' 1) = 1', '÷ and ×: 18 ' + M + ' 2 + 5 + 1', '= 22'])],
  revs=[('tb', 'What are the sign rules for multiplying and dividing integers?', ['Signs', 'Answer is', 'Example'],
         [['Like signs (+ +, ' + M + ' ' + M + ')', 'Positive', '(' + M + '3) × (' + M + '3) = 9'], ['Unlike signs (+ ' + M + ', ' + M + ' +)', 'Negative', '7 × (' + M + '4) = ' + M + '28'], ['Multiply by 0', '0', '(' + M + '9) × 0 = 0'], ['Divide by 0', 'Undefined', '8 ÷ 0 has no answer']], False),
        ('ol', 'What is the order of operations (BODMAS)?', ['<b>B</b>rackets first.', '<b>O</b>f (for example 1/4 of 12).', '<b>D</b>ivision, then <b>M</b>ultiplication.', '<b>A</b>ddition and <b>S</b>ubtraction last, from left to right.'], False)],
  worked=[("Work out " + M + "6 × 5 and 7 × (" + M + "4).",
           [(M + '6 × 5: unlike signs', 'A negative times a positive is negative.'), ('6 × 5 = 30, so ' + M + '30', 'Multiply the numbers, then give the sign.'), ('7 × (' + M + '4): unlike signs', 'Positive times negative is negative.'), ('7 × 4 = 28, so ' + M + '28', 'The answer is negative.')],
           M + '6 × 5 = ' + M + '30 and 7 × (' + M + '4) = ' + M + '28'),
          ("Work out " + M + "12 ÷ (" + M + "3) × 4.",
           [(M + '12 ÷ (' + M + '3): like signs', 'Like signs give a positive answer.'), ('= 4', '12 ÷ 3 = 4.'), ('4 × 4', 'Continue from left to right.'), ('= 16', 'Multiply.')],
           M + '12 ÷ (' + M + '3) × 4 = 16'),
          ("Work out 6 × 3 " + M + " 4 ÷ 2 + 5 + (2 " + M + " 1).",
           [('Brackets first: (2 ' + M + ' 1) = 1', 'Always start with the bracket.'), ('Division: 4 ÷ 2 = 2', 'Division comes before addition and subtraction.'), ('Multiplication: 6 × 3 = 18', 'Next, multiplication.'), ('18 ' + M + ' 2 + 5 + 1', 'Bring the pieces together.'), ('= 22', 'Add and subtract from left to right.')],
           '6 × 3 ' + M + ' 4 ÷ 2 + 5 + (2 ' + M + ' 1) = 22')],
  prac=[('Work out ' + M + '8 × 7.', M + '56', 'Unlike signs give a negative answer.', [M + '56']),
        ('Work out ' + M + '45 ÷ (' + M + '9).', '5', 'Like signs give a positive answer.', ['5']),
        ('Work out ' + M + '5 × 6 ÷ 2 + (' + M + '5).', M + '20', 'Multiply and divide first: ' + M + '30 ÷ 2 = ' + M + '15.', [M + '15 + (' + M + '5)', M + '20']),
        ('What is 9 ÷ 0?', 'undefined', 'Division by zero has no answer.', ['undefined'])],
  quiz=[('m', M + '6 × 5 =', M + '30', ['30', M + '11', '11']),
        ('m', M + '3 × (' + M + '3) =', '9', [M + '9', '6', M + '6']),
        ('m', M + '20 ÷ 4 =', M + '5', ['5', M + '16', '16']),
        ('m', '6 + 4 × 3 ' + M + ' 2 =', '16', ['28', '20', '14']),
        ('t', 'Two numbers with like signs have a positive product.', True),
        ('t', 'Division by zero is zero.', False)]),

 # ---------------------------------------------------------------- 1.2 Fractions
 ('1-2', 1): dict(
  beats=[("Equivalent fractions have the same value. Multiply or divide the numerator and the denominator by the same number. A fraction is in its simplest form when the numerator and denominator have no common factor other than 1.",
          'Equivalent fractions', ['1/2 = 2/4 = 3/6 = 4/8', '12/18 ÷ 6 on top and below', '= 2/3 (simplest form)', 'same number top and bottom']),
         ("To compare fractions, give them a common denominator found from the LCM of the denominators. For 1/2, 1/4, 5/6, 2/3 the LCM of 2, 4, 6 and 3 is 12. They become 6/12, 3/12, 10/12 and 8/12.",
          'Common denominator', ['LCM of 2, 4, 6, 3 = 12', '1/2 = 6/12   1/4 = 3/12', '5/6 = 10/12   2/3 = 8/12', 'ascending: 1/4, 1/2, 2/3, 5/6']),
         ("Another way to compare is to change each fraction to a percentage. For 5/12, 7/3, 11/5 and 9/4 we get 41.7%, 233.3%, 220% and 225%. From biggest to smallest (descending): 7/3, 9/4, 11/5, 5/12.",
          'Compare with percentages', ['5/12 × 100 = 41.7%', '7/3 × 100 = 233.3%', '11/5 × 100 = 220%   9/4 × 100 = 225%', 'descending: 7/3, 9/4, 11/5, 5/12'])],
  revs=[('ul', 'How do we compare and order fractions?', ['Find the <b>LCM</b> of the denominators and write <b>equivalent fractions</b> with that denominator.', 'Compare the numerators: <b>ascending</b> is smallest to biggest, <b>descending</b> is biggest to smallest.', 'Or change each fraction to a <b>percentage</b> and compare the percentages.'], False)],
  worked=[("Arrange 1/2, 1/4, 5/6 and 2/3 in ascending order.",
           [('LCM of 2, 4, 6, 3 is 12', 'Use 12 as the common denominator.'), ('1/2 = 6/12, 1/4 = 3/12', 'Multiply top and bottom by 6 and by 3.'), ('5/6 = 10/12, 2/3 = 8/12', 'Multiply top and bottom by 2 and by 4.'), ('3/12, 6/12, 8/12, 10/12', 'Order the numerators.'), ('1/4, 1/2, 2/3, 5/6', 'Change back to the original fractions.')],
           'Ascending order: 1/4, 1/2, 2/3, 5/6'),
          ("Arrange 5/12, 7/3, 11/5 and 9/4 in descending order using percentages.",
           [('5/12 × 100 = 41.7%', 'Change each fraction to a percentage.'), ('7/3 × 100 = 233.3%', 'Seven thirds is more than 2.'), ('11/5 × 100 = 220%', 'Eleven fifths is 2.2.'), ('9/4 × 100 = 225%', 'Nine quarters is 2.25.'), ('233.3%, 225%, 220%, 41.7%', 'Order from biggest to smallest.')],
           'Descending order: 7/3, 9/4, 11/5, 5/12')],
  prac=[('Write 3/4 as an equivalent fraction with denominator 20.', '15/20', 'Multiply top and bottom by 5.', ['15/20']),
        ('Arrange 2/3, 3/4 and 5/8 in ascending order.', '5/8, 2/3, 3/4', 'Common denominator 24: 16/24, 18/24, 15/24.', ['15/24 < 16/24 < 18/24', '5/8, 2/3, 3/4'])],
  quiz=[('m', 'Which fraction is equivalent to 2/3?', '4/6', ['3/4', '2/6', '4/9']),
        ('m', 'The LCM of 2, 4, 6 and 3 is:', '12', ['6', '24', '8']),
        ('t', 'Descending order means from the biggest to the smallest.', True)]),
 ('1-2', 2): dict(
  worked=[("Work out 3 3/4 ÷ 2 5/6.",
           [('Mixed numbers to improper fractions: 15/4 ÷ 17/6', '3 3/4 = 15/4 and 2 5/6 = 17/6.'), ('Change ÷ to × and flip: 15/4 × 6/17', 'Use the reciprocal of 17/6.'), ('Cancel 6 and 4 by 2: 15/2 × 3/17', 'Reduce before multiplying.'), ('= 45/34', 'Multiply the tops and the bottoms.'), ('= 1 11/34', 'Change to a mixed number.')],
           '3 3/4 ÷ 2 5/6 = 1 11/34')]),
 ('1-2', 3): dict(
  beats=[("Fractions follow the same BODMAS order. The word 'of' means multiply and is worked out before division. For 15 ÷ (1/4 of 12): 1/4 of 12 is 3, so 15 ÷ 3 = 5.",
          'BODMAS with fractions', ['15 ÷ (1/4 of 12)', '1/4 of 12 = 3', '15 ÷ 3', '= 5'])],
  worked=[("Work out 1/6 + 1/2 × {3/8 + (1/3 " + M + " 1/4)}.",
           [('Inner bracket: 1/3 ' + M + ' 1/4 = 1/12', 'LCM of 3 and 4 is 12: 4/12 ' + M + ' 3/12.'), ('Outer bracket: 3/8 + 1/12 = 11/24', 'LCM of 8 and 12 is 24: 9/24 + 2/24.'), ('Multiply: 1/2 × 11/24 = 11/48', 'Multiplication before addition.'), ('Add: 1/6 + 11/48 = 8/48 + 11/48', 'LCM of 6 and 48 is 48.'), ('= 19/48', 'Add the numerators.')],
           '1/6 + 1/2 × {3/8 + (1/3 ' + M + ' 1/4)} = 19/48'),
          ("Work out 2 1/3 × 1 1/2.",
           [('Improper fractions: 7/3 × 3/2', '2 1/3 = 7/3 and 1 1/2 = 3/2.'), ('Cancel the 3s: 7/1 × 1/2', 'The 3 on top and the 3 below cancel.'), ('= 7/2', 'Multiply across.'), ('= 3 1/2', 'Change to a mixed number.')],
           '2 1/3 × 1 1/2 = 3 1/2')],
  quiz=[('m', 'Work out 15 ÷ (1/4 of 12).', '5', ['45', '1', '3/4']),
        ('t', 'In BODMAS, "of" is worked out before division.', True)]),
 ('1-2', 4): dict(
  beats=[("Negative fractions follow the integer sign rules. To add " + M + "2/3 + (" + M + "1/5), use the common denominator 15: " + M + "10/15 + (" + M + "3/15) = " + M + "13/15. Adding two negatives gives a bigger negative.",
          'Negative fractions', [M + '2/3 + (' + M + '1/5)', '= ' + M + '10/15 + (' + M + '3/15)', '= ' + M + '13/15', 'two negatives: more negative']),
         ("Rates in real life. If a pipe fills a tank in 3 hours it fills 1/3 of it in one hour. Add the fractions of pipes that fill and subtract the fraction of a pipe that empties, then divide 1 by the result to get the time.",
          'Rates of work', ['A fills in 3 h: 1/3 per hour', 'B fills in 5 h: 1/5 per hour', 'C empties in 4 h: ' + M + '1/4 per hour', 'together: 1/3 + 1/5 ' + M + ' 1/4'])],
  worked=[("Work out " + M + "2/3 + (" + M + "1/5).",
           [('Common denominator 15', 'LCM of 3 and 5 is 15.'), (M + '2/3 = ' + M + '10/15', 'Multiply top and bottom by 5.'), (M + '1/5 = ' + M + '3/15', 'Multiply top and bottom by 3.'), (M + '10/15 + (' + M + '3/15) = ' + M + '13/15', 'Add the numerators, keeping the negative sign.')],
           M + '2/3 + (' + M + '1/5) = ' + M + '13/15'),
          ("Pipes A and B fill an empty tank in 3 hours and 5 hours. Pipe C empties it in 4 hours. All three are opened together. How long does the tank take to fill?",
           [('Fraction filled in one hour: 1/3 + 1/5 ' + M + ' 1/4', 'A and B fill, C empties.'), ('= 20/60 + 12/60 ' + M + ' 15/60', 'Common denominator 60.'), ('= 17/60 of the tank per hour', 'Add and subtract the numerators.'), ('Time = 1 ÷ 17/60 = 60/17', 'The whole tank is 1.'), ('= 3.53 hours', 'About 3 hours 32 minutes.')],
           'About 3.53 hours')],
  prac=[('Work out ' + M + '1/2 + (' + M + '1/3).', M + '5/6', 'Common denominator 6.', [M + '3/6 + (' + M + '2/6)', M + '5/6'])],
  quiz=[('m', M + '1/2 + (' + M + '1/4) =', M + '3/4', ['3/4', M + '1/4', M + '2/6']),
        ('t', 'A pipe that empties a tank is subtracted when finding the fraction filled per hour.', True)]),

 # ---------------------------------------------------------------- 1.3 Decimals
 ('1-3', 1): dict(
  beats=[("A decimal fraction has a denominator that is a power of 10, such as 10, 100 or 1000. So 1/10 = 0.1 tenths, 5/100 = 0.05 hundredths and 50/1000 = 0.05. The dot is the decimal point, and 8.3 means 8 + 3/10.",
          'Decimal fractions', ['1/10 = 0.1', '5/100 = 0.05', '50/1000 = 0.05', '8.3 = 8 + 3/10']),
         ("To change a decimal to a fraction, the last digit's place value gives the denominator. Count the decimal digits: that many zeros after the 1. So 0.625 has three digits, giving 625/1000 = 5/8 in lowest terms.",
          'Decimal to fraction', ['0.625 has 3 decimal digits', '= 625/1000', 'divide by 125', '= 5/8'])],
  revs=[('tb', 'What are the decimal place values?', ['Digit after the point', 'Place', 'Fraction'],
         [['1st', 'Tenths', '1/10'], ['2nd', 'Hundredths', '1/100'], ['3rd', 'Thousandths', '1/1000'], ['4th', 'Ten-thousandths', '1/10 000']], False)],
  worked=[("Change 0.625 to a fraction in its simplest form.",
           [('Three decimal digits, so the denominator is 1000', 'The last digit is in the thousandths place.'), ('0.625 = 625/1000', 'The digits form the numerator.'), ('Divide top and bottom by 125', '125 is the HCF of 625 and 1000.'), ('= 5/8', 'Lowest terms.')],
           '0.625 = 5/8')],
  prac=[('Write 0.35 as a fraction in lowest terms.', '7/20', '35/100, divide by 5.', ['35/100', '7/20'])],
  quiz=[('m', '0.05 as a fraction is:', '1/20', ['1/5', '5/10', '1/2']),
        ('m', 'In 0.625 the digit 5 is in the:', 'thousandths place', ['tenths place', 'hundredths place', 'ones place'])]),
 ('1-3', 2): dict(
  beats=[("A fraction in simplest form gives a terminating decimal only if its denominator has no prime factors other than 2 and 5. So 3/8 = 0.375 stops, but 1/3, 5/11 and 7/12 give non-terminating, recurring decimals.",
          'Terminating or recurring?', ['3/8: 8 = 2 × 2 × 2, stops: 0.375', '1/3: 3 is a new prime, recurs', '5/11: recurs 0.4545…', '7/12: 12 = 2 × 2 × 3, recurs'])],
  revs=[('ul', 'When does a fraction give a recurring decimal?', ['Write the fraction in <b>simplest form</b> and factorise the denominator.', 'If the denominator has only the prime factors <b>2 and 5</b>, the decimal <b>terminates</b>.', 'If it has any other prime factor, the decimal is <b>non-terminating</b> and <b>recurring</b>.', 'We put a <b>dot</b> above the first and last digit of the repeating pattern.'], False)],
  prac=[('Does 7/20 give a terminating or a recurring decimal?', 'terminating', '20 = 2 × 2 × 5, only the primes 2 and 5.', ['terminating', '7/20 = 0.35'])],
  quiz=[('m', 'Which fraction gives a recurring decimal?', '5/11', ['3/8', '7/20', '9/25']),
        ('t', '3/8 is a terminating decimal because 8 has only the prime factor 2.', True)]),
 ('1-3', 3): dict(
  beats=[("When only some of the digits repeat, multiply by 10 and by 100 to line the repeating parts up, then subtract. For r = 0.7333…, 10r = 7.333… and 100r = 73.333…. Subtracting gives 90r = 66, so r = 66/90 = 11/15.",
          'Mixed recurring decimals', ['r = 0.7333…', '10r = 7.333…', '100r = 73.333…', '90r = 66, r = 11/15'])],
  worked=[("Express 0.7333… as a fraction.",
           [('Let r = 0.7333…', 'Give the decimal a name.'), ('10r = 7.333…  and  100r = 73.333…', 'Multiply by 10 and by 100 so both have the same decimals.'), ('100r ' + M + ' 10r: 90r = 66', 'Subtract to remove the recurring part.'), ('r = 66/90', 'Divide by 90.'), ('= 11/15', 'Divide top and bottom by 6.')],
           '0.7333… = 11/15'),
          ("Express 0.151515… as a fraction.",
           [('Let r = 0.151515…', 'Two digits repeat.'), ('100r = 15.1515…', 'Multiply by 100.'), ('100r ' + M + ' r: 99r = 15', 'Subtract to remove the repeating part.'), ('r = 15/99', 'Divide by 99.'), ('= 5/33', 'Divide top and bottom by 3.')],
           '0.151515… = 5/33')],
  quiz=[('m', 'To change 0.6666… to a fraction, 10r ' + M + ' r gives:', '9r = 6', ['9r = 66', '10r = 6', 'r = 6']),
        ('m', '0.151515… as a fraction is:', '5/33', ['15/100', '1/15', '3/20'])]),
 ('1-3', 7): dict(
  beats=[("Multiplying decimals: multiply as whole numbers, then count the decimal digits in both numbers and put that many in the answer. For 2.1 × 1.2, 21 × 12 = 252 with 2 decimal digits, so 2.52. Check: 2 × 1 is about 2.",
          'Multiplying decimals', ['2.1 × 1.2', '21 × 12 = 252', '1 + 1 = 2 decimal places', '= 2.52 (check: about 2)']),
         ("Dividing decimals: write as a fraction and move the decimal point the same number of places in both numbers until both are whole. 4.36 ÷ 0.14 becomes 436 ÷ 14 = 31.14 to 2 decimal places.",
          'Dividing decimals', ['4.36 ÷ 0.14', '× 100 top and bottom', '436 ÷ 14', '= 31.14 (2 d.p.)'])],
  worked=[("Work out 4.36 ÷ 0.14 correct to 2 decimal places.",
           [('Move the point 2 places in both numbers', 'Multiply top and bottom by 100.'), ('436 ÷ 14', 'Both numbers are now whole.'), ('= 31.142857…', 'Divide.'), ('= 31.14', 'Round to 2 decimal places.')],
           '4.36 ÷ 0.14 = 31.14'),
          ("Work out 0.02 + 3.5 × 2.6 " + M + " 0.1 × (6.2 " + M + " 3.4).",
           [('Bracket: 6.2 ' + M + ' 3.4 = 2.8', 'Brackets first.'), ('Multiply: 3.5 × 2.6 = 9.1', 'Then the multiplications.'), ('0.1 × 2.8 = 0.28', 'The second multiplication.'), ('0.02 + 9.1 ' + M + ' 0.28', 'Add and subtract from left to right.'), ('= 8.84', 'Line up the decimal points.')],
           '0.02 + 3.5 × 2.6 ' + M + ' 0.1 × (6.2 ' + M + ' 3.4) = 8.84')],
  quiz=[('m', '2.1 × 1.2 =', '2.52', ['25.2', '0.252', '3.3']),
        ('t', 'When adding decimals we line up the decimal points.', True)]),

 # ---------------------------------------------------------------- 1.4 Squares and square roots
 ('1-4', 1): dict(
  beats=[("Tables give squares of numbers from 1.000 to 9.999 to 4 figures. For a number outside the range, write it in standard form first: 42.5² = (4.25 × 10)² = 4.25² × 10² = 18.06 × 100 = 1806, and 0.425² = 18.06 ÷ 100 = 0.1806.",
          'Numbers outside the table', ['4.25² = 18.06', '42.5² = 4.25² × 10²', '= 18.06 × 100 = 1806', '0.425² = 0.1806']),
         ("The columns to the right of the thick line are the mean differences. To find 4.256², read 4.25² = 18.06, then add the mean difference for 6 in the same row (about 5) to the last digit: 18.06 + 0.05 = 18.11.",
          'Mean differences', ['4.25² = 18.06', 'mean difference for 6 is 5', '18.06 + 0.05', '4.256² = 18.11'])],
  revs=[('ol', 'How do we use the table of squares?', ['Round to <b>4 figures</b> and write the number as <b>A × 10ⁿ</b> with A between 1 and 10.', 'Read the row for the first two figures and the column for the third.', 'Add the <b>mean difference</b> for the fourth figure.', 'Square the power of 10: (10ⁿ)² = 10²ⁿ, then multiply.'], False)],
  worked=[("Use tables to find 42.5² and 0.425², given that 4.25² = 18.06.",
           [('42.5 = 4.25 × 10', 'Write in standard form.'), ('42.5² = 4.25² × 10²', 'Square both parts.'), ('= 18.06 × 100 = 1806', 'Multiply by 100.'), ('0.425 = 4.25 ÷ 10', 'Now divide by 10.'), ('0.425² = 18.06 ÷ 100 = 0.1806', 'Divide by 100.')],
           '42.5² = 1806 and 0.425² = 0.1806')],
  quiz=[('m', 'Given 4.25² = 18.06, 42.5² is:', '1806', ['180.6', '18 060', '18.06']),
        ('t', 'The mean difference columns help us read the fourth figure of a number.', True)]),
 ('1-4', 2): dict(
  beats=[("Every positive number has two square roots, one positive and one negative: the square roots of 25 are 5 and " + M + "5. The symbol √ means the positive root. A number whose square root is an integer is a perfect square, such as 1, 4, 9, 25 and 36.",
          'Two square roots', ['5 × 5 = 25 and ' + M + '5 × ' + M + '5 = 25', '√25 = 5 (positive root)', 'perfect squares: 1, 4, 9, 25, 36', 'integer root = perfect square']),
         ("Square roots by factorisation: write the number as a product of prime factors, group them into two identical sets, and take one set. 81 = 3×3×3×3 = (3×3) × (3×3), so √81 = 3 × 3 = 9.",
          'Prime factorisation', ['81 = 3 × 3 × 3 × 3', '= (3 × 3) × (3 × 3)', 'pick one group: 3 × 3', '√81 = 9']),
         ("Tables give square roots of numbers from 1 to 99.99. For other numbers, write them as a number in that range times an even power of 10. So √359 = √(3.59 × 100) = 1.895 × 10 = 18.95.",
          'Outside the table range', ['359 = 3.59 × 10²', '√359 = √3.59 × 10', '= 1.895 × 10', '= 18.95'])],
  revs=[('ol', 'How do we find a square root by prime factors?', ['Divide the number by <b>prime numbers</b> until you reach 1.', 'Group the prime factors into <b>two identical sets</b>.', 'Take <b>one</b> of the sets and multiply it.', 'Check: the answer multiplied by itself gives the original number.'], False)],
  worked=[("Find √1764 by factorisation.",
           [('1764 = 2 × 2 × 3 × 3 × 7 × 7', 'Divide by 2, 2, 3, 3, 7, 7.'), ('Group into two identical sets', '(2 × 3 × 7) × (2 × 3 × 7).'), ('√1764 = 2 × 3 × 7', 'Take one set.'), ('= 42', 'Check: 42 × 42 = 1764.')],
           '√1764 = 42'),
          ("Find √441 by factorisation.",
           [('441 = 3 × 3 × 7 × 7', 'Divide by 3, 3, 7, 7.'), ('Group into two identical sets', '(3 × 7) × (3 × 7).'), ('√441 = 3 × 7', 'Take one set.'), ('= 21', 'Check: 21 × 21 = 441.')],
           '√441 = 21')],
  prac=[('Find √324 by prime factorisation.', '18', '324 = 2×2×3×3×3×3.', ['324 = 2 × 2 × 3 × 3 × 3 × 3', '2 × 3 × 3', '18']),
        ('What are the two square roots of 49?', '7 and ' + M + '7', 'Both 7 × 7 and ' + M + '7 × ' + M + '7 equal 49.', ['7 and ' + M + '7'])],
  quiz=[('m', 'The two square roots of 36 are:', '6 and ' + M + '6', ['6 only', '18 and ' + M + '18', '36 and ' + M + '36']),
        ('m', '√441 =', '21', ['11', '22', '41']),
        ('t', 'A perfect square has an integer as its square root.', True)]),
 ('1-4', 4): dict(
  quiz=[('m', 'Which of these is a perfect square?', '1764', ['1760', '1765', '1770'])]),
}

GLOSS = {
 '1-1': [("Natural numbers", "The positive integers 1, 2, 3, … used for counting."), ("Like signs", "Two numbers that are both positive or both negative; their product is positive."), ("Unlike signs", "One positive and one negative number; their product is negative."), ("BODMAS", "The order of operations: Brackets, Of, Division, Multiplication, Addition, Subtraction."), ("Undefined", "Has no answer, such as dividing by zero.")],
 '1-2': [("Equivalent fractions", "Fractions that have the same value, such as 1/2 and 3/6."), ("LCM", "The lowest common multiple: the smallest number that two or more numbers divide into."), ("Ascending order", "Arranged from the smallest to the biggest."), ("Descending order", "Arranged from the biggest to the smallest.")],
 '1-3': [("Decimal fraction", "A fraction whose denominator is a power of 10, written with a decimal point."), ("Terminating decimal", "A decimal that ends, such as 0.375."), ("Non-terminating decimal", "A decimal that goes on for ever, such as 0.333…")],
 '1-4': [("Mean difference", "The extra number read from the right-hand columns of a table to adjust the fourth figure."), ("Perfect square", "A number whose square root is an integer, such as 49."), ("Prime factor", "A prime number that divides exactly into a number.")],
}


def extend(ID, T):
    """T with the extra boards, revision sections, worked examples, practice and quiz items added to the matching topics"""
    T = copy.deepcopy(T)
    try:
        import worked8
        WK = worked8.WORKED
    except ImportError: WK = {}
    for (mid, n), ex in EXTRA.items():
        if mid != ID or n - 1 >= len(T): continue
        if ID == '1-1' and n == 5: continue  # G8 outcome e covers addition/subtraction only.
        t = T[n - 1]
        t['beats'] = list(t['beats']) + list(ex.get('beats', []))
        if ex.get('revs'): t['revs'] = list(t.get('revs') or [t['rev']]) + list(ex['revs'])
        if ex.get('worked'): t['worked'] = list(t.get('worked') or WK.get((ID, n), [])) + list(ex['worked'])
        t['quiz'] = list(t['quiz']) + list(ex.get('quiz', []))
        t['prac'] = list(t['prac']) + list(ex.get('prac', []))
    if ID == '1-1':
        # Keep worked examples within the same outcome, including examples
        # supplied by the shared worked-example registry.
        T[4]['worked'] = [copy.deepcopy(x) for x in WK.get((ID, 5), []) if not any(sign in str(x) for sign in ('×','÷','multiplication','division'))]
    return T
