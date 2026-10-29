"""Grade 7 Mathematics 1.1 Whole Numbers (KICD design: 20 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '1-1', 'Whole Numbers'
KIQ = ['Why do we write numbers in words and symbols?', 'Where do we use whole numbers in real life?']
OUT = [('a', 'Use place value and total value of digits up to hundreds of millions'), ('b', 'Read and write numbers in symbols and in words'), ('c', 'Round off numbers to the nearest hundreds up to millions'), ('d', 'Classify natural numbers as even, odd and prime'), ('e', 'Apply operations of whole numbers and work with number sequences')]
GLOSS = [('Place value', 'The value a digit has because of where it stands in a number, such as ones, tens or hundreds.'), ('Total value', 'The place value of a digit multiplied by the digit itself.'), ('Rounding off', 'Changing a number to a nearby, simpler number such as the nearest hundred.'), ('Prime number', 'A number with exactly two factors, 1 and itself, such as 2, 3, 5, 7.'),
         ('Sequence', 'A list of numbers that follow a rule.'), ('Cheque', 'A paper that tells a bank to pay a sum of money, with the amount written in words and in figures.')]
T = [
 dict(name='Place Value and Total Value',
  beats=[('Every digit in a number has a place value. From the right the places are ones, tens, hundreds, thousands, ten thousands, hundred thousands, millions, ten millions and hundred millions. In 4 592 360 the digit 5 is in the hundred thousands place, so its place value is 100 000.', 'Place value', ['ones, tens, hundreds', 'thousands, millions', 'hundred millions', '4 592 360: 5 is 100 000']),
         ('Total value is the digit times its place value. In 4 592 360 the digit 9 is in the ten thousands place, so its total value is 9 × 10 000 = 90 000. The digit 2 has total value 2 × 1 000 = 2 000. A number is the sum of the total values of its digits.', 'Total value', ['total = digit × place value', '9 × 10 000 = 90 000', '2 × 1 000 = 2 000', 'add all total values'])],
  prac=[('What is the place value of 7 in 3 705 218?', '100 000', '7 is in the hundred thousands place.', ['100 000']), ('Find the total value of 6 in 2 640 000.', '600 000', '6 × 100 000.', ['600 000']), ('Find the total value of 8 in 58 304.', '8 000', '8 is in the thousands place.', ['8 000']), ('What is the place value of 3 in 83 000 000?', '1 000 000', '3 is in the millions place.', ['1 000 000'])],
  rev=('ul', 'How do we use place value and total value?', ['<b>Place value</b> is the value of the place a digit stands in: ones, tens, hundreds, thousands...', '<b>Total value</b> = digit × place value.', 'Example: in 4 592 360 the 9 has place value 10 000 and total value 90 000.'], True),
  ex=('Write the total value of each digit in 5 204 (4 marks)', '5 000, 200, 0 and 4.'),
  quiz=[('m', 'The place value of 4 in 54 321 is:', '1 000', ['4', '4 000', '10 000']), ('m', 'The total value of 7 in 370 000 is:', '70 000', ['7', '7 000', '700 000']), ('t', 'Total value is the digit multiplied by its place value.', True)]),
 dict(name='Reading and Writing Numbers',
  beats=[('To read a large number, group the digits in threes from the right and say each group with its name. 3 450 207 is read three million, four hundred and fifty thousand, two hundred and seven. We write it in symbols with a small space between groups.', 'Words and symbols', ['3 450 207', '3 million', '450 thousand', '207']),
         ('A cheque has the amount in words and in figures, and they must match. For 24 500 shillings we write twenty-four thousand, five hundred shillings only. Writing the words carefully stops anyone changing the amount.', 'Writing a cheque', ['Sh 24 500', 'twenty-four thousand', 'five hundred only', 'words must match figures'])],
  prac=[('Write 8 000 050 in words. Type the word after eight million.', 'fifty', '8 million and fifty.', ['eight million and fifty']), ('Write in figures: five million, two hundred thousand.', '5 200 000', '5 million + 200 thousand.', ['5 200 000']), ('Write in figures: forty thousand and seven.', '40 007', 'No hundreds, tens.', ['40 007']), ('How many digits are in one hundred million?', '9', '1 followed by 8 zeros.', ['9'])],
  rev=('ul', 'How do we read and write whole numbers?', ['Group the digits in <b>threes from the right</b>.', 'Say each group with its name: millions, thousands, ones.', 'On a <b>cheque</b> the words and the figures must match.'], False),
  ex=('Write 6 030 400 in words. (2 marks)', 'Six million, thirty thousand, four hundred.'),
  quiz=[('m', '2 500 000 in words is:', 'two million, five hundred thousand', ['twenty-five thousand', 'two million, fifty thousand', 'two hundred and fifty thousand']), ('m', 'Fifteen thousand and two in figures is:', '15 002', ['15 200', '1 502', '150 002']), ('t', 'The words and the figures on a cheque must match.', True)]),
 dict(name='Rounding Off Numbers',
  beats=[('To round off, find the place you want, then look at the digit to its right. If that digit is 5 or more, add 1 to the digit you keep. If it is less than 5, leave it. Everything after becomes zero. 6 482 to the nearest hundred is 6 500.', 'Rounding rule', ['look at the next digit', '5 or more: round up', 'less than 5: keep', '6 482 → 6 500']),
         ('Round 3 457 891 to the nearest thousand: the thousands digit is 7 and the next digit is 8, so round up to 3 458 000. To the nearest million: the millions digit is 3 and the next digit is 4, so it stays 3 000 000.', 'Larger numbers', ['3 457 891', 'nearest thousand: 3 458 000', 'nearest million: 3 000 000', 'use a place value chart'])],
  prac=[('Round 7 846 to the nearest hundred.', '7 800', 'Next digit is 4.', ['7 800']), ('Round 56 700 to the nearest thousand.', '57 000', 'Next digit is 7.', ['57 000']), ('Round 2 489 000 to the nearest million.', '2 000 000', 'Next digit is 4.', ['2 000 000']), ('Round 8 650 000 to the nearest million.', '9 000 000', 'Next digit is 6.', ['9 000 000'])],
  rev=('ul', 'How do we round off numbers?', ['Choose the <b>place</b> to round to.', 'Look at the <b>next digit</b>: 5 or more rounds up, less than 5 stays.', 'Replace the digits after it with <b>zeros</b>.'], False),
  ex=('Round 4 372 569 to the nearest hundred thousand. (2 marks)', '4 400 000.'),
  quiz=[('m', '8 350 rounded to the nearest hundred is:', '8 400', ['8 300', '8 000', '9 000']), ('m', '46 499 rounded to the nearest thousand is:', '46 000', ['47 000', '46 500', '45 000']), ('t', 'When the next digit is 4 we round up.', False)]),
 dict(name='Even, Odd and Prime Numbers',
  beats=[('Even numbers can be shared into two equal groups, and they end in 0, 2, 4, 6 or 8. Odd numbers end in 1, 3, 5, 7 or 9. A prime number has exactly two factors: 1 and itself. The prime numbers begin 2, 3, 5, 7, 11, 13, 17, 19, 23.', 'Classifying numbers', ['even: ends 0 2 4 6 8', 'odd: ends 1 3 5 7 9', 'prime: two factors only', '2, 3, 5, 7, 11, 13']),
         ('The number 2 is the only even prime. The number 1 is not prime because it has only one factor. A number with more than two factors, like 9 or 15, is composite. We can find primes below 50 by crossing out the multiples of 2, 3, 5 and 7.', 'Special cases', ['2 is the only even prime', '1 is not prime', '9 and 15 are composite', 'sieve: cross out multiples'])],
  prac=[('Is 57 prime? Type yes or no.', 'no', '57 = 3 × 19.', ['no']), ('How many prime numbers are there between 1 and 20?', '8', '2, 3, 5, 7, 11, 13, 17, 19.', ['8']), ('Which is the only even prime number?', '2', 'It has two factors, 1 and 2.', ['2']), ('Is 51 odd or even?', 'odd', 'It ends in 1.', ['odd'])],
  rev=('tb', 'How are whole numbers classified?', ['Kind', 'Meaning', 'Examples'], [['Even', 'Divisible by 2', '2, 4, 6, 80'], ['Odd', 'Not divisible by 2', '1, 3, 5, 77'], ['Prime', 'Exactly two factors', '2, 3, 5, 7, 11'], ['Composite', 'More than two factors', '4, 9, 15, 21']], False),
  ex=('List all the prime numbers between 10 and 30. (3 marks)', '11, 13, 17, 19, 23, 29.'),
  quiz=[('m', 'Which number is prime?', '13', ['15', '21', '27']), ('m', 'Which is an odd number?', '2 345', ['2 346', '2 350', '2 348']), ('t', '1 is a prime number.', False)]),
 dict(name='Operations and Number Sequences',
  beats=[('When a calculation has several operations we follow the order: brackets first, then division and multiplication, then addition and subtraction from left to right. So 3 + 4 × 5 is 3 + 20 = 23, not 35. Digital devices such as calculators follow the same order.', 'Order of operations', ['brackets first', '× and ÷ before + and −', '3 + 4 × 5 = 23', 'then left to right']),
         ('A number sequence follows a rule. In 4, 9, 14, 19 we add 5 each time, so the next number is 24. In 2, 6, 18, 54 we multiply by 3, so the next is 162. To create a sequence, pick a start and a rule, for example start at 100 and subtract 8.', 'Sequences', ['4, 9, 14, 19: add 5', 'next number: 24', '2, 6, 18, 54: × 3', 'start + rule = sequence'])],
  prac=[('Work out 8 + 6 × 3.', '26', 'Multiply first: 18.', ['6 × 3 = 18', '8 + 18 = 26']), ('Work out 40 − 12 ÷ 4.', '37', '12 ÷ 4 = 3.', ['12 ÷ 4 = 3', '40 − 3 = 37']), ('What is the next number in 7, 14, 21, 28?', '35', 'Add 7.', ['35']), ('What is the next number in 100, 92, 84, 76?', '68', 'Subtract 8.', ['68'])],
  rev=('ul', 'How do we apply operations and sequences?', ['Do <b>brackets</b> first, then <b>× and ÷</b>, then <b>+ and −</b>.', 'A <b>sequence</b> follows a rule such as add 5 or multiply by 3.', 'Find the rule by looking at the <b>difference</b> or <b>ratio</b> between neighbours.'], True),
  ex=('Work out (12 + 8) ÷ 4 + 3 × 5. (3 marks)', '20 ÷ 4 + 15 = 5 + 15 = 20.'),
  worked=[('A shopkeeper buys 12 packets of sugar at Sh 160 each and sells them all at Sh 200 each. Find the profit.', [('Cost: 12 × 160', 'Multiply the number of packets by the cost.'), ('= 1 920', 'The cost is Sh 1 920.'), ('Sales: 12 × 200 = 2 400', 'Multiply by the selling price.'), ('Profit: 2 400 − 1 920', 'Sales minus cost.'), ('= 480', 'The profit.')], 'Sh 480'),
          ('Find the next two numbers in the sequence 3, 8, 13, 18.', [('Differences: 8 − 3 = 5', 'Find the rule.'), ('13 − 8 = 5 and 18 − 13 = 5', 'The rule is to add 5.'), ('18 + 5 = 23', 'The next number.'), ('23 + 5 = 28', 'And the next.')], '23 and 28'),
          ('Work out 5 + 3 × (10 − 4).', [('Brackets: 10 − 4 = 6', 'Start with the bracket.'), ('Multiply: 3 × 6 = 18', 'Multiplication before addition.'), ('Add: 5 + 18', 'Last step.'), ('= 23', 'The answer.')], '23')],
  quiz=[('m', '6 + 2 × 5 =', '16', ['40', '30', '26']), ('m', 'The next number in 5, 10, 20, 40 is:', '80', ['50', '60', '45']), ('t', 'Multiplication is done before addition.', True)])
]
GAME = [('The value a digit has by its position', 'place value'), ('A number with exactly two factors', 'prime number'), ('A list of numbers that follow a rule', 'sequence'), ('Changing a number to the nearest hundred, for example', 'rounding off')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
