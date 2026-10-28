"""Worked examples for the Grade 8 subjects (Agriculture and Nutrition, Pre-Technical, Integrated Science, Social Studies) where the topic has numbers and none were given yet."""
A = 'grade8/agriculture-nutrition'; P = 'grade8/pre-technical'; S = 'grade8/integrated-science'; SS = 'grade8/social-studies'
WORKED = {}

# ---------------- Agriculture and Nutrition
WORKED[(A, '1-1', 1)] = [
 ('A field rises 3 m over a horizontal distance of 60 m. Find the slope as a percentage.', [('Slope % = rise ÷ run × 100', 'Formula.'), ('= 3 ÷ 60 × 100', 'Substitute.'), ('= 5%', 'Calculate. A gentle slope.')], '5%'),
 ('A hillside rises 30 m over 100 m. Find the slope and say whether terraces are needed (steeper than 15%).', [('Slope = 30 ÷ 100 × 100 = 30%', 'Calculate.'), ('30% is greater than 15%', 'Compare.'), ('So terraces or contour strips are needed to stop erosion', 'Conclusion.')], '30%, terraces needed'),
 ('A bare slope loses 40 tonnes of soil per hectare a year. Mulching cuts the loss by 75%. How much is lost with mulch?', [('Reduction = 75/100 × 40 = 30 tonnes', 'Percentage.'), ('Loss with mulch = 40 − 30', 'Subtract.'), ('= 10 tonnes per hectare', 'Result.')], '10 tonnes per hectare')]
WORKED[(A, '2-4', 1)] = [
 ('Fish contains about 20 g of protein in every 100 g. How much protein is in a 150 g portion?', [('Protein = 20/100 × 150', 'Fraction of the portion.'), ('= 30 g', 'Calculate.')], '30 g'),
 ('A child needs about 40 g of protein a day. What fraction of this does the 150 g fish portion give?', [('Fraction = 30 ÷ 40', 'Part over whole.'), ('= 3/4 = 75%', 'Simplify.')], '75% of the day\'s protein'),
 ('Three fish weigh 450 g, 600 g and 750 g in total. Find the mean mass and the protein in an average fish (20 g per 100 g).', [('Total = 450 + 600 + 750 = 1 800 g', 'Add.'), ('Mean = 1 800 ÷ 3 = 600 g', 'Divide.'), ('Protein = 20/100 × 600 = 120 g', 'Percentage.')], 'Mean 600 g; 120 g of protein')]
WORKED[(A, '2-4', 3)] = [
 ('A chicken is roasted for 40 minutes per kilogram plus 20 minutes extra. How long for a 1.5 kg bird?', [('Time = 40 × 1.5 + 20', 'Rule.'), ('= 60 + 20', 'Multiply first.'), ('= 80 minutes', 'Add.')], '80 minutes (1 hour 20 minutes)'),
 ('How long for a 2 kg chicken?', [('Time = 40 × 2 + 20', 'Rule.'), ('= 100 minutes', 'Calculate.'), ('= 1 hour 40 minutes', 'Convert.')], '1 hour 40 minutes'),
 ('A 2.5 kg chicken is put in the oven at 5:30 pm. When is it ready, and what is the safe inside temperature?', [('Time = 40 × 2.5 + 20 = 120 minutes = 2 hours', 'Rule.'), ('Ready at 5:30 pm + 2 hours = 7:30 pm', 'Add.'), ('The middle must reach at least 75 °C', 'Cook until no pink shows.')], 'Ready at 7:30 pm; at least 75 °C inside')]
WORKED[(A, '2-5', 2)] = [
 ('About 25 litres of milk make 1 kg of butter. How much butter from 100 litres?', [('Butter = 100 ÷ 25', 'Divide.'), ('= 4 kg', 'Calculate.')], '4 kg'),
 ('Ghee is made from the butter and gives about 80% of its mass. Find the ghee from 4 kg of butter.', [('Ghee = 80/100 × 4', 'Percentage.'), ('= 3.2 kg', 'Calculate.')], '3.2 kg'),
 ('Ghee sells at Ksh 900 per kg. Find the value of 3.2 kg of ghee.', [('Value = 3.2 × 900', 'Mass times price per kg.'), ('= 2 880', 'Multiply.'), ('Ghee keeps for months, unlike fresh milk', 'Why processing adds value.')], 'Ksh 2 880')]
