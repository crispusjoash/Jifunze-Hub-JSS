"""Worked examples for Integrated Science, Grades 8 and 9 (topics that only had auto-built model answers).
WORKED[(directory, module, topic)] = [(question, [(line, why) ...], answer)]"""
G8 = 'grade8/integrated-science'
G9 = 'grade9/integrated-science'
WORKED = {}

# ================= Grade 8 =================
WORKED[(G8, '1-1', 1)] = [
 ('Classify each as an element or a compound: gold (Au), water (H2O), oxygen gas (O2), carbon dioxide (CO2).', [('Gold has one kind of atom, Au', 'One kind of atom = element.'), ('Oxygen gas O2 has only O atoms', 'Two atoms joined, still one element.'), ('Water H2O has hydrogen and oxygen joined', 'Different atoms joined = compound.'), ('CO2 has carbon and oxygen joined', 'Compound.')], 'Elements: gold and oxygen. Compounds: water and carbon dioxide.'),
 ('A water molecule is H2O. Say how many atoms and how many elements it has.', [('H2 means 2 hydrogen atoms', 'The small number is the atom count.'), ('O means 1 oxygen atom', 'No number means 1.'), ('Atoms = 2 + 1 = 3', 'Add them up.'), ('Elements = hydrogen and oxygen = 2', 'Count the different kinds.')], '3 atoms of 2 elements in one molecule')]
WORKED[(G8, '1-1', 2)] = [
 ('Write the symbols for sodium, potassium, iron, copper and chlorine.', [('Sodium comes from natrium: Na', 'Some symbols use the Latin name.'), ('Potassium comes from kalium: K', 'One capital letter.'), ('Iron comes from ferrum: Fe', 'Capital then small letter.'), ('Copper (cuprum) is Cu and chlorine is Cl', 'Second letter is always small.')], 'Na, K, Fe, Cu, Cl'),
 ('Write a word equation for magnesium burning in oxygen.', [('Reactants: magnesium and oxygen', 'What we start with.'), ('Product: magnesium oxide', 'Metal + oxygen gives an oxide.'), ('magnesium + oxygen -> magnesium oxide', 'Arrow means "forms".')], 'magnesium + oxygen -> magnesium oxide')]
WORKED[(G8, '1-1', 3)] = [
 ('Which element would you use for (a) breathing in hospitals (b) making electric wires (c) making water safe to drink?', [('(a) Oxygen supports respiration', 'Patients get pure oxygen.'), ('(b) Copper conducts electricity well', 'Wires must carry current.'), ('(c) Chlorine kills germs in water', 'Used in water treatment.')], 'Oxygen, copper, chlorine'),
 ('Sodium chloride (table salt) is a compound. Give two uses and say how you know it is a compound.', [('Uses: seasoning food and preserving fish', 'Salt draws water out of germs.'), ('It contains sodium and chlorine joined', 'Two elements chemically combined.'), ('Its properties differ from both elements', 'Sodium is a reactive metal, chlorine a poisonous gas.')], 'Seasoning and preserving; it is a compound of Na and Cl')]
WORKED[(G8, '1-2', 1)] = [
 ('Describe the particles in a solid, a liquid and a gas.', [('Solid: close, fixed in place, vibrate', 'Strong forces hold them.'), ('Liquid: close, slide past each other', 'Weaker forces.'), ('Gas: far apart, move fast in all directions', 'Almost no forces.')], 'Solid: fixed; liquid: sliding; gas: free and far apart'),
 ('Explain why the smell of cooking spreads across a room but a stone keeps its shape.', [('Smell particles are a gas and move freely', 'Gas particles move in all directions.'), ('They mix with the air: diffusion', 'They spread until even.'), ('Stone particles are held in fixed positions', 'They only vibrate, so the shape stays.')], 'Gas particles move and spread; solid particles are fixed')]
WORKED[(G8, '1-2', 2)] = [
 ('Ice at -10 C is heated. The temperature rises to 0 C, stays at 0 C for 6 minutes, then rises again. Explain the flat part.', [('Rise from -10 C to 0 C: ice warms', 'Heat raises the temperature.'), ('At 0 C the ice is melting', 'The heat breaks the bonds, not raises temperature.'), ('The flat part lasts 6 minutes', 'Until all the ice is water.')], 'The flat part is melting: heat is used to change state'),
 ('Pure water boils at 100 C. Salty water boils at 102 C. Find the rise in boiling point and explain it.', [('Rise = 102 - 100', 'Subtract.'), ('= 2 C', 'Boiling point went up.'), ('Impurities raise the boiling point and lower the freezing point', 'The rule.')], '2 C higher: impurities raise the boiling point')]
