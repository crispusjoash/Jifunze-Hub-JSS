"""Case examples with model answers (scenario, steps, model answer) for non-numeric topics of Christian Religious Education, Social Studies, Pre-Technical, Agriculture and Science."""
CRE = 'grade8/christian-religious-education'; SS = 'grade8/social-studies'; PT = 'grade8/pre-technical'; AG = 'grade8/agriculture-nutrition'; IS = 'grade8/integrated-science'
S9 = 'grade9/integrated-science'; P9 = 'grade9/pre-technical'; A9 = 'grade9/agriculture-nutrition'
WORKED = {}

# ---------------- CRE Grade 8
WORKED[(CRE, '3-1', 3)] = [
 ('Mercy has a serious illness and is afraid. How can she apply what Bartimaeus teaches about faith?', [('Bartimaeus cried out to Jesus and would not be silenced', 'Persistence in prayer.'), ('He believed Jesus could heal him', 'Faith.'), ('Mercy can pray with faith and ask her family and church to pray with her', 'Apply the lesson.'), ('She can also follow the doctor\'s advice and thank God for every help', 'Faith and wisdom together.')], 'Pray persistently with faith, ask others to pray, follow medical advice and give thanks'),
 ('A classmate is being laughed at because of a disability. Using the story, what should you do?', [('Many people told Bartimaeus to be quiet but Jesus stopped for him', 'Jesus values everyone.'), ('Do not join in the mocking', 'Do what Jesus would do.'), ('Encourage and include the classmate', 'Show compassion.'), ('Report serious bullying to a teacher', 'Protect the person.')], 'Refuse to mock, include and defend the classmate'),
 ('After being healed, what did Bartimaeus do and what can we learn?', [('He followed Jesus', 'Mark 10:52.'), ('He glorified God', 'Gratitude.'), ('We should respond to God\'s help with thanks and by serving others', 'Lesson.')], 'Follow Jesus with thanks and serve others')]
WORKED[(CRE, '4-1', 3)] = [
 ('Before the national exams Peter feels anxious. How can he use Jesus\' teaching on prayer?', [('Go to a quiet place and pray sincerely', 'Matthew 6:6.'), ('Use simple honest words, not many empty words', 'Matthew 6:7.'), ('Pray the Lord\'s Prayer: ask for daily bread, forgiveness and guidance', 'A pattern for prayer.'), ('Then study well and trust God', 'Prayer and effort go together.')], 'Pray privately and sincerely, then work hard and trust God'),
 ('Your friend says prayer is only for church. Give an answer using the teaching.', [('Jesus prayed alone, early in the morning', 'Mark 1:35.'), ('He taught prayer for every day and place', 'Matthew 6.'), ('So prayer can be at home, school or work', 'Conclusion.')], 'Prayer is for every time and place'),
 ('List the parts of the Lord\'s Prayer and what each teaches.', [('Our Father: God is loving and close', 'Relationship.'), ('Give us today our daily bread: depend on God for needs', 'Provision.'), ('Forgive us as we forgive: forgive others', 'Forgiveness.'), ('Lead us not into temptation: ask for protection', 'Guidance.')], 'Praise, provision, forgiveness and protection')]
WORKED[(CRE, '6-4', 2)] = [
 ('A group is spreading rumours about Neema online. List three effects on her.', [('Fear and sadness', 'Emotional effect.'), ('She may skip school and her marks fall', 'Academic effect.'), ('She may lose friends and feel alone', 'Social effect.')], 'Emotional, academic and social effects'),
 ('As her friend, what steps would you take?', [('Listen to her and show you care', 'Support.'), ('Tell a trusted teacher or counsellor', 'Seek help.'), ('Do not forward or like the messages', 'Do not take part.'), ('Pray with her and encourage her', 'Faith and encouragement.')], 'Support her, report, refuse to share and encourage her'),
 ('What does the Bible teach that applies?', [('"Do to others what you would have them do to you" (Matthew 7:12)', 'The golden rule.'), ('Love your neighbour as yourself (Mark 12:31)', 'Love.'), ('Bullying breaks these teachings', 'Conclusion.')], 'Treat others as you want to be treated')]

