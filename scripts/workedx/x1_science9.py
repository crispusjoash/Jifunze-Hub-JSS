"""Worked examples for Grade 9 Integrated Science. Key: ('grade9/integrated-science', module number, topic number)"""
D = 'grade9/integrated-science'
WORKED = {}

# ---- 1.1 Structure of the atom
WORKED[(D, '1-1', 1)] = [
 ('A sodium atom has atomic number 11 and mass number 23. How many protons, neutrons and electrons does it have?', [('Protons = atomic number = 11', 'The atomic number counts the protons.'), ('Electrons = protons = 11', 'A neutral atom has equal protons and electrons.'), ('Neutrons = mass number − atomic number = 23 − 11', 'Mass number counts protons and neutrons together.'), ('= 12', 'Subtract.')], '11 protons, 11 electrons, 12 neutrons'),
 ('Chlorine has atomic number 17 and mass number 35. Find its numbers of protons, electrons and neutrons.', [('Protons = 17 and electrons = 17', 'Atomic number and neutral atom.'), ('Neutrons = 35 − 17', 'Mass number minus atomic number.'), ('= 18', 'Subtract.')], '17 protons, 17 electrons, 18 neutrons'),
 ('Aluminium (used for sufuria and window frames) has atomic number 13 and mass number 27. Find the particles and the total charge on the nucleus.', [('Protons = 13, electrons = 13, neutrons = 27 − 13 = 14', 'Use the three rules.'), ('Each proton has charge +1 and neutrons have no charge', 'Only protons carry charge.'), ('Nuclear charge = +13', 'Equal to the atomic number.')], '13 p, 13 e, 14 n; nuclear charge +13')]
WORKED[(D, '1-1', 2)] = [
 ('A magnesium atom has 12 protons and 12 neutrons. Find its mass number.', [('Mass number = protons + neutrons', 'Definition.'), ('= 12 + 12', 'Substitute.'), ('= 24', 'Add.')], 'Mass number 24'),
 ('Potassium has atomic number 19 and mass number 39. Find the number of neutrons.', [('Neutrons = mass number − atomic number', 'Rearrange the definition.'), ('= 39 − 19', 'Substitute.'), ('= 20', 'Subtract.')], '20 neutrons'),
 ('An atom has mass number 56 and 30 neutrons. Find its atomic number and name the element from the periodic table.', [('Protons = mass number − neutrons', 'Rearrange.'), ('= 56 − 30 = 26', 'Subtract.'), ('Atomic number 26 is iron (Fe)', 'Look up 26 in the periodic table.')], 'Atomic number 26, iron')]
WORKED[(D, '1-1', 3)] = [
 ('Draw the electron arrangement of lithium (atomic number 3).', [('Electrons = 3', 'Equal to the atomic number.'), ('First shell holds up to 2: 2', 'Fill the first shell.'), ('The last electron goes in the second shell: 1', 'Remaining electron.'), ('Electron arrangement 2, 1', 'Draw 2 dots in the first circle and 1 in the second.')], '2, 1'),
 ('Write and describe the electron arrangement of oxygen (atomic number 8).', [('Electrons = 8', 'Atomic number.'), ('First shell: 2', 'Fill it first.'), ('Second shell: 8 − 2 = 6', 'The rest.'), ('Arrangement 2, 6: six outer electrons', 'It needs 2 more to fill the shell.')], '2, 6'),
 ('Write the electron arrangement of chlorine (17) and calcium (20).', [('Chlorine: 2 in the first shell, 8 in the second, 17 − 10 = 7 in the third', 'Shells hold 2, 8, 8.'), ('Chlorine = 2, 8, 7', 'Seven outer electrons.'), ('Calcium: 2, 8, 8 uses 18; the last 2 go to the fourth shell', '20 − 18 = 2.'), ('Calcium = 2, 8, 8, 2', 'Two outer electrons.')], 'Chlorine 2, 8, 7; calcium 2, 8, 8, 2')]
