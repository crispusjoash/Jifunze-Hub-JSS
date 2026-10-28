"""Worked examples for Grade 9 Mathematics: 4.3 Similarity and enlargement; 4.4 Trigonometry; 5.1 Grouped data; 5.2 Probability."""
WORKED = {}

# ---------------- 4.3 Similarity and enlargement
WORKED[('4-3', 1)] = [
 ('Triangle ABC has sides 3, 4 and 5 cm and triangle PQR has sides 6, 8 and 10 cm. Are they similar?', [('Ratios of matching sides: 6 ÷ 3 = 2', 'Shortest sides.'), ('8 ÷ 4 = 2 and 10 ÷ 5 = 2', 'The other pairs.'), ('All ratios are equal, so the triangles are similar', 'Same shape.')], 'Yes, scale factor 2'),
 ('Rectangle A is 4 cm by 6 cm and rectangle B is 10 cm by 14 cm. Are they similar?', [('10 ÷ 4 = 2.5', 'Widths.'), ('14 ÷ 6 = 2.33', 'Lengths.'), ('The ratios differ, so they are not similar', 'Angles are equal but sides are not in proportion.')], 'No'),
 ('Two triangles have angles 40°, 60°, 80° and 80°, 40°, 60°. Are they similar? State the matching angles.', [('Both have the angles 40°, 60° and 80°', 'Same set of angles.'), ('Equal angles mean the same shape', 'Rule.'), ('Matching sides lie opposite equal angles', 'How to match.')], 'Yes')]
WORKED[('4-3', 2)] = [
 ('Draw a rectangle similar to a 3 cm by 2 cm rectangle with scale factor 2.', [('New length = 3 × 2 = 6 cm', 'Multiply.'), ('New width = 2 × 2 = 4 cm', 'Multiply.'), ('Draw a 6 cm by 4 cm rectangle', 'Right angles stay right angles.')], '6 cm by 4 cm'),
 ('Draw a triangle similar to one with sides 6, 8 and 10 cm using scale factor ½.', [('New sides: 3, 4 and 5 cm', 'Half of each.'), ('Draw the 4 cm base', 'Start.'), ('Arcs of 3 cm and 5 cm from the two ends meet at the top', 'Compass.'), ('Join to complete', 'Triangle.')], 'A 3, 4, 5 cm triangle'),
 ('A photograph 12 cm by 8 cm is reduced so the longer side is 9 cm. Find the other side.', [('Scale factor = 9 ÷ 12 = ¾', 'Divide new by old.'), ('New width = 8 × ¾', 'Apply it.'), ('= 6 cm', 'Calculate.')], '6 cm')]
WORKED[('4-3', 3)] = [
 ('Enlarge the point A(1, 1) with centre the origin and scale factor 2.', [('Multiply both coordinates by 2', 'Centre at the origin.'), ('A′ = (2, 2)', 'The image.'), ('Check: OA′ is twice OA and in line with it', 'Enlargement property.')], 'A′(2, 2)'),
 ('Triangle ABC has A(1, 1), B(3, 1) and C(1, 2). Find the image with scale factor 2 and centre the origin.', [('A′ = (2, 2)', 'Multiply by 2.'), ('B′ = (6, 2)', 'Multiply by 2.'), ('C′ = (2, 4)', 'Multiply by 2.'), ('Each side is twice as long; AB = 2 and A′B′ = 4', 'Check.')], 'A′(2, 2), B′(6, 2), C′(2, 4)'),
 ('Enlarge P(4, 6) with scale factor ½ and centre the origin.', [('Multiply both by ½', 'Fractional scale factor gives a reduction.'), ('P′ = (2, 3)', 'Result.')], 'P′(2, 3)')]