WORKED[(G8, '1-3', 2)] = [
 ('Choose the best way to put out: (a) burning wood (b) cooking oil in a pan (c) an electrical fire.', [('(a) Wood: use water', 'Water cools the fuel.'), ('(b) Oil: cover with a lid or fire blanket', 'Water makes burning oil spread.'), ('(c) Electrical: switch off power, then use CO2', 'Water conducts electricity.')], 'Water; lid or blanket; switch off and use CO2'),
 ('Use the fire triangle to explain why covering a fire with a blanket puts it out.', [('A fire needs heat, fuel and oxygen', 'The three sides.'), ('A blanket cuts off the air supply', 'Removes oxygen.'), ('Remove one side and the fire stops', 'The triangle is broken.')], 'The blanket removes oxygen')]
WORKED[(G8, '1-3', 3)] = [
 ('A fire starts in a school dormitory. List the steps the learners should take.', [('Raise the alarm', 'Shout "fire" or ring the bell.'), ('Leave quickly and calmly, do not take belongings', 'Life is more important.'), ('Go to the assembly point and be counted', 'The teacher checks everyone is out.'), ('Call the fire brigade', 'Give the exact location.')], 'Alarm, evacuate, assemble, call the fire brigade'),
 ('Give three ways of preventing fires at home.', [('Keep matches away from children', 'Safe storage.'), ('Do not leave a cooker or iron unattended', 'Most fires start this way.'), ('Do not overload sockets', 'Overloading overheats wires.')], 'Matches stored safely, cookers watched, sockets not overloaded')]
WORKED[(G8, '2-1', 2)] = [
 ('Match each cell part to its job: nucleus, cell membrane, chloroplast, cell wall.', [('Nucleus controls the cell activities', 'Contains the genetic material.'), ('Cell membrane controls what enters and leaves', 'A thin boundary.'), ('Chloroplast makes food by photosynthesis', 'Only in plants.'), ('Cell wall gives plant cells shape', 'Made of cellulose.')], 'Nucleus: control; membrane: entry; chloroplast: food; wall: shape'),
 ('Name three differences between a plant cell and an animal cell.', [('Plant cells have a cell wall; animal cells do not', 'Difference 1.'), ('Plant cells have chloroplasts', 'Difference 2.'), ('Plant cells have a large vacuole', 'Difference 3; animal vacuoles are small.')], 'Cell wall, chloroplasts, large vacuole')]
WORKED[(G8, '2-1', 3)] = [
 ('List the steps for preparing a slide of onion skin.', [('Peel a thin layer from the inside of an onion', 'It must be one cell thick.'), ('Place it flat in a drop of water on a slide', 'Water keeps it flat.'), ('Add a drop of iodine and lower a cover slip', 'Iodine stains the nucleus.'), ('Lower the cover slip slowly at an angle', 'Avoids air bubbles.')], 'Peel, water, stain, cover slip'),
 ('The eyepiece lens is x10 and the objective is x40. Find the magnification.', [('Total = eyepiece x objective', 'Formula.'), ('= 10 x 40', 'Substitute.'), ('= 400', 'Multiply.')], 'x400'),
 ('A cell is drawn 2 mm long under a x400 magnification. Find its real size.', [('Real size = drawn size / magnification', 'Formula.'), ('= 2 / 400', 'Substitute.'), ('= 0.005 mm', 'Divide.'), ('= 5 micrometres (0.005 x 1 000)', 'Convert to micrometres.')], '0.005 mm (5 micrometres)')]
WORKED[(G8, '2-2', 3)] = [
 ('A wilted lettuce becomes firm when put in water. Explain.', [('Water is more in the beaker than in the cells', 'Cell sap is more concentrated.'), ('Water moves into the cells by osmosis', 'Through the partially permeable membrane.'), ('Cells swell and become turgid', 'The leaf is firm again.')], 'Osmosis made the cells turgid'),
 ('Explain why salting fish helps to preserve it.', [('Salt makes a strong solution outside the germs', 'Concentrated outside.'), ('Water leaves the germs by osmosis', 'They lose water.'), ('They shrivel and cannot grow', 'The fish lasts longer.')], 'Osmosis dries out germs')]
WORKED[(G8, '2-3', 1)] = [
 ('A girl has a 28-day cycle. Her period starts on 3 March. When does the next one start?', [('Cycle length = 28 days', 'Day 1 is the first day of bleeding.'), ('3 March + 28 days', 'Add the cycle length.'), ('March has 31 days: 3 + 28 = 31', 'The 31st is the last day of March.'), ('Next period starts on 31 March', 'Check on a calendar.')], '31 March'),
 ('For the same girl, ovulation is about 14 days before the next period. When is that?', [('Next period = 31 March', 'From the example above.'), ('31 - 14 = 17', 'Count back 14 days.'), ('Ovulation is about 17 March', 'The egg is released.')], 'About 17 March')]
