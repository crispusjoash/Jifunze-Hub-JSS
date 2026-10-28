"""Worked examples for Grade 9 Mathematics, strand 1 (Numbers). WORKED[(module id, topic number)] = [(question, [(line, why) ...], answer)]
Three examples per topic, from a light one to a slightly trickier one."""
WORKED = {}

# ---------------- 1.1 Integers
WORKED[('1-1', 1)] = [
 ('Work out (a) 8 + (−3) (b) −5 + (−4) (c) −6 + 9', [('(a) 8 + (−3) = 8 − 3 = 5', 'Adding a negative is the same as subtracting.'), ('(b) −5 + (−4) = −9', 'Two negatives: add the sizes and keep the minus.'), ('(c) −6 + 9 = 3', 'Different signs: subtract the sizes, keep the sign of the larger, which is positive.')], '5, −9 and 3'),
 ('Work out (a) 5 − (−3) (b) −4 − 6 (c) −7 − (−2)', [('(a) 5 − (−3) = 5 + 3 = 8', 'Minus a negative becomes plus.'), ('(b) −4 − 6 = −10', 'Move 6 more to the left of −4.'), ('(c) −7 − (−2) = −7 + 2 = −5', 'Change the double sign to plus, then add.')], '8, −10 and −5'),
 ('Work out (a) (−6) × 4 (b) (−5) × (−3) (c) (−36) ÷ 9 (d) (−24) ÷ (−6)', [('(a) (−6) × 4 = −24', 'Unlike signs give a negative.'), ('(b) (−5) × (−3) = 15', 'Like signs give a positive.'), ('(c) (−36) ÷ 9 = −4', 'Unlike signs give a negative.'), ('(d) (−24) ÷ (−6) = 4', 'Like signs give a positive.')], '−24, 15, −4 and 4')]
WORKED[('1-1', 2)] = [
 ('Work out 12 + 3 × (−2)', [('3 × (−2) = −6', 'Multiply first (BODMAS).'), ('12 + (−6) = 12 − 6', 'Then add.'), ('= 6', 'Subtract.')], '6'),
 ('Work out −8 + (−3) × (−4) − 10 ÷ (−2)', [('(−3) × (−4) = 12', 'Multiplication first.'), ('10 ÷ (−2) = −5', 'Then the division.'), ('−8 + 12 − (−5) = −8 + 12 + 5', 'Rewrite with the working.'), ('= 9', 'Add from left to right.')], '9'),
 ('Work out (−5 + 2) × (6 − 10) ÷ (−3)', [('−5 + 2 = −3', 'Brackets first.'), ('6 − 10 = −4', 'The second bracket.'), ('(−3) × (−4) = 12', 'Multiply.'), ('12 ÷ (−3) = −4', 'Then divide.')], '−4')]
WORKED[('1-1', 3)] = [
 ('At night the temperature in Nakuru is −4 °C. By midday it has risen by 11 °C. What is the midday temperature?', [('Start at −4 and rise by 11', 'A rise means add.'), ('−4 + 11', 'Write the sum.'), ('= 7', 'Different signs: 11 − 4 = 7, positive.')], '7 °C'),
 ('Wanjiru has Ksh 1 200 in her account. She withdraws Ksh 1 500 and later deposits Ksh 800. Find the balance after each step.', [('After withdrawing: 1 200 − 1 500 = −300', 'A negative balance means an overdraft.'), ('After depositing: −300 + 800', 'Add the deposit.'), ('= 500', 'Balance now Ksh 500.')], 'Overdraft of Ksh 300, then Ksh 500'),
 ('The temperature at 6 pm is 5 °C and it falls by 3 °C every hour. What is the temperature after 4 hours?', [('Change per hour = −3', 'A fall is negative.'), ('Change in 4 hours = 4 × (−3) = −12', 'Multiply.'), ('Temperature = 5 + (−12)', 'Start plus the change.'), ('= −7', 'Subtract the sizes: 12 − 5 = 7, negative.')], '−7 °C')]

