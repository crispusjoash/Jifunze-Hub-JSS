"""Worked examples for Agriculture and Nutrition, Grades 8 and 9 (topics that only had auto-built model answers).
WORKED[(directory, module, topic)] = [(question, [(line, why) ...], answer)]"""
G8 = 'grade8/agriculture-nutrition'
G9 = 'grade9/agriculture-nutrition'
WORKED = {}

# ================= Grade 8 =================
WORKED[(G8, '1-1', 2)] = [
 ('A shamba rises 6 m over a horizontal distance of 30 m. Find the slope as a percentage and choose a conservation method (under 12%: cover crops; 12 to 20%: grass strips; over 20%: terraces).', [('Slope = rise / run x 100', 'Formula.'), ('= 6 / 30 x 100', 'Substitute.'), ('= 20%', 'Calculate.'), ('At 20% use grass strips (or terraces if it is steeper)', 'Use the rule.')], 'Slope 20%: grass strips'),
 ('A 20 m2 vegetable bed is mulched with a layer 5 cm (0.05 m) thick. Find the volume of mulch needed.', [('Volume = area x thickness', 'Formula.'), ('= 20 x 0.05', 'Substitute.'), ('= 1 m3', 'Multiply.')], '1 m3 of mulch')]
WORKED[(G8, '1-1', 3)] = [
 ('A gully is forming on the school shamba. Write three actions that show care for the soil.', [('Plant Napier grass across the slope', 'Slows water.'), ('Fill the gully with stones and brushwood', 'Stops it growing.'), ('Do not graze animals near the gully', 'Protects cover.')], 'Grass strips, gully filling, no grazing'),
 ('Write a short pledge a learner can follow for one term to protect the soil.', [('I will not leave bare soil in my garden', 'Mulch or plant.'), ('I will plant a tree each term', 'Roots hold soil.'), ('I will tell others about erosion', 'Share knowledge.')], 'Mulch, plant a tree, educate others')]
WORKED[(G8, '1-2', 1)] = [
 ('A school wants to collect water for its kitchen garden. Choose between roof catchment, a water pan and a jug of tap water, and give a reason.', [('Roof catchment collects clean rain from iron sheets', 'Needs gutters and a tank.'), ('A water pan collects runoff from the ground', 'Cheaper but dirtier, needs a liner.'), ('Choose the roof system for clean water', 'Best for drinking and cooking.')], 'Roof catchment with a tank'),
 ('Name two ways of reducing water loss from a farm pond.', [('Line the pond with a plastic sheet', 'Stops seepage.'), ('Cover or plant trees near it', 'Cuts evaporation.')], 'Lining and shade')]
WORKED[(G8, '1-2', 2)] = [
 ('A roof is 10 m by 6 m. Annual rainfall is 800 mm. The roof gives 80% of the rain (runoff coefficient 0.8). Find the water harvested in litres.', [('Area = 10 x 6 = 60 m2', 'Roof area.'), ('Rain = 800 mm = 0.8 m', 'Change mm to m.'), ('Volume = 60 x 0.8 x 0.8 = 38.4 m3', 'Area x rain x coefficient.'), ('= 38.4 x 1 000 = 38 400 litres', '1 m3 = 1 000 litres.')], '38 400 litres a year'),
 ('A tank measures 3 m by 2 m by 1.5 m. How many days will it supply a school using 150 litres a day?', [('Volume = 3 x 2 x 1.5 = 9 m3', 'Capacity.'), ('= 9 000 litres', 'Convert.'), ('Days = 9 000 / 150', 'Divide by daily use.'), ('= 60', 'Calculate.')], '60 days')]
WORKED[(G8, '1-2', 3)] = [
 ('A gutter 8 m long must slope 1 cm for every 1 m so water flows to the tank. Find the total drop.', [('Drop = 1 cm x 8', 'Per metre times length.'), ('= 8 cm', 'Calculate.')], '8 cm'),
 ('Estimate the cost: gutter 8 m at Ksh 150 a metre, a tank at Ksh 10 000 and fittings Ksh 500.', [('Gutter = 8 x 150 = 1 200', 'Length times price.'), ('Total = 1 200 + 10 000 + 500', 'Add.'), ('= Ksh 11 700', 'Calculate.')], 'Ksh 11 700')]
WORKED[(G8, '2-1', 1)] = [
 ('A family has a 4 m by 5 m backyard. Choose three crops for the long rains and give a reason for each.', [('Kale (sukuma wiki): leaves harvested for weeks', 'Daily relish.'), ('Spinach: grows fast', 'Quick food.'), ('Onions: store well and sell', 'Income.')], 'Kale, spinach and onions'),
 ('State two advantages of a kitchen garden.', [('Fresh vegetables near the kitchen', 'Better nutrition.'), ('Saves money spent on vegetables', 'Lower costs.')], 'Fresh food and savings')]