WORKED[(G8, '2-3', 2)] = [
 ('A girl uses 4 pads a day for 5 days each month at Ksh 10 each. Find the monthly cost.', [('Pads per cycle = 4 x 5', 'Per day times days.'), ('= 20 pads', 'Total.'), ('Cost = 20 x 10', 'Number times price.'), ('= Ksh 200', 'Monthly cost.')], 'Ksh 200 a month'),
 ('Make a plan for managing cramps and hygiene during the period.', [('Change the pad every 4 to 6 hours', 'Prevents infection and odour.'), ('Wash with clean water and keep clean underwear', 'Hygiene.'), ('Use a warm compress and rest for cramps; see a nurse if severe', 'Comfort and when to get help.'), ('Keep a spare pad in the school bag', 'Be prepared.')], 'Change pads, wash, relieve cramps, carry spares')]
WORKED[(G8, '2-3', 3)] = [
 ('Arrange in order: implantation, ovulation, fertilisation, cell division of the zygote.', [('Ovulation: an egg is released', 'Day 14.'), ('Fertilisation: a sperm joins the egg in the oviduct', 'Within about 24 hours.'), ('Cell division: the zygote divides as it moves to the uterus', 'Forms a ball of cells.'), ('Implantation: the ball attaches to the uterus lining', 'About 6 to 10 days later.')], 'Ovulation, fertilisation, cell division, implantation'),
 ('Explain how identical twins form.', [('One egg is fertilised by one sperm', 'One zygote.'), ('The zygote splits into two early embryos', 'Two babies.'), ('They have the same genes', 'So they look alike.')], 'One zygote splits into two')]
WORKED[(G8, '2-3', 4)] = [
 ('A learner is worried she might have an STI. What should she do?', [('Not ignore the signs (pain, discharge, sores)', 'Early treatment is better.'), ('Visit a health centre or ask a trusted adult', 'Get tested and treated.'), ('Take the full treatment', 'Do not share medicine.'), ('Tell partners so they can be treated', 'Stops spreading.')], 'Seek health care early and complete treatment'),
 ('Give four ways of preventing STIs.', [('Abstain from sex', 'The surest way.'), ('Be faithful to one tested partner', 'Fewer risks.'), ('Use a condom correctly if sexually active (adults)', 'Reduces risk.'), ('Do not share needles or razors', 'Blood spreads infection.')], 'Abstinence, faithfulness, condoms, no sharing needles')]
WORKED[(G8, '3-1', 1)] = [
 ('Classify as renewable or non-renewable: solar, coal, wind, petroleum, geothermal.', [('Solar, wind and geothermal are replaced naturally', 'Renewable.'), ('Coal and petroleum took millions of years to form', 'They run out: non-renewable.')], 'Renewable: solar, wind, geothermal. Non-renewable: coal, petroleum'),
 ('Name the energy changes when a hydroelectric dam lights a bulb.', [('Water stored high has potential energy', 'Stored energy.'), ('Falling water has kinetic energy', 'Turns the turbine.'), ('The generator gives electrical energy', 'Kinetic to electrical.'), ('The bulb gives light and heat', 'Electrical to light and heat.')], 'Potential -> kinetic -> electrical -> light and heat')]
WORKED[(G8, '3-1', 3)] = [
 ('A socket is rated 13 A at 240 V. A 2 000 W kettle and a 1 500 W heater are plugged in. Is it overloaded?', [('Maximum power = V x I', 'Formula for power.'), ('= 240 x 13 = 3 120 W', 'The socket limit.'), ('Total load = 2 000 + 1 500 = 3 500 W', 'Add the appliances.'), ('3 500 is greater than 3 120', 'Compare.')], 'Yes, it is overloaded'),
 ('An iron of power 1 000 W uses a 240 V supply. Find the current and choose a fuse (3 A, 5 A or 13 A).', [('Current = power / voltage', 'I = P / V.'), ('= 1 000 / 240 = 4.2 A', 'Divide.'), ('The fuse must be just above 4.2 A', 'So it protects but does not blow.')], 'Current 4.2 A; use a 5 A fuse')]
WORKED[(G8, '3-2', 2)] = [
 ('Water in a bottle has holes at 5 cm, 10 cm and 15 cm below the surface. Compare the pressure at the holes. (p = density x g x depth, with water 1 000 kg/m3 and g = 10)', [('At 5 cm = 0.05 m: p = 1 000 x 10 x 0.05', 'Substitute.'), ('= 500 Pa', 'First hole.'), ('At 10 cm: 1 000 x 10 x 0.10 = 1 000 Pa', 'Double the depth, double the pressure.'), ('At 15 cm: 1 000 x 10 x 0.15 = 1 500 Pa', 'Third hole.')], '500 Pa, 1 000 Pa, 1 500 Pa: the deepest hole shoots farthest'),
 ('Explain why a dam wall is thicker at the bottom.', [('Pressure increases with depth', 'More water above.'), ('The bottom of the wall feels the greatest pressure', 'Needs more strength.'), ('A thicker base resists it', 'Stops the wall breaking.')], 'Pressure is greatest at the bottom')]