WORKED[('4-3', 4)] = [
 ('Enlarge P(2, 3) with scale factor 3 and centre C(1, 1).', [('Vector CP = (2 − 1, 3 − 1) = (1, 2)', 'From the centre to the point.'), ('Multiply by 3: (3, 6)', 'Scale factor.'), ('P′ = C + (3, 6) = (4, 7)', 'Add to the centre.')], 'P′(4, 7)'),
 ('Triangle with A(2, 1), B(4, 1), C(2, 3) is enlarged by scale factor 2 about the centre (0, 0). Draw the image.', [('A′(4, 2), B′(8, 2), C′(4, 6)', 'Double the coordinates.'), ('Draw lines from the centre through A, B and C', 'The construction.'), ('Mark A′, B′, C′ on these lines at twice the distance', 'Use a ruler.'), ('Join A′B′C′', 'The image.')], 'A′(4, 2), B′(8, 2), C′(4, 6)'),
 ('Square PQRS has P(2, 2), Q(4, 2), R(4, 4), S(2, 4). Enlarge it by scale factor 2 about the centre (1, 1).', [('P: vector from the centre (1, 1); × 2 = (2, 2); P′ = (1, 1) + (2, 2) = (3, 3)', 'Centre plus the scaled vector.'), ('Q: vector (3, 1); × 2 = (6, 2); Q′ = (7, 3)', 'Same method.'), ('R: vector (3, 3); × 2 = (6, 6); R′ = (7, 7)', 'Same method.'), ('S: vector (1, 3); × 2 = (2, 6); S′ = (3, 7). The image is a square of side 4', 'Side doubles from 2 to 4.')], 'P′(3, 3), Q′(7, 3), R′(7, 7), S′(3, 7)')]
WORKED[('4-3', 5)] = [
 ('Two similar rectangles measure 4 cm by 6 cm and 10 cm by 15 cm. Find the linear scale factor.', [('10 ÷ 4 = 2.5', 'Widths.'), ('15 ÷ 6 = 2.5', 'Lengths agree.'), ('Scale factor = 2.5', 'Small to large.')], '2.5'),
 ('Triangles ABC and PQR are similar with AB = 4 cm, PQ = 10 cm and BC = 6 cm. Find QR.', [('Scale factor = 10 ÷ 4 = 2.5', 'Matching sides.'), ('QR = 6 × 2.5', 'Apply it.'), ('= 15 cm', 'Calculate.')], '15 cm'),
 ('Two similar shapes have linear scale factor 3. The smaller has area 12 cm². Find the area of the larger.', [('Area scale factor = 3² = 9', 'Areas change by the square.'), ('Area = 12 × 9', 'Multiply.'), ('= 108 cm²', 'Calculate.')], '108 cm²')]

# ---------------- 4.4 Trigonometry
WORKED[('4-4', 2)] = [
 ('A right-angled triangle has opposite side 3 cm, adjacent 4 cm and hypotenuse 5 cm to the angle θ. Write sin θ, cos θ and tan θ.', [('sin θ = opposite ÷ hypotenuse = 3/5', 'SOH.'), ('cos θ = adjacent ÷ hypotenuse = 4/5', 'CAH.'), ('tan θ = opposite ÷ adjacent = 3/4', 'TOA.')], 'sin θ = 0.6, cos θ = 0.8, tan θ = 0.75'),
 ('In a right-angled triangle the sides are 5, 12 and 13. For the angle opposite 5, write the three ratios.', [('Opposite = 5, adjacent = 12, hypotenuse = 13', 'Label first.'), ('sin = 5/13, cos = 12/13', 'SOH and CAH.'), ('tan = 5/12', 'TOA.')], '5/13, 12/13 and 5/12'),
 ('If sin θ = 8/17, find cos θ and tan θ.', [('Opposite = 8, hypotenuse = 17', 'From the sine.'), ('Adjacent² = 17² − 8² = 289 − 64 = 225, so adjacent = 15', 'Pythagoras.'), ('cos θ = 15/17 and tan θ = 8/15', 'Write the ratios.')], 'cos θ = 15/17 and tan θ = 8/15')]