WORKED[(D, '1-1', 6)] = [
 ('Write the electron configuration of carbon (6) and state its group and period.', [('Electrons = 6', 'Atomic number.'), ('2 in the first shell, 4 in the second', '6 − 2 = 4.'), ('Configuration 2, 4', 'Write it.'), ('Outer electrons = 4, shells = 2: group 4 (14), period 2', 'Group = outer electrons; period = number of shells.')], '2, 4; group 4, period 2'),
 ('Write the electron configuration of sodium (11), the metal in common salt, and state its group and period.', [('11 electrons: 2 + 8 + 1', 'Fill the shells in order.'), ('Configuration 2, 8, 1', 'Write it.'), ('1 outer electron: group 1; 3 shells: period 3', 'Read off.')], '2, 8, 1; group 1, period 3'),
 ('Write the configurations of argon (18) and potassium (19) and explain why argon is unreactive.', [('Argon: 2, 8, 8', 'Fill the shells.'), ('Potassium: 2, 8, 8, 1', 'The 19th electron starts a new shell.'), ('Argon has a full outer shell, so it does not need to gain or lose electrons', 'Stable.')], 'Argon 2, 8, 8 (stable); potassium 2, 8, 8, 1')]

# ---- 1.2 Metals and alloys
WORKED[(D, '1-2', 2)] = [
 ('Brass is 70% copper and 30% zinc. How much copper and zinc are in a 500 g brass ornament?', [('Copper = 70/100 × 500', 'Percentage of the mass.'), ('= 350 g', 'Calculate.'), ('Zinc = 30/100 × 500 = 150 g', 'Second metal.'), ('Check: 350 + 150 = 500', 'The parts add to the whole.')], '350 g copper and 150 g zinc'),
 ('Solder is 60% tin and 40% lead. How much of each is in 250 g of solder?', [('Tin = 60/100 × 250 = 150 g', 'Percentage.'), ('Lead = 40/100 × 250 = 100 g', 'Percentage.'), ('150 + 100 = 250 g', 'Check.')], '150 g tin and 100 g lead'),
 ('Gold jewellery is 18 carat, meaning 18 parts in 24 are pure gold. Find the percentage of gold and the mass of gold in a 40 g ring.', [('Percentage = 18 ÷ 24 × 100', 'Fraction as a percentage.'), ('= 75%', 'Calculate.'), ('Gold = 75/100 × 40', 'Of the ring.'), ('= 30 g', 'Calculate.')], '75%; 30 g of gold')]

# ---- 2.1 Nutrition in plants
WORKED[(D, '2-1', 3)] = [
 ('Show that the equation 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂ for photosynthesis is balanced.', [('Left: C = 6, H = 6 × 2 = 12, O = 6 × 2 + 6 = 18', 'Count each atom.'), ('Right: C = 6, H = 12, O = 6 + 6 × 2 = 18', 'Count each atom.'), ('Both sides have C 6, H 12, O 18', 'Atoms are not lost or made.')], 'Balanced'),
 ('How many molecules of carbon dioxide and water are needed to make 3 molecules of glucose, and how many molecules of oxygen are released?', [('One glucose needs 6 CO₂ and 6 H₂O', 'From the equation.'), ('Three glucose: 3 × 6 = 18 CO₂ and 18 H₂O', 'Multiply by 3.'), ('Oxygen released: 3 × 6 = 18 O₂', 'Six per glucose.')], '18 CO₂, 18 H₂O and 18 O₂'),
 ('A maize leaf takes in 12 molecules of carbon dioxide. How many glucose molecules can it make and how many oxygen molecules are given out?', [('6 CO₂ make 1 glucose', 'From the equation.'), ('Glucose = 12 ÷ 6', 'Divide.'), ('= 2', 'Result.'), ('O₂ = 12', 'The same number of O₂ as CO₂.')], '2 glucose and 12 oxygen')]
WORKED[(D, '2-1', 6)] = [
 ('A water plant (Elodea) gives off 30 bubbles in 2 minutes with the lamp 10 cm away. Find the rate of photosynthesis in bubbles per minute.', [('Rate = bubbles ÷ time', 'Formula.'), ('= 30 ÷ 2', 'Substitute.'), ('= 15 bubbles per minute', 'Divide.')], '15 bubbles per minute'),
 ('At 20 cm from the lamp the same plant gives 12 bubbles in 2 minutes. Find the rate and the percentage fall from the rate at 10 cm.', [('Rate = 12 ÷ 2 = 6 per minute', 'Rate at 20 cm.'), ('Fall = 15 − 6 = 9', 'Difference.'), ('Percentage fall = 9 ÷ 15 × 100 = 60%', 'Over the first rate.'), ('Light gets weaker with distance, so photosynthesis slows', 'Conclusion.')], '6 bubbles per minute; a 60% fall'),
 ('Light intensity is 100 units at 10 cm. It is inversely proportional to the distance squared. Find it at 20 cm and at 5 cm.', [('Intensity ∝ 1 ÷ d²', 'The rule.'), ('At 20 cm: 100 × (10 ÷ 20)² = 100 × 1/4 = 25', 'Distance doubled, so a quarter.'), ('At 5 cm: 100 × (10 ÷ 5)² = 100 × 4 = 400', 'Distance halved, so four times.')], '25 units at 20 cm; 400 units at 5 cm')]