WORKED[(G8, '3-2', 3)] = [
 ('In a hydraulic jack the small piston has area 2 cm2 and a force of 50 N is applied. The large piston has area 100 cm2. Find the force on the large piston.', [('Pressure = force / area = 50 / 2', 'Pressure in the oil.'), ('= 25 N/cm2', 'The same everywhere in the liquid.'), ('Force = pressure x area = 25 x 100', 'On the large piston.'), ('= 2 500 N', 'Multiply.')], '2 500 N'),
 ('A person of mass 60 kg stands on 0.02 m2 of shoes, then on 0.2 m2 of snow shoes. Find both pressures. (g = 10)', [('Weight = 60 x 10 = 600 N', 'The force.'), ('Shoes: 600 / 0.02 = 30 000 Pa', 'Small area, large pressure.'), ('Snow shoes: 600 / 0.2 = 3 000 Pa', 'Ten times the area, a tenth of the pressure.')], '30 000 Pa and 3 000 Pa')]

# ================= Grade 9 =================
WORKED[(G9, '1-1', 4)] = [
 ('Sort into metals and non-metals: copper, sulphur, iron, carbon, zinc, oxygen.', [('Metals are shiny and conduct heat and electricity', 'Test or recall.'), ('Copper, iron and zinc are metals', 'They are also malleable.'), ('Sulphur, carbon and oxygen are non-metals', 'Dull and poor conductors (graphite is the exception).')], 'Metals: copper, iron, zinc. Non-metals: sulphur, carbon, oxygen'),
 ('A solid is shiny, bends without breaking and lights a bulb in a circuit. What is it?', [('Shiny = lustre', 'A metal property.'), ('Bends without breaking = malleable', 'Metal.'), ('Lights the bulb = conducts electricity', 'Metal.')], 'A metal')]
WORKED[(G9, '1-1', 5)] = [
 ('A learner collects spoon, charcoal, copper wire and a plastic pen. Classify them as metal or non-metal and give a reason for each.', [('Spoon and copper wire: metals, conduct and are shiny', 'Metals.'), ('Charcoal: non-metal, brittle and dull', 'Carbon.'), ('Plastic pen: non-metal, does not conduct', 'Insulator.')], 'Metals: spoon, wire; non-metals: charcoal, pen'),
 ('Why are electric wires made of metal and covered in plastic?', [('Metal conducts electricity', 'Carries the current.'), ('Plastic is an insulator', 'Protects us from shocks.')], 'Metal carries current; plastic insulates')]
WORKED[(G9, '1-2', 1)] = [
 ('A circuit with a bulb has a copper rod, a wooden rod and an iron nail connected in turn. Which light the bulb?', [('Copper conducts electricity', 'Bulb lights.'), ('Wood is an insulator', 'Bulb stays off.'), ('Iron conducts electricity', 'Bulb lights.')], 'Copper and iron'),
 ('Copper has density 8.9 g/cm3. Find the mass of 20 cm3 of copper.', [('Mass = density x volume', 'Formula.'), ('= 8.9 x 20', 'Substitute.'), ('= 178 g', 'Multiply.')], '178 g')]
WORKED[(G9, '1-2', 3)] = [
 ('Choose a suitable metal or alloy: (a) cooking pot (b) electric cable (c) aircraft body.', [('(a) Aluminium: light, conducts heat', 'Heats food quickly.'), ('(b) Copper: conducts electricity best', 'Used for wires.'), ('(c) Aluminium alloy: strong and light', 'Reduces weight.')], 'Aluminium, copper, aluminium alloy'),
 ('Brass is 70% copper and 30% zinc. Find the mass of copper in 500 g of brass.', [('Copper = 70/100 x 500', 'Percentage of the mass.'), ('= 350 g', 'Calculate.'), ('Zinc = 500 - 350 = 150 g', 'Check: 30% of 500.')], '350 g of copper and 150 g of zinc')]
WORKED[(G9, '1-2', 5)] = [
 ('Why is stainless steel used for sinks and knives instead of iron?', [('Iron rusts when wet', 'It corrodes.'), ('Stainless steel contains chromium', 'An alloy.'), ('Chromium protects it from rusting', 'It lasts longer.')], 'Stainless steel does not rust'),
 ('A farmer compares an iron panga that rusts and a steel one that does not. Which is the better buy if the steel one costs Ksh 600 for 5 years and the iron one Ksh 250 for 1 year?', [('Iron per year = 250', 'One year of use.'), ('Steel per year = 600 / 5 = 120', 'Divide the cost by years.'), ('120 is less than 250', 'Compare.')], 'Steel is cheaper: Ksh 120 a year')]
