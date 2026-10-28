"""Grade 9 Mathematics real-life scenario problems, strand 1 (Numbers): 1.1 to 1.4. Step text is 'line | why'."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 1.1 Integers
WORKED[('1-1', 1)] = [
 E('Mama Mboga made a profit of Ksh 450 on Monday, a loss of Ksh 700 on Tuesday and a profit of Ksh 300 on Wednesday. Find her net result.',
   ['Profit is positive, loss is negative | Write each day as an integer.', '450 + (−700) + 300 | Add the three results.', '450 − 700 = −250 | First two days.', '−250 + 300 = 50 | Add Wednesday.'], 'A net profit of Ksh 50'),
 E('On Mt Kenya the base camp is at 12 °C and the summit at −8 °C. Find the difference in temperature.',
   ['Difference = higher − lower | Subtract.', '12 − (−8) | Substitute.', '= 12 + 8 | Minus a negative is plus.', '= 20 | Add.'], '20 °C'),
 E('Brian has a Fuliza overdraft of Ksh 300 (−300). He deposits Ksh 1 000 and then buys 4 airtime vouchers at Ksh 150 each. Find his balance.',
   ['After the deposit: −300 + 1 000 = 700 | Add the deposit.', 'Airtime = 4 × 150 = 600 | Total spent.', 'Balance = 700 − 600 | Subtract the spending.', '= 100 | Result.'], 'Ksh 100')]
WORKED[('1-1', 2)] = [
 E('A kiosk lost Ksh 120 each day for 3 days and made Ksh 200 profit each day for 5 days. One day it also paid Ksh 40 for a licence. Find the net result.',
   ['3 × (−120) + 5 × 200 − 40 | Write the expression.', '−360 + 1 000 − 40 | Multiply first.', '−360 + 1 000 = 640 | Add.', '640 − 40 = 600 | Subtract the licence.'], 'A net profit of Ksh 600'),
 E('A lift starts at floor 5. It goes down 3 floors twice and then up 4 floors. Which floor does it stop at?',
   ['5 + 2 × (−3) + 4 | Write the expression.', '5 + (−6) + 4 | Multiplication first.', '5 − 6 = −1 | Add from the left.', '−1 + 4 = 3 | Add 4.'], 'Floor 3'),
 E('At 6 pm Nakuru is 14 °C. The temperature falls 3 °C each hour for 5 hours, then rises 2 °C each hour for 2 hours. Find the final temperature.',
   ['14 + 5 × (−3) + 2 × 2 | Write the expression.', '14 − 15 + 4 | Multiply first.', '14 − 15 = −1 | Add from the left.', '−1 + 4 = 3 | Final temperature.'], '3 °C')]
WORKED[('1-1', 3)] = [
 E('A diver at Diani reef dives from the sea surface to 18 m below, then rises 7 m. Find her depth as an integer.',
   ['Below sea level is negative: −18 | Start.', 'Rising is positive: +7 | Movement.', '−18 + 7 = −11 | Add.', 'She is 11 m below the surface | Interpret.'], '−11 m'),
 E('Kamau\'s kiosk made these monthly results (Ksh): 8 000, −2 500, 6 000 and −4 000. Find the total and the average per month.',
   ['Total = 8 000 − 2 500 + 6 000 − 4 000 | Add all.', '= 7 500 | Total.', 'Average = 7 500 ÷ 4 | Divide by 4 months.', '= 1 875 | Result.'], 'Total Ksh 7 500; average Ksh 1 875'),
 E('In three league games Gor Mahia scored 5, 6 and 1 goals and conceded 8, 2 and 1. Find the total goal difference.',
   ['Game 1: 5 − 8 = −3 | Scored minus conceded.', 'Game 2: 6 − 2 = 4 | Second game.', 'Game 3: 1 − 1 = 0 | Third game.', '−3 + 4 + 0 = 1 | Add the differences.'], 'A goal difference of +1')]
WORKED[('1-1', 4)] = [
 E('A spreadsheet holds daily balances −12, 30, −7, 25 and −18 in cells A1 to A5. What does =SUM(A1:A5) give?',
   ['−12 + 30 = 18 | First two cells.', '18 + (−7) = 11 | Add the third.', '11 + 25 = 36 | Add the fourth.', '36 + (−18) = 18 | Add the last.'], '18'),
 E('Using a calculator, work out (−24) × (−5) ÷ 8. Show the key presses and the answer.',
   ['Press (−) 24 × (−) 5 = | Use the negative key, not minus.', 'The display shows 120 | Two negatives give positive.', 'Press ÷ 8 = | Divide the result.', '120 ÷ 8 = 15 | Answer.'], '15'),
 E('Cell B2 holds the maximum temperature and C2 the minimum. On Mt Kenya B2 = 3 and C2 = −6. What does =B2−C2 show?',
   ['B2 − C2 = 3 − (−6) | Substitute the cells.', '= 3 + 6 | Minus a negative is plus.', '= 9 | The temperature range.', 'On the Nairobi plains 28 − 19 = 9 as well | Check with another case.'], '9 °C')]
WORKED[('1-1', 5)] = [
 E('A bank statement shows deposits as positive and withdrawals as negative: +5 000, −1 800, −2 200, +900. Find the closing balance from an opening balance of Ksh 2 000.',
   ['Total change = 5 000 − 1 800 − 2 200 + 900 | Add all entries.', '= 1 900 | Total change.', 'Closing = 2 000 + 1 900 | Add to the opening balance.', '= 3 900 | Closing balance.'], 'Ksh 3 900'),
 E('Eldoret is 2 085 m above sea level and Kisumu is 1 131 m. Find how much higher Eldoret is. What integer shows Mombasa\'s height?',
   ['2 085 − 1 131 | Subtract the heights.', '= 954 m | The difference.', 'Mombasa is at sea level | Height 0.', 'A place below sea level is negative | The sign shows direction.'], '954 m; Mombasa is 0 m'),
 E('Explain with integers why a team with a goal difference of −4 is below a team with +2. Find the gap.',
   ['−4 is to the left of +2 on the number line | Compare.', 'Gap = 2 − (−4) | Subtract.', '= 2 + 4 = 6 | Simplify.', 'So the gap is 6 goals | Interpret.'], '6 goals')]

# ---------------- 1.2 Cubes and cube roots
WORKED[('1-2', 1)] = [
 E('A cubic water tank has sides of 1.5 m. Find its volume in m³ and in litres. (1 m³ = 1 000 litres)',
   ['Volume = 1.5³ | Cube of the side.', '1.5 × 1.5 = 2.25 | First two.', '2.25 × 1.5 = 3.375 m³ | Third.', '3.375 × 1 000 = 3 375 litres | Convert.'], '3.375 m³ = 3 375 litres'),
 E('A sugar box is a cube of side 12 cm. Find its volume.',
   ['Volume = 12³ | Cube of the side.', '12 × 12 = 144 | First two.', '144 × 12 = 1 728 | Third.', 'Volume = 1 728 cm³ | Units are cubic.'], '1 728 cm³'),
 E('A concrete block is a cube of side 0.4 m. Find the volume of one block and of 25 blocks.',
   ['0.4³ = 0.4 × 0.4 × 0.4 | Cube.', '0.4 × 0.4 = 0.16 | First two.', '0.16 × 0.4 = 0.064 m³ | One block.', '25 × 0.064 = 1.6 m³ | Twenty-five blocks.'], '0.064 m³ and 1.6 m³')]
WORKED[('1-2', 2)] = [
 E('A shop container is a cube of side 2.4 m. Use tables to find its volume.',
   ['Find 2.4 in the table of cubes | Row 2.4, column 0.', 'Cube of 2.4 = 13.824 | Table entry.', 'To 4 significant figures: 13.82 | Tables give four figures.', 'Volume = 13.82 m³ | Units.'], '13.82 m³'),
 E('A cubic storage tank has sides of 3.7 m. Use tables to find its volume.',
   ['Row 3.7, column 0 of the cubes table | Locate.', '3.7³ = 50.653 | Value.', 'Round to 4 s.f.: 50.65 | Tables.', 'Volume = 50.65 m³ | Units.'], '50.65 m³'),
 E('A small cubic cooler has sides of 0.35 m. Use tables to find its volume.',
   ['0.35 = 3.5 ÷ 10 | Move the decimal point.', '3.5³ = 42.88 (from tables) | Table entry.', '0.35³ = 42.88 ÷ 1 000 | Divide by 10³.', '= 0.04288 m³ | Result.'], '0.04288 m³')]
WORKED[('1-2', 3)] = [
 E('A cubic box holds 729 cm³ of rice. Find the length of its side using prime factors.',
   ['729 = 3 × 3 × 3 × 3 × 3 × 3 | Divide by 3 six times.', 'Groups of three: (3×3×3)(3×3×3) | Make two groups.', 'Side = 3 × 3 | One 3 from each group.', '= 9 cm | Check: 9³ = 729.'], '9 cm'),
 E('A cooler box is a cube of volume 3 375 cm³. Find its side by factors.',
   ['3 375 = 3 × 3 × 3 × 5 × 5 × 5 | Divide by 3 then 5.', 'Groups: (3×3×3)(5×5×5) | Two groups of three.', 'Side = 3 × 5 | One from each group.', '= 15 cm | Check: 15³ = 3 375.'], '15 cm'),
 E('A cube-shaped block has volume 8 000 cm³. Find the side by factors.',
   ['8 000 = 2×2×2×2×2×2×5×5×5 | Prime factors.', 'Groups: (2×2×2)(2×2×2)(5×5×5) | Three groups.', 'Side = 2 × 2 × 5 | One from each group.', '= 20 cm | Check: 20³ = 8 000.'], '20 cm')]
WORKED[('1-2', 4)] = [
 E('A cubic store has a volume of 30 m³. Use tables to find the length of one side.',
   ['Find 30 in the cube roots table | Numbers 10 to 100.', '∛30 = 3.107 | Table entry.', 'Check: 3.107³ ≈ 30 | Cube the answer.', 'Side = 3.107 m | Units.'], '3.107 m'),
 E('A cubic crate holds 75 litres. Use tables to find the length of its side. (1 litre = 1 dm³)',
   ['75 lies between 10 and 100 | Pick the table.', 'Row 75: ∛75 = 4.217 | Table entry.', 'Check: 4.217³ ≈ 75 | Cube it.', 'Side ≈ 4.217 dm = 42.17 cm | 1 litre = 1 dm³.'], '42.17 cm'),
 E('A cube has volume 0.5 m³. Use tables to find its side.',
   ['0.5 = 500 ÷ 1 000 | Make a number the table has.', '∛500 = 7.937 | Table entry.', '∛1 000 = 10 | Cube root of 1 000.', 'Side = 7.937 ÷ 10 = 0.7937 m | Divide.'], '0.7937 m')]
WORKED[('1-2', 5)] = [
 E('A cubic tank holds 27 000 litres. Find the length of its side. (1 m³ = 1 000 litres)',
   ['27 000 litres = 27 m³ | Divide by 1 000.', 'Side³ = 27 | Volume of a cube.', '27 = 3 × 3 × 3 | Factors.', 'Side = 3 m | Cube root.'], '3 m'),
 E('A box is a cube of side 40 cm. It is painted outside at Ksh 0.05 per cm². Find the cost.',
   ['One face = 40 × 40 = 1 600 cm² | Area of a square.', 'Six faces = 6 × 1 600 = 9 600 cm² | Cube has six faces.', 'Cost = 9 600 × 0.05 | Rate times area.', '= 480 | Cost in shillings.'], 'Ksh 480'),
 E('A cube of ice has side 20 cm. Ice has density 0.9 g/cm³. Find the mass.',
   ['Volume = 20³ = 8 000 cm³ | Cube the side.', 'Mass = density × volume | Formula.', '= 0.9 × 8 000 | Substitute.', '= 7 200 g = 7.2 kg | Convert.'], '7.2 kg')]
WORKED[('1-2', 6)] = [
 E('Use a calculator to find the side of a cube of volume 2 197 cm³.',
   ['Press shift then ∛ then 2197 | Cube root key.', 'The display shows 13 | Result.', 'Check: 13 × 13 × 13 = 2 197 | Cube it.', 'Side = 13 cm | Units.'], '13 cm'),
 E('In a spreadsheet, A1 to A5 hold 1, 2, 3, 4, 5 and B1 holds =A1^3 copied down to B5. What is =SUM(B1:B5)?',
   ['B column: 1, 8, 27, 64, 125 | The cubes.', '1 + 8 + 27 = 36 | First three.', '36 + 64 + 125 = 225 | All five.', '225 = 15² | The sum of cubes is a square.'], '225'),
 E('A calculator shows ∛15.625. Find the answer and explain what it means for a cube of volume 15.625 m³.',
   ['∛15.625 = 2.5 | Use the cube root key.', 'Check: 2.5 × 2.5 × 2.5 = 15.625 | Multiply.', 'Side = 2.5 m | The cube root is the side.', 'Face area = 2.5² = 6.25 m² | Extension.'], 'Side 2.5 m')]

# ---------------- 1.3 Indices and logarithms
WORKED[('1-3', 1)] = [
 E('A bacteria cell doubles every hour. Starting with 1 cell, how many are there after 10 hours? Write in index form first.',
   ['2 × 2 × ... (10 times) = 2^10 | Ten doublings.', '2^5 = 32 | Half way.', '2^10 = 32 × 32 | Square it.', '= 1 024 | Result.'], '1 024 cells'),
 E('A rumour on WhatsApp is forwarded to 3 people. Each of them forwards it to 3 more, for 4 rounds. How many receive it in round 4?',
   ['Round 4 = 3 × 3 × 3 × 3 | Four rounds.', '= 3^4 | Index form.', '3^2 = 9, so 9 × 9 | Break up.', '= 81 people | Result.'], '81 people'),
 E('A school has 360 pupils in one stream. Write 360 as a product of prime factors in index form.',
   ['360 ÷ 2 = 180; ÷ 2 = 90; ÷ 2 = 45 | Three twos.', '45 ÷ 3 = 15; ÷ 3 = 5 | Two threes.', '5 ÷ 5 = 1 | One five.', '360 = 2^3 × 3^2 × 5 | Index form.'], '2^3 × 3^2 × 5')]
WORKED[('1-3', 2)] = [
 E('A farm is 10^3 m long and 10^2 m wide. Find its area in index form.',
   ['Area = 10^3 × 10^2 | Length times width.', '= 10^(3 + 2) | Add the indices.', '= 10^5 | Index form.', '= 100 000 m² | Value.'], '10^5 m² = 100 000 m²'),
 E('A culture has 2^8 cells and 2^5 are removed in groups of 2^5. How many groups of size 2^5 are there? Use the laws.',
   ['2^8 ÷ 2^5 | Division.', '= 2^(8 − 5) | Subtract indices.', '= 2^3 | Index form.', '= 8 groups | Value.'], '8 groups'),
 E('Simplify (5^2)^3 ÷ 5^4 and give the value.',
   ['(5^2)^3 = 5^(2 × 3) = 5^6 | Multiply indices.', '5^6 ÷ 5^4 = 5^(6 − 4) | Subtract.', '= 5^2 | Index form.', '= 25 | Value.'], '25')]
WORKED[('1-3', 3)] = [
 E('Work out 2^4 × 4^2 by writing both with base 2.',
   ['4 = 2^2, so 4^2 = (2^2)^2 = 2^4 | Same base.', '2^4 × 2^4 | Rewrite.', '= 2^8 | Add indices.', '= 256 | Value.'], '256'),
 E('Solve 9^x = 27 by writing both sides with base 3.',
   ['9 = 3^2, so 9^x = 3^(2x) | Same base.', '27 = 3^3 | Same base.', '2x = 3 | Equal bases, equal indices.', 'x = 1.5 | Divide by 2.'], 'x = 1.5'),
 E('Find the value of 16^(1/2) × 8^(1/3) and of 25^(−1/2).',
   ['16^(1/2) = square root of 16 = 4 | Fractional index is a root.', '8^(1/3) = cube root of 8 = 2 | Cube root.', '4 × 2 = 8 | Multiply.', '25^(−1/2) = 1 ÷ 5 = 1/5 | Negative index is reciprocal.'], '8 and 1/5')]
WORKED[('1-3', 4)] = [
 E('The Richter scale uses powers of 10. Write 10 000 as a power of 10 and state log 10 000. Do the same for 0.01.',
   ['10 000 = 10^4, so log 10 000 = 4 | Index is the logarithm.', '0.01 = 1/100 = 10^(−2) | Negative index.', 'log 0.01 = −2 | Index again.', 'Check: 10^4 = 10 000 | Confirm.'], '4 and −2'),
 E('Given log 5 = 0.6990, find log 50 and log 5 000.',
   ['50 = 5 × 10 | Split off a power of 10.', 'log 50 = 0.6990 + 1 = 1.6990 | log 10 = 1.', '5 000 = 5 × 10^3 | Split.', 'log 5 000 = 0.6990 + 3 = 3.6990 | Add 3.'], '1.6990 and 3.6990'),
 E('If log x = 1.5441, use that log 35 = 1.5441 to find x, and find the number of digits of 35.',
   ['Same logarithm, same number | Equal logs.', 'x = 35 | Result.', 'The whole part 1 means two digits | The characteristic is digits − 1.', '35 has 2 digits | Check.'], 'x = 35')]
WORKED[('1-3', 5)] = [
 E('Use a calculator to find log 250 to 4 decimal places.',
   ['Press log 250 = | Log key.', 'The display shows 2.39794 | Calculator.', 'Round to 4 d.p.: 2.3979 | Rounding.', '10^2.3979 ≈ 250 | Check with the power key.'], '2.3979'),
 E('A spreadsheet has 100, 1 000 and 10 000 in A1:A3 and =LOG10(A1) copied down. What values appear?',
   ['LOG10(100) = 2 | 10^2 = 100.', 'LOG10(1 000) = 3 | 10^3.', 'LOG10(10 000) = 4 | 10^4.', 'The values are 2, 3 and 4 | Result.'], '2, 3 and 4'),
 E('Use a calculator to find 10^2.5 and say between which two powers of 10 it lies.',
   ['Press 10 then the power key then 2.5 | Calculator.', '10^2.5 = 316.2 | Display.', '10^2 = 100 and 10^3 = 1 000 | Neighbouring powers.', '316.2 lies between them | Check.'], '316.2')]
WORKED[('1-3', 6)] = [
 E('An earthquake of magnitude 7 is compared with one of magnitude 5 on the Richter scale. Each step is 10 times as strong. How many times stronger is it?',
   ['Difference = 7 − 5 = 2 steps | Subtract.', 'Strength ratio = 10^2 | Each step multiplies by 10.', '= 100 | Value.', 'It is 100 times stronger | Interpret.'], '100 times'),
 E('The pH of lemon juice is 3 and of milk is 6. Each pH unit is a factor of 10. How many times more acidic is lemon juice?',
   ['Difference = 6 − 3 = 3 | pH units.', 'Ratio = 10^3 | Powers of 10.', '= 1 000 | Value.', 'Lemon juice is 1 000 times more acidic | Interpret.'], '1 000 times'),
 E('A loud radio is 50 dB and normal talking is 20 dB. Every 10 dB is 10 times the energy. Compare the energy.',
   ['Difference = 50 − 20 = 30 dB | Subtract.', '30 ÷ 10 = 3 steps | Number of steps.', 'Ratio = 10^3 = 1 000 | Powers of 10.', 'The radio carries 1 000 times the energy | Interpret.'], '1 000 times')]

# ---------------- 1.4 Compound proportions and rates of work
WORKED[('1-4', 1)] = [
 E('A Sacco shares a dividend of Ksh 90 000 among three members in the ratio 2 : 3 : 4. Find each share.',
   ['Total parts = 2 + 3 + 4 = 9 | Add.', '1 part = 90 000 ÷ 9 = 10 000 | One part.', 'Shares = 20 000, 30 000, 40 000 | Multiply.', 'Check: 20 + 30 + 40 = 90 thousand | Total.'], 'Ksh 20 000, Ksh 30 000, Ksh 40 000'),
 E('Three children inherit 2.4 acres of land in the ratio 1 : 2 : 3. Find each share.',
   ['Total parts = 1 + 2 + 3 = 6 | Add.', '1 part = 2.4 ÷ 6 = 0.4 acres | One part.', 'Shares: 0.4, 0.8 and 1.2 acres | Multiply.', 'Check: 0.4 + 0.8 + 1.2 = 2.4 | Total.'], '0.4, 0.8 and 1.2 acres'),
 E('Two partners put in Ksh 150 000 and Ksh 250 000. A profit of Ksh 64 000 is shared in the ratio of their investments. Find each share.',
   ['Ratio = 150 000 : 250 000 = 3 : 5 | Divide by 50 000.', 'Total parts = 8; 1 part = 64 000 ÷ 8 = 8 000 | One part.', 'First = 3 × 8 000 = 24 000 | Share.', 'Second = 5 × 8 000 = 40 000 | Share.'], 'Ksh 24 000 and Ksh 40 000')]
WORKED[('1-4', 2)] = [
 E('A : B = 3 : 2 and B : C = 4 : 5. Find A : B : C.',
   ['LCM of 2 and 4 is 4 | Make B equal.', 'A : B = 3 : 2 = 6 : 4 | Multiply by 2.', 'B : C = 4 : 5 | Already 4.', 'A : B : C = 6 : 4 : 5 | Join.'], '6 : 4 : 5'),
 E('A farmer plants maize : beans = 5 : 2 and beans : peas = 3 : 1 on 46 acres. Find the acres of each.',
   ['LCM of 2 and 3 is 6 | Make beans equal.', 'Maize : beans = 15 : 6; beans : peas = 6 : 2 | Scale.', 'Maize : beans : peas = 15 : 6 : 2 | Join.', '46 ÷ 23 = 2, so 30, 12 and 4 acres | Share.'], '30, 12 and 4 acres'),
 E('Cement : sand = 1 : 3 and sand : ballast = 2 : 3. A mix has 170 kg in total. Find each mass.',
   ['LCM of 3 and 2 is 6 | Make sand equal.', 'Cement : sand = 2 : 6; sand : ballast = 6 : 9 | Scale.', 'Cement : sand : ballast = 2 : 6 : 9 (17 parts) | Join.', '170 ÷ 17 = 10 kg; masses 20, 60 and 90 kg | Share.'], '20 kg, 60 kg and 90 kg')]
WORKED[('1-4', 3)] = [
 E('A photo 4 cm by 6 cm is enlarged. The sizes 4, 6 and c cm are in continued proportion. Find c.',
   ['4 : 6 = 6 : c | Continued proportion.', '4c = 6 × 6 = 36 | Cross multiply.', 'c = 9 | Divide by 4.', 'Check: 6 ÷ 4 = 1.5 and 9 ÷ 6 = 1.5 | Equal ratios.'], 'c = 9 cm'),
 E('Find the mean proportional between Ksh 4 and Ksh 25.',
   ['4 : x = x : 25 | Mean proportional.', 'x² = 4 × 25 = 100 | Cross multiply.', 'x = 10 | Square root.', 'Check: 4 : 10 = 10 : 25 = 2 : 5 | Equal ratios.'], 'Ksh 10'),
 E('Three loans are in continued proportion. The smallest is Ksh 2 000 and the largest Ksh 18 000. Find the middle loan.',
   ['2 000 : x = x : 18 000 | Set up.', 'x² = 2 000 × 18 000 = 36 000 000 | Cross multiply.', 'x = 6 000 | Square root.', 'Ratio 1 : 3 : 9 | Check: each is 3 times the one before.'], 'Ksh 6 000')]
WORKED[('1-4', 4)] = [
 E('5 workers fence 200 m in 6 days. How many days do 8 workers need to fence 400 m?',
   ['More workers: fewer days, multiply by 5/8 | Inverse.', 'More fence: more days, multiply by 400/200 | Direct.', 'Days = 6 × 5/8 × 400/200 | Combine.', '= 6 × 5/8 × 2 = 7.5 | Calculate.'], '7.5 days'),
 E('4 machines fill 2 400 bottles in 6 hours. How many bottles do 6 machines fill in 8 hours?',
   ['More machines: more bottles, multiply by 6/4 | Direct.', 'More hours: more bottles, multiply by 8/6 | Direct.', 'Bottles = 2 400 × 6/4 × 8/6 | Combine.', '= 4 800 | Calculate.'], '4 800 bottles'),
 E('15 men dig 3 wells in 12 days. How many days do 20 men need to dig 4 wells?',
   ['More men: fewer days, multiply by 15/20 | Inverse.', 'More wells: more days, multiply by 4/3 | Direct.', 'Days = 12 × 15/20 × 4/3 | Combine.', '= 12 | Calculate.'], '12 days')]
WORKED[('1-4', 5)] = [
 E('Pipe A fills a tank in 10 hours and pipe B in 15 hours. How long do both take together?',
   ['A fills 1/10 and B 1/15 per hour | Rates.', '1/10 + 1/15 = 3/30 + 2/30 = 5/30 | Add the rates.', '= 1/6 of the tank per hour | Simplify.', 'Time = 6 hours | Invert.'], '6 hours'),
 E('Three painters can paint a school in 4, 12 and 6 days alone. How long do all three take together?',
   ['Rates: 1/4, 1/12 and 1/6 per day | Per day.', '3/12 + 1/12 + 2/12 = 6/12 | Common denominator.', '= 1/2 of the job per day | Simplify.', 'Time = 2 days | Invert.'], '2 days'),
 E('A tap fills a tank in 5 hours and an outlet empties it in 20 hours. How long to fill with both open?',
   ['Tap: 1/5 per hour; outlet: 1/20 per hour | Rates.', 'Net = 4/20 − 1/20 = 3/20 | Subtract.', 'Time = 20/3 = 6 2/3 hours | Invert.', '= 6 hours 40 minutes | 2/3 of 60 = 40.'], '6 hours 40 minutes')]
WORKED[('1-4', 6)] = [
 E('A Sacco shares Ksh 45 000 in the ratio 4 : 5 using a spreadsheet. Show the formulas and the values.',
   ['A1 = 45000 and the parts total 9 | Set up.', 'B1 = A1*4/9 | First share formula.', 'C1 = A1*5/9 | Second share formula.', 'B1 = 20 000 and C1 = 25 000 | Results.'], 'Ksh 20 000 and Ksh 25 000'),
 E('Use a calculator for: 12 workers finish a job in 15 days. How many days do 9 workers need?',
   ['Fewer workers: more days | Inverse.', 'Days = 15 × 12 ÷ 9 | Enter 15 × 12 ÷ 9.', 'Display shows 20 | Calculator.', 'Answer: 20 days | Check: 12 × 15 = 9 × 20.'], '20 days'),
 E('Compare 2 kg maize flour at Ksh 150 with 5 kg at Ksh 360. Which is cheaper per kg? Use a spreadsheet formula =B2/C2.',
   ['B2 = 150, C2 = 2: 150 ÷ 2 | First pack.', '= 75 per kg | Result.', 'B3 = 360, C3 = 5: 360 ÷ 5 = 72 per kg | Second pack.', '72 is less than 75 | The 5 kg pack is cheaper.'], 'The 5 kg pack at Ksh 72 per kg')]
WORKED[('1-4', 7)] = [
 E('A chapati recipe uses 2 cups of flour for 4 people. How much flour is needed for 10 people?',
   ['Ratio flour : people = 2 : 4 = 1 : 2 | Simplify.', 'For 10 people: 10 ÷ 2 = 5 cups | Scale.', 'Check: 5 : 10 = 1 : 2 | Same ratio.', 'This is direct proportion | More people, more flour.'], '5 cups'),
 E('A concrete mix is 1 : 2 : 4 (cement : sand : ballast). How much of each is in 14 bags in total?',
   ['Total parts = 1 + 2 + 4 = 7 | Add.', '1 part = 14 ÷ 7 = 2 bags | One part.', 'Cement 2, sand 4, ballast 8 bags | Multiply.', 'Check: 2 + 4 + 8 = 14 | Total.'], '2, 4 and 8 bags'),
 E('A matatu uses 12 litres of fuel for 150 km. How far can it go on 20 litres, and how many litres for 400 km?',
   ['Rate = 150 ÷ 12 = 12.5 km per litre | Unit rate.', 'Distance = 20 × 12.5 = 250 km | Direct proportion.', 'Litres = 400 ÷ 12.5 = 32 | Reverse.', 'Check: 12 × 400 ÷ 150 = 32 | Alternative.'], '250 km and 32 litres')]