# ---------------- 1.2 Cubes and cube roots
WORKED[('1-2', 1)] = [
 ('Find the cube of 4.', [('4³ = 4 × 4 × 4', 'Multiply the number by itself three times.'), ('4 × 4 = 16', 'First two fours.'), ('16 × 4 = 64', 'Then the third four.')], '64'),
 ('Work out (−3)³.', [('(−3)³ = (−3) × (−3) × (−3)', 'Write out the multiplication.'), ('(−3) × (−3) = 9', 'Two negatives give a positive.'), ('9 × (−3) = −27', 'Positive times negative is negative.')], '−27'),
 ('Work out (a) (2/3)³ (b) 1.5³', [('(a) (2/3)³ = 2³/3³', 'Cube the top and the bottom.'), ('= 8/27', '2³ = 8 and 3³ = 27.'), ('(b) 1.5³ = 1.5 × 1.5 × 1.5', 'Decimals multiply the same way.'), ('1.5 × 1.5 = 2.25; 2.25 × 1.5 = 3.375', 'Two steps.')], '8/27 and 3.375')]
WORKED[('1-2', 2)] = [
 ('Use tables to find the cube of 1.2.', [('Find row 1.2 in the table of cubes', 'Rows give the first two figures.'), ('Read the value under column 0', 'No extra digit.'), ('1.2³ = 1.728', 'The value in the table.')], '1.728'),
 ('Use tables to find the cube of 2.5.', [('Row 2.5, column 0', 'Locate the entry.'), ('2.5³ = 15.625', 'The exact value.'), ('Rounded to 4 significant figures: 15.63', 'Tables give four figures.')], '15.63'),
 ('Use tables to find the cube of 25.', [('25 = 2.5 × 10', 'Write it as a number between 1 and 10 times 10.'), ('25³ = 2.5³ × 10³', 'Cube both parts.'), ('= 15.63 × 1 000', 'Cube of 2.5 from tables; 10³ = 1 000.'), ('= 15 630', 'Multiply.')], '15 630')]
WORKED[('1-2', 3)] = [
 ('Find the cube root of 216 by factors.', [('216 = 2 × 2 × 2 × 3 × 3 × 3', 'Divide by primes: 216, 108, 54, 27, 9, 3.'), ('Group in threes: (2 × 2 × 2) × (3 × 3 × 3)', 'Each group of three equal factors gives one.'), ('∛216 = 2 × 3 = 6', 'Take one factor from each group.')], '6'),
 ('Find ∛1 728 by factors.', [('1 728 = 2 × 2 × 2 × 2 × 2 × 2 × 3 × 3 × 3', 'Divide by 2 six times, then by 3 three times.'), ('Groups: (2 × 2 × 2) × (2 × 2 × 2) × (3 × 3 × 3)', 'Three groups of three.'), ('∛1 728 = 2 × 2 × 3 = 12', 'One factor from each group.')], '12'),
 ('Find (a) ∛(−343) (b) ∛(27/64)', [('343 = 7 × 7 × 7, so ∛343 = 7', 'Factor first.'), ('A negative cube root is negative: ∛(−343) = −7', 'A cube keeps the sign.'), ('∛27 = 3 and ∛64 = 4', 'Take the roots of top and bottom.'), ('∛(27/64) = 3/4', 'Put them together.')], '−7 and 3/4')]
WORKED[('1-2', 4)] = [
 ('Use tables to find the cube root of 20.', [('20 lies between 10 and 100', 'Pick the right table of cube roots.'), ('Read the entry for 20 in that table', 'Row 20.'), ('∛20 = 2.714', 'The tabulated value.')], '2.714'),
 ('Use tables to find the cube root of 5.', [('5 lies between 1 and 10', 'Use the table for numbers from 1 to 10.'), ('Row 5.0', 'Locate the entry.'), ('∛5 = 1.710', 'The tabulated value.')], '1.710'),
 ('Use tables to find the cube root of 2 000.', [('2 000 = 2 × 1 000', 'Make the number 1 000 times a smaller one.'), ('∛2 000 = ∛2 × ∛1 000', 'Split the root.'), ('= 1.260 × 10', '∛2 = 1.260 from tables and ∛1 000 = 10.'), ('= 12.60', 'Multiply.')], '12.60')]