WORKED[('4-4', 3)] = [
 ('Use tables to find sin 40°.', [('Find row 40 in the table of sines', 'Rows give the degrees.'), ('Read the column 0′', 'No extra minutes.'), ('sin 40° = 0.6428', 'The entry.')], '0.6428'),
 ('Use tables to find cos 25° and tan 50°.', [('cos 25°: row 25 in the cosine table gives 0.9063', 'Table of cosines.'), ('tan 50°: row 50 in the tangent table gives 1.1918', 'Table of tangents.')], '0.9063 and 1.1918'),
 ('Use tables to find the angle whose sine is 0.5.', [('Look in the sine table for 0.5000', 'Search the body of the table.'), ('It is in the row 30°', 'Read the angle.')], '30°')]
WORKED[('4-4', 4)] = [
 ('Use a calculator to find sin 35°, cos 62° and tan 71° to 4 decimal places.', [('sin 35° = 0.5736', 'Press sin 35.'), ('cos 62° = 0.4695', 'Press cos 62.'), ('tan 71° = 2.9042', 'Press tan 71.')], '0.5736, 0.4695 and 2.9042'),
 ('Find θ if sin θ = 0.5.', [('θ = sin⁻¹ 0.5', 'Inverse sine (shift, sin).'), ('= 30°', 'Calculator.')], '30°'),
 ('Find θ if tan θ = 2.5 to 1 decimal place.', [('θ = tan⁻¹ 2.5', 'Inverse tangent.'), ('= 68.2°', 'Calculator in degree mode.')], '68.2°')]
WORKED[('4-4', 5)] = [
 ('A right-angled triangle has hypotenuse 10 cm and an angle of 30°. Find the side opposite the angle.', [('sin 30° = opposite ÷ 10', 'Opposite and hypotenuse: sine.'), ('Opposite = 10 × sin 30°', 'Rearrange.'), ('= 10 × 0.5 = 5 cm', 'Calculate.')], '5 cm'),
 ('The side adjacent to a 40° angle is 8 cm. Find the opposite side.', [('tan 40° = opposite ÷ 8', 'Opposite and adjacent: tangent.'), ('Opposite = 8 × tan 40°', 'Rearrange.'), ('= 8 × 0.8391 = 6.71 cm', 'Calculate.')], '6.71 cm'),
 ('A right-angled triangle has opposite 5 cm and adjacent 12 cm. Find the angle.', [('tan θ = 5 ÷ 12 = 0.4167', 'Opposite and adjacent.'), ('θ = tan⁻¹ 0.4167', 'Inverse.'), ('= 22.6°', 'Calculator.')], '22.6°')]

# ---------------- 5.1 Grouped data
WORKED[('5-1', 1)] = [
 ('Marks run from 15 to 92. Choose a class width for about 8 classes.', [('Range = 92 − 15 = 77', 'Largest minus smallest.'), ('77 ÷ 8 = 9.6', 'Divide by the number of classes.'), ('Use a width of 10: classes 10–19, 20–29, …, 90–99', 'A round number.')], 'Class width 10'),
 ('Heights range from 142 cm to 188 cm. Choose a class width for 5 classes.', [('Range = 188 − 142 = 46', 'Find it.'), ('46 ÷ 5 = 9.2', 'Divide.'), ('Class width 10: 140–149, 150–159, …, 180–189', 'Round up to 10.')], 'Class width 10'),
 ('The ages of 30 people run from 3 to 63. Choose a class width and write the classes.', [('Range = 60', 'Find it.'), ('A width of 10 gives 7 classes', '60 ÷ 10 = 6, plus one for the end.'), ('Classes: 0–9, 10–19, 20–29, 30–39, 40–49, 50–59, 60–69', 'Write them.')], 'Class width 10')]