WORKED[(G8, '2-1', 3)] = [
 ('A bed is 4 m by 1 m. Kale is spaced 50 cm by 50 cm. How many plants fit?', [('Area per plant = 0.5 x 0.5 = 0.25 m2', 'Spacing in metres.'), ('Bed area = 4 x 1 = 4 m2', 'Area.'), ('Plants = 4 / 0.25 = 16', 'Divide.')], '16 plants'),
 ('Tomatoes are spaced 60 cm by 45 cm in a 6 m by 3 m plot. How many plants?', [('Area per plant = 0.6 x 0.45 = 0.27 m2', 'Spacing.'), ('Plot = 6 x 3 = 18 m2', 'Area.'), ('18 / 0.27 = 66.7', 'Divide.'), ('Use 66 plants', 'Round down to whole plants.')], '66 plants'),
 ('Each of 16 kale plants gives 2 kg. At Ksh 40 a kilogram find the income.', [('Total = 16 x 2 = 32 kg', 'Yield.'), ('Income = 32 x 40', 'Price.'), ('= Ksh 1 280', 'Multiply.')], 'Ksh 1 280')]
WORKED[(G8, '2-2', 1)] = [
 ('State two advantages of the fold system over free range.', [('Birds are protected from predators and theft', 'Enclosed.'), ('The fold is moved to fresh ground, which breaks disease cycles', 'Fresh grass and cleaner.')], 'Protection and fresh ground'),
 ('Why is a movable fold good for the soil?', [('Droppings fertilise a new patch each time', 'Manure.'), ('Grass is not overgrazed', 'Recovers.')], 'Spreads manure evenly')]
WORKED[(G8, '2-2', 2)] = [
 ('A fold houses 10 birds at 0.5 m2 each. Find the floor area and the length if the width is 1 m.', [('Area = 10 x 0.5 = 5 m2', 'Space for birds.'), ('Length = area / width', 'Rectangle.'), ('= 5 / 1 = 5 m', 'Calculate.')], '5 m by 1 m'),
 ('List the steps for managing birds in a fold each day.', [('Move the fold to fresh ground', 'Clean grass.'), ('Give clean water and feed', 'Nutrition.'), ('Collect eggs and check for sick birds', 'Health.')], 'Move, feed and water, collect and check')]
WORKED[(G8, '2-2', 3)] = [
 ('A fold has 20 hens at 0.5 m2 each. Find the fold area.', [('Area = 20 x 0.5', 'Birds times space.'), ('= 10 m2', 'Calculate.')], '10 m2'),
 ('The 20 hens eat 120 g each a day. Find the feed needed in 30 days and the cost at Ksh 50 per kg.', [('Daily feed = 20 x 120 = 2 400 g = 2.4 kg', 'Change to kg.'), ('30 days = 2.4 x 30 = 72 kg', 'Monthly feed.'), ('Cost = 72 x 50 = Ksh 3 600', 'Price.')], '72 kg costing Ksh 3 600'),
 ('75% of the hens lay each day and eggs sell at Ksh 13.33 each (Ksh 400 a tray of 30). Find the monthly profit.', [('Eggs per day = 75/100 x 20 = 15', 'Laying hens.'), ('Eggs in 30 days = 450 = 15 trays', '450 / 30.'), ('Income = 15 x 400 = Ksh 6 000', 'Sales.'), ('Profit = 6 000 - 3 600 = Ksh 2 400', 'Subtract feed cost.')], 'Ksh 2 400 profit a month')]
WORKED[(G8, '2-3', 2)] = [
 ('Match the pest to a control: aphids on kale, maize stalk borer, a fungal leaf spot.', [('Aphids: spray soapy water or neem', 'Biological or botanical.'), ('Stalk borer: crop rotation and destroying stalks', 'Cultural.'), ('Leaf spot: remove infected leaves and avoid wetting leaves', 'Cultural and hygiene.')], 'Spray, rotate and destroy residues, remove infected leaves'),
 ('Explain how crop rotation reduces pests.', [('A pest that likes one crop loses its host', 'Starved.'), ('Its numbers fall before the next crop', 'Less damage.')], 'Breaks the pest cycle')]
WORKED[(G8, '2-3', 3)] = [
 ('A neem extract is mixed 100 mL in 10 L of water. How much extract is needed for 20 L?', [('Ratio = 100 mL : 10 L', 'Dose per litre = 10 mL.'), ('20 L x 10 mL = 200 mL', 'Scale up.')], '200 mL'),
 ('List safety rules when preparing a spray.', [('Wear gloves, a mask and long sleeves', 'Protect skin and lungs.'), ('Do not eat or drink while spraying', 'Avoid swallowing.'), ('Wash hands and equipment; keep away from children', 'After use.')], 'Protective clothing, no eating, wash up')]