WORKED[(G9, '1-3', 1)] = [
 ('State the freezing and boiling points of pure water and say what happens to its volume on freezing.', [('Freezes at 0 C', 'At normal pressure.'), ('Boils at 100 C', 'At sea level.'), ('Ice takes more space than water', 'It expands by about 9%.')], '0 C, 100 C; expands on freezing'),
 ('Density of water is 1 g/cm3. Find the mass of 250 cm3 and say why ice floats.', [('Mass = 1 x 250', 'Density x volume.'), ('= 250 g', 'Result.'), ('Ice is less dense than water', 'Same mass in a bigger volume.')], '250 g; ice floats because it is less dense')]
WORKED[(G9, '1-3', 2)] = [
 ('Soap is added to samples one drop at a time. Sample A makes lather after 2 drops, B after 12. Which is hard?', [('Soft water lathers easily', 'Few drops.'), ('Hard water forms scum first', 'Needs more soap.'), ('B needs 12 drops, A only 2', 'Compare.')], 'B is hard water, A is soft'),
 ('A sample forms scum, but after boiling it lathers easily. What kind of hardness is it?', [('Boiling removed the hardness', 'Temporary hardness.'), ('Boiling decomposes calcium hydrogencarbonate', 'It leaves limescale.')], 'Temporary hardness')]
WORKED[(G9, '1-3', 4)] = [
 ('State two disadvantages of hard water in a home.', [('It wastes soap by forming scum', 'Costs more.'), ('It forms limescale in kettles and pipes', 'Wastes fuel, blocks pipes.')], 'Wastes soap; limescale'),
 ('State two advantages of hard water.', [('It has a better taste', 'Dissolved minerals.'), ('Calcium helps teeth and bones; it does not dissolve lead from pipes', 'Health benefits.')], 'Taste and calcium for health')]
WORKED[(G9, '1-3', 5)] = [
 ('A family has hard borehole water. Suggest how they can use it wisely.', [('Boil water for washing small items to soften it', 'Temporary hardness.'), ('Use it for drinking since it has minerals', 'Taste and calcium.'), ('Use rainwater for washing clothes', 'Soft, saves soap.')], 'Boil, drink the hard water, collect rainwater for washing'),
 ('Why do we descale kettles using vinegar?', [('Limescale is calcium carbonate', 'A base.'), ('Vinegar is an acid and reacts with it', 'Dissolves the scale.'), ('The kettle heats faster', 'Saves energy.')], 'Acid dissolves limescale')]
WORKED[(G9, '2-1', 1)] = [
 ('Name the parts of a leaf in a cross section from top to bottom.', [('Cuticle and upper epidermis', 'Protect the leaf.'), ('Palisade mesophyll', 'Most chloroplasts.'), ('Spongy mesophyll with air spaces', 'Gas exchange.'), ('Lower epidermis with stomata and guard cells', 'Open and close the pores.')], 'Cuticle, upper epidermis, palisade, spongy, lower epidermis with stomata'),
 ('Which layer makes most food, and why?', [('Palisade cells are packed with chloroplasts', 'They hold chlorophyll.'), ('They lie near the top where light arrives', 'Light is needed.')], 'Palisade mesophyll')]
WORKED[(G9, '2-1', 2)] = [
 ('State how each feature helps photosynthesis: thin flat blade, stomata, chloroplasts.', [('Thin flat blade: large area, short path for gases and light', 'Adaptation 1.'), ('Stomata: let CO2 in and O2 out', 'Adaptation 2.'), ('Chloroplasts: trap light energy', 'Adaptation 3.')], 'Large area, gas exchange, light trapping'),
 ('A leaf has 300 stomata per mm2. How many are on 50 mm2?', [('Number = 300 x 50', 'Per mm2 times area.'), ('= 15 000', 'Multiply.')], '15 000 stomata')]
WORKED[(G9, '2-1', 4)] = [
 ('Describe the starch test on a leaf.', [('Boil the leaf in water to kill it', 'Stops reactions, softens it.'), ('Boil in ethanol (water bath) to remove chlorophyll', 'Colour removed.'), ('Rinse in warm water', 'Soften the brittle leaf.'), ('Add iodine: blue-black means starch is present', 'The test result.')], 'Boil, ethanol, rinse, iodine'),
 ('A plant leaf covered with black paper tests negative for starch while an uncovered leaf is positive. What does this show?', [('Variable changed: light', 'Covered or not.'), ('No light, no starch', 'Negative result.'), ('Conclusion', 'Light is needed for photosynthesis.')], 'Light is needed for photosynthesis')]
WORKED[(G9, '2-1', 5)] = [
 ('Explain how photosynthesis supports life on the farm.', [('Plants make glucose using sunlight', 'Food for crops and animals.'), ('They release oxygen', 'We breathe it.'), ('They take in carbon dioxide', 'Keeps air balanced.')], 'Food, oxygen and balanced air'),
 ('Why should farmers avoid cutting trees along rivers?', [('Trees photosynthesise and give oxygen', 'Clean air.'), ('Roots hold the soil', 'Prevent erosion.')], 'Trees protect air and soil')]