# ---- 2.2 Nutrition in animals
WORKED[(D, '2-2', 7)] = [
 ('Carbohydrates give 17 kJ of energy per gram. How much energy is in 50 g of carbohydrate?', [('Energy = mass × energy per gram', 'Formula.'), ('= 50 × 17', 'Substitute.'), ('= 850 kJ', 'Multiply.')], '850 kJ'),
 ('A meal has 60 g carbohydrate (17 kJ/g), 20 g protein (17 kJ/g) and 15 g fat (37 kJ/g). Find its total energy.', [('Carbohydrate: 60 × 17 = 1 020 kJ', 'First part.'), ('Protein: 20 × 17 = 340 kJ', 'Second part.'), ('Fat: 15 × 37 = 555 kJ', 'Third part.'), ('Total = 1 020 + 340 + 555 = 1 915 kJ', 'Add.')], '1 915 kJ'),
 ('A teenager needs 10 000 kJ a day. What percentage of this does the meal above supply?', [('Percentage = 1 915 ÷ 10 000 × 100', 'Part over whole.'), ('= 19.15%', 'Calculate.'), ('About 19%, so the other meals must supply the remaining 81%', 'Conclusion.')], 'About 19%')]

# ---- 2.4 Interdependence
WORKED[(D, '2-4', 1)] = [
 ('A student counts the plants in five 1 m² quadrats: 3, 5, 4, 6, 2. A field is 200 m². Estimate the number of plants.', [('Mean per quadrat = (3 + 5 + 4 + 6 + 2) ÷ 5 = 20 ÷ 5', 'Average count.'), ('= 4 plants per m²', 'Divide.'), ('Field total = 4 × 200', 'Scale to the whole field.'), ('= 800 plants', 'Multiply.')], 'About 800 plants'),
 ('In a quadrat of 0.5 m² there are 9 grass tufts. Estimate the number in a 100 m² pasture.', [('Per m² = 9 ÷ 0.5 = 18', 'Convert to 1 m².'), ('Pasture = 18 × 100', 'Scale up.'), ('= 1 800 tufts', 'Multiply.')], '1 800 tufts'),
 ('To estimate the tilapia in a pond, 20 fish are caught, marked and released. A later catch of 30 fish has 6 marked. Estimate the population.', [('Marked fraction in the second catch = 6/30 = 1/5', 'The sample shows the fraction marked.'), ('That equals 20 ÷ N, so N = 20 × 30 ÷ 6', 'Capture-recapture formula.'), ('= 100 fish', 'Calculate.')], 'About 100 fish')]
WORKED[(D, '2-4', 2)] = [
 ('In the chain grass → grasshopper → frog → snake, the grass holds 10 000 kJ. Only 10% passes to the next level. Find the energy at each level.', [('Grasshopper = 10% of 10 000 = 1 000 kJ', 'First transfer.'), ('Frog = 10% of 1 000 = 100 kJ', 'Second transfer.'), ('Snake = 10% of 100 = 10 kJ', 'Third transfer.')], 'Grasshopper 1 000 kJ, frog 100 kJ, snake 10 kJ'),
 ('A hawk in the chain grass → grasshopper → lizard → hawk gets 50 kJ. How much energy did the grass have?', [('Each step passes 10%, so the previous level has 10 times as much', 'Reverse the transfer.'), ('Lizard = 50 × 10 = 500 kJ', 'One step back.'), ('Grasshopper = 5 000 kJ and grass = 50 000 kJ', 'Two more steps back.')], '50 000 kJ'),
 ('How much of the energy in grass is lost before it reaches a snake three steps along, and where does it go?', [('Passed on = 10% at every step: 1/10 × 1/10 × 1/10 = 1/1 000', 'Three transfers.'), ('Percentage passed = 0.1%', 'As a percentage.'), ('Lost = 100 − 0.1 = 99.9%', 'Heat, movement, waste.')], '99.9% is lost as heat, movement and waste')]