WORKED[(G8, '2-4', 2)] = [
 ('Describe how to prepare a tilapia for cooking.', [('Scale from tail to head', 'Remove scales.'), ('Cut open the belly and remove the gut', 'Take out the insides.'), ('Wash well in clean water', 'Remove blood.'), ('Make cuts on the sides for seasoning', 'Cooks evenly.')], 'Scale, gut, wash, score'),
 ('A fish weighs 1.2 kg. 20% is waste. How many 160 g servings does it give?', [('Waste = 0.2 x 1.2 = 0.24 kg', 'Find the waste.'), ('Edible = 1.2 - 0.24 = 0.96 kg = 960 g', 'Subtract.'), ('Servings = 960 / 160 = 6', 'Divide.')], '6 servings')]
WORKED[(G8, '2-5', 1)] = [
 ('Why does milk go sour if left in a warm kitchen?', [('Bacteria are present in milk', 'Everywhere.'), ('They grow fast when warm', 'Best at 30 to 40 C.'), ('They turn lactose into lactic acid', 'Sour taste and curdling.')], 'Bacteria multiply in warmth'),
 ('Bacteria double every 20 minutes. How many are there after 2 hours starting with 1?', [('2 hours = 120 min = 6 doublings', '120 / 20.'), ('Number = 2^6', 'Doubling six times.'), ('= 64', 'Calculate.')], '64 bacteria')]
WORKED[(G8, '2-6', 1)] = [
 ('Match the nutrient to a source and a function: carbohydrates, proteins, vitamins.', [('Carbohydrates: ugali, rice; give energy', 'Fuel.'), ('Proteins: beans, fish; build the body', 'Growth and repair.'), ('Vitamins: sukuma wiki, fruit; protect from disease', 'Protection.')], 'Energy, growth, protection'),
 ('Classify a plate of ugali, beans and sukuma wiki.', [('Ugali is a carbohydrate', 'Energy food.'), ('Beans are a protein', 'Body building.'), ('Sukuma wiki gives vitamins and fibre', 'Protective.')], 'It is a balanced meal')]
WORKED[(G8, '2-6', 2)] = [
 ('Plan a balanced lunch for 5 people: ugali Ksh 40, sukuma wiki Ksh 20, beans Ksh 50. Find the cost per person.', [('Total = 40 + 20 + 50', 'Add the items.'), ('= Ksh 110', 'Meal cost.'), ('Per person = 110 / 5', 'Divide.'), ('= Ksh 22', 'Calculate.')], 'Ksh 22 each'),
 ('Add 2 litres of milk at Ksh 60 a litre. Find the new cost per person.', [('Milk = 2 x 60 = Ksh 120', 'Cost of milk.'), ('Total = 110 + 120 = 230', 'New total.'), ('Per person = 230 / 5 = Ksh 46', 'Divide.')], 'Ksh 46 each')]
WORKED[(G8, '2-6', 3)] = [
 ('Serve at 1:00 pm. Beans take 60 minutes, ugali 20 minutes and sukuma wiki 15 minutes. Plan the start times.', [('Beans start at 12:00', '60 minutes before 1:00.'), ('Sukuma wiki start at 12:45', '15 minutes before.'), ('Ugali start at 12:40', '20 minutes before.')], 'Beans 12:00, ugali 12:40, sukuma 12:45'),
 ('List hygiene steps before and while serving.', [('Wash hands with soap and clean utensils', 'Before cooking.'), ('Cover cooked food', 'Against flies.'), ('Serve with clean spoons', 'Avoid contamination.')], 'Wash, cover, serve cleanly')]
WORKED[(G8, '3-1', 3)] = [
 ('Sort kitchen waste: peelings, plastic bags, tins, bones.', [('Peelings: compost heap', 'Organic.'), ('Plastic bags and tins: recycle or take to a collection point', 'Inorganic.'), ('Bones: bury or give to dogs, not in the compost', 'Slow to rot.')], 'Compost, recycle, bury'),
 ('List steps of proper handwashing.', [('Wet hands and lather with soap', 'Start.'), ('Scrub palms, backs, between fingers for 20 seconds', 'Kills germs.'), ('Rinse and dry with a clean cloth', 'Finish.')], 'Wet, scrub for 20 seconds, rinse and dry')]