WORKED[(G9, '2-2', 1)] = [
 ('Classify the feeding of: a cow, a lion, a human, a tapeworm.', [('Cow: herbivore (plants)', 'Holozoic nutrition.'), ('Lion: carnivore (meat)', 'Holozoic.'), ('Human: omnivore (both)', 'Holozoic.'), ('Tapeworm: parasite living in a host', 'Parasitic nutrition.')], 'Herbivore, carnivore, omnivore, parasite'),
 ('A mushroom feeds on dead leaves. What kind of nutrition is this?', [('It feeds on dead material', 'Not a living host.'), ('It digests outside its body', 'Saprophytic nutrition.')], 'Saprophytic')]
WORKED[(G9, '2-2', 2)] = [
 ('Write the human dental formula and find the number of teeth.', [('Per half jaw: incisors 2, canine 1, premolars 2, molars 3', 'Upper and lower are the same.'), ('One half jaw = 2 + 1 + 2 + 3 = 8', 'Add.'), ('Teeth = 8 x 4 half jaws = 32', 'Two halves, two jaws.')], '32 teeth'),
 ('Match the tooth to its job: incisor, canine, premolar, molar.', [('Incisor cuts', 'Chisel shaped.'), ('Canine tears', 'Pointed.'), ('Premolar and molar crush and grind', 'Broad flat tops.')], 'Cut, tear, crush and grind')]
WORKED[(G9, '2-2', 3)] = [
 ('A skull has large pointed canines and sharp back teeth for slicing. Which kind of animal is it?', [('Large canines', 'Tear flesh.'), ('Carnassial slicing teeth', 'Cut meat.'), ('So a carnivore', 'Dog, lion or cat.')], 'A carnivore'),
 ('A dog has I 3/3, C 1/1, PM 4/4, M 2/3 in each side of the jaw. How many teeth has it?', [('Upper side: 3 + 1 + 4 + 2 = 10', 'One side of the top jaw.'), ('Lower side: 3 + 1 + 4 + 3 = 11', 'One side of the bottom jaw.'), ('Total = 2 x (10 + 11) = 42', 'Two sides.')], '42 teeth')]
WORKED[(G9, '2-2', 4)] = [
 ('Follow a piece of bread through the digestive system.', [('Mouth: chewing and amylase turn starch to maltose', 'Mechanical and chemical.'), ('Stomach: churning and protease starts protein digestion', 'Acid kills germs.'), ('Small intestine: enzymes finish digestion', 'Maltase gives glucose.'), ('Glucose is absorbed into the blood', 'In the ileum.')], 'Starch -> maltose -> glucose -> blood'),
 ('Fill in: amylase acts on ___ to give ___; protease acts on ___ to give ___; lipase acts on ___ to give ___.', [('Amylase: starch -> maltose', 'Carbohydrate.'), ('Protease: protein -> amino acids', 'Protein.'), ('Lipase: fats -> fatty acids and glycerol', 'Fat.')], 'Starch/maltose; protein/amino acids; fat/fatty acids and glycerol')]
WORKED[(G9, '2-2', 5)] = [
 ('Why do cows chew the cud?', [('Grass is hard to digest (cellulose)', 'Needs more time.'), ('They bring food back to the mouth', 'Chew again.'), ('Bacteria in the rumen break cellulose down', 'Adaptation of herbivores.')], 'To digest cellulose'),
 ('Why can a lion go days without eating?', [('Meat is rich in protein and fat', 'High energy.'), ('Digestion is quick', 'Short gut.')], 'Meat gives plenty of energy')]
WORKED[(G9, '2-2', 6)] = [
 ('Describe how glucose gets from the small intestine to a body cell.', [('Villi in the ileum absorb glucose', 'Large surface area.'), ('It passes into the blood capillaries', 'Thin walls.'), ('Blood carries it via the liver to cells', 'The liver controls the level.'), ('Cells use it in respiration (assimilation)', 'Energy released.')], 'Villi -> blood -> liver -> cells'),
 ('Distinguish egestion from excretion.', [('Egestion: removal of undigested food (faeces)', 'Never entered cells.'), ('Excretion: removal of waste made by cells (urea, CO2)', 'Made by metabolism.')], 'Egestion is food residue; excretion is cell waste')]
WORKED[(G9, '2-3', 1)] = [
 ('State the job of each flower part: petal, anther, stigma, ovary.', [('Petal attracts insects', 'Colour and scent.'), ('Anther makes pollen', 'Male part.'), ('Stigma receives pollen', 'Sticky.'), ('Ovary holds the ovules', 'Becomes the fruit.')], 'Attract, make pollen, receive pollen, hold ovules'),
 ('Name the male and female parts.', [('Stamen: anther and filament', 'Male.'), ('Carpel: stigma, style and ovary', 'Female.')], 'Stamen (male), carpel (female)')]
