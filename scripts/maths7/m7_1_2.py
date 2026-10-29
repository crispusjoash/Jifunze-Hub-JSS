"""Grade 7 Mathematics 1.2 Factors (KICD design: 7 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '1-2', 'Factors'
KIQ = ['Why do we find factors of numbers?', 'Where do we use factors, GCD and LCM in real life?']
OUT = [('a', 'Test divisibility of numbers by 2, 3, 4, 5, 6, 8, 9, 10 and 11'), ('b', 'Express composite numbers as a product of prime factors'), ('c', 'Work out the GCD and the LCM of numbers'), ('d', 'Apply the GCD and the LCM in real life situations')]
GLOSS = [('Factor', 'A number that divides another number exactly.'), ('Divisible', 'A number is divisible by another when it divides with no remainder.'), ('Prime factor', 'A factor that is a prime number.'), ('GCD', 'The Greatest Common Divisor: the largest number that divides all the given numbers.'), ('LCM', 'The Least Common Multiple: the smallest number that all the given numbers divide into.'), ('Factor tree', 'A diagram that splits a number into smaller factors until only primes are left.')]
T = [
 dict(name='Divisibility Tests',
  beats=[('A number is divisible by 2 if it ends in 0, 2, 4, 6 or 8. By 5 if it ends in 0 or 5. By 10 if it ends in 0. By 3 if the sum of its digits is divisible by 3. By 9 if the digit sum is divisible by 9. For example 462 has digit sum 12, so it is divisible by 3 but not by 9.', 'Easy tests', ['2: last digit even', '5: ends 0 or 5', '3: digit sum ÷ 3', '9: digit sum ÷ 9']),
         ('By 4 if the last two digits make a number divisible by 4. By 8 if the last three digits are divisible by 8. By 6 if it is divisible by both 2 and 3. By 11 if the sum of digits in odd places minus the sum in even places is 0 or divisible by 11. Example: 2 728, since 2 + 2 − (7 + 8) = −11, is divisible by 11.', 'More tests', ['4: last two digits ÷ 4', '8: last three digits ÷ 8', '6: divisible by 2 and 3', '11: alternate digit sums'])],
  prac=[('Is 3 724 divisible by 4? Type yes or no.', 'yes', 'Last two digits are 24.', ['24 ÷ 4 = 6', 'yes']), ('Is 5 217 divisible by 3? Type yes or no.', 'yes', '5 + 2 + 1 + 7 = 15.', ['15 ÷ 3 = 5', 'yes']), ('Is 1 458 divisible by 9? Type yes or no.', 'yes', '1 + 4 + 5 + 8 = 18.', ['18 ÷ 9 = 2', 'yes']), ('Is 8 723 divisible by 11? Type yes or no.', 'yes', 'Odd places 8 + 2, even places 7 + 3.', ['8 + 2 = 10', '7 + 3 = 10', '10 − 10 = 0, so yes'])],
  rev=('tb', 'How do we test if a number is divisible?', ['By', 'Test'], [['2', 'Ends in 0, 2, 4, 6, 8'], ['3', 'Digit sum divisible by 3'], ['4', 'Last two digits divisible by 4'], ['5', 'Ends in 0 or 5'], ['6', 'Divisible by 2 and 3'], ['8', 'Last three digits divisible by 8'], ['9', 'Digit sum divisible by 9'], ['10', 'Ends in 0'], ['11', 'Difference of alternate digit sums is 0 or divisible by 11']], True),
  ex=('Is 3 168 divisible by 6? Give a reason. (2 marks)', 'It is even and 3 + 1 + 6 + 8 = 18 is divisible by 3, so yes.'),
  quiz=[('m', 'Which number is divisible by 9?', '738', ['739', '742', '751']), ('m', 'A number divisible by 6 is divisible by:', '2 and 3', ['2 and 4', '3 and 9', '5 and 2']), ('t', 'A number ending in 5 is divisible by 5.', True)]),
 dict(name='Prime Factorisation',
  beats=[('Every composite number can be written as a product of prime factors. Divide by the smallest prime that works and keep going until the quotient is 1. For 60: 60 ÷ 2 = 30, 30 ÷ 2 = 15, 15 ÷ 3 = 5, 5 ÷ 5 = 1. So 60 = 2 × 2 × 3 × 5.', 'Repeated division', ['60 ÷ 2 = 30', '30 ÷ 2 = 15', '15 ÷ 3 = 5, 5 ÷ 5 = 1', '60 = 2 × 2 × 3 × 5']),
         ('A factor tree gives the same result. Split 84 into 4 × 21, then 4 into 2 × 2 and 21 into 3 × 7. The leaves of the tree are the primes 2, 2, 3, 7. We write the answer with powers: 84 = 2² × 3 × 7.', 'Factor tree', ['84 = 4 × 21', '4 = 2 × 2, 21 = 3 × 7', '84 = 2 × 2 × 3 × 7', '84 = 2² × 3 × 7'])],
  prac=[('36 = 2 × 2 × 3 × 3. How many times does 3 appear as a factor of 36?', '2', 'Count the 3s.', ['2']), ('How many prime factors (counting repeats) does 40 have?', '4', '40 = 2 × 2 × 2 × 5.', ['4']), ('What is the largest prime factor of 90?', '5', '90 = 2 × 3 × 3 × 5.', ['5']), ('What is the smallest prime factor of 91?', '7', '91 = 7 × 13.', ['7'])],
  rev=('ul', 'How do we write a number as a product of prime factors?', ['Divide repeatedly by the <b>smallest prime</b> that goes in.', 'Or draw a <b>factor tree</b> and keep splitting until only primes remain.', 'Use powers: 84 = 2² × 3 × 7.'], False),
  ex=('Express 180 as a product of prime factors. (3 marks)', '180 = 2² × 3² × 5.'),
  quiz=[('m', '24 as a product of prime factors is:', '2 × 2 × 2 × 3', ['2 × 3 × 4', '4 × 6', '2 × 12']), ('m', 'Which is a prime factor of 35?', '7', ['5 × 7', '35', '1']), ('t', 'Every composite number can be written as a product of primes.', True)]),
 dict(name='GCD and LCM',
  beats=[('The Greatest Common Divisor, GCD, of 24 and 36 is the largest number dividing both. Write each as primes: 24 = 2³ × 3 and 36 = 2² × 3². Take each common prime with the smaller power: 2² × 3 = 12. So the GCD of 24 and 36 is 12.', 'GCD', ['24 = 2³ × 3', '36 = 2² × 3²', 'common primes, smaller power', 'GCD = 2² × 3 = 12']),
         ('The Least Common Multiple, LCM, is the smallest number that both divide into. Take every prime with the larger power: 2³ × 3² = 72. So the LCM of 24 and 36 is 72. Check: 72 ÷ 24 = 3 and 72 ÷ 36 = 2.', 'LCM', ['all primes, larger power', 'LCM = 2³ × 3² = 72', '72 ÷ 24 = 3', '72 ÷ 36 = 2'])],
  prac=[('Find the GCD of 18 and 30.', '6', '18 = 2 × 3², 30 = 2 × 3 × 5.', ['6']), ('Find the LCM of 6 and 8.', '24', 'Multiples of 8: 8, 16, 24.', ['24']), ('Find the GCD of 28 and 42.', '14', '28 = 2² × 7, 42 = 2 × 3 × 7.', ['14']), ('Find the LCM of 12 and 18.', '36', '12 = 2² × 3, 18 = 2 × 3².', ['36'])],
  rev=('tb', 'How do we find the GCD and the LCM?', ['', 'GCD', 'LCM'], [['Write each number as', 'prime factors', 'prime factors'], ['Take', 'common primes only', 'every prime'], ['Power used', 'smaller', 'larger'], ['Answer for 24 and 36', '12', '72']], False),
  ex=('Find the GCD and the LCM of 45 and 60. (4 marks)', '45 = 3² × 5, 60 = 2² × 3 × 5; GCD = 3 × 5 = 15; LCM = 2² × 3² × 5 = 180.'),
  quiz=[('m', 'GCD of 12 and 18 is:', '6', ['36', '3', '2']), ('m', 'LCM of 4 and 10 is:', '20', ['40', '2', '14']), ('t', 'The LCM of two numbers is never smaller than the larger number.', True)]),
 dict(name='Applying GCD and LCM',
  beats=[('Use the GCD when we share or cut into the biggest equal groups. A teacher has 24 pencils and 36 erasers and wants identical packs with nothing left over. The most packs is the GCD of 24 and 36, which is 12 packs, each with 2 pencils and 3 erasers.', 'Using the GCD', ['24 pencils, 36 erasers', 'GCD = 12 packs', 'each: 2 pencils', 'each: 3 erasers']),
         ('Use the LCM when events repeat together. A bus leaves every 12 minutes and a matatu every 18 minutes. They leave together at 6:00 am. The next time is after the LCM of 12 and 18, which is 36 minutes, at 6:36 am.', 'Using the LCM', ['bus every 12 min', 'matatu every 18 min', 'LCM = 36 minutes', 'together again 6:36 am'])],
  prac=[('Two ropes of length 48 m and 72 m are cut into equal pieces, as long as possible. Find the length of each piece in metres.', '24', 'GCD of 48 and 72.', ['24']), ('Two lights flash every 8 s and every 12 s. After how many seconds do they flash together again?', '24', 'LCM of 8 and 12.', ['24']), ('What is the largest number of equal teams from 30 girls and 42 boys, with no one left over?', '6', 'GCD of 30 and 42.', ['6']), ('Bells ring every 15 min and every 20 min. They ring together now. After how many minutes will they ring together again?', '60', 'LCM of 15 and 20.', ['60'])],
  rev=('ul', 'Where do we use the GCD and the LCM?', ['<b>GCD</b>: sharing into the biggest equal groups or cutting equal pieces.', '<b>LCM</b>: when two repeating events happen together again.', 'Read the problem: <b>biggest equal parts</b> means GCD, <b>together again</b> means LCM.'], True),
  ex=('A farmer has 60 mangoes and 90 oranges. He packs them in the same number of fruits per bag with one kind only. Find the largest number of fruits in a bag. (3 marks)', 'GCD of 60 and 90 = 30.'),
  worked=[('Find the GCD and LCM of 20 and 30.', [('20 = 2² × 5', 'Prime factors of 20.'), ('30 = 2 × 3 × 5', 'Prime factors of 30.'), ('GCD = 2 × 5 = 10', 'Common primes, smaller powers.'), ('LCM = 2² × 3 × 5 = 60', 'All primes, larger powers.')], 'GCD = 10, LCM = 60'),
          ('Two buses start from a stage together. One returns every 40 minutes and the other every 60 minutes. When will they next be together?', [('40 = 2³ × 5', 'Prime factors.'), ('60 = 2² × 3 × 5', 'Prime factors.'), ('LCM = 2³ × 3 × 5 = 120', 'Larger powers.'), ('120 minutes = 2 hours', 'Convert.')], 'After 2 hours'),
          ('A teacher shares 32 books and 48 pens equally among the greatest number of learners with none left. How many learners?', [('32 = 2⁵', 'Prime factors.'), ('48 = 2⁴ × 3', 'Prime factors.'), ('GCD = 2⁴ = 16', 'Smaller power of 2.')], '16 learners')],
  quiz=[('m', 'Events that repeat together again use the:', 'LCM', ['GCD', 'sum', 'difference']), ('m', 'The most equal packs from 18 and 27 items is:', '9', ['18', '3', '54']), ('t', 'GCD is used to share things into the biggest equal groups.', True)])
]
GAME = [('A number that divides another exactly', 'factor'), ('Largest number dividing all given numbers', 'gcd'), ('Smallest number all given numbers divide into', 'lcm'), ('A factor that is a prime number', 'prime factor')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