WORKED[('1-2', 5)] = [
 ('Find the volume of a cubic box of side 7 cm.', [('Volume of a cube = side³', 'Formula.'), ('= 7 × 7 × 7', 'Substitute.'), ('= 343 cm³', 'Multiply.')], '343 cm³'),
 ('A cube has volume 512 cm³. Find the length of one side.', [('side³ = 512', 'Volume is side cubed.'), ('512 = 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2', 'Factor.'), ('side = 2 × 2 × 2 = 8', 'Cube root: one factor from each group of three.')], '8 cm'),
 ('A cubic tank has sides 1.2 m. How many litres of water can it hold? (1 m³ = 1 000 litres)', [('Volume = 1.2³', 'Cube the side.'), ('= 1.728 m³', 'From tables or multiplication.'), ('Litres = 1.728 × 1 000', 'Convert m³ to litres.'), ('= 1 728', 'Multiply.')], '1 728 litres')]

# ---------------- 1.3 Indices and logarithms
WORKED[('1-3', 1)] = [
 ('Write 8 and 81 in index form.', [('8 = 2 × 2 × 2', 'Break it into equal factors.'), ('8 = 2³', 'Three twos.'), ('81 = 3 × 3 × 3 × 3 = 3⁴', 'Four threes.')], '8 = 2³ and 81 = 3⁴'),
 ('Write 2 × 2 × 3 × 3 × 3 in index form and find its value.', [('2 × 2 = 2²', 'Two twos.'), ('3 × 3 × 3 = 3³', 'Three threes.'), ('Index form: 2² × 3³', 'Join them.'), ('= 4 × 27 = 108', 'Value.')], '2² × 3³ = 108'),
 ('Write 200 as a product of prime factors in index form.', [('200 ÷ 2 = 100; 100 ÷ 2 = 50; 50 ÷ 2 = 25', 'Three twos.'), ('25 ÷ 5 = 5; 5 ÷ 5 = 1', 'Two fives.'), ('200 = 2 × 2 × 2 × 5 × 5', 'All the factors.'), ('200 = 2³ × 5²', 'Index form.')], '2³ × 5²')]
WORKED[('1-3', 2)] = [
 ('Show that 2³ × 2⁴ = 2⁷.', [('2³ = 2 × 2 × 2 and 2⁴ = 2 × 2 × 2 × 2', 'Expand both.'), ('2³ × 2⁴ = 2 × 2 × 2 × 2 × 2 × 2 × 2', 'Seven twos in all.'), ('= 2⁷', 'So 3 + 4 = 7: add the indices when multiplying.')], '2⁷ (a^m × a^n = a^(m+n))'),
 ('Simplify (a) 5⁶ ÷ 5² (b) (3²)³', [('(a) 5⁶ ÷ 5² = 5^(6 − 2)', 'Subtract the indices when dividing.'), ('= 5⁴', 'Result.'), ('(b) (3²)³ = 3² × 3² × 3²', 'A power of a power.'), ('= 3⁶', 'Multiply the indices: 2 × 3 = 6.')], '5⁴ and 3⁶'),
 ('Show that any number to the power 0 is 1, using 7³ ÷ 7³.', [('7³ ÷ 7³ = 1', 'Anything divided by itself is 1.'), ('7³ ÷ 7³ = 7^(3 − 3) = 7⁰', 'The law for dividing.'), ('So 7⁰ = 1', 'Both equal the same thing.')], '7⁰ = 1')]
WORKED[('1-3', 3)] = [
 ('Simplify 2⁵ × 2³ ÷ 2⁴ and find its value.', [('2⁵ × 2³ = 2^(5 + 3) = 2⁸', 'Add when multiplying.'), ('2⁸ ÷ 2⁴ = 2^(8 − 4) = 2⁴', 'Subtract when dividing.'), ('2⁴ = 16', 'Evaluate.')], '16'),
 ('Simplify (3²)³ × 3⁻⁴.', [('(3²)³ = 3⁶', 'Multiply the indices.'), ('3⁶ × 3⁻⁴ = 3^(6 − 4)', 'Add the indices 6 and −4.'), ('= 3² = 9', 'Evaluate.')], '9'),
 ('Solve (a) 2ˣ = 32 (b) 3^(x + 1) = 81', [('(a) 32 = 2⁵, so 2ˣ = 2⁵', 'Write both sides with base 2.'), ('x = 5', 'Equal bases, so equal indices.'), ('(b) 81 = 3⁴, so x + 1 = 4', 'Write 81 as a power of 3.'), ('x = 3', 'Subtract 1.')], 'x = 5 and x = 3')]
