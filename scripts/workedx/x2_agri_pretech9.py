"""Worked examples for Grade 9 Agriculture and Nutrition and Pre-Technical Studies."""
A = 'grade9/agriculture-nutrition'; P = 'grade9/pre-technical'
WORKED = {}

# ---------------- Agriculture and Nutrition
WORKED[(A, '1-1', 2)] = [
 ('A dairy farmer has 5 cows. Each needs 10 kg of hay a day. How much hay must be stored for a 90-day dry season?', [('Daily hay = 5 × 10', 'Cows times hay each.'), ('= 50 kg per day', 'Multiply.'), ('Total = 50 × 90', 'Days of drought.'), ('= 4 500 kg', 'Multiply.')], '4 500 kg'),
 ('The hay is baled in 20 kg bales. How many bales are needed?', [('Bales = total mass ÷ mass of a bale', 'Divide.'), ('= 4 500 ÷ 20', 'Substitute.'), ('= 225', 'Divide.')], '225 bales'),
 ('One hectare of Rhodes grass gives 3 000 kg of hay. How many hectares must be cut to make 4 500 kg?', [('Area = needed ÷ yield per hectare', 'Divide.'), ('= 4 500 ÷ 3 000', 'Substitute.'), ('= 1.5', 'Divide.')], '1.5 hectares')]
WORKED[(A, '1-1', 4)] = [
 ('Fresh grass is 80% water. How much dry matter is in 1 000 kg of fresh grass, and how much hay at 15% moisture does it make?', [('Dry matter = 20% of 1 000 = 200 kg', '100% − 80% water.'), ('Hay is 85% dry matter, so hay = 200 ÷ 0.85', 'Dry matter is 85% of the hay.'), ('= 235 kg', 'Divide, about 235 kg.')], 'About 235 kg of hay'),
 ('A bale measures 0.9 m by 0.5 m by 0.4 m. Find its volume and how many bales fit in a store of 72 m³ (ignore gaps).', [('Volume = 0.9 × 0.5 × 0.4', 'Length × width × height.'), ('= 0.18 m³', 'Multiply.'), ('Bales = 72 ÷ 0.18', 'Store volume over bale volume.'), ('= 400', 'Divide.')], '0.18 m³; 400 bales'),
 ('The 400 bales each weigh 20 kg. For how many days can they feed 20 cows eating 10 kg of hay each daily?', [('Total hay = 400 × 20 = 8 000 kg', 'Multiply.'), ('Daily use = 20 × 10 = 200 kg', 'Cows times ration.'), ('Days = 8 000 ÷ 200', 'Divide.'), ('= 40 days', 'Result.')], '40 days')]
WORKED[(A, '1-1', 5)] = [
 ('A rectangular hay stack is 5 m long, 4 m wide and 3 m high. Hay weighs 70 kg per m³ when stacked. Find the mass of hay.', [('Volume = 5 × 4 × 3 = 60 m³', 'Length × width × height.'), ('Mass = 60 × 70', 'Volume times density.'), ('= 4 200 kg', 'Multiply.')], '4 200 kg'),
 ('A stack with a ridged top has a triangular end of base 4 m and height 3 m and a length of 5 m. Find its volume and mass at 70 kg per m³.', [('End area = ½ × 4 × 3 = 6 m²', 'Triangle.'), ('Volume = 6 × 5 = 30 m³', 'Area times length.'), ('Mass = 30 × 70 = 2 100 kg', 'Multiply.')], '30 m³; 2 100 kg'),
 ('For how many days does the 4 200 kg stack feed 10 cows eating 10 kg a day each?', [('Daily use = 10 × 10 = 100 kg', 'Cows times ration.'), ('Days = 4 200 ÷ 100', 'Divide.'), ('= 42 days', 'Result.')], '42 days')]