# ---- 3.1 Curved mirrors
WORKED[(D, '3-1', 2)] = [
 ('A concave mirror has radius of curvature 20 cm. Find its focal length.', [('f = R ÷ 2', 'The focus is halfway to the centre of curvature.'), ('= 20 ÷ 2', 'Substitute.'), ('= 10 cm', 'Divide.')], '10 cm'),
 ('A concave mirror has focal length 15 cm. Find its radius of curvature.', [('R = 2f', 'Rearrange.'), ('= 2 × 15', 'Substitute.'), ('= 30 cm', 'Multiply.')], '30 cm'),
 ('An object is 30 cm from a concave mirror of focal length 10 cm. Find the image distance using 1/f = 1/u + 1/v.', [('1/v = 1/f − 1/u = 1/10 − 1/30', 'Rearrange.'), ('= 3/30 − 1/30 = 2/30', 'Common denominator.'), ('v = 30 ÷ 2 = 15 cm', 'Invert.'), ('The image is real, in front of the mirror', 'Positive v is a real image.')], 'Image 15 cm in front of the mirror'),
 ('An object is 5 cm from a concave mirror of focal length 10 cm. Find the image distance and describe the image.', [('1/v = 1/10 − 1/5 = 1/10 − 2/10', 'Substitute.'), ('= −1/10, so v = −10 cm', 'Negative v.'), ('The image is behind the mirror: virtual and upright', 'Object inside the focal length.')], 'v = −10 cm: a virtual image behind the mirror')]
WORKED[(D, '3-1', 3)] = [
 ('The object is 30 cm from the mirror and the image is 15 cm from it. Find the magnification and describe the size.', [('m = image distance ÷ object distance', 'Formula for size change.'), ('= 15 ÷ 30', 'Substitute.'), ('= 0.5', 'Divide.'), ('Less than 1: the image is diminished', 'Smaller than the object.')], 'm = 0.5, diminished'),
 ('An object is 5 cm from a concave mirror and its virtual image is 10 cm behind it. Find the magnification.', [('m = 10 ÷ 5', 'Sizes of the distances.'), ('= 2', 'Divide.'), ('Greater than 1, so the image is magnified (and upright, virtual)', 'Like a shaving mirror.')], 'm = 2, magnified'),
 ('An object 4 cm tall gives an image with magnification 3. Find the image height.', [('Image height = m × object height', 'Definition.'), ('= 3 × 4', 'Substitute.'), ('= 12 cm', 'Multiply.')], '12 cm')]

# ---- 3.2 Waves
WORKED[(D, '3-2', 3)] = [
 ('A wave has frequency 5 Hz and wavelength 2 m. Find its speed.', [('v = f × λ', 'Wave equation.'), ('= 5 × 2', 'Substitute.'), ('= 10 m/s', 'Multiply.')], '10 m/s'),
 ('A wave takes 0.02 s to complete one oscillation. Find its period and frequency.', [('Period T = 0.02 s', 'Time for one wave.'), ('f = 1 ÷ T', 'Frequency from the period.'), ('= 1 ÷ 0.02 = 50 Hz', 'Divide.')], 'T = 0.02 s; f = 50 Hz'),
 ('Sound travels at 340 m/s. Find the wavelength of a note of frequency 170 Hz.', [('λ = v ÷ f', 'Rearrange.'), ('= 340 ÷ 170', 'Substitute.'), ('= 2 m', 'Divide.')], '2 m'),
 ('A radio wave travels at 3 × 10⁸ m/s. Find the wavelength of a station on 100 MHz (1 × 10⁸ Hz).', [('λ = v ÷ f = 3 × 10⁸ ÷ 1 × 10⁸', 'Substitute.'), ('= 3 m', 'Divide.')], '3 m')]
WORKED[(D, '3-2', 4)] = [
 ('A ship sends an echo-sounder pulse and the echo returns from the sea bed after 0.4 s. Sound travels at 1 500 m/s in water. Find the depth.', [('The pulse goes down and back, so distance = speed × time ÷ 2', 'Two-way trip.'), ('= 1 500 × 0.4 ÷ 2', 'Substitute.'), ('= 300 m', 'Calculate.')], '300 m'),
 ('A boy shouts and hears the echo from a cliff after 2 s. Speed of sound is 340 m/s. How far is the cliff?', [('Total distance = 340 × 2 = 680 m', 'Out and back.'), ('Distance to the cliff = 680 ÷ 2', 'Half the trip.'), ('= 340 m', 'Divide.')], '340 m'),
 ('An ultrasound pulse in water at 1 500 m/s returns from a shoal of fish after 0.02 s. How deep is the shoal?', [('Depth = 1 500 × 0.02 ÷ 2', 'Substitute.'), ('= 30 ÷ 2', 'Multiply.'), ('= 15 m', 'Divide.')], '15 m')]