WORKED[(A, '2-5', 3)] = [
 ('Fresh beef is 70% water. How much dry matter is in 4 kg?', [('Dry matter = 30% of 4', '100% − 70%.'), ('= 1.2 kg', 'Calculate.')], '1.2 kg'),
 ('Beef is dried to 20% moisture to make biltong. Find the mass of biltong from 4 kg.', [('Biltong is 80% dry matter', '100% − 20%.'), ('Mass = 1.2 ÷ 0.8', 'Divide.'), ('= 1.5 kg', 'Result.')], '1.5 kg'),
 ('Find the mass of water lost and the percentage lost from the 4 kg.', [('Water lost = 4 − 1.5 = 2.5 kg', 'Subtract.'), ('% = 2.5 ÷ 4 × 100', 'Over the original.'), ('= 62.5%', 'Calculate.')], '2.5 kg; 62.5%')]
WORKED[(A, '3-1', 1)] = [
 ('One bacterium on a dirty chopping board divides every 20 minutes. How many are there after 1 hour?', [('Doublings = 60 ÷ 20 = 3', 'How many 20-minute steps.'), ('Number = 2³ = 2 × 2 × 2', 'Each step doubles.'), ('= 8', 'Multiply.')], '8 bacteria'),
 ('How many after 2 hours?', [('Doublings = 120 ÷ 20 = 6', 'Steps.'), ('Number = 2⁶', 'Doubling six times.'), ('= 64', 'Calculate.')], '64 bacteria'),
 ('How many after 4 hours if food is left out, and why must food be refrigerated?', [('Doublings = 240 ÷ 20 = 12', 'Steps.'), ('Number = 2¹² = 4 096', 'Calculate.'), ('Cold slows bacteria down, so refrigeration keeps the number low', 'Conclusion.')], '4 096 bacteria')]
WORKED[(A, '4-2', 1)] = [
 ('A cow drinks about 50 litres of water a day. How much do 8 cows need each day?', [('Daily need = 8 × 50', 'Cows times water each.'), ('= 400 litres', 'Multiply.')], '400 litres'),
 ('A trough is 2 m long, 0.5 m wide and 0.4 m deep. Find its capacity in litres (1 m³ = 1 000 litres).', [('Volume = 2 × 0.5 × 0.4', 'Length × width × depth.'), ('= 0.4 m³', 'Multiply.'), ('= 0.4 × 1 000 = 400 litres', 'Convert.')], '400 litres'),
 ('For how many days does a full 2 000-litre tank supply the 8 cows?', [('Days = 2 000 ÷ 400', 'Divide.'), ('= 5 days', 'Result. Refill the tank in time.')], '5 days')]

# ---------------- Pre-Technical Studies Grade 8
WORKED[(P, '1-2', 1)] = [
 ('A phone holds photographs of 5 MB each. How many fit on a 2 GB memory card? (1 GB = 1 000 MB)', [('2 GB = 2 × 1 000 = 2 000 MB', 'Convert.'), ('Photos = 2 000 ÷ 5', 'Divide.'), ('= 400', 'Result.')], '400 photographs'),
 ('A 16 GB flash disk is used to store 4 GB movies. How many movies fit?', [('Movies = 16 ÷ 4', 'Divide.'), ('= 4', 'Result.')], '4 movies'),
 ('A 600 MB file is downloaded at 5 MB per second. How long does it take?', [('Time = size ÷ speed', 'Formula.'), ('= 600 ÷ 5 = 120 seconds', 'Divide.'), ('= 2 minutes', 'Convert.')], '2 minutes')]