WORKED[(A, '1-2', 2)] = [
 ('A family wastes food worth Ksh 80 each day. How much is wasted in a week and in a month of 30 days?', [('Week = 80 × 7 = 560', '7 days.'), ('Month = 80 × 30 = 2 400', '30 days.')], 'Ksh 560 a week; Ksh 2 400 a month'),
 ('Over a whole year of 365 days, how much money is wasted? What could it buy if a 2 kg packet of maize flour costs Ksh 160?', [('Year = 80 × 365 = 29 200', 'Multiply.'), ('Packets = 29 200 ÷ 160', 'Divide by the price.'), ('= 182.5, so 182 packets', 'Whole packets only.')], 'Ksh 29 200; 182 packets of flour'),
 ('Cold rice and ugali are cut into 8 equal portions from 2 kg of leftovers. What is the mass of each portion and the cost saved if 1 kg costs Ksh 140?', [('Portion = 2 000 g ÷ 8 = 250 g', 'Divide.'), ('Value of 2 kg = 2 × 140 = 280', 'Price times mass.'), ('Each portion is worth 280 ÷ 8 = 35', 'Divide the value.')], '250 g each, worth Ksh 35 each')]
WORKED[(A, '1-3', 5)] = [
 ('A farmer keeps 5 cows. Each gives 10 kg of dung a day. How much manure is collected in a 30-day month?', [('Daily = 5 × 10 = 50 kg', 'Cows times dung.'), ('Monthly = 50 × 30', 'Days.'), ('= 1 500 kg', 'Multiply.')], '1 500 kg'),
 ('If the manure sells at Ksh 5 per kg, what is it worth, and what does the farmer save by using it instead of buying fertiliser worth Ksh 1 200?', [('Value = 1 500 × 5 = 7 500', 'Multiply.'), ('Using it on the farm saves the Ksh 1 200 that would be spent', 'Resource recycled.')], 'Worth Ksh 7 500; saves Ksh 1 200'),
 ('Kitchen scraps feed the chickens and save Ksh 40 a day on feed. How much is saved in a year?', [('Saving = 40 × 365', 'Per day times days.'), ('= 14 600', 'Multiply.')], 'Ksh 14 600')]
WORKED[(A, '2-1', 4)] = [
 ('Organic manure is applied at 10 tonnes per hectare. How much is needed for a plot of 0.25 hectare, and how many 50 kg bags is that?', [('Manure = 10 × 0.25 = 2.5 tonnes', 'Rate times area.'), ('2.5 tonnes = 2 500 kg', '1 tonne = 1 000 kg.'), ('Bags = 2 500 ÷ 50 = 50', 'Divide by the bag mass.')], '2.5 tonnes; 50 bags'),
 ('A kitchen garden measures 10 m by 5 m. Compost is spread at 2 kg per m². Find the compost needed.', [('Area = 10 × 5 = 50 m²', 'Rectangle.'), ('Compost = 50 × 2', 'Rate times area.'), ('= 100 kg', 'Multiply.')], '100 kg'),
 ('A compost heap mixes dry (brown) and fresh (green) material in the ratio 2 : 1. How much of each makes 30 kg?', [('Total parts = 2 + 1 = 3', 'Add the ratio.'), ('1 part = 30 ÷ 3 = 10 kg', 'One part.'), ('Brown = 2 × 10 = 20 kg; green = 10 kg', 'Share.')], '20 kg brown and 10 kg green')]
WORKED[(A, '2-2', 1)] = [
 ('A store has a floor of 4 m by 3 m. Maize bags 0.9 m by 0.5 m are stacked on pallets, using 70% of the floor and 6 bags high. How many bags are stored?', [('Floor = 4 × 3 = 12 m²; usable = 70% of 12 = 8.4 m²', 'Leave room to walk and ventilate.'), ('Bag base = 0.9 × 0.5 = 0.45 m²', 'Area of one bag.'), ('Bags per layer = 8.4 ÷ 0.45 = 18 (whole bags)', 'Round down.'), ('Total = 18 × 6 = 108 bags', 'Six layers.')], '108 bags'),
 ('Each bag holds 90 kg. Find the mass stored in the 108 bags and its value at Ksh 3 000 a bag.', [('Mass = 108 × 90 = 9 720 kg', 'Multiply.'), ('Value = 108 × 3 000 = 324 000', 'Multiply.')], '9 720 kg worth Ksh 324 000'),
 ('How many more bags would fit if the stack were 8 bags high?', [('Layers = 8, so bags = 18 × 8 = 144', 'Multiply.'), ('Extra = 144 − 108 = 36', 'Subtract. Keep stacks stable and away from the walls.')], '36 more bags')]