WORKED[('5-1', 2)] = [
 ('Group these marks into classes of width 10: 12, 15, 22, 25, 28, 31, 34, 36, 41, 44.', [('Classes: 10–19, 20–29, 30–39, 40–49', 'Set up.'), ('10–19: 12, 15 → 2', 'Tally.'), ('20–29: 22, 25, 28 → 3', 'Tally.'), ('30–39: 31, 34, 36 → 3 and 40–49: 41, 44 → 2', 'Tally; total 10.')], '2, 3, 3 and 2'),
 ('Ages: 5, 7, 8, 11, 12, 12, 14, 17, 18, 19, 21, 23. Make a frequency table with class width 5 starting at 5.', [('Classes 5–9, 10–14, 15–19, 20–24', 'Set up.'), ('5–9: 5, 7, 8 → 3', 'Tally.'), ('10–14: 11, 12, 12, 14 → 4; 15–19: 17, 18, 19 → 3', 'Tally.'), ('20–24: 21, 23 → 2. Total = 12', 'Check against the 12 values.')], '3, 4, 3 and 2'),
 ('Complete a table of the frequencies 4, 9, 7 and 5 for the classes 0–9, 10–19, 20–29 and 30–39 and find the total.', [('Write the classes and frequencies', 'Table.'), ('Total frequency = 4 + 9 + 7 + 5', 'Add.'), ('= 25', 'The number of observations.')], 'Total 25')]
WORKED[('5-1', 3)] = [
 ('Frequencies: 0–9 has 3, 10–19 has 8, 20–29 has 5. Find the modal class.', [('The modal class has the highest frequency', 'Rule.'), ('Highest frequency is 8', 'Compare.'), ('Modal class = 10–19', 'The class with 8.')], '10–19'),
 ('Frequencies: 1–10 has 6, 11–20 has 9, 21–30 has 12, 31–40 has 4. Find the modal class.', [('The highest frequency is 12', 'Compare.'), ('Modal class = 21–30', 'The class with 12.')], '21–30'),
 ('In a survey of 24 shoes, sizes 3–4 had 5, sizes 5–6 had 11 and sizes 7–8 had 8. Find the modal class and the fraction of shoes in it.', [('Highest frequency = 11', 'Compare.'), ('Modal class = sizes 5–6', 'The class with 11.'), ('Fraction = 11/24', 'Class frequency over the total.')], 'Sizes 5–6; 11/24')]
WORKED[('5-1', 4)] = [
 ('Find the mean: classes 0–9 (f = 4), 10–19 (f = 6), 20–29 (f = 10).', [('Midpoints: 4.5, 14.5, 24.5', 'Middle of each class.'), ('fx: 4 × 4.5 = 18; 6 × 14.5 = 87; 10 × 24.5 = 245', 'Multiply.'), ('Σfx = 350 and Σf = 20', 'Add the columns.'), ('Mean = 350 ÷ 20 = 17.5', 'Divide.')], '17.5'),
 ('Find the mean: classes 10–19 (f = 5), 20–29 (f = 10), 30–39 (f = 5).', [('Midpoints: 14.5, 24.5, 34.5', 'Middles.'), ('fx: 72.5, 245, 172.5', 'Multiply.'), ('Σfx = 490 and Σf = 20', 'Add.'), ('Mean = 490 ÷ 20 = 24.5', 'Divide.')], '24.5'),
 ('Find the mean: classes 1–10 (f = 2), 11–20 (f = 5), 21–30 (f = 8), 31–40 (f = 5).', [('Midpoints: 5.5, 15.5, 25.5, 35.5', 'Middles.'), ('fx: 11, 77.5, 204, 177.5', 'Multiply.'), ('Σfx = 470 and Σf = 20', 'Add.'), ('Mean = 470 ÷ 20 = 23.5', 'Divide.')], '23.5')]