WORKED[(G9, '2-3', 3)] = [
 ('A flower has small dull petals, long hanging stamens and a feathery stigma. How is it pollinated?', [('Small dull petals: no need to attract insects', 'Wind flower.'), ('Hanging stamens release pollen to the wind', 'Exposed anthers.'), ('Feathery stigma catches pollen', 'Large surface.')], 'By wind'),
 ('Give three features of an insect-pollinated flower.', [('Large coloured scented petals', 'Attract insects.'), ('Nectar', 'Reward.'), ('Sticky pollen and stigma', 'Stick to the insect.')], 'Bright petals, nectar, sticky pollen')]
WORKED[(G9, '2-3', 4)] = [
 ('Put in order: pollination, fertilisation, fruit formation, pollen tube growth.', [('Pollination: pollen lands on the stigma', 'First.'), ('Pollen tube grows down the style', 'Carries the male nucleus.'), ('Fertilisation: the male nucleus joins the ovule', 'In the ovary.'), ('Fruit forms from the ovary', 'Seeds form from ovules.')], 'Pollination, tube growth, fertilisation, fruit'),
 ('State what the ovule and ovary become.', [('Ovule -> seed', 'Contains the embryo.'), ('Ovary -> fruit', 'Protects the seed.')], 'Ovule -> seed; ovary -> fruit')]
WORKED[(G9, '2-3', 5)] = [
 ('Classify the dispersal of dandelion, bur, coconut and bean.', [('Dandelion: wind (parachute of hairs)', 'Light and hairy.'), ('Bur: animals (hooks)', 'Sticks to fur.'), ('Coconut: water (floats, fibrous husk)', 'Buoyant.'), ('Bean: explosion of the pod', 'Pod dries and twists.')], 'Wind, animals, water, explosion'),
 ('Why do seeds need to be dispersed?', [('To avoid competing with the parent for water, light and space', 'Survival.'), ('To colonise new places', 'Spread the species.')], 'Reduce competition and spread')]
WORKED[(G9, '2-3', 6)] = [
 ('A farmer keeps bees near his mango trees. Explain the benefit.', [('Bees visit the flowers for nectar', 'Feeding.'), ('They carry pollen to other flowers', 'Pollination.'), ('More fruits form', 'Better yield and honey too.')], 'Pollination increases the mango harvest'),
 ('A flower farm sells 5 000 stems at Ksh 12 each. Find the income.', [('Income = 5 000 x 12', 'Number times price.'), ('= Ksh 60 000', 'Multiply.')], 'Ksh 60 000')]
WORKED[(G9, '2-4', 3)] = [
 ('A catchment loses 10 hectares of forest every year from 200 hectares. After how many years is half gone?', [('Half of 200 = 100 hectares', 'Target loss.'), ('Years = 100 / 10', 'Loss divided by yearly loss.'), ('= 10 years', 'Calculate.')], '10 years'),
 ('Explain how clearing forest changes the water in a river.', [('Without trees rain runs off fast', 'Less infiltration.'), ('Soil is washed into the river (siltation)', 'Muddy water.'), ('The river dries in the dry season', 'Springs fail.')], 'Floods, silt and drying')]
WORKED[(G9, '2-4', 4)] = [
 ('In the food chain grass -> grasshopper -> frog -> snake, what happens if all the frogs die?', [('Grasshoppers increase', 'No predator.'), ('They eat more grass', 'Grass decreases.'), ('Snakes lose food', 'They starve or move away.')], 'The chain is disturbed'),
 ('Name two non-living factors that a plant depends on and explain.', [('Water: needed for photosynthesis', 'Raw material.'), ('Soil minerals: for growth', 'Nutrients.')], 'Water and soil minerals')]
WORKED[(G9, '2-4', 5)] = [
 ('Order the steps of the nitrogen cycle.', [('Nitrogen-fixing bacteria change nitrogen gas to nitrates', 'In root nodules and soil.'), ('Plants absorb nitrates and make protein', 'Uptake.'), ('Animals eat plants', 'Pass the nitrogen on.'), ('Decay returns ammonia; denitrifying bacteria release nitrogen gas', 'Cycle completes.')], 'Fixation, uptake, feeding, decay and denitrification'),
 ('How does planting beans help the soil?', [('Beans are legumes with nitrogen-fixing bacteria', 'In the nodules.'), ('The soil gets more nitrates', 'Natural fertiliser.')], 'It adds nitrates to the soil')]