# ---------------- Social Studies Grade 8
WORKED[(SS, '3-6', 2)] = [
 ('Two communities argue over a shared well. Suggest a peaceful way to settle it.', [('Invite both sides to speak and listen calmly', 'Dialogue.'), ('Find the real need: enough water for people and animals', 'Identify interests.'), ('Agree on a timetable for using the well', 'Compromise.'), ('Choose a respected elder to oversee the agreement', 'Mediation.')], 'Dialogue, shared timetable and an elder as mediator'),
 ('Two students disagree about who should lead the school club. Apply the steps of resolving conflict.', [('Stay calm and do not insult each other', 'Respect.'), ('Each states their view and reasons', 'Listen.'), ('Look for a solution, for example taking turns or voting', 'Options.'), ('Accept the result and shake hands', 'Closure.')], 'Listen, find options, agree and accept the result'),
 ('Name three methods of resolving conflict and when each is suited.', [('Negotiation: the two sides talk directly', 'Small disagreements.'), ('Mediation: a neutral person helps', 'When talks stall.'), ('Arbitration or the courts: a decision is given', 'Serious disputes.')], 'Negotiation, mediation, arbitration')]

# ---------------- Pre-Technical Grade 8
WORKED[(PT, '1-1', 2)] = [
 ('A pan of cooking oil catches fire in the school kitchen. What should the cook do?', [('Switch off the heat if safe', 'Remove the source.'), ('Cover the pan with a lid or damp cloth', 'Cut off the oxygen.'), ('Never pour water on an oil fire', 'It spreads the flames.'), ('Raise the alarm and leave if the fire grows', 'Safety first.')], 'Switch off, smother, no water, raise the alarm'),
 ('Match the extinguisher to the fire: paper, electrical equipment, petrol.', [('Paper: water or foam', 'Ordinary combustibles.'), ('Electrical: carbon dioxide or dry powder', 'Never water.'), ('Petrol: foam or dry powder', 'Flammable liquids.')], 'Water/foam, CO₂, foam/powder'),
 ('Use the word PASS to describe how to use an extinguisher.', [('Pull the pin', 'P'), ('Aim at the base of the fire', 'A'), ('Squeeze the handle', 'S'), ('Sweep from side to side', 'S')], 'Pull, Aim, Squeeze, Sweep')]
WORKED[(PT, '1-3', 1)] = [
 ('A shopkeeper sells you an expired packet of milk. What can you do?', [('Keep the receipt and the packet', 'Evidence.'), ('Return to the shop and ask for a refund or replacement', 'Your right.'), ('If refused, report to the consumer protection office or county trade office', 'Seek help.')], 'Return with evidence; if refused, report'),
 ('List four consumer rights.', [('The right to safe goods', 'Safety.'), ('The right to correct information', 'Honest labels.'), ('The right to choose', 'Choice.'), ('The right to be heard and to get redress', 'Complaints.')], 'Safety, information, choice, redress')]

# ---------------- Agriculture Grade 8
WORKED[(AG, '2-3', 1)] = [
 ('Leaves of kale have small holes and green caterpillars are found underneath. Name the problem and the damage.', [('Pest: caterpillars', 'Insect that feeds on the crop.'), ('Damage: they eat the leaves and lower the yield', 'Effect.'), ('Hand-pick them early', 'A first, safe control.')], 'Caterpillars; hand-picking'),
 ('Maize leaves have brown spots with yellow edges that spread. Is this a pest or a disease?', [('No insect is seen', 'Rule out pests.'), ('Spots that spread point to a fungus', 'Leaf blight.'), ('It is a disease: remove infected leaves and rotate crops', 'Control.')], 'A disease'),
 ('Name three ways a farmer can reduce pests without chemicals.', [('Crop rotation', 'Breaks the cycle.'), ('Intercropping with repellent plants such as onions', 'Natural defence.'), ('Clean farming and removing weeds', 'Fewer hiding places.')], 'Rotation, intercropping and clean farming')]