WORKED[('1-3', 4)] = [
 ('Write 1 000 and 0.001 as powers of 10 and state their common logarithms.', [('1 000 = 10³, so log 1 000 = 3', 'The index is the logarithm.'), ('0.001 = 1/1 000 = 10⁻³', 'A negative index for a small number.'), ('log 0.001 = −3', 'The index again.')], '3 and −3'),
 ('Given log 2 = 0.3010, find log 20 and log 200.', [('20 = 2 × 10', 'Split off a power of 10.'), ('log 20 = log 2 + log 10 = 0.3010 + 1', 'log 10 = 1.'), ('= 1.3010', 'Add.'), ('log 200 = 0.3010 + 2 = 2.3010', 'log 100 = 2.')], '1.3010 and 2.3010'),
 ('If log x = 2.3010 and log 2 = 0.3010, find x.', [('2.3010 = 2 + 0.3010', 'Split into whole and decimal parts.'), ('= log 100 + log 2', 'log 100 = 2.'), ('= log (100 × 2) = log 200', 'Adding logs means multiplying numbers.'), ('x = 200', 'The number whose log is 2.3010.')], '200')]

# ---------------- 1.4 Compound proportions and rates of work
WORKED[('1-4', 1)] = [
 ('Share Ksh 6 000 between Atieno and Baraka in the ratio 2 : 3.', [('Total parts = 2 + 3 = 5', 'Add the ratio parts.'), ('1 part = 6 000 ÷ 5 = 1 200', 'Value of one part.'), ('Atieno = 2 × 1 200 = 2 400', 'Her parts.'), ('Baraka = 3 × 1 200 = 3 600', 'His parts.')], 'Ksh 2 400 and Ksh 3 600'),
 ('Divide 90 kg of maize in the ratio 1 : 2 : 3.', [('Total parts = 1 + 2 + 3 = 6', 'Add.'), ('1 part = 90 ÷ 6 = 15 kg', 'One part.'), ('Shares: 1 × 15, 2 × 15, 3 × 15', 'Multiply each ratio number.'), ('= 15 kg, 30 kg, 45 kg', 'Check: they add to 90.')], '15 kg, 30 kg and 45 kg'),
 ('Money is shared in the ratio 2 : 3 : 5. The difference between the largest and smallest shares is Ksh 1 500. Find the total.', [('Largest − smallest = 5 − 2 = 3 parts', 'Parts that make the difference.'), ('3 parts = 1 500, so 1 part = 500', 'Divide.'), ('Total parts = 2 + 3 + 5 = 10', 'All the parts.'), ('Total = 10 × 500 = 5 000', 'Multiply.')], 'Ksh 5 000')]
WORKED[('1-4', 2)] = [
 ('A : B = 1 : 2 and B : C = 3 : 4. Find A : B : C.', [('Make the B parts equal: the LCM of 2 and 3 is 6', 'B must be the same in both ratios.'), ('A : B = 1 : 2 = 3 : 6', 'Multiply by 3.'), ('B : C = 3 : 4 = 6 : 8', 'Multiply by 2.'), ('A : B : C = 3 : 6 : 8', 'Join the ratios.')], '3 : 6 : 8'),
 ('a : b = 2 : 3 and b : c = 4 : 5. Find a : b : c.', [('LCM of 3 and 4 is 12', 'Make b equal.'), ('a : b = 2 : 3 = 8 : 12', 'Multiply by 4.'), ('b : c = 4 : 5 = 12 : 15', 'Multiply by 3.'), ('a : b : c = 8 : 12 : 15', 'Join.')], '8 : 12 : 15'),
 ('x : y = 3 : 4 and y : z = 6 : 7. Share Ksh 3 500 in the ratio x : y : z.', [('LCM of 4 and 6 is 12', 'Make y equal.'), ('x : y = 9 : 12 and y : z = 12 : 14', 'Multiply by 3 and by 2.'), ('x : y : z = 9 : 12 : 14, total 35 parts', 'Add the parts.'), ('1 part = 3 500 ÷ 35 = 100', 'One part.'), ('Shares: 900, 1 200 and 1 400', 'Multiply each by 100.')], 'Ksh 900, Ksh 1 200 and Ksh 1 400')]