WORKED[('5-1', 5)] = [
 ('Classes 1–10 (f = 4), 11–20 (f = 9), 21–30 (f = 7), 31–40 (f = 5). Find the median class.', [('Total = 25, so the median is the 13th value', '(25 + 1) ÷ 2.'), ('Cumulative frequencies: 4, 13, 20, 25', 'Running totals.'), ('The 13th value is in the second class', 'First cumulative total that reaches 13.')], '11–20'),
 ('Classes 0–9 (f = 2), 10–19 (f = 6), 20–29 (f = 5), 30–39 (f = 2). Find the median class.', [('Total = 15, so the median is the 8th value', '(15 + 1) ÷ 2.'), ('Cumulative: 2, 8, 13, 15', 'Running totals.'), ('The 8th value is in 10–19', 'Reached at the second class.')], '10–19'),
 ('Classes 1–10 (f = 3), 11–20 (f = 8), 21–30 (f = 9), 31–40 (f = 5). Estimate the median.', [('n = 25; the median is the 12.5th value', 'n ÷ 2.'), ('Cumulative: 3, 11, 20, 25; the median class is 21–30', 'Where 12.5 falls.'), ('Median ≈ 20.5 + (12.5 − 11) ÷ 9 × 10', 'Lower boundary + (position − cumulative before) ÷ f × width.'), ('= 20.5 + 1.67 = 22.2', 'Calculate.')], 'About 22.2')]

# ---------------- 5.2 Probability
WORKED[('5-2', 1)] = [
 ('A fair die is rolled once. Find P(4) and P(an even number).', [('Outcomes: 1, 2, 3, 4, 5, 6 (6 equally likely)', 'List them.'), ('P(4) = 1/6', 'One favourable outcome.'), ('Even: 2, 4, 6, so P(even) = 3/6 = 1/2', 'Three favourable outcomes.')], '1/6 and 1/2'),
 ('A bag has 3 red, 5 blue and 2 green balls. One is drawn without looking. Find P(green).', [('Total balls = 3 + 5 + 2 = 10', 'All outcomes.'), ('Green balls = 2', 'Favourable.'), ('P(green) = 2/10 = 1/5', 'Simplify.')], '1/5'),
 ('A coin is tossed 50 times and a head shows 27 times. Find the experimental probability of a head and compare it with the expected value.', [('Experimental P(head) = 27/50 = 0.54', 'Heads over trials.'), ('Theoretical P(head) = 1/2 = 0.5', 'Fair coin.'), ('They are close; more tosses would bring them nearer', 'Compare.')], '0.54 compared with 0.5')]
WORKED[('5-2', 2)] = [
 ('A fair die is rolled. Find P(7) and P(a number less than 7).', [('No face shows 7, so P(7) = 0', 'An impossible event.'), ('Every face is less than 7, so P = 6/6 = 1', 'A certain event.')], '0 and 1'),
 ('A bag has 4 red and 6 white balls. Find P(not red).', [('P(red) = 4/10', 'Favourable over total.'), ('P(not red) = 1 − 4/10', 'Complement.'), ('= 6/10 = 3/5', 'Simplify.')], '3/5'),
 ('The probability of rain tomorrow is 0.35. State the probability of no rain and explain why probabilities lie between 0 and 1.', [('P(no rain) = 1 − 0.35 = 0.65', 'Complement.'), ('0 means impossible and 1 means certain', 'The two ends.'), ('Every event lies between: 0 ≤ P ≤ 1', 'The range.')], '0.65; 0 ≤ P ≤ 1')]
WORKED[('5-2', 3)] = [
 ('A bag has 3 red, 5 blue and 2 green balls. Find P(red or blue).', [('Red and blue cannot both happen: mutually exclusive', 'Check.'), ('P(red or blue) = 3/10 + 5/10', 'Add.'), ('= 8/10 = 4/5', 'Simplify.')], '4/5'),
 ('A fair die is rolled. Find P(2 or 5).', [('A single roll cannot be both 2 and 5', 'Mutually exclusive.'), ('1/6 + 1/6 = 2/6', 'Add.'), ('= 1/3', 'Simplify.')], '1/3'),
 ('A fair die is rolled. Find P(an even number or a 3) and P(neither).', [('Even: 2, 4, 6; and 3: no overlap', 'Check for overlap.'), ('3/6 + 1/6 = 4/6 = 2/3', 'Add.'), ('P(neither) = 1 − 2/3 = 1/3', 'Complement: 1 and 5.')], '2/3 and 1/3')]
