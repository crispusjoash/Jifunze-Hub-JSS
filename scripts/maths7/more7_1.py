"""Grade 7 Mathematics, Numbers strand: extra concepts merged into the module specs (checked against the KICD Grade 7 design; wording and worked answers are our own)."""
M = '−'

EXTRA = {
 # ---------------------------------------------------------------- 1.1 Whole numbers
 ('1-1', 1): dict(
  beats=[('To compare whole numbers, first count the digits: the number with more digits is bigger. If the digit counts are the same, compare the digits from the left, one place at a time. For example 4 582 000 is greater than 4 579 999: the first two digits are equal, and then 8 is greater than 7 in the ten thousands place.',
          'Comparing numbers', ['more digits = bigger', 'same digits: compare from the left', '4 582 000 > 4 579 999', 'use < and > to write it']),
         ('A number can be written in expanded form to show the total value of every digit. 3 405 070 = 3 000 000 + 400 000 + 5 000 + 70. A zero holds a place, so no value is written for it. We can also read it back: three million, four hundred and five thousand, and seventy.',
          'Expanded form', ['3 405 070', '= 3 000 000 + 400 000', '+ 5 000 + 70', 'a zero holds the place'])],
  revs=[('ul', 'How do we compare and expand whole numbers?', ['A number with <b>more digits</b> is greater.', 'With the same number of digits, compare from the <b>left</b>.', '<b>Expanded form</b> adds the total value of each digit.'], False)],
  prac=[('Which is greater, 4 582 000 or 4 579 999? Type the greater number without spaces.', '4582000', 'Compare the hundred thousands, ten thousands, then thousands.', ['4582000']), ('Write 60 000 000 + 700 000 + 20 as one number without spaces.', '60700020', 'Put a 0 in each empty place.', ['60700020'])],
  quiz=[('m', 'Which number is the greatest?', '9 100 000', ['987 654', '9 099 999', '910 000']), ('t', 'A zero in a number holds a place.', True)]),
 ('1-1', 2): dict(
  beats=[('We write large numbers in groups of three digits, separated by a space, so that they are easy to read: 125 600 and 62 800 045. Never put a comma where you would use a decimal point. On a cheque the amount is written in words and in figures, and the word "only" is added so that nobody can change it.',
          'Writing numbers clearly', ['groups of three digits', '125 600  (Sh)', 'words: one hundred and twenty-five thousand, six hundred', 'add "only" on a cheque'])],
  revs=[('ul', 'How do we read and write large numbers?', ['Split the digits into <b>groups of three</b> from the right.', 'Read each group and add <b>thousand</b> or <b>million</b>.', 'On a <b>cheque</b> write the words and the figures, then "only".'], False)],
  prac=[('Write 8 050 000 in words. Type the number of thousands: how many thousands are in 8 050 000? (no spaces)', '8050', '8 050 000 ÷ 1 000.', ['8050'])],
  quiz=[('m', '305 040 is read:', 'three hundred and five thousand and forty', ['thirty-five thousand and forty', 'three hundred and fifty thousand and four', 'three million fifty thousand and forty']), ('t', 'We group digits in threes from the right.', True)]),
 ('1-1', 3): dict(
  beats=[('Rounding is used to estimate. To estimate 4 872 + 3 129 round each number to the nearest thousand: 5 000 + 3 000 = 8 000. The exact answer is 8 001, so the estimate is close. Rounding gives a quick check that an answer is sensible.',
          'Estimating by rounding', ['4 872 → 5 000', '3 129 → 3 000', 'estimate = 8 000', 'exact = 8 001'])],
  revs=[('ul', 'Why do we round numbers?', ['To make numbers <b>easier</b> to use and remember.', 'To <b>estimate</b> an answer before or after we work it out.', 'Look at the digit on the right: <b>5 or more rounds up</b>.'], False)],
  prac=[('Estimate 6 138 + 2 861 by rounding each to the nearest thousand.', '9000', '6 000 + 3 000.', ['9000'])],
  quiz=[('m', 'Round 3 468 to the nearest hundred.', '3 500', ['3 400', '3 470', '3 000']), ('t', 'We round 5 up.', True)]),
 ('1-1', 4): dict(
  beats=[('The natural numbers are 1, 2, 3, 4 … and the whole numbers start with 0. A factor divides a number exactly, and a multiple is made by multiplying. The Sieve of Eratosthenes finds primes: write the numbers 1 to 50, cross out 1, then cross out the multiples of 2, 3, 5 and 7 but not those numbers themselves. The numbers left are prime.',
          'Natural numbers and primes', ['natural: 1, 2, 3, …', 'whole: 0, 1, 2, 3, …', 'sieve: cross out multiples of 2, 3, 5, 7', 'primes ≤ 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47'])],
  revs=[('ul', 'What are natural, even, odd and prime numbers?', ['<b>Natural numbers</b>: 1, 2, 3 …', '<b>Prime</b>: exactly two factors (1 and itself); <b>2</b> is the only even prime.', 'A <b>composite</b> number has more than two factors.'], False)],
  prac=[('How many prime numbers are there between 1 and 20? Type the number.', '8', '2, 3, 5, 7, 11, 13, 17, 19.', ['8'])],
  quiz=[('m', 'Which number is prime?', '29', ['27', '33', '39']), ('t', '1 is a prime number.', False)]),
 ('1-1', 5): dict(
  beats=[('Number sequences follow a rule. In 5, 9, 13, 17 … the rule is "add 4". The nth term is 4n + 1, so the 10th term is 4 × 10 + 1 = 41. Some sequences multiply: 2, 6, 18, 54 … multiply by 3. You can create your own sequence by choosing a starting number and a rule, for example start at 100 and subtract 7.',
          'Number sequences', ['5, 9, 13, 17 …: add 4', 'nth term = 4n + 1', '2, 6, 18, 54 …: × 3', 'make your own: start, rule']),
         ('Operations on whole numbers follow BODMAS: Brackets, Of, Division, Multiplication, Addition, Subtraction. Division and multiplication have the same rank, and so do addition and subtraction, so work from left to right. A calculator or computer follows the same rules.',
          'Order of operations', ['Brackets first', 'Of, Division, Multiplication', 'Addition, Subtraction', 'left to right in each rank'])],
  revs=[('ul', 'How do we work with sequences and combined operations?', ['Find the <b>difference</b> or the <b>ratio</b> between terms to get the rule.', 'The <b>nth term</b> of 4, 7, 10 … is 3n + 1.', 'Use <b>BODMAS</b> for combined operations.'], False)],
  prac=[('Find the next term of the sequence 100, 93, 86, 79, …', '72', 'Subtract 7.', ['72']), ('Work out 5 + 4 × (10 − 6) − 3. Type the number.', '18', 'Brackets, then ×.', ['18'])],
  quiz=[('m', 'The next term of 2, 6, 18, 54 is:', '162', ['108', '72', '216']), ('t', 'In 12 − 4 + 3 we work from the left.', True)]),

 # ---------------------------------------------------------------- 1.2 Factors
 ('1-2', 1): dict(
  beats=[('Why do the divisibility tests work? A number is divisible by 3 if its digit sum is, because 10, 100, 1 000 … all leave a remainder of 1 when divided by 3 or 9. A number is divisible by 6 if it passes the tests for 2 and 3. For 11 subtract the sums of alternate digits: 1 386 gives (1 + 8) − (3 + 6) = 0, so 11 divides it.',
          'Why the tests work', ['3 and 9: digit sum', '6: tests for 2 and 3', '11: difference of alternate digit sums', '1 386 ÷ 11 = 126'])],
  revs=[('tb', 'What are the divisibility tests?', ['Divisor', 'Test'], [['2', 'last digit is 0, 2, 4, 6 or 8'], ['3', 'digit sum is a multiple of 3'], ['4', 'last two digits divide by 4'], ['5', 'last digit is 0 or 5'], ['6', 'divisible by 2 and by 3'], ['8', 'last three digits divide by 8'], ['9', 'digit sum is a multiple of 9'], ['10', 'last digit is 0'], ['11', 'alternate digit sums differ by 0 or 11']], False)],
  prac=[('Is 2 574 divisible by 9? Type yes or no.', 'yes', 'Digit sum 18.', ['yes'])],
  quiz=[('m', 'Which number is divisible by 11?', '2 541', ['2 543', '2 545', '2 549']), ('t', 'A number divisible by 4 is always divisible by 8.', False)]),
 ('1-2', 2): dict(
  beats=[('A factor tree splits a number into factors until every branch ends in a prime. For 60: 60 = 6 × 10, 6 = 2 × 3 and 10 = 2 × 5, so 60 = 2 × 2 × 3 × 5 = 2² × 3 × 5. Whichever way you split the number, the prime factors at the ends are always the same.',
          'Factor trees', ['60 = 6 × 10', '6 = 2 × 3,  10 = 2 × 5', '60 = 2 × 2 × 3 × 5', '= 2² × 3 × 5'])],
  revs=[('ul', 'How do we use prime factors?', ['Split the number until all the factors are <b>prime</b>.', 'Write repeated factors with an <b>index</b>: 2 × 2 × 2 = 2³.', 'The prime factors of a number are <b>unique</b>.'], False)],
  prac=[('Write 90 as a product of prime factors in the form 2 × 3² × 5. How many prime factors are there counting repeats? Type the number.', '4', '2, 3, 3, 5.', ['4'])],
  quiz=[('m', '84 = ', '2² × 3 × 7', ['2 × 3 × 7', '2³ × 3 × 7', '2² × 3² × 7']), ('t', 'Every composite number can be written as a product of primes.', True)]),
 ('1-2', 3): dict(
  beats=[('The LCM can also be found by the division method. Write the numbers in a row and divide by primes that divide at least one of them, bringing down numbers that do not divide. For 12 and 18: ÷2 gives 6, 9; ÷2 gives 3, 9 (bring 9 down); ÷3 gives 1, 3; ÷3 gives 1, 1. The LCM is 2 × 2 × 3 × 3 = 36.',
          'LCM by division', ['÷ 2:  12, 18 → 6, 9', '÷ 2:  6, 9 → 3, 9', '÷ 3:  3, 9 → 1, 3', '÷ 3 → 1, 1;  LCM = 36'])],
  revs=[('ul', 'How do we find the GCD and the LCM?', ['<b>GCD</b>: product of the common primes with the lowest powers.', '<b>LCM</b>: product of all the primes with the highest powers.', 'GCD × LCM = the <b>product of the two numbers</b>.'], False)],
  prac=[('Find the LCM of 12 and 18. Type the number.', '36', 'Division method or primes.', ['36'])],
  quiz=[('m', 'The GCD of 18 and 24 is:', '6', ['3', '12', '72']), ('t', 'The LCM of two numbers is never less than the larger number.', True)]),

 # ---------------------------------------------------------------- 1.3 Fractions
 ('1-3', 1): dict(
  beats=[('Equivalent fractions have the same value: 1/2 = 2/4 = 3/6. Multiply or divide the top and the bottom by the same number. A fraction is in its simplest form when the top and bottom have no common factor except 1. To simplify 18/24, divide both by the GCD 6 to get 3/4.',
          'Equivalent fractions', ['1/2 = 2/4 = 3/6', 'same number on top and bottom', 'simplest form: divide by the GCD', '18/24 = 3/4'])],
  revs=[('ul', 'What are equivalent fractions?', ['<b>Equivalent</b> fractions have the same value.', 'Multiply or divide the top and the bottom by the <b>same number</b>.', 'Divide by the <b>GCD</b> to get the simplest form.'], False)],
  prac=[('Write 18/24 in its simplest form. Type it like 3/4.', '3/4', 'Divide by 6.', ['3/4'])],
  quiz=[('m', 'Which fraction is equivalent to 2/3?', '8/12', ['6/12', '5/6', '4/9']), ('t', '3/6 is in its simplest form.', False)]),
 ('1-3', 2): dict(
  beats=[('When adding mixed numbers with unlike fractions, change the fraction parts to a common denominator first. For 2 3/4 + 1 5/6: the LCM of 4 and 6 is 12, so 2 9/12 + 1 10/12 = 3 19/12 = 4 7/12. If the top is larger than the bottom, change the improper fraction back to a mixed number and add the whole number.',
          'Adding mixed numbers', ['common denominator 12', '2 9/12 + 1 10/12', '= 3 19/12', '= 4 7/12'])],
  revs=[('ul', 'How do we add and subtract fractions?', ['Change to a <b>common denominator</b> (the LCM).', 'Add or subtract the <b>numerators</b> only.', 'Change an <b>improper fraction</b> back to a mixed number.'], False)],
  prac=[('Work out 1/2 + 1/3. Type the answer as a fraction like 5/6.', '5/6', 'Common denominator 6.', ['5/6'])],
  quiz=[('m', '3/5 − 1/4 =', '7/20', ['2/9', '4/9', '3/1']), ('t', 'We add fractions by adding the denominators.', False)]),
 ('1-3', 3): dict(
  beats=[('To find a fraction of a quantity, divide by the denominator and multiply by the numerator. 3/5 of Sh 250: 250 ÷ 5 = 50 and 50 × 3 = 150. To find what fraction one quantity is of another, write it as a fraction and simplify: 20 minutes out of 1 hour is 20/60 = 1/3.',
          'Fraction of a quantity', ['3/5 of 250', '250 ÷ 5 = 50', '50 × 3 = 150', '20 min of 60 min = 1/3'])],
  revs=[('ul', 'How do we multiply fractions?', ['Multiply the <b>numerators</b> and the <b>denominators</b>.', '<b>Cancel</b> common factors first.', '"Of" means <b>multiply</b>.'], False)],
  prac=[('Find 3/5 of 250. Type the number.', '150', '250 ÷ 5 × 3.', ['150'])],
  quiz=[('m', '2/3 × 9/10 =', '3/5', ['11/13', '18/13', '2/5']), ('t', '"Of" in 1/2 of 8 means multiply.', True)]),
 ('1-3', 4): dict(
  beats=[('Combined operations with fractions follow BODMAS. For 1/2 + 1/3 × 3/4: multiply first, 1/3 × 3/4 = 1/4, then add 1/2 + 1/4 = 3/4. Work out brackets first, then Of, Division, Multiplication, Addition and Subtraction. Write each step on a new line so that no step is lost.',
          'BODMAS with fractions', ['1/2 + 1/3 × 3/4', 'multiply first: 1/3 × 3/4 = 1/4', '1/2 + 1/4', '= 3/4'])],
  revs=[('ul', 'How do we divide fractions?', ['Divide by a fraction = multiply by its <b>reciprocal</b>.', 'Change <b>mixed numbers</b> to improper fractions first.', 'Use <b>BODMAS</b> for combined operations.'], False)],
  prac=[('Work out 1/2 + 1/3 × 3/4. Type the answer as a fraction.', '3/4', 'Multiply first.', ['3/4'])],
  quiz=[('m', 'The reciprocal of 2/7 is:', '7/2', ['2/7', '−2/7', '5/2']), ('t', 'To divide by 1/4 we multiply by 4.', True)]),

 # ---------------------------------------------------------------- 1.4 Decimals
 ('1-4', 1): dict(
  beats=[('To compare decimals, write them with the same number of decimal places and compare the digits from the left. 0.305 < 0.35 because 0.305 and 0.350 differ at the hundredths: 0 < 5. To change a fraction to a decimal, divide the top by the bottom: 3/8 = 3 ÷ 8 = 0.375. A decimal such as 0.45 is 45/100 = 9/20.',
          'Comparing and changing decimals', ['0.35 = 0.350 > 0.305', '3/8 = 3 ÷ 8 = 0.375', '0.45 = 45/100 = 9/20', 'round to decimal places'])],
  revs=[('ul', 'How do we compare and change decimals?', ['Give them the <b>same number of places</b> and compare from the left.', 'Fraction → decimal: <b>divide</b> the top by the bottom.', 'Decimal → fraction: write it over 10, 100, 1 000 and <b>simplify</b>.'], False)],
  prac=[('Change 3/8 to a decimal. Type the number.', '0.375', '3 ÷ 8.', ['0.375']), ('Change 0.45 to a fraction in its simplest form. Type it like 9/20.', '9/20', '45/100.', ['9/20'])],
  quiz=[('m', 'Which decimal is the smallest?', '0.099', ['0.1', '0.11', '0.2']), ('t', '0.5 is greater than 0.45.', True)]),
 ('1-4', 2): dict(
  beats=[('To multiply a decimal by 10, 100 or 1 000, move the point one, two or three places to the right: 3.62 × 100 = 362. The digits do not change; the point moves. This is because each place is ten times bigger than the one on its right.',
          'Multiplying by 10, 100, 1 000', ['3.62 × 10 = 36.2', '3.62 × 100 = 362', '0.045 × 1 000 = 45', 'move the point right'])],
  revs=[('ul', 'How do we multiply decimals?', ['Ignore the points and <b>multiply as whole numbers</b>.', 'Give the answer as many <b>decimal places</b> as there are in both numbers together.', 'To multiply by 10, 100, 1 000 <b>move the point right</b>.'], False)],
  prac=[('Work out 0.045 × 1 000. Type the number.', '45', 'Move the point 3 places.', ['45'])],
  quiz=[('m', '2.5 × 0.4 =', '1', ['10', '0.1', '0.01']), ('t', '3.62 × 100 = 362.', True)]),
 ('1-4', 3): dict(
  beats=[('To divide by 10, 100 or 1 000 move the point to the left: 45.6 ÷ 100 = 0.456. To divide by a decimal, make the divisor a whole number by multiplying both numbers by 10, 100 and so on. Then 0.84 ÷ 0.12 becomes 84 ÷ 12 = 7.',
          'Dividing decimals', ['45.6 ÷ 100 = 0.456', 'move the point left', '0.84 ÷ 0.12 = 84 ÷ 12', '= 7'])],
  revs=[('ul', 'How do we divide decimals?', ['Make the <b>divisor a whole number</b> by multiplying both numbers by 10, 100 …', 'Then divide <b>as whole numbers</b>.', 'To divide by 10, 100, 1 000 <b>move the point left</b>.'], False)],
  prac=[('Work out 45.6 ÷ 100. Type the number.', '0.456', 'Move the point 2 places left.', ['0.456'])],
  quiz=[('m', '4.8 ÷ 0.8 =', '6', ['0.6', '60', '3.84']), ('t', 'Dividing by 0.1 makes a number ten times bigger.', True)]),
 ('1-4', 4): dict(
  beats=[('Combined operations with decimals also follow BODMAS. For 2.5 + 1.5 × 2 − 0.5: multiply first, 1.5 × 2 = 3, then 2.5 + 3 − 0.5 = 5. In shopping, always check that the amount of money has two decimal places, for example Sh 145.50, and that the change is worked out correctly.',
          'BODMAS and money', ['2.5 + 1.5 × 2 − 0.5', '= 2.5 + 3 − 0.5', '= 5', 'money: two decimal places'])],
  revs=[('ul', 'How do we use decimals in real life?', ['Money, mass, length and capacity are often <b>decimals</b>.', 'Use <b>BODMAS</b> for combined operations.', 'Check that the answer is <b>sensible</b> by estimating.'], False)],
  prac=[('Work out 2.5 + 1.5 × 2 − 0.5. Type the number.', '5', 'Multiply first.', ['5'])],
  quiz=[('m', 'Change from Sh 500 after buying Sh 345.50 of goods:', 'Sh 154.50', ['Sh 155.50', 'Sh 145.50', 'Sh 154.05']), ('t', 'Money amounts are written with two decimal places.', True)]),

 # ---------------------------------------------------------------- 1.5 Squares and square roots
 ('1-5', 1): dict(
  beats=[('A perfect square is the square of a whole number: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 … A shortcut for a number ending in 5: for 35² multiply the tens digit 3 by the next number 4 to get 12, then write 25: 1 225. The area of a square of side s is s², which is why we call it squaring.',
          'Perfect squares', ['1, 4, 9, 16, 25, 36 …', '35²: 3 × 4 = 12, then 25', '35² = 1 225', 'area of a square = s²'])],
  revs=[('ul', 'What is the square of a number?', ['The <b>square</b> of n is n × n = n².', 'Perfect squares: 1, 4, 9, 16, 25 …', 'The <b>area of a square</b> is side × side.'], False)],
  prac=[('Find 35². Type the number without spaces.', '1225', '3 × 4 = 12, then 25.', ['1225'])],
  quiz=[('m', '(0.3)² =', '0.09', ['0.9', '0.6', '0.009']), ('t', '49 is a perfect square.', True)]),
 ('1-5', 2): dict(
  beats=[('The division method finds square roots of large numbers: pair the digits from the right, find the largest square that fits the first pair, subtract, bring down the next pair and double the quotient. With a calculator, use the square root key. For decimals pair the digits from the decimal point, and for a fraction take the root of the top and the bottom.',
          'Other ways to find roots', ['prime factors: pair equal factors', 'division method: pair digits', 'calculator: √ key', '√(9/16) = 3/4']),
         ('A number that is not a perfect square has a square root that never ends. We estimate it between two whole numbers: √20 is between 4 and 5 because 16 < 20 < 25, and it is about 4.47. A calculator gives √20 = 4.472 …',
          'Estimating roots', ['16 < 20 < 25', '4 < √20 < 5', '√20 ≈ 4.47', 'not a whole number'])],
  revs=[('ul', 'How do we find square roots?', ['By <b>prime factors</b>: pair the equal factors and take one of each pair.', 'By the <b>division method</b> or with a calculator.', '√(a/b) = √a ÷ √b; <b>estimate</b> if it is not a perfect square.'], False)],
  prac=[('Find √196. Type the number.', '14', '14 × 14 = 196.', ['14'])],
  quiz=[('m', '√0.64 =', '0.8', ['0.08', '8', '0.32']), ('t', '√20 lies between 4 and 5.', True)]),
 ('1-5', 3): dict(
  beats=[('Squares and roots solve real problems. The area of a square floor is 144 m², so its side is √144 = 12 m. The diagonal of a square field is longer than its side. Pythagoras uses squares: a² + b² = c². Always check that your answer has the right unit, such as m for a length and m² for an area.',
          'Squares in real life', ['area 144 m² → side √144', 'side = 12 m', 'length in m, area in m²', 'link: a² + b² = c²'])],
  revs=[('ul', 'Where do we use squares and square roots?', ['Finding the <b>side of a square</b> from its area.', 'Finding the <b>area</b> from the side.', 'In <b>Pythagoras</b>: a² + b² = c².'], False)],
  prac=[('A square has area 144 m². Find its side in metres.', '12', '√144.', ['12'])],
  quiz=[('m', 'The side of a square of area 81 cm² is:', '9 cm', ['9 cm²', '40.5 cm', '81 cm']), ('t', 'The unit of an area is square units.', True)]),
}

GLOSS = {
 '1-1': [('Natural numbers', 'The counting numbers 1, 2, 3, …'), ('Expanded form', 'A number written as the sum of the total values of its digits.')],
 '1-2': [('Prime factor', 'A factor that is a prime number.'), ('Index', 'The small raised number that shows how many times a factor is multiplied, as in 2³.')],
 '1-3': [('Equivalent fractions', 'Fractions that have the same value, such as 1/2 and 3/6.'), ('Improper fraction', 'A fraction whose numerator is bigger than its denominator.')],
 '1-4': [('Decimal place', 'The position of a digit after the decimal point.')],
 '1-5': [('Perfect square', 'A number that is the square of a whole number, such as 49.')],
}