WORKED[(G8, '4-1', 1)] = [
 ('Match the tool to its use: tape measure, scissors, needle, thimble.', [('Tape measure: measures the body or fabric', 'Measurement.'), ('Scissors: cut fabric', 'Cutting.'), ('Needle: carries thread', 'Sewing.'), ('Thimble: protects the finger', 'Safety.')], 'Measure, cut, sew, protect'),
 ('Choose a stitch for (a) joining two pieces (b) a hem.', [('(a) Running stitch or back stitch for a strong seam', 'Strong joint.'), ('(b) Slip stitch (hemming) keeps the hem hidden', 'Neat.')], 'Back stitch and slip stitch')]
WORKED[(G8, '4-1', 2)] = [
 ('An apron is 80 cm long with a 5 cm hem at the bottom and 3 cm at the top, and is 60 cm wide. The fabric is 1 m wide. Find the length of fabric to buy.', [('Cut length = 80 + 5 + 3', 'Length plus hems.'), ('= 88 cm', 'Add.'), ('Width 60 cm fits in 1 m', 'Use the width of the cloth.'), ('Buy 1 m (88 cm rounded up)', 'Round up.')], '1 metre'),
 ('A pillowcase is 50 cm by 70 cm with 2 cm seams and a 10 cm flap. Find the length of cloth to cut from 1 m wide cloth.', [('Width = 50 + 4 = 54 cm', 'Two seams.'), ('Length = 2 x 70 + 10 + 4 = 154 cm', 'Front, back, flap and seams.'), ('Buy 1.6 m', 'Round up.')], '1.6 metres')]
WORKED[(G8, '4-1', 3)] = [
 ('Describe steps for making a pillowcase.', [('Measure, mark and cut the cloth', 'Add seam allowance.'), ('Fold with the right sides together and pin', 'Prepare.'), ('Stitch the sides, turn the right way and hem the opening', 'Finish.')], 'Cut, pin, stitch, hem'),
 ('How do you care for the finished item?', [('Wash with mild soap and rinse', 'Clean.'), ('Dry in the shade and iron on the correct setting', 'Protects colour.')], 'Wash gently, dry in the shade')]
WORKED[(G8, '4-2', 2)] = [
 ('A cylindrical waterer has radius 10 cm and height 30 cm. Find its capacity in litres. (use 3.14; 1 000 cm3 = 1 litre)', [('Volume = pi x r x r x h', 'Formula.'), ('= 3.14 x 10 x 10 x 30', 'Substitute.'), ('= 9 420 cm3', 'Calculate.'), ('= 9.42 litres', 'Divide by 1 000.')], '9.42 litres'),
 ('Hens drink 0.25 litre each a day. How many hens does the waterer serve for one day?', [('9.42 / 0.25', 'Capacity over use.'), ('= 37.7', 'Divide.'), ('37 hens', 'Round down.')], '37 hens')]
WORKED[(G8, '4-2', 3)] = [
 ('A 2 litre bottle waterer serves 8 chicks drinking 0.1 litre each a day. How many days does it last?', [('Daily use = 8 x 0.1 = 0.8 litre', 'Per day.'), ('Days = 2 / 0.8', 'Capacity over use.'), ('= 2.5 days', 'Calculate.')], '2.5 days'),
 ('How do you test and care for a waterer?', [('Fill with water and check for leaks', 'Test.'), ('Clean it daily', 'Avoid germs and algae.'), ('Place in shade, raised off the ground', 'Keeps water cool and clean.')], 'Test for leaks, clean daily, place in shade')]
WORKED[(G8, '4-3', 1)] = [
 ('Match the ICT tool to its use in farming: mobile phone, radio, computer.', [('Mobile phone: market prices by SMS and mobile money', 'Information and payment.'), ('Radio: weather and farm programmes', 'Information.'), ('Computer: records and research', 'Data.')], 'Phone, radio, computer'),
 ('Name two ICT services for farmers.', [('SMS price alerts', 'Market information.'), ('Mobile money (M-Pesa)', 'Pay and receive safely.')], 'Price alerts and mobile money')]
WORKED[(G8, '4-3', 2)] = [
 ('The forecast says heavy rain in 2 days. Decide what to do with a newly sown bed.', [('Cover or mulch the seedbed', 'Stops seeds washing away.'), ('Dig drainage channels', 'Prevents flooding.'), ('Delay spraying', 'The rain washes it away.')], 'Protect the bed and drain it'),
 ('Tomatoes sell at Ksh 60/kg in town and Ksh 45/kg locally. Carrying 100 kg to town costs Ksh 500. Which is better?', [('Town income = 100 x 60 = 6 000', 'Sales in town.'), ('Net = 6 000 - 500 = 5 500', 'Minus transport.'), ('Local income = 100 x 45 = 4 500', 'Local sales.'), ('5 500 is greater than 4 500', 'Compare.')], 'Town: Ksh 1 000 more')]