WORKED[(P, '1-3', 3)] = [
 ('Maize flour costs Ksh 130 for 2 kg and Ksh 300 for 5 kg. Find the price per kg of each.', [('2 kg pack: 130 ÷ 2 = 65', 'Unit price.'), ('5 kg pack: 300 ÷ 5 = 60', 'Unit price.')], 'Ksh 65 per kg and Ksh 60 per kg'),
 ('Which is the better buy and how much is saved on 10 kg?', [('The 5 kg pack is cheaper per kg', '60 is less than 65.'), ('Saving per kg = 65 − 60 = 5', 'Subtract.'), ('On 10 kg: 10 × 5 = 50', 'Multiply.')], 'The 5 kg pack; saves Ksh 50 on 10 kg'),
 ('A shopkeeper marks an item Ksh 1 000 then gives a 15% discount. Find the price you pay and check your change from Ksh 1 000.', [('Discount = 15/100 × 1 000 = 150', 'Percentage.'), ('Price = 1 000 − 150 = 850', 'Subtract.'), ('Change = 1 000 − 850 = 150', 'Always check the receipt and change.')], 'Ksh 850; change Ksh 150')]
WORKED[(P, '3-1', 1)] = [
 ('A concrete mix is 1 part cement, 2 parts sand and 4 parts ballast by volume. How much of each is in 14 buckets of mix?', [('Total parts = 1 + 2 + 4 = 7', 'Add the ratio.'), ('1 part = 14 ÷ 7 = 2 buckets', 'One part.'), ('Cement 2, sand 4, ballast 8 buckets', 'Multiply each by 2.')], '2 cement, 4 sand, 8 ballast'),
 ('Mortar for a wall is 1 cement to 3 sand. How much of each in 12 buckets?', [('Total parts = 4', 'Add.'), ('1 part = 12 ÷ 4 = 3 buckets', 'One part.'), ('Cement 3 buckets, sand 9 buckets', 'Multiply.')], '3 cement and 9 sand'),
 ('A plywood board is 1.2 m by 2.4 m with 3 layers (veneers) each 2 mm thick. Find its area and thickness.', [('Area = 1.2 × 2.4 = 2.88 m²', 'Multiply.'), ('Thickness = 3 × 2 = 6 mm', 'Add the layers.'), ('Each layer\'s grain runs across the next for strength', 'Why composites are strong.')], '2.88 m²; 6 mm thick')]
WORKED[(P, '4-2', 3)] = [
 ('On a map with scale 1 cm : 5 km, a factory is 6 cm from the market. Find the real distance.', [('Distance = 6 × 5', 'Map length times the scale.'), ('= 30 km', 'Multiply.')], '30 km'),
 ('A lorry travels 30 km at 60 km/h. Find the time taken.', [('Time = distance ÷ speed', 'Formula.'), ('= 30 ÷ 60', 'Substitute.'), ('= 0.5 hours = 30 minutes', 'Divide.')], '30 minutes'),
 ('Transport costs Ksh 25 per km. Find the cost of one trip of 30 km and of a return trip.', [('One way = 30 × 25 = 750', 'Multiply.'), ('Return = 2 × 750 = 1 500', 'Double.'), ('A site nearer the market would cut this cost', 'Why location matters.')], 'Ksh 750 one way; Ksh 1 500 return')]
WORKED[(P, '5-4', 2)] = [
 ('A learner saves Ksh 500 each month for 12 months. How much is saved?', [('Total = 500 × 12', 'Multiply.'), ('= 6 000', 'Calculate.')], 'Ksh 6 000'),
 ('Ksh 10 000 earns 5% a year compound interest in a bank. Find the amount after 2 years.', [('Year 1: 10 000 × 1.05 = 10 500', 'Add 5%.'), ('Year 2: 10 500 × 1.05 = 11 025', 'Add 5% again.'), ('Interest earned = 11 025 − 10 000 = 1 025', 'Subtract.')], 'Ksh 11 025; interest Ksh 1 025'),
 ('Compare with keeping the Ksh 10 000 at home. Find the difference after 2 years.', [('At home: 10 000 (no growth, and a risk of theft)', 'No interest.'), ('Difference = 11 025 − 10 000', 'Subtract.'), ('= 1 025 more in the bank', 'Result.')], 'Ksh 1 025 more in the bank')]