WORKED[(G9, '2-4', 6)] = [
 ('A river near a town has dead fish after factory waste was released. Explain.', [('Waste adds poisons and uses oxygen', 'Pollution.'), ('Fish cannot breathe or are poisoned', 'Die.'), ('Humans downstream get sick', 'Contaminated water.')], 'Pollution kills living things'),
 ('Suggest an action plan for the community.', [('Report to NEMA and the county', 'Authorities act.'), ('Plant trees on the river bank', 'Filters runoff.'), ('Educate people not to dump waste', 'Prevention.')], 'Report, plant trees, educate')]
WORKED[(G9, '3-1', 1)] = [
 ('A shaving mirror curves inwards and a car side mirror curves outwards. Name each.', [('Curved inwards (like a cave): concave', 'Converging.'), ('Curved outwards: convex', 'Diverging.')], 'Shaving: concave; side mirror: convex'),
 ('An object 30 cm from a concave mirror of focal length 10 cm. Find the image distance.', [('1/v = 1/f - 1/u', 'Mirror formula.'), ('1/v = 1/10 - 1/30 = 2/30', 'Common denominator.'), ('v = 15 cm', 'Invert. Real image in front of the mirror.')], '15 cm in front of the mirror')]
WORKED[(G9, '3-1', 4)] = [
 ('Choose the mirror: (a) car side mirror (b) dentist (c) torch reflector.', [('(a) Convex: wide view', 'Image smaller.'), ('(b) Concave: magnified image', 'Object close to the mirror.'), ('(c) Concave: parallel beam', 'Lamp at the focus.')], 'Convex, concave, concave'),
 ('A shaving mirror has f = 20 cm. Face at 5 cm. Find image distance and magnification.', [('1/v = 1/20 - 1/5 = -3/20', 'Mirror formula.'), ('v = -6.67 cm', 'Negative: virtual image behind the mirror.'), ('m = -v/u = 6.67 / 5', 'Magnification.'), ('= 1.33, upright and enlarged', 'Calculate.')], 'v = -6.67 cm; magnification 1.33')]
WORKED[(G9, '3-1', 5)] = [
 ('Why are convex mirrors placed at blind corners in a car park?', [('They show a wide field of view', 'Many cars seen.'), ('The image is upright and smaller', 'Always.'), ('Drivers can see approaching cars', 'Safer.')], 'Wide view makes the corner safer'),
 ('Why do solar cookers use concave mirrors?', [('Parallel sun rays are focused to a point', 'Converging.'), ('The heat is concentrated', 'High temperature.')], 'They focus sunlight')]
WORKED[(G9, '3-2', 1)] = [
 ('A string vibrates 10 times in 5 seconds. Find the frequency and period.', [('Frequency = vibrations / time = 10 / 5', 'Per second.'), ('= 2 Hz', 'Calculate.'), ('Period = 1 / frequency = 1 / 2 = 0.5 s', 'T = 1/f.')], '2 Hz; 0.5 s'),
 ('A stone dropped in a pond makes waves. What carries the energy outwards?', [('The water moves up and down', 'Particles stay near their place.'), ('The disturbance spreads out', 'Energy travels.')], 'The waves carry energy, not matter')]
WORKED[(G9, '3-2', 2)] = [
 ('Classify as transverse or longitudinal: light, sound, a rope shaken up and down, a slinky pushed in and out.', [('Light and the rope: vibrate at right angles to travel', 'Transverse.'), ('Sound and the pushed slinky: vibrate along the travel direction', 'Longitudinal.')], 'Transverse: light, rope. Longitudinal: sound, slinky'),
 ('What are compressions and rarefactions?', [('Compression: particles squeezed together', 'High pressure.'), ('Rarefaction: particles spread out', 'Low pressure.')], 'Close and spread parts of a longitudinal wave')]
WORKED[(G9, '3-2', 5)] = [
 ('A ship sends a sound pulse and hears the echo after 0.2 s. Sound travels at 1 500 m/s in water. Find the depth.', [('Distance = speed x time = 1 500 x 0.2', 'Total path.'), ('= 300 m', 'Down and back.'), ('Depth = 300 / 2 = 150 m', 'One way.')], '150 m'),
 ('FM radio 98.4 MHz travels at 3 x 10^8 m/s. Find the wavelength.', [('Wavelength = speed / frequency', 'v = f x wavelength.'), ('= 3 x 10^8 / 98.4 x 10^6', 'Substitute.'), ('= 3.05 m', 'Divide.')], '3.05 m')]
WORKED[(G9, '3-2', 6)] = [
 ('Give three uses of waves at home or school.', [('Radio and TV use radio waves', 'Communication.'), ('Microwaves heat food', 'Cooking.'), ('Ultrasound scans check unborn babies', 'Medicine.')], 'Communication, heating, medical imaging'),
 ('Why do we avoid very loud sound?', [('Large amplitude means more energy', 'Loudness.'), ('It can damage the ear drum', 'Hearing loss.'), ('Wear ear protectors in noisy workshops', 'Prevention.')], 'Loud sound harms hearing')]