WORKED[(A, '2-2', 3)] = [
 ('A grain sample weighs 100 g wet and 87.5 g after drying completely. Find its moisture content and say whether it is safe (below 13.5%).', [('Water lost = 100 − 87.5 = 12.5 g', 'Subtract.'), ('Moisture = 12.5 ÷ 100 × 100 = 12.5%', 'Percentage of the wet mass.'), ('12.5% is below 13.5%, so it is safe to store', 'Compare.')], '12.5%, safe'),
 ('200 kg of maize at 18% moisture is dried to 13%. Find the mass after drying.', [('Dry matter = 82% of 200 = 164 kg', '100% − 18%.'), ('Dried maize is 87% dry matter', '100% − 13%.'), ('Mass = 164 ÷ 0.87 = 188.5 kg', 'Divide.')], 'About 188.5 kg'),
 ('A farmer stores 50 bags worth Ksh 3 000 each. Pests spoil 4% of them. Find the loss.', [('Spoiled bags = 4% of 50 = 2', 'Percentage.'), ('Loss = 2 × 3 000', 'Value.'), ('= 6 000', 'Multiply. Clean stores and treated bags would prevent it.')], '2 bags; Ksh 6 000')]
WORKED[(A, '2-3', 2)] = [
 ('A pancake recipe for 4 people uses 1 cup flour, 1 cup milk and 1 egg. Scale it for 12 people.', [('Scale factor = 12 ÷ 4 = 3', 'Three times as many.'), ('Flour = 1 × 3 = 3 cups; milk = 3 cups', 'Multiply.'), ('Eggs = 1 × 3 = 3', 'Multiply.')], '3 cups flour, 3 cups milk, 3 eggs'),
 ('Bread dough uses flour and water in the ratio 5 : 3 by mass. How much water for 1 kg and for 2.5 kg of flour?', [('Water for 1 kg = 3/5 × 1 000 = 600 ml', 'Ratio gives 3 for every 5.'), ('For 2.5 kg: 3/5 × 2 500 = 1 500 ml', 'Scale up.'), ('= 1.5 litres', 'Convert.')], '600 ml and 1.5 litres'),
 ('Chapati dough needs 2 teaspoons of salt for every 500 g of flour. How much salt for 1.5 kg of flour?', [('1.5 kg = 1 500 g', 'Convert.'), ('1 500 ÷ 500 = 3', 'Number of 500 g lots.'), ('Salt = 3 × 2 = 6 teaspoons', 'Multiply.')], '6 teaspoons')]
WORKED[(A, '2-3', 3)] = [
 ('Ingredients cost Ksh 240 and make 24 mandazi. Find the cost of one.', [('Cost each = 240 ÷ 24', 'Divide.'), ('= 10', 'Result.')], 'Ksh 10'),
 ('Each mandazi sells at Ksh 15. Find the profit on all 24 and the percentage profit.', [('Income = 24 × 15 = 360', 'Sales.'), ('Profit = 360 − 240 = 120', 'Income minus cost.'), ('% profit = 120 ÷ 240 × 100 = 50%', 'Profit over cost.')], 'Ksh 120; 50%'),
 ('How many mandazi must be sold to recover the Ksh 240?', [('Each earns Ksh 15', 'Selling price.'), ('Number = 240 ÷ 15', 'Divide.'), ('= 16', 'Result. Every mandazi after the 16th is profit.')], '16 mandazi')]
WORKED[(A, '4-1', 2)] = [
 ('A farmer grafts 40 mango seedlings and 34 take. Find the success rate.', [('Rate = successes ÷ total × 100', 'Percentage.'), ('= 34 ÷ 40 × 100', 'Substitute.'), ('= 85%', 'Calculate.')], '85%'),
 ('A grafted seedling sells for Ksh 150 and costs Ksh 60 to produce. Find the profit on the 34 that took.', [('Profit each = 150 − 60 = 90', 'Subtract.'), ('Total = 34 × 90', 'Multiply.'), ('= 3 060', 'Result.')], 'Ksh 3 060'),
 ('How many grafts failed, and what percentage is that? How many new grafts replace them?', [('Failed = 40 − 34 = 6', 'Subtract.'), ('% = 6 ÷ 40 × 100 = 15%', 'Percentage.'), ('Replace with 6 new grafts', 'One for each failure.')], '6 failed (15%); 6 replacements')]