# ---------------- Integrated Science Grade 8
WORKED[(S, '2-2', 2)] = [
 ('A potato strip of mass 20 g is left in pure water and becomes 24 g. Find the percentage change in mass.', [('Change = 24 − 20 = 4 g', 'Subtract.'), ('% change = 4 ÷ 20 × 100', 'Over the starting mass.'), ('= +20%', 'The strip gained water by osmosis.')], '+20%'),
 ('A potato strip of mass 20 g is left in strong salt solution and becomes 16 g. Find the percentage change.', [('Change = 16 − 20 = −4 g', 'Subtract.'), ('% change = −4 ÷ 20 × 100', 'Over the starting mass.'), ('= −20%', 'It lost water to the strong solution.')], '−20%'),
 ('Four strips are in solutions of 0%, 1%, 2% and 3% salt. Their changes are +20%, +5%, −8% and −18%. At about which strength is there no change?', [('The change goes from +5% to −8%', 'The sign changes between 1% and 2%.'), ('Zero change is where the water movement in equals out', 'Same concentration as the cell.'), ('Estimate by proportion: 1% + 5 ÷ 13 ≈ 1.4%', 'Interpolate between the two results.')], 'About 1.4% salt')]
WORKED[(S, '2-2', 1)] = [
 ('Ink spreads through 100 ml of cold water in 60 seconds and through warm water in 20 seconds. How many times faster is it in warm water?', [('Ratio = 60 ÷ 20', 'Time cold over time warm.'), ('= 3', 'Divide.'), ('Particles move faster when heated, so diffusion is 3 times faster', 'Conclusion.')], '3 times faster'),
 ('A scent spreads 6 m across a room in 30 seconds. Find the average speed of the scent.', [('Speed = distance ÷ time', 'Formula.'), ('= 6 ÷ 30', 'Substitute.'), ('= 0.2 m/s', 'Divide.')], '0.2 m/s'),
 ('A cell has 100 oxygen particles outside for every 20 inside. In which direction do particles move and what is the difference?', [('Outside = 100, inside = 20', 'Compare.'), ('Difference = 100 − 20 = 80', 'Subtract.'), ('Particles move from high to low concentration: into the cell', 'Direction.')], 'Into the cell, down a difference of 80')]

# ---------------- Social Studies Grade 8
WORKED[(SS, '3-4', 3)] = [
 ('Kenya\'s population was about 38.6 million in 2009 and 47.6 million in 2019. Find the increase and the percentage increase.', [('Increase = 47.6 − 38.6', 'Subtract.'), ('= 9.0 million', 'Calculate.'), ('% increase = 9.0 ÷ 38.6 × 100', 'Over the first figure.'), ('= 23.3%', 'Calculate.')], '9.0 million; 23.3%'),
 ('Find the average yearly growth of the population from 2009 to 2019.', [('Years = 2019 − 2009 = 10', 'Subtract.'), ('Yearly increase = 9.0 ÷ 10', 'Divide.'), ('= 0.9 million (900 000) people a year', 'Calculate.')], '0.9 million a year'),
 ('Kenya has an area of about 580 000 km². Find the population density in 2019.', [('Density = population ÷ area', 'Formula.'), ('= 47 600 000 ÷ 580 000', 'Substitute.'), ('= 82 people per km²', 'Divide.')], 'About 82 people per km²')]