WORKED[('5-2', 4)] = [
 ('A coin is tossed 100 times with 46 heads. Find the relative frequency of heads.', [('Relative frequency = heads ÷ tosses', 'Formula.'), ('= 46/100 = 0.46', 'Calculate.'), ('Compare with the theory, 0.5', 'Close.')], '0.46'),
 ('A spinner has red, green and blue. In 200 spins red came up 80 times and green 70 times. Find the experimental P(red), P(green) and P(blue).', [('P(red) = 80/200 = 0.4', 'Red.'), ('P(green) = 70/200 = 0.35', 'Green.'), ('Blue = 200 − 80 − 70 = 50, P(blue) = 50/200 = 0.25', 'The rest.')], '0.4, 0.35 and 0.25'),
 ('For two mutually exclusive events P(A) = 0.3 and P(B) = 0.45. Find P(A or B) and P(neither).', [('P(A or B) = 0.3 + 0.45 = 0.75', 'Add.'), ('P(neither) = 1 − 0.75 = 0.25', 'Complement.')], '0.75 and 0.25')]
WORKED[('5-2', 5)] = [
 ('A coin is tossed and a die is rolled. Find P(head and a 6).', [('The coin does not affect the die: independent', 'Check.'), ('P(head) = 1/2 and P(6) = 1/6', 'Each.'), ('P(both) = 1/2 × 1/6 = 1/12', 'Multiply.')], '1/12'),
 ('A coin is tossed twice. Find P(two heads).', [('P(head) = 1/2 each time', 'Independent tosses.'), ('1/2 × 1/2 = 1/4', 'Multiply.')], '1/4'),
 ('A bag has 3 red and 5 blue balls (10 in total with 2 green). A ball is drawn and put back, then another is drawn. Find P(red then blue).', [('P(red) = 3/10', 'First draw.'), ('P(blue) = 5/10 because the first ball was replaced', 'Second draw is unchanged.'), ('P(red then blue) = 3/10 × 5/10 = 15/100 = 0.15', 'Multiply.')], '0.15')]
WORKED[('5-2', 6)] = [
 ('Draw a tree diagram for two tosses of a coin and find P(HH).', [('First toss: H or T, each 1/2', 'Two branches.'), ('From each, a second toss: H or T, each 1/2', 'Two more branches each.'), ('Outcomes HH, HT, TH, TT, each 1/2 × 1/2 = 1/4', 'Multiply along branches.')], 'P(HH) = 1/4'),
 ('A bag has 2 red and 3 blue balls. A ball is drawn, replaced, and another is drawn. Use a tree diagram to find P(RR), P(BB) and P(one of each).', [('P(R) = 2/5 and P(B) = 3/5 on every branch', 'Replacement.'), ('P(RR) = 2/5 × 2/5 = 4/25; P(BB) = 3/5 × 3/5 = 9/25', 'Multiply along branches.'), ('One of each: RB + BR = 6/25 + 6/25 = 12/25', 'Add the two routes.'), ('Check: 4/25 + 9/25 + 12/25 = 1', 'Total.')], '4/25, 9/25 and 12/25'),
 ('The chance of rain on a day is 0.3. Using a tree diagram for two days, find P(rain on both) and P(rain on exactly one day).', [('P(rain, rain) = 0.3 × 0.3 = 0.09', 'Both days.'), ('P(rain, no rain) = 0.3 × 0.7 = 0.21', 'First day only.'), ('P(no rain, rain) = 0.7 × 0.3 = 0.21', 'Second day only.'), ('Exactly one = 0.21 + 0.21 = 0.42', 'Add.')], '0.09 and 0.42')]