WORKED[(G8, '4-3', 3)] = [
 ('Give three rules for using ICT safely.', [('Keep passwords private and hard to guess', 'Protect accounts.'), ('Do not share PINs or click unknown links', 'Avoid scams.'), ('Limit screen time and take breaks', 'Health.')], 'Private passwords, no unknown links, limited screen time'),
 ('A message says you won Ksh 50 000 if you send Ksh 500 first. What do you do?', [('Do not send money', 'It is a scam.'), ('Do not reply or give details', 'Protect yourself.'), ('Delete and report to the phone company', 'Warn others.')], 'Ignore and report it')]

# ================= Grade 9 =================
WORKED[(G9, '1-1', 1)] = [
 ('Compare hay and silage as ways of conserving forage.', [('Hay: dried grass at about 15% moisture', 'Stored dry in bales.'), ('Silage: fresh grass pressed and fermented without air', 'Stays moist.'), ('Both feed animals in the dry season', 'Same purpose.')], 'Hay is dried; silage is fermented'),
 ('Which method suits a farm with plenty of sun but no pit?', [('Sun is available', 'Drying works.'), ('No pit or tank for silage', 'Cannot ferment.')], 'Hay')]
WORKED[(G9, '1-1', 3)] = [
 ('5 cows eat 10 kg of hay each daily for a 90 day drought. How many 20 kg bales are needed?', [('Daily = 5 x 10 = 50 kg', 'All cows.'), ('90 days = 50 x 90 = 4 500 kg', 'Total.'), ('Bales = 4 500 / 20 = 225', 'Divide by bale mass.')], '225 bales'),
 ('A bale sells for Ksh 300. Find the cost of buying the hay instead.', [('225 x 300', 'Bales times price.'), ('= Ksh 67 500', 'Multiply.')], 'Ksh 67 500')]
WORKED[(G9, '1-1', 6)] = [
 ('Give the steps for making hay.', [('Cut the grass at flowering', 'Best nutrients.'), ('Dry in the sun for 2 to 3 days, turning it', 'To 15% moisture.'), ('Bale and store under a roof', 'Protect from rain.')], 'Cut, dry, bale, store'),
 ('One cubic metre of silage holds about 600 kg. How many cubic metres are needed for 3 000 kg?', [('3 000 / 600', 'Mass over density.'), ('= 5 m3', 'Calculate.')], '5 m3')]
WORKED[(G9, '1-2', 1)] = [
 ('A family throws away food worth Ksh 30 a day. Find the loss in a month of 30 days and in a year.', [('Month = 30 x 30 = Ksh 900', 'Per day times days.'), ('Year = 900 x 12 = Ksh 10 800', 'Months times 12.')], 'Ksh 900 a month; Ksh 10 800 a year'),
 ('Give two reasons for conserving leftovers.', [('Saves money', 'Less wasted.'), ('Reduces hunger and waste in the environment', 'Better use of food.')], 'Saving and less waste')]
WORKED[(G9, '1-2', 3)] = [
 ('Suggest how to use leftover ugali, rice and vegetables.', [('Ugali: slice and fry or make porridge', 'New dish.'), ('Rice: fried rice with vegetables', 'Another meal.'), ('Vegetables: add to soup', 'Nothing wasted.')], 'Fried ugali, fried rice, soup'),
 ('Plan a day of meals that use Monday dinner leftovers.', [('Tuesday breakfast: uji from leftover ugali', 'Use it early.'), ('Tuesday lunch: fried rice', 'With vegetables.')], 'Uji and fried rice')]
WORKED[(G9, '1-2', 4)] = [
 ('Rice cooked at 1:00 pm stays at room temperature until 5:00 pm. Is it safe?', [('Time = 5 - 1 = 4 hours', 'Subtract.'), ('Cooked food must not stay out for more than 2 hours', 'Rule.'), ('4 is more than 2', 'Compare.')], 'Not safe, throw it away'),
 ('To what temperature should leftovers be reheated and how long can they be kept in a fridge?', [('Reheat to at least 75 C (piping hot)', 'Kills germs.'), ('Keep in the fridge for up to 3 days', 'Cold slows bacteria.')], '75 C; 3 days')]
WORKED[(G9, '1-3', 1)] = [
 ('Describe the flow of resources in an integrated farm with cows, crops and a biogas unit.', [('Cows give milk and manure', 'Products.'), ('Manure feeds the biogas unit and the crops', 'Gas for cooking and slurry fertiliser.'), ('Crop residues feed the cows', 'Cycle closes.')], 'Manure and residues are reused'),
 ('Name three components of integrated farming.', [('Crops', 'Food and income.'), ('Livestock', 'Manure and milk.'), ('Fish ponds, agroforestry or biogas', 'More products.')], 'Crops, livestock and an extra enterprise')]