WORKED[('1-4', 3)] = [
 ('Find c if 4 : 6 = 6 : c are in continued proportion.', [('4 : 6 = 6 : c means 4/6 = 6/c', 'Write as fractions.'), ('4 × c = 6 × 6', 'Cross multiply.'), ('c = 36 ÷ 4 = 9', 'Divide.')], 'c = 9'),
 ('Find the mean proportional x between 4 and 9, that is 4 : x = x : 9.', [('4/x = x/9', 'Write as fractions.'), ('x² = 4 × 9 = 36', 'Cross multiply.'), ('x = 6', 'Square root of 36.')], 'x = 6'),
 ('The numbers 3, 6 and c are in continued proportion. Find c and the ratio 3 : 6 : c in simplest form.', [('3 : 6 = 6 : c', 'Continued proportion.'), ('3c = 36, so c = 12', 'Cross multiply and divide.'), ('3 : 6 : 12', 'The three numbers.'), ('= 1 : 2 : 4', 'Divide by 3.')], 'c = 12; ratio 1 : 2 : 4')]
WORKED[('1-4', 4)] = [
 ('4 men dig a trench in 6 days. How long will 3 men take, working at the same rate?', [('Fewer men, more days: inverse proportion', 'Reason about the change.'), ('Days = 6 × 4/3', 'Multiply by the ratio of men, larger over smaller.'), ('= 8', 'Calculate.')], '8 days'),
 ('8 pumps fill 3 tanks in 6 hours. How long do 4 pumps take to fill 2 tanks?', [('Fewer pumps: more time, so multiply by 8/4', 'Inverse proportion for the pumps.'), ('Fewer tanks: less time, so multiply by 2/3', 'Direct proportion for the tanks.'), ('Hours = 6 × 8/4 × 2/3', 'Combine the ratios.'), ('= 6 × 2 × 2/3 = 8', 'Calculate.')], '8 hours'),
 ('12 men build 6 houses in 30 days. How many days do 15 men need to build 10 houses?', [('More men: fewer days, so multiply by 12/15', 'Inverse for the men.'), ('More houses: more days, so multiply by 10/6', 'Direct for the houses.'), ('Days = 30 × 12/15 × 10/6', 'Combine.'), ('= 30 × 0.8 × 1.6667 = 40', 'Calculate: (30 × 12 × 10) ÷ (15 × 6) = 3 600 ÷ 90.')], '40 days')]
WORKED[('1-4', 5)] = [
 ('Juma can do a job in 6 days and Kamau in 3 days. How long do they take together?', [('Juma in 1 day = 1/6 of the job', 'Rate per day.'), ('Kamau in 1 day = 1/3 of the job', 'Rate per day.'), ('Together in 1 day = 1/6 + 1/3 = 1/2', 'Add the rates.'), ('Days = 1 ÷ 1/2 = 2', 'Invert the combined rate.')], '2 days'),
 ('One pipe fills a tank in 4 hours and another in 12 hours. How long do both take together?', [('In 1 hour: 1/4 + 1/12', 'Add the parts filled per hour.'), ('= 3/12 + 1/12 = 4/12 = 1/3', 'Common denominator.'), ('Time = 1 ÷ 1/3 = 3', 'Invert.')], '3 hours'),
 ('A tap fills a tank in 6 hours but a leak empties it in 12 hours. How long does it take to fill the tank with both working?', [('Tap fills 1/6 per hour', 'Rate in.'), ('Leak empties 1/12 per hour', 'Rate out.'), ('Net rate = 1/6 − 1/12 = 2/12 − 1/12 = 1/12', 'Subtract the leak.'), ('Time = 12 hours', 'Invert.')], '12 hours')]
