"""Grade 9 Mathematics real-life scenario problems: 4.3 Similarity and enlargement; 4.4 Trigonometry; 5.1 Grouped data; 5.2 Probability. Step text is 'line | why'."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 4.3 Similarity and enlargement
WORKED[('4-3', 1)] = [
 E('A photo is 10 cm by 15 cm. The enlargement is 20 cm by 30 cm. Are the two photos similar?',
   ['20 ÷ 10 = 2 | Widths.', '30 ÷ 15 = 2 | Lengths.', 'The ratios are equal | Same scale factor.', 'So the photos are similar | Same shape.'], 'Yes, scale factor 2'),
 E('Two roof frames are triangles with sides 3, 4, 5 m and 9, 12, 15 m. Are they similar?',
   ['9 ÷ 3 = 3 | Shortest sides.', '12 ÷ 4 = 3 and 15 ÷ 5 = 3 | Other sides.', 'All ratios are 3 | Equal.', 'So the frames are similar | Scale factor 3.'], 'Yes, scale factor 3'),
 E('Two plots measure 8 m by 12 m and 10 m by 14 m. Are they similar?',
   ['10 ÷ 8 = 1.25 | Widths.', '14 ÷ 12 = 1.17 | Lengths.', 'The ratios are different | Not equal.', 'So the plots are not similar | Different shape.'], 'No')]
WORKED[('4-3', 2)] = [
 E('A logo is 4 cm by 3 cm. Find the size of a similar logo with scale factor 2.5.',
   ['Length = 4 × 2.5 = 10 cm | Multiply.', 'Width = 3 × 2.5 = 7.5 cm | Multiply.', 'Draw a rectangle 10 cm by 7.5 cm | Right angles stay.', 'The shapes are similar | Same proportions.'], '10 cm by 7.5 cm'),
 E('A house is 10 m by 6 m. A model is built at scale 1 : 50. Find the model sizes in cm.',
   ['10 m = 1 000 cm | Convert.', 'Model length = 1 000 ÷ 50 = 20 cm | Divide by the scale.', 'Model width = 600 ÷ 50 = 12 cm | Divide.', 'Draw a rectangle 20 cm by 12 cm | Model plan.'], '20 cm by 12 cm'),
 E('A photo 18 cm by 12 cm is reduced so that its width is 6 cm. Find the scale factor and the new length.',
   ['Scale factor = 6 ÷ 12 = 1/2 | New over old.', 'The 18 cm side is the length | Longer side.', 'New length = 18 × ½ = 9 cm | Multiply.', 'The new photo is 9 cm by 6 cm | Check ratio 3 : 2.'], 'Scale factor ½; 9 cm by 6 cm')]
WORKED[('4-3', 3)] = [
 E('Enlarge the point A(2, 1) with scale factor 3 and centre the origin.',
   ['Multiply both coordinates by 3 | Centre at the origin.', 'x: 2 × 3 = 6 | New x.', 'y: 1 × 3 = 3 | New y.', 'A′ = (6, 3) | Image.'], 'A′(6, 3)'),
 E('Triangle A(1, 1), B(4, 1), C(1, 3) is enlarged by scale factor 2 about the origin. Find the image and compare the areas.',
   ['A′ = (2, 2), B′ = (8, 2), C′ = (2, 6) | Double the coordinates.', 'Original area = ½ × 3 × 2 = 3 | Base 3, height 2.', 'Image area = ½ × 6 × 4 = 12 | Base 6, height 4.', 'Area is 4 times bigger: 2² | Area factor is the square.'], 'Area multiplies by 4'),
 E('A shape has a corner P(8, 4). Find its image with scale factor ½ about the origin.',
   ['A fraction gives a reduction | Smaller image.', 'x: 8 × ½ = 4 | New x.', 'y: 4 × ½ = 2 | New y.', 'P′ = (4, 2) | Image.'], 'P′(4, 2)')]
WORKED[('4-3', 4)] = [
 E('Enlarge P(3, 2) with scale factor 2 and centre C(1, 1).',
   ['Vector CP = (3 − 1, 2 − 1) = (2, 1) | Centre to the point.', 'Multiply by 2: (4, 2) | Scale factor.', 'P′ = C + (4, 2) | Add to the centre.', '= (5, 3) | Image.'], 'P′(5, 3)'),
 E('Enlarge Q(3, 1) with scale factor 3 and centre (2, 0).',
   ['Vector from the centre = (1, 1) | Q − centre.', 'Multiply by 3: (3, 3) | Scale factor.', 'Q′ = (2, 0) + (3, 3) | Add to the centre.', '= (5, 3) | Image.'], 'Q′(5, 3)'),
 E('The rectangle (2, 2), (6, 2), (6, 4), (2, 4) is reduced by scale factor ½ about the origin. Find the image and both areas.',
   ['Halve every coordinate | Reduction.', 'Image: (1, 1), (3, 1), (3, 2), (1, 2) | Four corners.', 'Original area = 4 × 2 = 8 | Base times height.', 'Image area = 2 × 1 = 2, which is ¼ of 8 | Area factor ¼.'], 'Image has area 2')]
WORKED[('4-3', 5)] = [
 E('A model car is built at scale 1 : 20. The model is 18 cm long. Find the length of the real car.',
   ['Real length = model × 20 | Scale factor 20.', '= 18 × 20 | Substitute.', '= 360 cm | Multiply.', '= 3.6 m | Convert.'], '3.6 m'),
 E('Two similar plots have a linear scale factor 1.5. The small one has perimeter 40 m and area 100 m². Find the large plot\'s perimeter and area.',
   ['Perimeter = 40 × 1.5 = 60 m | Lengths use the factor.', 'Area factor = 1.5² = 2.25 | Square it.', 'Area = 100 × 2.25 | Multiply.', '= 225 m² | Result.'], '60 m and 225 m²'),
 E('A 2 m stick casts a shadow of 3 m while a tree casts one of 12 m at the same time. Find the height of the tree.',
   ['The triangles are similar | Same sun angle.', 'Scale factor = 12 ÷ 3 = 4 | Shadows.', 'Height = 2 × 4 | Multiply.', '= 8 m | Result.'], '8 m')]
WORKED[('4-3', 6)] = [
 E('A photocopier enlarges to 150%. A 20 cm picture is copied. Find the new length and the area factor.',
   ['Scale factor = 150% = 1.5 | Convert.', 'New length = 20 × 1.5 = 30 cm | Multiply.', 'Area factor = 1.5² = 2.25 | Square.', 'A 400 cm² picture becomes 900 cm² | 400 × 2.25.'], '30 cm; area × 2.25'),
 E('An architect\'s model has scale 1 : 200. A building is 45 m high. Find the model height in cm.',
   ['45 m = 4 500 cm | Convert.', 'Model height = 4 500 ÷ 200 | Divide by the scale.', '= 22.5 cm | Result.', 'Check: 22.5 × 200 = 4 500 | Verify.'], '22.5 cm'),
 E('On the same 1 : 200 model the base area is 30 cm². Find the real base area in m².',
   ['Area factor = 200² = 40 000 | Square the scale.', 'Real area = 30 × 40 000 | Multiply.', '= 1 200 000 cm² | Result.', '÷ 10 000 = 120 m² | Convert.'], '120 m²')]

# ---------------- 4.4 Trigonometry
WORKED[('4-4', 1)] = [
 E('A 5 m ladder leans on a wall with its foot 3 m from the wall and reaches 4 m up. For the angle at the ground, name the three sides.',
   ['Hypotenuse = the ladder, 5 m | Opposite the right angle.', 'Opposite = the wall height, 4 m | Across from the angle.', 'Adjacent = the ground distance, 3 m | Next to the angle.', 'Check: 3² + 4² = 25 = 5² | Pythagoras.'], 'Hyp 5 m; opp 4 m; adj 3 m'),
 E('A kite string is 13 m long. The kite is 5 m high and 12 m horizontally from the holder. Name the sides for the angle at the holder.',
   ['Hypotenuse = string, 13 m | Longest side.', 'Opposite = height, 5 m | Across from the angle.', 'Adjacent = horizontal distance, 12 m | Next to the angle.', 'Check: 5² + 12² = 169 = 13² | Pythagoras.'], 'Hyp 13; opp 5; adj 12'),
 E('A roof truss has a rafter of 5 m, a half-span of 4 m and a height of 3 m. Name the sides for the angle at the eaves.',
   ['Hypotenuse = the rafter, 5 m | Longest side.', 'Opposite = the height, 3 m | Across.', 'Adjacent = the half-span, 4 m | Next to the angle.', 'The other angle swaps opposite and adjacent | Careful.'], 'Hyp 5; opp 3; adj 4')]
WORKED[('4-4', 2)] = [
 E('A 5 m ladder reaches 4 m up a wall and its foot is 3 m from the wall. Find sin, cos and tan of the angle at the ground.',
   ['sin = opposite ÷ hypotenuse = 4/5 | SOH.', 'cos = adjacent ÷ hypotenuse = 3/5 | CAH.', 'tan = opposite ÷ adjacent = 4/3 | TOA.', 'As decimals: 0.8, 0.6 and 1.333 | Convert.'], 'sin 0.8; cos 0.6; tan 1.333'),
 E('A kite string is 13 m, the height 5 m and the horizontal distance 12 m. Find the three ratios for the angle at the holder.',
   ['sin = 5/13 | Opposite over hypotenuse.', 'cos = 12/13 | Adjacent over hypotenuse.', 'tan = 5/12 | Opposite over adjacent.', 'As decimals: 0.385, 0.923, 0.417 | Convert.'], '5/13, 12/13 and 5/12'),
 E('A ramp has tan θ = 0.75. Find sin θ and cos θ.',
   ['tan = 3/4: opposite 3, adjacent 4 | Write as a fraction.', 'Hypotenuse² = 3² + 4² = 25 | Pythagoras.', 'Hypotenuse = 5 | Square root.', 'sin θ = 0.6 and cos θ = 0.8 | Ratios.'], 'sin 0.6; cos 0.8')]
WORKED[('4-4', 3)] = [
 E('A 10 m ladder makes an angle of 40° with the ground. Use tables (sin 40° = 0.6428) to find how high it reaches.',
   ['sin 40° = height ÷ 10 | Opposite over hypotenuse.', 'Height = 10 × 0.6428 | Rearrange.', '= 6.428 m | Multiply.', 'It reaches about 6.4 m | Rounded.'], '6.4 m'),
 E('A 12 m rafter slopes at 25° to the horizontal. Use tables (cos 25° = 0.9063) to find the horizontal span.',
   ['cos 25° = span ÷ 12 | Adjacent over hypotenuse.', 'Span = 12 × 0.9063 | Rearrange.', '= 10.88 m | Multiply.', 'The span is 10.9 m | Rounded.'], '10.9 m'),
 E('From 30 m away the top of a tower has an elevation of 50°. Use tables (tan 50° = 1.1918) to find its height.',
   ['tan 50° = height ÷ 30 | Opposite over adjacent.', 'Height = 30 × 1.1918 | Rearrange.', '= 35.75 m | Multiply.', 'The tower is 35.8 m | Rounded.'], '35.8 m')]
WORKED[('4-4', 4)] = [
 E('A ramp 8 m long makes an angle of 35° with the ground. Use a calculator to find the vertical rise.',
   ['sin 35° = rise ÷ 8 | Opposite over hypotenuse.', 'Press sin 35 = on the calculator | 0.5736.', 'Rise = 8 × 0.5736 | Multiply.', '= 4.59 m | Result.'], '4.59 m'),
 E('A rope of 10 m is tied to a pole 8 m above the ground. Find the angle it makes with the ground.',
   ['sin θ = 8 ÷ 10 = 0.8 | Opposite over hypotenuse.', 'θ = sin⁻¹ 0.8 | Inverse sine.', 'Press shift, sin, 0.8 | Calculator.', 'θ = 53.1° | Result.'], '53.1°'),
 E('A roof rises 5 m over a horizontal distance of 2 m. Find the angle of its slope using tan.',
   ['tan θ = 5 ÷ 2 = 2.5 | Opposite over adjacent.', 'θ = tan⁻¹ 2.5 | Inverse tangent.', 'Press shift, tan, 2.5 | Calculator.', 'θ = 68.2° | Result.'], '68.2°')]
WORKED[('4-4', 5)] = [
 E('A 6 m ladder leans against a wall at 70° to the ground. Find the height reached and the distance of the foot from the wall.',
   ['Height = 6 × sin 70° | Opposite over hypotenuse.', '= 6 × 0.9397 = 5.64 m | Calculate.', 'Foot distance = 6 × cos 70° | Adjacent over hypotenuse.', '= 6 × 0.3420 = 2.05 m | Calculate.'], '5.64 m and 2.05 m'),
 E('A ramp rises 0.9 m over a horizontal distance of 7.5 m. Find the angle of the ramp.',
   ['tan θ = 0.9 ÷ 7.5 | Opposite over adjacent.', '= 0.12 | Divide.', 'θ = tan⁻¹ 0.12 | Inverse.', '= 6.8° | Calculator.'], '6.8°'),
 E('A surveyor 50 m from the base of a tower measures an elevation of 28°. Her eye is 1.5 m above the ground. Find the height of the tower.',
   ['Height above the eye = 50 × tan 28° | Opposite = adjacent × tan.', '= 50 × 0.5317 = 26.6 m | Calculate.', 'Add the eye height | The angle starts at her eye.', 'Tower = 26.6 + 1.5 = 28.1 m | Result.'], '28.1 m')]
WORKED[('4-4', 6)] = [
 E('A safe ladder angle is 75°. A 4 m ladder is used this way. How high does it reach and how far is its foot from the wall?',
   ['Height = 4 × sin 75° = 4 × 0.9659 | Opposite.', '= 3.86 m | Calculate.', 'Foot = 4 × cos 75° = 4 × 0.2588 | Adjacent.', '= 1.04 m | Calculate.'], '3.86 m and 1.04 m'),
 E('A road rises 8 m for every 100 m along the ground. Find the angle of the slope.',
   ['tan θ = 8 ÷ 100 = 0.08 | Opposite over adjacent.', 'θ = tan⁻¹ 0.08 | Inverse.', '= 4.6° | Calculator.', 'A gentle slope | Interpret.'], '4.6°'),
 E('To find the width of a river a learner stands 60 m along the bank from a point opposite a tree. The angle between the bank and the line to the tree is 40°. Find the width.',
   ['The width is opposite the angle | Across the river.', 'tan 40° = width ÷ 60 | Opposite over adjacent.', 'Width = 60 × 0.8391 | Rearrange.', '= 50.3 m | Result.'], '50.3 m')]

# ---------------- 5.1 Data interpretation (grouped data)
WORKED[('5-1', 1)] = [
 E('Maths scores run from 18 to 94. A teacher wants about 8 classes. Choose a class width.',
   ['Range = 94 − 18 = 76 | Largest minus smallest.', '76 ÷ 8 = 9.5 | Divide by the classes.', 'Round to a neat width of 10 | Easy to read.', 'Classes: 10–19, 20–29, ..., 90–99 | Write them.'], 'Class width 10'),
 E('Daily sales of a shop run from Ksh 120 to Ksh 980. Choose a class width for about 9 classes.',
   ['Range = 980 − 120 = 860 | Find it.', '860 ÷ 9 = 95.6 | Divide.', 'Choose 100 | Neat width.', 'Classes: 100–199, 200–299, ..., 900–999 | Write them.'], 'Class width 100'),
 E('The ages of 40 people at a clinic run from 2 to 71. Choose a class width for about 7 classes.',
   ['Range = 71 − 2 = 69 | Find it.', '69 ÷ 7 = 9.9 | Divide.', 'Choose 10 | Neat width.', 'Classes: 0–9, 10–19, ..., 70–79 | Write them.'], 'Class width 10')]
WORKED[('5-1', 2)] = [
 E('Group these 20 marks with width 10: 34, 45, 52, 58, 61, 63, 65, 67, 70, 72, 74, 75, 77, 81, 83, 85, 88, 90, 92, 95.',
   ['Classes: 30–39, 40–49, ..., 90–99 | Set up.', '30–39: 1; 40–49: 1; 50–59: 2 | Tally.', '60–69: 4; 70–79: 5; 80–89: 4; 90–99: 3 | Tally.', 'Total = 1 + 1 + 2 + 4 + 5 + 4 + 3 = 20 | Check.'], '1, 1, 2, 4, 5, 4, 3'),
 E('Heights (cm) of 12 seedlings: 5, 7, 8, 11, 12, 12, 14, 17, 18, 19, 21, 23. Make a table with width 5 starting at 5.',
   ['Classes: 5–9, 10–14, 15–19, 20–24 | Set up.', '5–9: 5, 7, 8 → 3 | Tally.', '10–14: 11, 12, 12, 14 → 4 | Tally.', '15–19: 3; 20–24: 2; total 12 | Check.'], '3, 4, 3, 2'),
 E('Fill in the missing frequency: classes 0–9, 10–19, 20–29 and 30–39 have frequencies 4, 9, f and 5. The total is 25.',
   ['Sum = 4 + 9 + f + 5 = 25 | Total.', '18 + f = 25 | Add.', 'f = 7 | Subtract.', 'Check: 4 + 9 + 7 + 5 = 25 | Verify.'], 'f = 7')]
WORKED[('5-1', 3)] = [
 E('A teacher\'s table gives frequencies 3, 8, 12 and 5 for the classes 0–9, 10–19, 20–29 and 30–39. Find the modal class.',
   ['The modal class has the highest frequency | Rule.', 'Highest frequency = 12 | Compare.', 'Modal class = 20–29 | Result.', 'Most pupils scored 20 to 29 | Interpret.'], '20–29'),
 E('Daily milk (litres) from 26 cows: 5–9 has 4, 10–14 has 11, 15–19 has 9 and 20–24 has 2. Find the modal class.',
   ['Highest frequency = 11 | Compare.', 'Class = 10–14 | Result.', 'Total = 4 + 11 + 9 + 2 = 26 | Check.', 'Most cows give 10 to 14 litres | Interpret.'], '10–14 litres'),
 E('Boda boda daily income (Ksh): 500–999 has 6, 1 000–1 499 has 12, 1 500–1 999 has 8, 2 000–2 499 has 4. Find the modal class and the fraction of riders in it.',
   ['Highest frequency = 12 | Compare.', 'Modal class = 1 000–1 499 | Result.', 'Total riders = 6 + 12 + 8 + 4 = 30 | Add.', 'Fraction = 12/30 = 2/5 | Simplify.'], '1 000–1 499; 2/5')]
WORKED[('5-1', 4)] = [
 E('Find the mean: 0–9 (f = 3), 10–19 (f = 7), 20–29 (f = 10).',
   ['Midpoints: 4.5, 14.5, 24.5 | Middle of each class.', 'fx: 13.5, 101.5, 245 | Frequency × midpoint.', 'Σfx = 360 and Σf = 20 | Add.', 'Mean = 360 ÷ 20 = 18 | Divide.'], '18'),
 E('Find the mean milk yield: 5–9 (f = 4), 10–14 (f = 11), 15–19 (f = 9), 20–24 (f = 2).',
   ['Midpoints: 7, 12, 17, 22 | Middles.', 'fx: 28, 132, 153, 44 | Multiply.', 'Σfx = 357 and Σf = 26 | Add.', 'Mean = 357 ÷ 26 = 13.7 litres | Divide.'], '13.7 litres'),
 E('Sacks have masses 40–49 kg (f = 2), 50–59 kg (f = 5) and 60–69 kg (f = 3). Find the mean mass.',
   ['Midpoints: 44.5, 54.5, 64.5 | Middles.', 'fx: 89, 272.5, 193.5 | Multiply.', 'Σfx = 555 and Σf = 10 | Add.', 'Mean = 55.5 kg | Divide.'], '55.5 kg')]
WORKED[('5-1', 5)] = [
 E('Classes 1–10 (f = 4), 11–20 (f = 9), 21–30 (f = 7), 31–40 (f = 5). Find the median class.',
   ['n = 25; the median is the 13th value | (25 + 1) ÷ 2.', 'Cumulative: 4, 13, 20, 25 | Running totals.', 'The 13th value is in the second class | First total reaching 13.', 'Median class = 11–20 | Result.'], '11–20'),
 E('Classes 0–9 (f = 2), 10–19 (f = 6), 20–29 (f = 8), 30–39 (f = 4). Estimate the median.',
   ['n = 20; n ÷ 2 = 10 | Position.', 'Cumulative: 2, 8, 16, 20 | Running totals.', 'Median class = 20–29 | Contains the 10th.', 'Median ≈ 19.5 + (10 − 8) ÷ 8 × 10 = 22 | Interpolate.'], 'About 22'),
 E('Using milk yields 5–9 (4), 10–14 (11), 15–19 (9), 20–24 (2), estimate the median.',
   ['n = 26; n ÷ 2 = 13 | Position.', 'Cumulative: 4, 15, 24, 26 | Running totals.', 'Median class = 10–14 | Contains the 13th.', 'Median ≈ 9.5 + (13 − 4) ÷ 11 × 5 = 13.6 | Interpolate.'], 'About 13.6 litres')]
WORKED[('5-1', 6)] = [
 E('Boda boda incomes: 500–999 (6), 1 000–1 499 (12), 1 500–1 999 (8), 2 000–2 499 (4). Find the mean income.',
   ['Midpoints: 749.5, 1 249.5, 1 749.5, 2 249.5 | Middles.', 'fx: 4 497; 14 994; 13 996; 8 998 | Multiply.', 'Σfx = 42 485 and Σf = 30 | Add.', 'Mean = 42 485 ÷ 30 = 1 416.2 | Divide.'], 'About Ksh 1 416'),
 E('Class A has mean 62 with 40 pupils and class B has mean 58 with 60 pupils. Find the mean of both classes together.',
   ['Total A = 62 × 40 = 2 480 | Sum of marks.', 'Total B = 58 × 60 = 3 480 | Sum of marks.', 'Total = 5 960 for 100 pupils | Add.', 'Mean = 5 960 ÷ 100 = 59.6 | Result.'], '59.6'),
 E('Explain why a school uses the modal class of shoe sizes when ordering stock. Sizes 3–4: 18 pupils, 5–6: 42, 7–8: 20.',
   ['Highest frequency = 42 | Compare.', 'Modal class = sizes 5–6 | Result.', 'Fraction = 42 ÷ 80 = 21/40 | Over the total.', 'Order the most pairs of sizes 5–6 | Interpret.'], 'Sizes 5–6; 21/40 of pupils')]

# ---------------- 5.2 Probability
WORKED[('5-2', 1)] = [
 E('A fair die is rolled once. Find the probability of a prime number.',
   ['Outcomes 1 to 6 are equally likely | Six outcomes.', 'Primes: 2, 3, 5 | Three favourable.', 'P = 3/6 | Favourable over total.', '= 1/2 | Simplify.'], '1/2'),
 E('A raffle sells 200 tickets and has one prize. Wanjiku buys 5 tickets. Find her chance of winning.',
   ['Total outcomes = 200 | Tickets.', 'Favourable = 5 | Her tickets.', 'P = 5/200 | Divide.', '= 1/40 = 0.025 | Simplify.'], '1/40'),
 E('A bag has 4 red and 6 white balls. Find P(red) and the expected number of reds in 50 draws with replacement.',
   ['P(red) = 4/10 = 0.4 | Favourable over total.', 'Expected = 50 × 0.4 | Draws times P.', '= 20 reds | Result.', 'The actual number may differ | Chance.'], '0.4; about 20')]
WORKED[('5-2', 2)] = [
 E('State the probability that it snows in Nairobi tomorrow and that the sun rises tomorrow.',
   ['Snow in Nairobi cannot happen | Impossible event.', 'P(snow) = 0 | Probability 0.', 'The sun will rise | Certain event.', 'P(sunrise) = 1 | Probability 1.'], '0 and 1'),
 E('The forecast gives P(rain) = 0.35 for tomorrow. Find P(no rain).',
   ['P(no rain) = 1 − P(rain) | Complement.', '= 1 − 0.35 | Substitute.', '= 0.65 | Subtract.', 'It lies between 0 and 1 | Check.'], '0.65'),
 E('A bus is late with probability 0.15. Find P(on time) and the number of late days expected in 40 days.',
   ['P(on time) = 1 − 0.15 = 0.85 | Complement.', 'Late days = 40 × 0.15 | Days times P.', '= 6 | Multiply.', 'About 6 days late | Interpret.'], '0.85; about 6 days')]
WORKED[('5-2', 3)] = [
 E('A spinner lands on red (0.2), blue (0.3) or green (0.5). Find P(red or blue).',
   ['Red and blue cannot both occur | Mutually exclusive.', 'P(red or blue) = 0.2 + 0.3 | Add.', '= 0.5 | Result.', 'Check: P(green) = 0.5 | 1 − 0.5.'], '0.5'),
 E('Pupils travel to school: P(walk) = 0.35 and P(matatu) = 0.45. Find P(walk or matatu) and P(another way).',
   ['P(walk or matatu) = 0.35 + 0.45 | Add.', '= 0.8 | Result.', 'P(other) = 1 − 0.8 | Complement.', '= 0.2 | Result.'], '0.8 and 0.2'),
 E('A die is rolled. Find P(an odd number or a 6).',
   ['Odd: 1, 3, 5 so P = 3/6 | Odd numbers.', 'P(6) = 1/6 | One outcome.', 'No outcome is both | Mutually exclusive.', 'P = 3/6 + 1/6 = 4/6 = 2/3 | Add.'], '2/3')]
WORKED[('5-2', 4)] = [
 E('A coin is tossed 50 times and a head appears 28 times. Find the experimental probability of a head.',
   ['Relative frequency = heads ÷ tosses | Formula.', '= 28 ÷ 50 | Substitute.', '= 0.56 | Divide.', 'The theory says 0.5 | Close.'], '0.56'),
 E('A die is rolled 200 times and shows a 6 on 38 rolls. Compare the experimental and theoretical probabilities.',
   ['Experimental = 38 ÷ 200 = 0.19 | Relative frequency.', 'Theoretical = 1/6 = 0.167 | Equally likely.', 'The difference is 0.023 | Subtract.', 'More rolls would bring them closer | Law of large numbers.'], '0.19 against 0.167'),
 E('300 seeds are planted and 255 germinate. Find the probability of germination and the number expected from 400 seeds.',
   ['P = 255 ÷ 300 = 0.85 | Relative frequency.', 'Expected = 400 × 0.85 | Seeds times P.', '= 340 | Multiply.', 'About 340 seeds | Interpret.'], '0.85; about 340 seeds')]
WORKED[('5-2', 5)] = [
 E('The chance of rain on Saturday is 0.3 and on Sunday 0.4, independent. Find P(rain on both days).',
   ['The days are independent | Check.', 'P(both) = 0.3 × 0.4 | Multiply.', '= 0.12 | Result.', 'A 12% chance | Interpret.'], '0.12'),
 E('A footballer scores a penalty with probability 0.8. Find P(scores two in a row) and P(scores at least one of two).',
   ['Both: 0.8 × 0.8 = 0.64 | Multiply.', 'Neither: 0.2 × 0.2 = 0.04 | Both miss.', 'At least one = 1 − 0.04 | Complement.', '= 0.96 | Result.'], '0.64 and 0.96'),
 E('Each of two machines is faulty with probability 0.05, independently. Find P(both faulty) and P(neither faulty).',
   ['Both: 0.05 × 0.05 = 0.0025 | Multiply.', 'Each works with probability 0.95 | Complement.', 'Neither: 0.95 × 0.95 | Multiply.', '= 0.9025 | Result.'], '0.0025 and 0.9025')]
WORKED[('5-2', 6)] = [
 E('A bag has 3 red and 2 blue balls. A ball is drawn, replaced and another drawn. Use a tree diagram to find P(RR), P(BB) and P(different).',
   ['P(R) = 3/5 and P(B) = 2/5 on every branch | Replacement.', 'P(RR) = 3/5 × 3/5 = 9/25 | Along the branch.', 'P(BB) = 2/5 × 2/5 = 4/25 | Along the branch.', 'P(different) = 6/25 + 6/25 = 12/25 | RB and BR.'], '9/25, 4/25 and 12/25'),
 E('A player scores each kick with probability 0.7. Draw a tree for two kicks and find P(both), P(exactly one) and P(none).',
   ['Score 0.7, miss 0.3 on each branch | Tree.', 'Both = 0.7 × 0.7 = 0.49 | Along the branch.', 'Exactly one = 0.7 × 0.3 + 0.3 × 0.7 = 0.42 | Two routes.', 'None = 0.3 × 0.3 = 0.09 | Check: total 1.'], '0.49, 0.42 and 0.09'),
 E('A seed germinates with probability 0.9. Two seeds are planted. Use a tree to find P(at least one germinates).',
   ['Fail = 0.1 on each branch | Complement.', 'Neither germinates = 0.1 × 0.1 = 0.01 | Along the branch.', 'At least one = 1 − 0.01 | Complement.', '= 0.99 | Result.'], '0.99')]
WORKED[('5-2', 7)] = [
 E('The probability that a pupil fails a test is 0.1. How many of 300 pupils are expected to fail?',
   ['Expected = n × P | Formula.', '= 300 × 0.1 | Substitute.', '= 30 | Multiply.', 'About 30 pupils | Interpret.'], 'About 30'),
 E('A raffle sells 1 000 tickets and has 3 prizes. Njeri buys 10 tickets. Estimate her chance of winning a prize.',
   ['Each ticket wins with probability 3/1 000 | Three prizes.', 'For 10 tickets: 10 × 3/1 000 | Add the chances.', '= 30/1 000 = 0.03 | Multiply.', 'About a 3% chance | Interpret.'], 'About 0.03'),
 E('The forecast says a 70% chance of rain each day this week. How many rainy days are expected in 7 days?',
   ['P(rain) = 0.7 | Convert.', 'Expected = 7 × 0.7 | Days times P.', '= 4.9 | Multiply.', 'About 5 days | Round.'], 'About 5 days')]