WORKED[(G9, '1-3', 2)] = [
 ('Make a scale model 1 : 100 of a 20 m by 30 m farm. Find the model size.', [('20 m = 2 000 cm; 2 000 / 100 = 20 cm', 'Divide by the scale.'), ('30 m = 3 000 cm; 3 000 / 100 = 30 cm', 'Same.')], '20 cm by 30 cm'),
 ('List the steps of making the model.', [('Mark the boundary and sections on cardboard', 'Layout.'), ('Make the house, pond, crops and animals', 'Components.'), ('Draw arrows for the resource flows', 'Show the links.')], 'Layout, parts and arrows')]
WORKED[(G9, '1-3', 3)] = [
 ('A farm earns Ksh 30 000 from maize alone. Adding a fish pond adds Ksh 12 000 and biogas saves Ksh 3 000. Find the new income.', [('Extra = 12 000 + 3 000 = 15 000', 'Add.'), ('Total = 30 000 + 15 000', 'Old plus new.'), ('= Ksh 45 000', 'Result.')], 'Ksh 45 000'),
 ('Find the percentage increase.', [('Increase = 15 000', 'From above.'), ('15 000 / 30 000 x 100', 'Over the old income.'), ('= 50%', 'Calculate.')], '50% increase')]
WORKED[(G9, '1-3', 4)] = [
 ('Match the component to what it gives: dairy cow, fish pond, biogas, fodder trees.', [('Dairy cow: milk and manure', 'Products.'), ('Fish pond: fish and nutrient-rich water', 'Irrigation.'), ('Biogas: cooking gas and slurry', 'Energy.'), ('Fodder trees: feed and shade', 'Livestock.')], 'Milk, fish, gas, fodder'),
 ('A farm wastes crop residues. How can they be reused?', [('Feed to cows', 'Fodder.'), ('Compost into manure', 'Soil fertility.')], 'As feed or compost')]
WORKED[(G9, '2-1', 1)] = [
 ('List organic gardening practices.', [('Make and use compost and manure', 'Feed the soil.'), ('Use crop rotation and mulch', 'Control pests and weeds.'), ('Use natural pesticides like neem', 'Avoid chemicals.')], 'Compost, rotation, mulch, natural sprays'),
 ('Make a compost heap with brown and green materials in the ratio 2 : 1 using 60 kg of material.', [('Total parts = 2 + 1 = 3', 'Add the ratio.'), ('Brown = 2/3 x 60 = 40 kg', 'Dry material.'), ('Green = 1/3 x 60 = 20 kg', 'Fresh material.')], '40 kg brown, 20 kg green')]
WORKED[(G9, '2-1', 3)] = [
 ('Give two health reasons for organic vegetables.', [('No chemical pesticide residues', 'Safer to eat.'), ('Often fresher and richer in nutrients', 'Healthier.')], 'No residues and fresher'),
 ('Organic kale sells at Ksh 60 a kilogram and ordinary kale at Ksh 40. Find the extra income from 50 kg.', [('Extra per kg = 60 - 40 = 20', 'Difference.'), ('50 x 20', 'Times the amount.'), ('= Ksh 1 000', 'Multiply.')], 'Ksh 1 000 more')]
WORKED[(G9, '2-1', 5)] = [
 ('A neem spray uses 1 kg of crushed leaves in 10 litres of water. How much leaf is needed for 25 litres?', [('1 kg per 10 litres = 0.1 kg per litre', 'Rate.'), ('25 x 0.1 = 2.5 kg', 'Scale up.')], '2.5 kg'),
 ('How do you control weeds organically?', [('Mulch the soil', 'Blocks light.'), ('Weed by hand early', 'Before they seed.')], 'Mulching and early hand weeding')]
WORKED[(G9, '2-1', 6)] = [
 ('Write a short calendar for growing organic kale for 10 weeks.', [('Week 0: prepare the bed with compost', 'Fertile soil.'), ('Week 1: transplant seedlings 50 cm apart', 'Spacing.'), ('Weeks 2 to 9: mulch, weed, spray neem if needed', 'Care.'), ('Week 10: harvest leaves', 'Pick from the bottom.')], 'Prepare, transplant, care, harvest'),
 ('20 plants give 1.5 kg each. At Ksh 60/kg find the income.', [('Yield = 20 x 1.5 = 30 kg', 'Total.'), ('Income = 30 x 60', 'Price.'), ('= Ksh 1 800', 'Multiply.')], 'Ksh 1 800')]