WORKED[(SS, '3-4', 2)] = [
 ('In a year 12 000 people arrive in a town and 9 000 leave. Find the net migration.', [('Net = arrivals − departures', 'Definition.'), ('= 12 000 − 9 000', 'Substitute.'), ('= +3 000', 'Gain.')], '+3 000'),
 ('A rural area has 4 000 arrivals and 7 500 departures. Find the net migration and say what it means.', [('Net = 4 000 − 7 500', 'Substitute.'), ('= −3 500', 'Loss.'), ('The population is shrinking as people leave for towns', 'Interpretation.')], '−3 500'),
 ('A town of 50 000 people has net migration of +3 000. Find the new population and the percentage growth from migration alone.', [('New = 50 000 + 3 000 = 53 000', 'Add.'), ('% = 3 000 ÷ 50 000 × 100', 'Over the original.'), ('= 6%', 'Calculate.')], '53 000; 6%')]
WORKED[(SS, '4-1', 2)] = [
 ('A map has the scale 1 : 50 000. A road measures 4.6 cm on the map. Find the real distance in km.', [('1 cm = 50 000 cm = 0.5 km', 'Convert the scale.'), ('Distance = 4.6 × 0.5', 'Map length times the scale.'), ('= 2.3 km', 'Calculate.')], '2.3 km'),
 ('A winding river is measured with a thread as 9.2 cm. Find its real length on the same map.', [('Straighten the thread and measure 9.2 cm', 'Thread method for curves.'), ('Length = 9.2 × 0.5', 'Scale.'), ('= 4.6 km', 'Calculate.')], '4.6 km'),
 ('On the map each grid square has sides of 2 cm. Find the area of one square on the ground, and of a lake covering 24 squares.', [('2 cm = 2 × 0.5 = 1 km', 'Side on the ground.'), ('One square = 1 × 1 = 1 km²', 'Area.'), ('Lake = 24 × 1 = 24 km²', 'Multiply.')], '1 km² per square; 24 km²')]
WORKED[(SS, '4-2', 2)] = [
 ('Temperature falls by 6.5 °C for every 1 000 m of height. A town at sea level is 27 °C. Find the temperature at a town 1 700 m above sea level.', [('Fall = 1 700 ÷ 1 000 × 6.5', 'Per thousand metres.'), ('= 11.05 °C', 'Calculate.'), ('Temperature = 27 − 11.05 = 15.95 °C', 'Subtract.')], 'About 16 °C'),
 ('Find the temperature at the top of Mount Kenya (5 199 m) from the same sea level temperature.', [('Fall = 5 199 ÷ 1 000 × 6.5 = 33.8 °C', 'Calculate.'), ('Temperature = 27 − 33.8', 'Subtract.'), ('= −6.8 °C', 'Below freezing, so snow stays on the peak.')], '−6.8 °C'),
 ('The temperature on a hill is 18 °C while at the base (near sea level) it is 27 °C. How high is the hill?', [('Fall = 27 − 18 = 9 °C', 'Subtract.'), ('Height = 9 ÷ 6.5 × 1 000', 'Reverse the rule.'), ('= 1 385 m', 'Calculate.')], 'About 1 385 m')]
WORKED[(SS, '4-3', 3)] = [
 ('About 7% of Kenya\'s 580 000 km² is forest. Find the forest area.', [('Forest = 7/100 × 580 000', 'Percentage.'), ('= 40 600 km²', 'Calculate.')], '40 600 km²'),
 ('The Constitution requires at least 10% tree cover. Find the area needed and the extra area to plant.', [('Needed = 10/100 × 580 000 = 58 000 km²', 'Percentage.'), ('Extra = 58 000 − 40 600', 'Subtract.'), ('= 17 400 km²', 'Calculate.')], '58 000 km² needed; 17 400 km² to add'),
 ('A school plants 3 000 seedlings and 80% survive. How many trees grow, and how many seedlings are needed to get 3 000 trees?', [('Survive = 80/100 × 3 000 = 2 400', 'Percentage.'), ('For 3 000 trees: 3 000 ÷ 0.8', 'Divide by the survival rate.'), ('= 3 750 seedlings', 'Calculate.')], '2 400 trees; 3 750 seedlings')]