WORKED[(AG, '3-1', 2)] = [
 ('List the steps for cleaning the kitchen after cooking.', [('Clear the leftovers into the waste bin', 'Remove food.'), ('Wash utensils with warm soapy water, then rinse', 'Clean.'), ('Wipe the table and cooker', 'Surfaces.'), ('Sweep and mop the floor; air-dry the dishes', 'Finish.')], 'Clear, wash, wipe, sweep and dry'),
 ('Why should we wash chopping boards used for raw meat separately?', [('Raw meat carries germs', 'Source.'), ('The germs can move to other foods', 'Cross-contamination.'), ('So use separate boards and wash with hot water', 'Prevention.')], 'To prevent cross-contamination')]

# ---------------- Integrated Science Grade 8
WORKED[(IS, '1-3', 1)] = [
 ('A fire starts in a tray of paper in a classroom. Name the fire triangle parts and a way to put it out.', [('Fuel: the paper', 'Burns.'), ('Oxygen: from the air', 'Needed.'), ('Heat: the flame', 'Starts it.'), ('Remove one: smother or use water', 'Breaks the triangle.')], 'Fuel, oxygen and heat; remove one'),
 ('Classify these fires: wood, cooking oil, an electrical heater.', [('Wood: class A (solids)', 'Water can be used.'), ('Cooking oil: class F (fats)', 'Use a lid or fire blanket.'), ('Electrical: electrical fire', 'Switch off power; use CO₂.')], 'A, F, electrical'),
 ('Why is a fire blanket better than water on an oil fire?', [('Oil is lighter than water and floats', 'Water does not mix.'), ('Water can spatter burning oil', 'Spreads the fire.'), ('A blanket cuts off the oxygen', 'Smothers it.')], 'It smothers the flames safely')]
WORKED[(IS, '1-2', 3)] = [
 ('Classify as physical or chemical change: melting ice, burning wood, dissolving sugar, rusting iron.', [('Melting ice: physical (can freeze again)', 'Reversible.'), ('Burning wood: chemical (new substances)', 'Ash and gases.'), ('Dissolving sugar: physical', 'Can be recovered.'), ('Rusting: chemical', 'Iron oxide forms.')], 'Physical, chemical, physical, chemical'),
 ('Give two signs that a chemical change has happened.', [('A new substance forms, such as ash or rust', 'Product.'), ('A gas is made, heat or light is given out, or the colour changes', 'Evidence.')], 'New substance, gas, heat or colour change')]
WORKED[(IS, '2-1', 1)] = [
 ('Name the parts of a plant cell not found in an animal cell and give their jobs.', [('Cell wall: gives shape and support', 'Outside the membrane.'), ('Chloroplasts: make food by photosynthesis', 'Green parts.'), ('Large vacuole: stores water and keeps the cell firm', 'Central sap.')], 'Cell wall, chloroplasts and large vacuole'),
 ('Where would you find more mitochondria: a muscle cell or a skin cell? Why?', [('Mitochondria release energy', 'Respiration.'), ('Muscles need a lot of energy to move', 'Active.'), ('So muscle cells have more', 'Conclusion.')], 'Muscle cells')]

# ---------------- Grade 9 Integrated Science (non-numeric)
WORKED[(S9, '1-3', 3)] = [
 ('A kettle in a hard-water area gets a white crust (scale). Why, and how can the water be softened?', [('Temporary hard water contains calcium hydrogencarbonate', 'Dissolved from rocks.'), ('Boiling makes it form solid calcium carbonate (scale)', 'The crust.'), ('Boiling the water before use softens it', 'Method for temporary hardness.')], 'Boiling removes temporary hardness'),
 ('Soap makes little lather in the water from a borehole. How do you test and soften it?', [('Shake a sample with soap: little lather and scum means hard', 'Test.'), ('Add washing soda, which removes calcium as a solid', 'Softening method.'), ('Test again: good lather means the water is soft', 'Check.')], 'Add washing soda and retest')]