WORKED[(A, '4-2', 2)] = [
 ('Fresh tomatoes are 94% water. How much dry matter is in 10 kg, and how much dried product at 10% moisture does it give?', [('Dry matter = 6% of 10 = 0.6 kg', '100% − 94%.'), ('Dried product is 90% dry matter', '100% − 10%.'), ('Mass = 0.6 ÷ 0.9 = 0.67 kg', 'Divide.')], 'About 0.67 kg'),
 ('Fresh sukuma wiki (kale) is 85% water. How much dried leaf at 10% moisture comes from 5 kg?', [('Dry matter = 15% of 5 = 0.75 kg', 'Calculate.'), ('Dried = 0.75 ÷ 0.9', 'Divide by 90%.'), ('= 0.83 kg', 'Result.')], 'About 0.83 kg'),
 ('A homemade dryer costs Ksh 3 000 and saves Ksh 900 of vegetables per batch. After how many batches has it paid for itself?', [('Batches = 3 000 ÷ 900', 'Divide.'), ('= 3.33', 'Result.'), ('Round up to 4 batches', 'It needs a whole batch to pass the cost.')], '4 batches')]

# ---------------- Pre-Technical Studies Grade 9
WORKED[(P, '1-1', 3)] = [
 ('The safe rule for a ladder is 1 m out for every 4 m up (4 to 1). How far from the wall should the foot be to reach a window 6 m high?', [('Base distance = height ÷ 4', 'The 4-to-1 rule.'), ('= 6 ÷ 4', 'Substitute.'), ('= 1.5 m', 'Divide.')], '1.5 m'),
 ('How far out should the foot be to reach a gutter 3 m high?', [('Base = 3 ÷ 4', 'The same rule.'), ('= 0.75 m', 'Divide.')], '0.75 m'),
 ('A ladder reaches 5 m up a wall with its foot 1.25 m from the wall. Find the ladder length and check the rule.', [('Length² = 5² + 1.25² = 25 + 1.5625', 'Pythagoras.'), ('= 26.5625, so length = 5.15 m', 'Square root.'), ('Base ÷ height = 1.25 ÷ 5 = 1/4', 'Exactly the 4-to-1 rule: safe.')], '5.15 m, safe')]
WORKED[(P, '1-2', 4)] = [
 ('A cleaning mix needs 1 part bleach to 9 parts water. How much water for 100 ml of bleach, and what is the total?', [('Water = 9 × 100', 'Nine parts.'), ('= 900 ml', 'Multiply.'), ('Total = 100 + 900 = 1 000 ml = 1 litre', 'Add.')], '900 ml water; 1 litre'),
 ('How much bleach and water make 5 litres at the same strength (1 : 9)?', [('Total parts = 1 + 9 = 10', 'Add the ratio.'), ('1 part = 5 000 ÷ 10 = 500 ml', 'One part.'), ('Bleach 500 ml; water 9 × 500 = 4 500 ml', 'Share.')], '500 ml bleach, 4.5 litres water'),
 ('A pesticide is mixed 1 part to 4 parts water. How much of each for a 2-litre sprayer?', [('Total parts = 5; 1 part = 2 000 ÷ 5 = 400 ml', 'One part.'), ('Pesticide 400 ml; water 4 × 400 = 1 600 ml', 'Share. Wear gloves and a mask.')], '400 ml pesticide and 1 600 ml water')]