WORKED[(G9, '2-2', 2)] = [
 ('List the steps for preparing a store for maize.', [('Sweep and remove old grain', 'Pests hide there.'), ('Repair cracks and holes', 'Keep rats out.'), ('Spray or dust with approved insecticide and let it air', 'Kill insects.')], 'Clean, repair, treat'),
 ('A store measures 3 m by 2 m by 2 m and maize is 650 kg per m3. Find the capacity in 90 kg bags.', [('Volume = 3 x 2 x 2 = 12 m3', 'Volume.'), ('Mass = 12 x 650 = 7 800 kg', 'Capacity.'), ('Bags = 7 800 / 90 = 86.7', 'Divide.'), ('About 86 bags', 'Round down.')], 'About 86 bags')]
WORKED[(G9, '2-2', 4)] = [
 ('Maize must be dried to 13.5% moisture before storage. A sample reads 16%. What should the farmer do?', [('16 is more than 13.5', 'Compare.'), ('Dry the maize further in the sun', 'Reduce the moisture.'), ('Test again before storing', 'Check.')], 'Dry more and test again'),
 ('List signs of spoilage to watch for.', [('Mouldy smell', 'Fungi.'), ('Weevil holes and dust', 'Insects.'), ('Wet or warm grain', 'Moisture.')], 'Mould, holes, dampness')]
WORKED[(G9, '2-2', 5)] = [
 ('Compare a granary and a metal silo.', [('Granary: cheap and made from local material', 'Pests can enter.'), ('Silo: airtight and pest proof', 'Costs more.'), ('Choose by budget and quantity', 'Decision.')], 'Silo is safer; granary is cheaper'),
 ('Describe the preparation of a granary.', [('Remove old grain and sweep', 'Clean.'), ('Repair thatch and raise it on stones', 'Keep out rain and rats.')], 'Clean and repair')]
WORKED[(G9, '2-2', 6)] = [
 ('A farmer stores 50 bags and loses 2% to pests. How many bags are lost?', [('2/100 x 50', 'Percentage.'), ('= 1 bag', 'Calculate.')], '1 bag'),
 ('List weekly checks.', [('Look for pests and mould', 'Inspect.'), ('Check the roof and floor', 'Leaks.'), ('Record what you find', 'Keep records.')], 'Inspect, check, record')]
WORKED[(G9, '2-3', 1)] = [
 ('Classify: dough for chapati, batter for pancakes, pastry for a pie.', [('Dough is thick and can be kneaded', 'Little liquid.'), ('Batter is thin and pourable', 'Much liquid.'), ('Pastry is fat rubbed into flour', 'Short crumbly texture.')], 'Dough, batter, pastry'),
 ('Which flour mixture is used for mandazi and for pancakes?', [('Mandazi: dough that is rolled and cut', 'Thick.'), ('Pancakes: batter', 'Pourable.')], 'Dough and batter')]
WORKED[(G9, '2-3', 4)] = [
 ('One kilogram of flour makes 40 mandazi sold at Ksh 5 each. The ingredients cost Ksh 120. Find the profit.', [('Income = 40 x 5 = 200', 'Sales.'), ('Profit = 200 - 120', 'Minus cost.'), ('= Ksh 80', 'Result.')], 'Ksh 80'),
 ('Why are flour products good business for youth?', [('Low start-up cost', 'Few tools.'), ('Local demand', 'Quick sales.')], 'Low cost and demand')]
WORKED[(G9, '2-3', 5)] = [
 ('A pancake batter uses 1 cup flour to 1.5 cups liquid. Find the liquid for 3 cups of flour.', [('Ratio 1 : 1.5', 'Given.'), ('3 x 1.5 = 4.5', 'Scale up.')], '4.5 cups'),
 ('Why is the batter rested for 30 minutes?', [('The flour absorbs the liquid', 'Smooth.'), ('Lumps disappear', 'Better texture.')], 'Smoother pancakes')]
WORKED[(G9, '3-1', 1)] = [
 ('Give two reasons for cleaning a pit latrine and bins.', [('Prevents bad smells and flies', 'Comfort.'), ('Prevents diseases such as cholera', 'Health.')], 'Smell and disease'),
 ('Draw up a cleaning schedule for a household bin.', [('Empty daily', 'Prevent smell.'), ('Wash with soap and water weekly', 'Clean.'), ('Disinfect monthly', 'Kill germs.')], 'Daily, weekly, monthly')]
WORKED[(G9, '3-1', 2)] = [
 ('List steps for cleaning a bin.', [('Wear gloves', 'Protect hands.'), ('Empty it and scrub with soap and water', 'Remove dirt.'), ('Rinse, disinfect and dry', 'Finish.')], 'Gloves, scrub, rinse and dry'),
 ('Bleach is mixed 1 part to 20 parts water. How much bleach is in 1 litre of mix (about)?', [('Total parts = 21', '1 + 20.'), ('1 litre = 1 000 mL; 1 000 / 21 = 47.6', 'One part.'), ('About 48 mL of bleach', 'Round.')], 'About 48 mL')]