WORKED[(S9, '2-3', 2)] = [
 ('A bee visits a hibiscus flower and then another hibiscus. Describe the pollination.', [('Pollen sticks to the bee at the anthers', 'Pick up.'), ('The bee carries it to another flower\'s stigma', 'Transfer.'), ('This is cross-pollination by an insect', 'Name it.')], 'Cross-pollination by an insect'),
 ('Maize flowers have no bright petals and produce much light pollen. How are they pollinated?', [('Light pollen is carried by the wind', 'Wind.'), ('Feathery stigmas catch the pollen', 'Adaptation.'), ('So maize is wind-pollinated', 'Conclusion.')], 'Wind-pollinated')]
WORKED[(S9, '1-2', 4)] = [
 ('A bicycle chain is left outside in the rain. What happens and how can it be prevented?', [('Iron reacts with oxygen and water to form rust', 'Rusting.'), ('The metal weakens and flakes', 'Effect.'), ('Prevent by oiling, painting or galvanising', 'Keep air and water away.')], 'Rusts; oil, paint or galvanise'),
 ('Name three methods of preventing rust and an example of each.', [('Painting: gates and roofs', 'Barrier.'), ('Greasing: bicycle chains', 'Barrier.'), ('Galvanising: mabati roofing sheets', 'Zinc coating.')], 'Painting, greasing, galvanising')]

# ---------------- Grade 9 Pre-Technical and Agriculture (non-numeric)
WORKED[(P9, '5-1', 2)] = [
 ('Classify these as banks, SACCOs or mobile money: Equity, Stima SACCO, M-Pesa.', [('Equity: a commercial bank', 'Licensed to take deposits.'), ('Stima SACCO: a savings and credit co-operative', 'Members save and borrow.'), ('M-Pesa: mobile money service', 'Money transfer by phone.')], 'Bank, SACCO, mobile money'),
 ('A group of farmers wants a loan for a water pump. Which institution suits them and why?', [('A SACCO lends to members at lower interest', 'Members help each other.'), ('A bank also lends but may need security', 'Compare.'), ('The SACCO is often the best first choice', 'Conclusion.')], 'A SACCO')]
WORKED[(P9, '1-3', 4)] = [
 ('Amina is good at drawing and enjoys helping people. Suggest two careers and explain why.', [('Talents: drawing and caring', 'Match talent to career.'), ('Architect or graphic designer uses drawing', 'Career 1.'), ('Nurse or social worker uses caring', 'Career 2.'), ('Explore both through school clubs and visits', 'Next step.')], 'Architect/designer and nurse/social worker'),
 ('List steps to choose a career.', [('Know your talents, interests and values', 'Self-awareness.'), ('Research careers and the subjects needed', 'Information.'), ('Talk to a counsellor and a professional', 'Advice.'), ('Choose and plan your steps', 'Decision.')], 'Know yourself, research, ask, choose')]
WORKED[(A9, '4-1', 3)] = [
 ('A grafted mango seedling has yellow leaves a week after grafting. What care is needed?', [('Check the union is tight and covered with tape', 'Keep out water.'), ('Water moderately and shade from hot sun', 'Care.'), ('Remove side shoots from the rootstock', 'So energy goes to the scion.')], 'Check the union, water, shade and remove shoots'),
 ('List the signs that a graft has taken.', [('The scion stays green', 'Healthy.'), ('New buds and leaves appear on the scion', 'Growth.'), ('The union swells and heals', 'Success.')], 'Green scion, new shoots and healed union')]