WORKED[(P, '2-1', 2)] = [
 ('A cube has sides of 40 mm. Draw it in cabinet oblique projection (depth drawn at half scale, receding at 45°). Give the measurements of the drawing.', [('Front face: a true square 40 mm × 40 mm', 'The front is drawn full size.'), ('Depth lines go back at 45°', 'Receding angle.'), ('Depth length = 40 ÷ 2 = 20 mm', 'Cabinet: half the true depth.'), ('Join the back corners to the front corners', 'Complete the cube.')], 'Front 40 × 40 mm; receding lines 20 mm long at 45°'),
 ('A block measures 60 mm long, 30 mm high and 40 mm deep. Give the measurements for a cabinet oblique drawing.', [('Front face: 60 mm wide and 30 mm high', 'True shape.'), ('Receding lines at 45°', 'Standard angle.'), ('Length of each = 40 ÷ 2 = 20 mm', 'Half of the depth.')], 'Front 60 × 30 mm; receding lines 20 mm'),
 ('Draw the same block in cavalier oblique and compare the receding length.', [('Front face stays 60 mm × 30 mm', 'True shape.'), ('Cavalier draws the depth at full scale: 40 mm', 'No reduction.'), ('Cavalier looks longer: 40 mm instead of 20 mm', 'Cabinet looks more natural.')], 'Receding lines 40 mm (cavalier) against 20 mm (cabinet)')]
WORKED[(P, '2-2', 2)] = [
 ('A turtle program says: repeat 4 times [forward 50, turn 90 degrees]. What shape does it draw and how far does the turtle travel?', [('Each repeat draws one side and turns a quarter turn', '90° × 4 = 360°.'), ('The four equal sides make a square', 'Shape.'), ('Distance = 4 × 50 = 200 steps', 'Multiply.')], 'A square; 200 steps'),
 ('What does repeat 6 times [forward 30, turn 60 degrees] draw, and how far does the turtle move?', [('Turns add to 6 × 60 = 360°', 'A full turn, so the path closes.'), ('Six equal sides: a regular hexagon', 'Shape.'), ('Distance = 6 × 30 = 180 steps', 'Multiply.')], 'A hexagon; 180 steps'),
 ('A program starts with score = 0 and repeats 7 times: add 5 to the score. What is the final score?', [('Each repeat adds 5', 'Instruction.'), ('Score = 0 + 7 × 5', 'Repeat seven times.'), ('= 35', 'Calculate.')], '35')]
WORKED[(P, '3-1', 1)] = [
 ('A wood sample weighs 120 g fresh and 100 g after oven drying. Find its moisture content as a percentage of the dry mass.', [('Water = 120 − 100 = 20 g', 'Subtract.'), ('Moisture = water ÷ dry mass × 100', 'Formula.'), ('= 20 ÷ 100 × 100 = 20%', 'Calculate. Seasoned timber is about 12–15%.')], '20%, still too wet to use'),
 ('Seasoned timber at 15% moisture has an oven-dry mass of 2 kg. Find its mass as sold.', [('Mass = dry mass × (1 + 15/100)', 'Add the water.'), ('= 2 × 1.15', 'Substitute.'), ('= 2.3 kg', 'Multiply.')], '2.3 kg'),
 ('A cypress plank is 3 m long, 0.2 m wide and 0.025 m thick. Timber costs Ksh 30 000 per m³. Find its volume and cost.', [('Volume = 3 × 0.2 × 0.025', 'Length × width × thickness.'), ('= 0.015 m³', 'Multiply.'), ('Cost = 0.015 × 30 000', 'Volume times price.'), ('= 450', 'Multiply.')], '0.015 m³; Ksh 450')]
WORKED[(P, '3-2', 3)] = [
 ('A school produces 120 kg of waste a week; 40% is paper. How much paper is that?', [('Paper = 40/100 × 120', 'Percentage.'), ('= 48 kg', 'Calculate.')], '48 kg'),
 ('The waste is 40% paper, 25% food and 15% plastic and the rest is other. Find the mass of each.', [('Food = 25/100 × 120 = 30 kg', 'Percentage.'), ('Plastic = 15/100 × 120 = 18 kg', 'Percentage.'), ('Other = 120 − 48 − 30 − 18 = 24 kg', 'The remainder (20%).')], 'Paper 48 kg, food 30 kg, plastic 18 kg, other 24 kg'),
 ('Paper and plastic can be recycled. What percentage of the waste and what mass is recyclable?', [('Recyclable = 40% + 15% = 55%', 'Add.'), ('Mass = 48 + 18 = 66 kg', 'Add.'), ('Food waste can go to the compost heap instead', 'Handle each type properly.')], '55%, 66 kg')]