WORKED[(G9, '3-1', 3)] = [
 ('Make a weekly rota for 4 family members to clean the latrine and bin.', [('Monday: Amina, Tuesday: Brian', 'Share the work.'), ('Wednesday: Caro, Thursday: Dan', 'Rotate.'), ('Friday to Sunday: repeat', 'Everyone is responsible.')], 'A shared rota'),
 ('Why is it better to share the work?', [('Fairness', 'Equal duty.'), ('Cleaning is done regularly', 'Good habits.')], 'Fair and regular')]
WORKED[(G9, '3-2', 1)] = [
 ('Name three ways of disinfecting clothes.', [('Boil for 10 minutes', 'Heat kills germs.'), ('Soak in diluted bleach', 'Chemical.'), ('Iron and dry in strong sunlight', 'Heat and UV.')], 'Boil, bleach, sun and iron'),
 ('Why should you not mix bleach with other cleaners?', [('They can release toxic gases', 'Chemical danger.'), ('Use only water to dilute', 'Safe.')], 'Toxic gas risk')]
WORKED[(G9, '3-2', 2)] = [
 ('Bleach is diluted 1 part to 10 parts water. How much bleach is needed for 5.5 litres of mix?', [('Total parts = 11', '1 + 10.'), ('5.5 / 11 = 0.5 litre per part', 'Find one part.'), ('Bleach = 0.5 litre', 'One part.'), ('Water = 5 litres', 'Ten parts.')], '0.5 litre bleach and 5 litres water'),
 ('Describe the steps of disinfecting a school uniform.', [('Wash with soap and rinse', 'Remove dirt.'), ('Soak in diluted bleach for 15 minutes (white clothes only)', 'Kill germs.'), ('Rinse and dry in the sun', 'Finish.')], 'Wash, soak, rinse, dry')]
WORKED[(G9, '3-2', 3)] = [
 ('Why should the family disinfect cloths used by a sick person?', [('Germs stay on cloth', 'Spread.'), ('Disinfecting protects others', 'Prevents infection.')], 'To stop germs spreading'),
 ('Which saves more: boiling or bleach, if gas costs Ksh 20 per boil and bleach Ksh 5 per wash?', [('Boiling = 20', 'Cost of fuel.'), ('Bleach = 5', 'Cost per wash.'), ('Bleach is Ksh 15 cheaper', 'Compare.')], 'Bleach is cheaper by Ksh 15')]
WORKED[(G9, '4-1', 1)] = [
 ('Describe how to graft a mango seedling.', [('Choose a healthy rootstock and a scion from a good tree', 'Parts.'), ('Make matching cuts on both', 'So the tissues touch.'), ('Join and tie with grafting tape', 'Hold in place.'), ('Keep it shaded and moist', 'Until it takes.')], 'Cut, join, tie, protect'),
 ('Why is grafting used instead of growing from seed?', [('The fruit is the same as the parent', 'True to type.'), ('The tree fruits sooner', 'Early harvest.')], 'Same fruit and early bearing')]
WORKED[(G9, '4-1', 4)] = [
 ('A nursery grafts 20 seedlings and 80% succeed. How many grow?', [('80/100 x 20', 'Percentage.'), ('= 16', 'Calculate.')], '16 plants'),
 ('Each grafted seedling sells for Ksh 150 and costs Ksh 40. Find the profit on the 16.', [('Profit each = 150 - 40 = 110', 'Per plant.'), ('Profit = 16 x 110', 'Total.'), ('= Ksh 1 760', 'Multiply.')], 'Ksh 1 760')]
WORKED[(G9, '4-2', 1)] = [
 ('List the parts of a homemade sun dryer.', [('A wooden frame with trays of wire mesh', 'Holds food.'), ('A clear plastic cover', 'Traps heat.'), ('Air vents', 'Let moist air out.')], 'Frame, trays, plastic cover, vents'),
 ('2 kg of fresh kale loses 85% of its mass as water on drying. Find the mass of dried kale.', [('Water lost = 0.85 x 2 = 1.7 kg', 'Percentage.'), ('Dried = 2 - 1.7 = 0.3 kg', 'Remainder.')], '0.3 kg')]
WORKED[(G9, '4-2', 3)] = [
 ('Dried kale sells for Ksh 800 per kg. Find the income from 0.3 kg.', [('0.3 x 800', 'Mass times price.'), ('= Ksh 240', 'Multiply.')], 'Ksh 240'),
 ('Compare selling 2 kg of fresh kale at Ksh 40 a kg with drying it.', [('Fresh = 2 x 40 = 80', 'Sale of fresh.'), ('Dried = 240', 'From above.'), ('240 - 80 = 160', 'Gain from drying.')], 'Ksh 160 more by drying')]