WORKED[(P, '4-3', 3)] = [
 ('A stool needs wood costing Ksh 600, nails Ksh 50 and varnish Ksh 150. Find the cost of materials.', [('Total = 600 + 50 + 150', 'Add.'), ('= 800', 'Calculate.')], 'Ksh 800'),
 ('The maker wants a 25% profit on the cost. What is the selling price?', [('Profit = 25/100 × 800 = 200', 'Percentage of the cost.'), ('Price = 800 + 200', 'Add.'), ('= 1 000', 'Result.')], 'Ksh 1 000'),
 ('If 5 stools are sold in a month, find the income and the total profit.', [('Income = 5 × 1 000 = 5 000', 'Multiply.'), ('Cost = 5 × 800 = 4 000', 'Multiply.'), ('Profit = 5 000 − 4 000 = 1 000', 'Subtract.')], 'Income Ksh 5 000; profit Ksh 1 000')]
WORKED[(P, '5-1', 4)] = [
 ('A learner saves Ksh 10 000 in a SACCO that pays 6% simple interest a year. Find the interest after 2 years.', [('I = P × R × T ÷ 100', 'Formula.'), ('= 10 000 × 6 × 2 ÷ 100', 'Substitute.'), ('= 1 200', 'Calculate.')], 'Ksh 1 200'),
 ('A youth group borrows Ksh 20 000 at 12% a year for 1 year. Find the total to repay and the monthly instalment.', [('Interest = 20 000 × 12 × 1 ÷ 100 = 2 400', 'Simple interest.'), ('Total = 20 000 + 2 400 = 22 400', 'Add.'), ('Monthly = 22 400 ÷ 12 = 1 866.67', 'Divide by 12 months.')], 'Ksh 22 400; about Ksh 1 867 a month'),
 ('A learner wants to save Ksh 18 000 by saving Ksh 1 500 each month. How many months will it take?', [('Months = 18 000 ÷ 1 500', 'Divide.'), ('= 12', 'Result.')], '12 months')]
WORKED[(P, '5-2', 3)] = [
 ('VAT of 16% is charged on goods worth Ksh 5 000. Find the VAT and the total.', [('VAT = 16/100 × 5 000', 'Percentage.'), ('= 800', 'Calculate.'), ('Total = 5 000 + 800 = 5 800', 'Add.')], 'VAT Ksh 800; total Ksh 5 800'),
 ('A radio costs Ksh 11 600 including 16% VAT. Find the price before VAT.', [('11 600 is 116% of the price', '100% + 16%.'), ('1% = 11 600 ÷ 116 = 100', 'Divide.'), ('100% = 100 × 100 = 10 000', 'Multiply.')], 'Ksh 10 000'),
 ('An employee earns Ksh 20 000. Suppose the first Ksh 24 000 of pay is taxed at 10%. Find the tax and the pay left.', [('Tax = 10/100 × 20 000', 'Percentage of the pay.'), ('= 2 000', 'Calculate.'), ('Pay left = 20 000 − 2 000 = 18 000', 'Subtract. (Real taxes also allow reliefs.)')], 'Tax Ksh 2 000; Ksh 18 000 left')]
WORKED[(P, '5-3', 3)] = [
 ('A kiosk sells airtime and snacks: rent and other fixed costs are Ksh 6 000 a month. Each snack sells at Ksh 50 and costs Ksh 30 to buy. Find the profit on each snack.', [('Profit each = 50 − 30', 'Price minus buying cost.'), ('= 20', 'Subtract.'), ('This 20 helps pay the fixed costs', 'Contribution.')], 'Ksh 20 on each snack'),
 ('How many snacks must be sold each month to break even?', [('Break-even = fixed costs ÷ profit each', 'Formula.'), ('= 6 000 ÷ 20', 'Substitute.'), ('= 300', 'Divide.')], '300 snacks'),
 ('The owner sells 200 snacks. Find the profit or loss, and how many must be sold for a profit of Ksh 4 000.', [('At 200: 200 × 20 − 6 000 = 4 000 − 6 000 = −2 000', 'A loss of Ksh 2 000.'), ('For a Ksh 4 000 profit: (6 000 + 4 000) ÷ 20', 'Add the target to the fixed costs.'), ('= 500 snacks', 'Divide.')], 'Loss of Ksh 2 000; 500 snacks')]
