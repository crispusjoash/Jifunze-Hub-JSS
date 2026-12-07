"""Worked examples for Pre-Technical Studies, Grades 8 and 9 (topics that only had auto-built model answers).
WORKED[(directory, module, topic)] = [(question, [(line, why) ...], answer)]"""
G8 = 'grade8/pre-technical'
G9 = 'grade9/pre-technical'
WORKED = {}

# ================= Grade 8 =================
WORKED[(G8, '1-1', 1)] = [
 ('A workshop has oily rags in a corner near a welding machine. Name the cause of fire and how to prevent it.', [('Fuel: oily rags burn easily', 'The fire triangle needs fuel.'), ('Heat: sparks from welding', 'Heat source.'), ('Oxygen: always in the air', 'Third side.'), ('Prevent: keep rags in a metal bin with a lid, away from sparks', 'Remove fuel or heat.')], 'Keep rags in a covered metal bin away from sparks'),
 ('List four ways of preventing fire in a work area.', [('Keep exits clear', 'Escape.'), ('Do not overload sockets', 'Overheating.'), ('Store fuels in labelled safe containers', 'Fuel control.'), ('Keep extinguishers and train workers', 'Quick action.')], 'Clear exits, safe sockets, safe fuel storage, extinguishers')]
WORKED[(G8, '1-1', 3)] = [
 ('A school computer shows a virus warning after a learner plugs in a flash disk. Give the steps to secure the data.', [('Remove the flash disk and disconnect from the network', 'Stop it spreading.'), ('Run an antivirus scan and delete threats', 'Clean the computer.'), ('Restore files from a backup', 'Recover data.'), ('Scan every disk before use in future', 'Prevention.')], 'Isolate, scan, restore, scan disks'),
 ('List three ways of keeping data safe.', [('Use strong passwords', 'Prevent access.'), ('Back up to another drive or cloud', 'Prevent loss.'), ('Keep antivirus updated', 'Block malware.')], 'Passwords, backups, antivirus')]
WORKED[(G8, '1-2', 2)] = [
 ('Describe how to start and shut down a computer correctly.', [('Switch on the monitor and CPU and wait for the desktop', 'Start.'), ('Close all programs and save work', 'Before shutting down.'), ('Click Start, Shut down, then switch off the monitor', 'Correct order.')], 'Start, save, shut down properly'),
 ('Give two rules for using a keyboard and mouse.', [('Keep hands clean and dry; no food or drinks near them', 'Prevent damage.'), ('Click gently, do not bang keys', 'Lasts longer.')], 'Clean hands and gentle use')]
WORKED[(G8, '1-2', 3)] = [
 ('Match the device to a daily use: monitor, printer, scanner.', [('Monitor shows information', 'Output.'), ('Printer makes paper copies', 'Output.'), ('Scanner copies a document into the computer', 'Input.')], 'Display, print, scan'),
 ('A shop owner keeps stock records on a computer. Name hardware used and why.', [('Keyboard for typing records', 'Input.'), ('Printer for receipts', 'Output.'), ('Hard disk to store files', 'Storage.')], 'Keyboard, printer, storage')]
WORKED[(G8, '1-3', 2)] = [
 ('A shop sells goods with the wrong weights. Which government body helps the customer?', [('Weights and Measures checks scales', 'Fair trade.'), ('The Kenya Bureau of Standards checks quality', 'Standards.'), ('Report to the county trade office', 'Action.')], 'Report to Weights and Measures or KEBS'),
 ('Name three ways the government protects consumers.', [('Laws against selling fake or expired goods', 'Safety.'), ('Standards marks (KEBS)', 'Quality.'), ('Consumer protection offices', 'Complaints.')], 'Laws, standards and complaint offices')]
WORKED[(G8, '2-1', 1)] = [
 ('A shop owner sends a price list to customers. Name three forms of communication.', [('Written: a printed list or letter', 'Form 1.'), ('Oral: a phone call or meeting', 'Form 2.'), ('Electronic: SMS or WhatsApp', 'Form 3.')], 'Written, oral, electronic'),
 ('Which form suits an urgent message to a supplier 100 km away?', [('The message must arrive at once', 'Urgent.'), ('A phone call or SMS is fast', 'Quick.')], 'Phone call or SMS')]
WORKED[(G8, '2-1', 2)] = [
 ('Choose a channel to tell 200 customers about a new product, with a budget of Ksh 500.', [('SMS to 200 customers at Ksh 1 each = Ksh 200', 'Calculate the cost.'), ('Radio advert may cost more than the budget', 'Compare.'), ('Choose SMS', 'Within the budget and reaches everyone.')], 'SMS: Ksh 200'),
 ('List factors for choosing a channel.', [('Cost', 'Within the budget.'), ('Speed', 'How urgent.'), ('Number and place of people', 'Reach.')], 'Cost, speed, reach')]
WORKED[(G8, '2-1', 3)] = [
 ('Is it ethical to tell a customer a product has no defects when you know it does?', [('Honesty is a value in business', 'Principle.'), ('Hiding defects harms the customer', 'Consequence.'), ('It is unethical', 'Decision.')], 'Unethical'),
 ('Give two examples of ethical communication.', [('Giving correct prices and information', 'Honest.'), ('Respectful language to customers', 'Polite.')], 'Honest and polite')]
WORKED[(G8, '2-2', 1)] = [
 ('A plan of a room shows 1 cm for 50 cm. Write the representative fraction.', [('Same units: 1 cm to 50 cm', 'Both in cm.'), ('RF = 1 / 50', 'Plan length over real length.')], '1 : 50'),
 ('A map has RF 1 : 100 000. What real distance is 3 cm?', [('Real = 3 x 100 000 = 300 000 cm', 'Multiply.'), ('= 3 000 m = 3 km', 'Divide by 100, then by 1 000.')], '3 km')]
WORKED[(G8, '2-2', 2)] = [
 ('A plain scale has RF 1 : 50 and must measure up to 4 m. Find its length.', [('4 m = 400 cm', 'Same units.'), ('Length = 400 / 50 = 8 cm', 'Apply the RF.')], '8 cm'),
 ('A plain scale has RF 1 : 20 and must read to 3 m. Find its length.', [('3 m = 300 cm', 'Convert.'), ('300 / 20 = 15 cm', 'Divide.')], '15 cm')]
WORKED[(G8, '2-2', 3)] = [
 ('Draw a plain scale of RF 1 : 50 showing metres up to 4 m.', [('Length = 8 cm', 'From the example.'), ('Draw a line 8 cm long', 'With a ruler.'), ('Divide it into 4 equal parts of 2 cm', 'One metre each.'), ('Label 0, 1, 2, 3, 4 m and the RF', 'Finish.')], 'A line of 8 cm divided into 4 metres'),
 ('Use the scale to find the real length of a line measuring 5 cm.', [('1 cm represents 50 cm', 'RF.'), ('5 x 50 = 250 cm', 'Multiply.'), ('= 2.5 m', 'Convert.')], '2.5 m')]
WORKED[(G8, '2-3', 1)] = [
 ('Name two visual programming tools and what each is used for.', [('Scratch: animations, stories and games', 'Blocks.'), ('App Inventor: phone apps', 'Blocks.')], 'Scratch and App Inventor'),
 ('Why is visual programming good for beginners?', [('Blocks snap together', 'No typing errors.'), ('Results appear at once', 'Quick feedback.')], 'Easy and visual')]
WORKED[(G8, '2-3', 2)] = [
 ('Name the parts of a Scratch screen.', [('Stage where the animation runs', 'Output.'), ('Block palette: motion, looks, sound', 'Commands.'), ('Scripts area where blocks are joined', 'Programs.'), ('Sprite list', 'Characters.')], 'Stage, palette, scripts, sprites'),
 ('Which block moves a sprite 10 steps?', [('Open the Motion category', 'Group.'), ('Drag "move 10 steps" to the scripts area', 'Place.')], 'move (10) steps')]
WORKED[(G8, '2-3', 3)] = [
 ('Write a Scratch script to make a sprite square-shaped path.', [('Repeat 4 times', 'Four sides.'), ('Move 50 steps', 'Side length.'), ('Turn 90 degrees', 'Right angles.')], 'repeat 4 [move 50, turn 90]'),
 ('How many times must the loop repeat to draw a triangle with turns of 120 degrees?', [('Total turn = 360 degrees', 'Full circle.'), ('360 / 120 = 3', 'Divide.')], '3 times')]
WORKED[(G8, '3-1', 2)] = [
 ('Plywood is made of thin layers glued with the grain at right angles. State two properties that result.', [('Strong in both directions', 'Cross grain.'), ('Does not split easily', 'Layers resist.')], 'Strong and does not split'),
 ('A sheet of plywood is 2.4 m by 1.2 m. Find its area.', [('Area = 2.4 x 1.2', 'Length times width.'), ('= 2.88 m2', 'Multiply.')], '2.88 m2')]
WORKED[(G8, '3-1', 3)] = [
 ('Choose a composite for each use: wardrobe, roof (corrugated), car body panel.', [('Wardrobe: plywood or chipboard', 'Cheap boards.'), ('Roof: fibre-cement or fibreglass sheets', 'Light and weatherproof.'), ('Car panel: fibreglass', 'Strong and light.')], 'Plywood, fibre-cement, fibreglass'),
 ('Why are composites used instead of single materials?', [('They combine the best properties', 'Strong and light.'), ('They can be cheaper', 'Use waste material.')], 'Combined properties')]
WORKED[(G8, '3-2', 1)] = [
 ('List ceramic items found at home and school.', [('Cups and plates', 'Clay.'), ('Sinks and toilets', 'Porcelain.'), ('Floor tiles and bricks', 'Fired clay.')], 'Crockery, sanitary ware, tiles and bricks'),
 ('A potter fires 40 pots and 5 break. What percentage survive?', [('Survive = 35', 'Subtract.'), ('35 / 40 x 100', 'Percentage.'), ('= 87.5%', 'Calculate.')], '87.5%')]
WORKED[(G8, '3-2', 2)] = [
 ('State three physical properties of ceramics.', [('Hard and brittle', 'Breaks without bending.'), ('Heat resistant', 'Used in kilns.'), ('Poor conductor of electricity', 'Insulators.')], 'Hard, brittle, heat resistant'),
 ('Why are electric insulators made of ceramic?', [('They do not conduct electricity', 'Safe.'), ('They resist heat and weather', 'Last long.')], 'They are insulators')]
WORKED[(G8, '3-2', 3)] = [
 ('Match the ceramic to its use: porcelain, clay brick, clay pot.', [('Porcelain: sinks, cups, insulators', 'Smooth and strong.'), ('Brick: building walls', 'Strong in compression.'), ('Clay pot: cooling water', 'Porous, evaporation cools.')], 'Sanitary ware, walls, cooling water'),
 ('A pot maker sells a pot for Ksh 300 and each costs Ksh 120. Find the profit on 15 pots.', [('Profit each = 180', 'Difference.'), ('15 x 180', 'Number times profit.'), ('= Ksh 2 700', 'Multiply.')], 'Ksh 2 700')]
WORKED[(G8, '4-1', 1)] = [
 ('Select a cutting tool: (a) wood (b) metal (c) paper.', [('(a) Hand saw or panga', 'Teeth cut wood.'), ('(b) Hacksaw with fine teeth', 'Hard material.'), ('(c) Scissors or a knife', 'Thin material.')], 'Saw, hacksaw, scissors'),
 ('Why does a hacksaw have more teeth than a wood saw?', [('Metal is harder', 'Needs small cuts.'), ('Fine teeth cut cleanly', 'Smooth edge.')], 'To cut hard metal')]
WORKED[(G8, '4-1', 2)] = [
 ('List safety steps when sawing a plank.', [('Clamp the wood firmly', 'No slipping.'), ('Mark the line and start with short strokes', 'Control.'), ('Keep fingers behind the blade', 'Avoid cuts.'), ('Wear goggles', 'Eye safety.')], 'Clamp, mark, cut safely, wear goggles'),
 ('How long is each piece if a 2.4 m board is cut into 6 equal parts, allowing no waste?', [('2.4 m = 240 cm', 'Same units.'), ('240 / 6 = 40', 'Divide.')], '40 cm')]
WORKED[(G8, '4-1', 3)] = [
 ('How do you care for a saw?', [('Clean and dry after use', 'Prevents rust.'), ('Oil lightly and hang it up', 'Protects the teeth.'), ('Get blunt blades sharpened', 'Cuts better.')], 'Clean, oil, store, sharpen'),
 ('Why is a sharp tool safer than a blunt one?', [('Less force needed', 'Less slipping.'), ('Cuts accurately', 'Controlled.')], 'Less force means fewer accidents')]
WORKED[(G8, '4-2', 1)] = [
 ('A carpenter plans to make 10 stools a week. List the factors that decide the size of his workshop.', [('Number of workers', 'Space to move.'), ('Machines and storage', 'Equipment.'), ('Quantity of products', 'Output.')], 'Workers, machines, output'),
 ('Space needed is 6 m2 per worker. For 4 workers, find the floor area.', [('4 x 6', 'Workers times space.'), ('= 24 m2', 'Multiply.')], '24 m2')]
WORKED[(G8, '4-2', 2)] = [
 ('A bakery chooses a location. Give three factors.', [('Nearness to customers', 'Sales.'), ('Availability of water, power and roads', 'Services.'), ('Cost of rent and security', 'Costs.')], 'Customers, services, cost'),
 ('Site A has rent Ksh 8 000 and 200 customers a day; Site B Ksh 3 000 and 80 customers. Customers spend Ksh 50 each. Which gives the better daily profit before other costs (30 days)?', [('A: 200 x 50 = 10 000 a day; monthly 300 000 - 8 000 = 292 000', 'Income minus rent.'), ('B: 80 x 50 = 4 000; monthly 120 000 - 3 000 = 117 000', 'Income minus rent.'), ('A is greater', 'Compare.')], 'Site A')]
WORKED[(G8, '5-1', 1)] = [
 ('Write the bookkeeping equation and use it: assets Ksh 50 000, liabilities Ksh 20 000. Find the capital.', [('Assets = liabilities + capital', 'The equation.'), ('50 000 = 20 000 + capital', 'Substitute.'), ('Capital = 30 000', 'Subtract.')], 'Ksh 30 000'),
 ('Classify: cash, a loan, shop furniture, the owner\'s investment.', [('Cash and furniture: assets', 'Owned.'), ('Loan: liability', 'Owed.'), ('Owner\'s investment: capital', 'Owner\'s part.')], 'Assets, liability, capital')]
WORKED[(G8, '5-1', 2)] = [
 ('A trader buys 10 shirts for Ksh 3 000 and sells each at Ksh 450. Find the cost per shirt, the profit and the percentage profit.', [('Cost each = 3 000 / 10 = 300', 'Divide.'), ('Profit each = 450 - 300 = 150', 'Subtract.'), ('% profit = 150 / 300 x 100', 'On cost.'), ('= 50%', 'Calculate.')], 'Ksh 300; Ksh 150; 50%'),
 ('A shop wants a 20% profit on goods costing Ksh 500. Find the selling price.', [('Profit = 20 / 100 x 500 = 100', 'Percentage.'), ('Price = 500 + 100', 'Add.'), ('= Ksh 600', 'Result.')], 'Ksh 600')]
WORKED[(G8, '5-1', 3)] = [
 ('Prepare a statement of financial position: cash 8 000, stock 12 000, equipment 10 000, loan 6 000. Find the capital.', [('Assets = 8 000 + 12 000 + 10 000 = 30 000', 'Add.'), ('Liabilities = 6 000', 'The loan.'), ('Capital = 30 000 - 6 000 = 24 000', 'Balance.')], 'Capital Ksh 24 000'),
 ('Check that it balances.', [('Liabilities + capital = 6 000 + 24 000', 'Add.'), ('= 30 000 = assets', 'Equal.')], 'It balances')]
WORKED[(G8, '5-1', 4)] = [
 ('Enter in a cash book: 1 May cash sales 2 000; 2 May bought stock 800; 3 May paid rent 500. Find the balance.', [('Cash in = 2 000', 'Debit.'), ('Cash out = 800 + 500 = 1 300', 'Credit.'), ('Balance = 2 000 - 1 300 = 700', 'Subtract.')], 'Ksh 700'),
 ('Opening balance 700 and on 4 May sales are 1 500. Find the closing balance.', [('700 + 1 500', 'Add.'), ('= 2 200', 'Closing balance.')], 'Ksh 2 200')]
WORKED[(G8, '5-2', 1)] = [
 ('A youth earns Ksh 3 000 from mowing lawns and Ksh 1 500 from selling eggs. Find the total income and name the sources.', [('Sources: services and sales of produce', 'Types.'), ('Total = 3 000 + 1 500', 'Add.'), ('= Ksh 4 500', 'Sum.')], 'Ksh 4 500'),
 ('List four sources of income for an individual.', [('Wages or salary', 'Employment.'), ('Business profit', 'Self employment.'), ('Gifts and pocket money', 'Gifts.'), ('Interest on savings', 'Investment.')], 'Wages, business, gifts, interest')]
WORKED[(G8, '5-2', 2)] = [
 ('Give two reasons for budgeting.', [('To plan spending within income', 'No overspending.'), ('To save for goals', 'Future.')], 'Control spending and save'),
 ('Income is Ksh 4 500 and planned spending Ksh 5 200. What should the person do?', [('Spending exceeds income by 5 200 - 4 500 = 700', 'Compare.'), ('Cut Ksh 700 of wants', 'Adjust.')], 'Reduce spending by Ksh 700')]
WORKED[(G8, '5-2', 3)] = [
 ('Make a monthly budget: income 4 500; food 2 000; transport 600; savings 500; airtime 300. Find what is left.', [('Total spending = 2 000 + 600 + 500 + 300', 'Add.'), ('= 3 400', 'Total.'), ('Left = 4 500 - 3 400 = 1 100', 'Subtract.')], 'Ksh 1 100 left'),
 ('Put Ksh 400 of the balance in an emergency fund. How much remains?', [('1 100 - 400', 'Subtract.'), ('= 700', 'Remaining.')], 'Ksh 700')]
WORKED[(G8, '5-2', 4)] = [
 ('Is it ethical to spend money entrusted to you for a school fund on yourself?', [('The money belongs to others', 'Trust.'), ('Using it is theft', 'Unethical.')], 'Unethical'),
 ('Give two ethical practices with income.', [('Declare and pay taxes', 'Honesty.'), ('Pay debts on time', 'Responsible.')], 'Pay taxes and debts')]
WORKED[(G8, '5-3', 1)] = [
 ('A learner sells mandazi near the school gate. Define the market and choose the best market.', [('Market: people who want and can buy the product', 'Definition.'), ('Learners and teachers at break time', 'Target customers.')], 'The school community'),
 ('Name the 4 Ps of marketing.', [('Product', 'What you sell.'), ('Price', 'How much.'), ('Place', 'Where.'), ('Promotion', 'How you tell customers.')], 'Product, price, place, promotion')]
WORKED[(G8, '5-3', 2)] = [
 ('List sources of market information.', [('Customers (asking and surveys)', 'Primary.'), ('Competitors', 'Observe.'), ('Radio, newspapers and the internet', 'Secondary.')], 'Customers, competitors, media'),
 ('In a survey of 50 learners, 35 would buy mandazi. Find the percentage.', [('35 / 50 x 100', 'Percentage.'), ('= 70%', 'Result.')], '70%')]
WORKED[(G8, '5-3', 3)] = [
 ('Choose a market for tomatoes: village market (Ksh 40/kg) or town (Ksh 60/kg, transport Ksh 400 for 100 kg).', [('Town: 100 x 60 = 6 000 - 400 = 5 600', 'Net.'), ('Village: 100 x 40 = 4 000', 'Net.'), ('5 600 is greater', 'Compare.')], 'Town market'),
 ('Name two tools to promote a business.', [('Posters and flyers', 'Visible.'), ('Social media or SMS', 'Fast and cheap.')], 'Posters and social media')]
WORKED[(G8, '5-4', 1)] = [
 ('Give two reasons for saving.', [('Emergencies', 'Unexpected costs.'), ('Future goals such as school fees', 'Plans.')], 'Emergencies and goals'),
 ('Difference between saving and investing.', [('Saving keeps money safe for later', 'Low risk.'), ('Investing uses money to earn more', 'More risk, more gain.')], 'Safety versus growth')]
WORKED[(G8, '5-4', 3)] = [
 ('Plan to save Ksh 6 000 in 10 months. How much monthly?', [('6 000 / 10', 'Divide.'), ('= Ksh 600', 'Monthly saving.')], 'Ksh 600'),
 ('A learner saves Ksh 200 a month. In how many months will she save Ksh 3 000?', [('3 000 / 200', 'Divide.'), ('= 15 months', 'Result.')], '15 months')]
WORKED[(G8, '5-4', 4)] = [
 ('Is it ethical to invest in a scheme that promises to double your money in a week?', [('Such promises are usually pyramid scams', 'Warning sign.'), ('Check registration with the authority', 'Verify.')], 'Unethical or risky: avoid it'),
 ('Name two ethical savings practices.', [('Save in registered institutions', 'Safe.'), ('Do not mislead others to invest', 'Honest.')], 'Registered institutions and honesty')]

# ================= Grade 9 =================
WORKED[(G9, '1-1', 1)] = [
 ('Name three types of raised platforms and one use of each.', [('Ladder: reach small heights', 'Portable.'), ('Scaffold: building work', 'Stable platform.'), ('Stool or step: shelves at home', 'Short.')], 'Ladder, scaffold, step'),
 ('Which platform is best for painting a two-storey wall?', [('A big area at height', 'Needs a wide platform.'), ('Scaffold', 'Safe for movement.')], 'Scaffold')]
WORKED[(G9, '1-1', 2)] = [
 ('List risks of working on a raised platform.', [('Falling', 'Injuries.'), ('Falling tools', 'Hit people below.'), ('Platform collapse', 'Overloading.')], 'Falls, falling objects, collapse'),
 ('A platform carries 200 kg. A worker is 70 kg and tools 30 kg. How much more can it carry?', [('Load = 70 + 30 = 100 kg', 'Add.'), ('Spare = 200 - 100', 'Subtract.'), ('= 100 kg', 'Result.')], '100 kg')]
WORKED[(G9, '1-1', 4)] = [
 ('Give three safety rules for using a ladder.', [('Place on firm level ground at the 4 : 1 rule', 'Stable.'), ('Face the ladder and keep 3 points of contact', 'Balance.'), ('Do not stand on the top step', 'Avoid tipping.')], 'Firm base, 3 points of contact, not the top step'),
 ('A ladder reaches a wall 4 m high. By the 4 : 1 rule how far from the wall is its foot?', [('Distance = height / 4', 'Rule.'), ('= 4 / 4 = 1 m', 'Divide.')], '1 m')]
WORKED[(G9, '1-2', 1)] = [
 ('Identify hazardous substances at home.', [('Bleach and paraffin', 'Chemicals.'), ('Pesticides and batteries', 'Poison.')], 'Cleaners, fuels, pesticides'),
 ('How do you recognise a hazardous product?', [('Hazard symbols on the label', 'Hazard symbols show the type of danger.'), ('Warnings like "keep away from children"', 'Written warnings explain the precautions to take.')], 'Check the hazard symbols and read the written warnings on the product label.')]
WORKED[(G9, '1-2', 2)] = [
 ('Classify: petrol, bleach, battery acid, rat poison.', [('Petrol: flammable', 'Burns.'), ('Bleach: corrosive/irritant', 'Skin.'), ('Battery acid: corrosive', 'Burns skin.'), ('Rat poison: toxic', 'Harms if swallowed.')], 'Flammable, irritant, corrosive, toxic'),
 ('Where are these found in the locality?', [('Garages', 'Petrol, acid.'), ('Farms', 'Pesticides.')], 'Garages and farms')]
WORKED[(G9, '1-2', 3)] = [
 ('Describe safe handling of a pesticide.', [('Read the label first', 'Instructions.'), ('Wear gloves, mask and boots', 'Protection.'), ('Never put it in a drink bottle', 'Avoid mistakes.'), ('Wash after use and store locked', 'Safety.')], 'Read, protect, label, wash, lock away'),
 ('Dilution: 50 mL in 10 L. How much for 40 L?', [('40 / 10 = 4 times', 'Scale.'), ('4 x 50 = 200 mL', 'Multiply.')], '200 mL')]
WORKED[(G9, '1-2', 5)] = [
 ('Why should hazardous substances be labelled?', [('So people know the danger', 'Warning.'), ('So the right first aid is used', 'Response.')], 'Warning and first aid'),
 ('A child drank paraffin. List first steps.', [('Do not induce vomiting', 'Danger.'), ('Rush to hospital with the container', 'Show the substance.')], 'Go to hospital at once')]
WORKED[(G9, '1-3', 1)] = [
 ('Name three ways of nurturing a talent in football.', [('Practise regularly', 'Skill.'), ('Join a club', 'Training.'), ('Get a coach', 'Guidance.')], 'Practice, club, coach'),
 ('A learner practises 45 minutes a day, 5 days a week. How many hours in 4 weeks?', [('45 x 5 = 225 min a week', 'Weekly.'), ('x 4 = 900 min', 'Four weeks.'), ('= 15 hours', 'Divide by 60.')], '15 hours')]
WORKED[(G9, '1-3', 2)] = [
 ('Match talents to careers: drawing, cooking, speaking.', [('Drawing: architect, designer', 'Visual.'), ('Cooking: chef', 'Food.'), ('Speaking: journalist, lawyer', 'Communication.')], 'Designer, chef, journalist'),
 ('What subjects help a future engineer?', [('Mathematics', 'Calculations.'), ('Science and pre-technical', 'Principles.')], 'Mathematics and science')]
WORKED[(G9, '1-3', 3)] = [
 ('Is it ethical to use your talent in drawing to forge a certificate?', [('Forgery is dishonest', 'Illegal.'), ('It harms others', 'Consequence.')], 'Unethical'),
 ('Give two ethical uses of talent.', [('Earning an honest living', 'Work.'), ('Helping the community', 'Service.')], 'Honest work and service')]
WORKED[(G9, '2-1', 1)] = [
 ('State the features of an oblique drawing.', [('The front face is drawn true shape', 'Facing us.'), ('Depth lines at 45 degrees', 'Slanting.'), ('Depth is drawn half its length', 'Cavalier or cabinet.')], 'True front, 45 degree depth, half length'),
 ('A block is 8 cm long, 6 cm high and 4 cm deep. Give the drawn depth in cabinet projection.', [('Half of 4 cm', 'Cabinet rule.'), ('= 2 cm at 45 degrees', 'Result.')], '2 cm at 45 degrees')]
WORKED[(G9, '2-1', 3)] = [
 ('Draw an L-shaped block in oblique projection: steps.', [('Draw the front view (L shape) true size', 'Face first.'), ('From each corner draw 45 degree lines of half depth', 'Receding lines.'), ('Join the ends and show hidden edges dotted', 'Complete.')], 'Front view, 45 degree lines, join'),
 ('A cube has side 6 cm. Find the depth line in cabinet projection and the drawn size of the front face.', [('Front face: 6 cm by 6 cm', 'True.'), ('Depth = 3 cm at 45 degrees', 'Half.')], 'Face 6 by 6; depth 3 cm')]
WORKED[(G9, '2-1', 4)] = [
 ('Name two occupations that use oblique drawing.', [('Furniture makers', 'Show a table.'), ('Engineers and builders', 'Show parts.')], 'Furniture makers and engineers'),
 ('Why is oblique easier than other 3D drawings?', [('Front face is true shape', 'No distortion.'), ('Uses simple angles', 'Easy to draw.')], 'Simple and accurate front')]
WORKED[(G9, '2-2', 1)] = [
 ('Name areas where visual programming solves problems.', [('School: quizzes and animations', 'Learning.'), ('Business: simple order apps', 'Tools.'), ('Farming: reminders for spraying', 'Planning.')], 'Education, business, farming'),
 ('Why use blocks instead of text code?', [('Fewer syntax errors', 'Beginners.'), ('Fast results', 'Immediate.')], 'Easier and faster')]
WORKED[(G9, '2-2', 3)] = [
 ('Describe a program that reminds a farmer to water seedlings every 2 hours.', [('Forever loop', 'Keeps running.'), ('Wait 7 200 seconds (2 x 60 x 60)', 'Time.'), ('Say "Water the seedlings"', 'Reminder.')], 'forever: wait 7200 s, say reminder'),
 ('Give two ways visual programming helps daily life.', [('Automates repeated tasks', 'Saves time.'), ('Makes learning games', 'Fun.')], 'Automation and learning')]
WORKED[(G9, '3-1', 2)] = [
 ('List steps preparing a log for use as timber.', [('Fell the tree and cut into logs', 'Harvest.'), ('Saw into planks', 'Conversion.'), ('Season by drying for several weeks', 'Reduce moisture.'), ('Treat against pests', 'Preservation.')], 'Fell, saw, season, treat'),
 ('Wood must reach 12% moisture. A board is 20% moist. How many percentage points must be lost?', [('20 - 12', 'Subtract.'), ('= 8', 'Percentage points.')], '8 points')]
WORKED[(G9, '3-1', 3)] = [
 ('Match wood to use: mahogany, cypress, bamboo.', [('Mahogany: furniture (hardwood)', 'Hard and good looking.'), ('Cypress: roofing timber (softwood)', 'Cheap and light.'), ('Bamboo: scaffolding and crafts', 'Fast growing.')], 'Furniture, roofing, scaffolds'),
 ('A hardwood table costs Ksh 15 000 and a softwood one Ksh 9 000. Find the difference as a percentage of the softwood price.', [('Difference = 6 000', 'Subtract.'), ('6 000 / 9 000 x 100', 'Percentage.'), ('= 66.7%', 'Result.')], '66.7% more')]
WORKED[(G9, '3-1', 4)] = [
 ('Give two reasons why wood is valuable in the community.', [('Used in building and furniture', 'Products.'), ('Fuel and income', 'Energy.')], 'Building and fuel'),
 ('A carpenter makes 8 stools from one log, each sold at Ksh 1 200 and costing Ksh 500. Find the profit.', [('Profit each = 700', 'Subtract.'), ('8 x 700 = 5 600', 'Total.')], 'Ksh 5 600')]
WORKED[(G9, '3-2', 1)] = [
 ('Sort waste: peelings, plastic bottles, scrap metal, glass.', [('Peelings: organic', 'Compost.'), ('Plastic, metal and glass: recyclable', 'Collect.')], 'Organic and recyclable'),
 ('A school collects 120 plastic bottles a week. How many in 12 weeks?', [('120 x 12', 'Multiply.'), ('= 1 440', 'Total.')], '1 440 bottles')]
WORKED[(G9, '3-2', 2)] = [
 ('List safe ways to handle waste.', [('Wear gloves and closed shoes', 'Protection.'), ('Separate sharp objects', 'Avoid cuts.'), ('Wash hands afterwards', 'Hygiene.')], 'Gloves, separate sharps, wash'),
 ('Where should broken glass go?', [('Wrap it in thick paper', 'Protect collectors.'), ('Put in a labelled bin', 'Dispose.')], 'Wrapped in a labelled bin')]
WORKED[(G9, '3-2', 4)] = [
 ('Give two reasons for handling waste properly.', [('Prevents disease', 'Health.'), ('Protects the environment', 'Clean surroundings.')], 'Health and environment'),
 ('A group turns 30 bottles into planters and sells each at Ksh 80, costing Ksh 20. Find the profit.', [('Profit each = 60', 'Subtract.'), ('30 x 60 = 1 800', 'Total.')], 'Ksh 1 800')]
WORKED[(G9, '4-1', 1)] = [
 ('Name holding tools and their use: vice, clamp, pliers.', [('Vice: holds work on a bench', 'Fixed.'), ('Clamp: holds pieces together', 'Portable.'), ('Pliers: grip small items', 'Hand.')], 'Vice, clamp, pliers'),
 ('Which tool holds glued wood overnight?', [('Pressure is needed while glue dries', 'Need.'), ('A G-clamp', 'Result.')], 'A clamp')]
WORKED[(G9, '4-1', 2)] = [
 ('Select a holding tool: (a) round pipe for sawing (b) wire for bending (c) two planks glued.', [('(a) Pipe vice or chain vice', 'Grips round objects.'), ('(b) Pliers', 'Grip and bend.'), ('(c) G-clamp', 'Press.')], 'Pipe vice, pliers, G-clamp'),
 ('Why use a vice instead of holding the work?', [('Both hands are free', 'Safety.'), ('Work does not move', 'Accuracy.')], 'Safe and accurate')]
WORKED[(G9, '4-1', 3)] = [
 ('Steps for holding a plank in a vice for sawing.', [('Place the plank with the line above the jaws', 'Position.'), ('Tighten firmly but not hard', 'Prevent damage.'), ('Saw close to the jaws', 'Reduce vibration.')], 'Position, tighten, saw'),
 ('Use pliers to cut 3 pieces of 15 cm wire from a 1 m coil. How much is left?', [('3 x 15 = 45 cm', 'Used.'), ('100 - 45 = 55 cm', 'Left.')], '55 cm')]
WORKED[(G9, '4-1', 4)] = [
 ('List how to care for holding tools.', [('Clean after use', 'Remove dirt.'), ('Oil the screw thread', 'Smooth.'), ('Store in a dry place', 'Prevent rust.')], 'Clean, oil, store dry'),
 ('Why is a rusty vice a problem?', [('Jaws stick', 'Hard to adjust.'), ('Poor grip', 'Unsafe.')], 'Sticks and slips')]
WORKED[(G9, '4-1', 5)] = [
 ('Why are holding tools important?', [('They hold the work steady', 'Safety.'), ('They make work accurate', 'Quality.')], 'Safe and accurate work'),
 ('A mechanic uses a clamp to fix a part and finishes 6 jobs a day instead of 4. Find the percentage increase.', [('Increase = 2', 'Difference.'), ('2 / 4 x 100', 'On old.'), ('= 50%', 'Result.')], '50% more')]
WORKED[(G9, '4-2', 1)] = [
 ('Name driving tools: screwdriver, hammer, spanner.', [('Screwdriver: drives screws', 'Turning.'), ('Hammer: drives nails', 'Striking.'), ('Spanner: turns nuts and bolts', 'Torque.')], 'Screwdriver, hammer, spanner'),
 ('Which tool for a 13 mm nut?', [('Match the size', 'Fit.'), ('A 13 mm spanner', 'Right size.')], 'A 13 mm spanner')]
WORKED[(G9, '4-2', 2)] = [
 ('Select a tool: (a) cross-head screw (b) 10 cm nail (c) loose bolt.', [('(a) Phillips screwdriver', 'Fits the head.'), ('(b) Claw hammer', 'Strike nails.'), ('(c) Spanner', 'Nut and bolt.')], 'Phillips screwdriver, hammer, spanner'),
 ('Why match the screwdriver to the screw?', [('Prevents damaged heads', 'Care.'), ('Gives good grip', 'Efficiency.')], 'Prevents damage')]
WORKED[(G9, '4-2', 3)] = [
 ('Steps for driving a nail into wood.', [('Hold the nail near the head and tap gently', 'Start.'), ('Remove fingers and hit firmly', 'Safe.'), ('Stop when the head touches the wood', 'Do not dent.')], 'Tap, strike, stop'),
 ('Nails are Ksh 150 per kg and 1 kg has about 200 nails. Find the cost of 50 nails.', [('50 / 200 = 0.25 kg', 'Fraction of a kilogram.'), ('0.25 x 150 = 37.5', 'Cost.')], 'Ksh 37.50')]
WORKED[(G9, '4-2', 4)] = [
 ('How do you care for a hammer?', [('Keep the handle tight and sound', 'Avoid flying heads.'), ('Wipe and store dry', 'Prevent rust.')], 'Check handle and store dry'),
 ('Why oil a spanner lightly?', [('Prevents rust', 'Protection.'), ('Keeps it clean', 'Longer life.')], 'To prevent rust')]
WORKED[(G9, '4-2', 5)] = [
 ('Why are driving tools important?', [('They fix parts together', 'Assembly.'), ('They make repairs possible', 'Maintenance.')], 'Assembly and repair'),
 ('A repairer is paid Ksh 400 per bicycle fixed. Find the income for 12 bicycles.', [('12 x 400', 'Multiply.'), ('= Ksh 4 800', 'Total.')], 'Ksh 4 800')]
WORKED[(G9, '4-3', 1)] = [
 ('Identify a problem at home that Pre-Technical can solve: shoes on the floor.', [('Problem: shoes scattered', 'Observe.'), ('Idea: a shoe rack', 'Solution.')], 'A shoe rack'),
 ('List other problems that can be solved with technical skills.', [('Leaking taps', 'Plumbing.'), ('Broken chairs', 'Carpentry.')], 'Repairs')]
WORKED[(G9, '4-3', 2)] = [
 ('Choose between a shoe rack and a stool using cost and need.', [('Rack: Ksh 500, solves the problem', 'Direct.'), ('Stool: Ksh 300, not related', 'Not needed.')], 'Shoe rack'),
 ('A rack uses 4 planks of 1 m at Ksh 120 each and nails Ksh 30. Find the cost.', [('4 x 120 = 480', 'Planks.'), ('480 + 30 = 510', 'Add nails.')], 'Ksh 510')]
WORKED[(G9, '4-3', 4)] = [
 ('List skills used in making the rack.', [('Measuring and marking', 'Accuracy.'), ('Sawing and joining', 'Making.'), ('Finishing', 'Quality.')], 'Measure, cut, join, finish'),
 ('Sell 5 racks at Ksh 800. Profit after Ksh 510 cost each.', [('Profit each = 290', 'Subtract.'), ('5 x 290 = 1 450', 'Total.')], 'Ksh 1 450')]
WORKED[(G9, '5-1', 1)] = [
 ('Name financial institutions in Kenya.', [('Banks', 'Savings and loans.'), ('SACCOs', 'Members.'), ('Mobile money providers', 'Transfers.')], 'Banks, SACCOs, mobile money'),
 ('Which is best for a group of farmers who want cheap loans?', [('They share a link', 'Group.'), ('A SACCO', 'Member loans.')], 'A SACCO')]
WORKED[(G9, '5-1', 3)] = [
 ('A SACCO member saves Ksh 2 000 a month. Loans are three times savings. Find the loan limit after 6 months.', [('Savings = 12 000', '6 x 2 000.'), ('Loan limit = 3 x 12 000', 'Rule.'), ('= 36 000', 'Result.')], 'Ksh 36 000'),
 ('List services of a bank.', [('Savings accounts', 'Keep money.'), ('Loans', 'Borrow.'), ('Money transfer', 'Send.')], 'Savings, loans, transfer')]
WORKED[(G9, '5-2', 1)] = [
 ('Give reasons for government involvement in business.', [('Protect consumers', 'Safety.'), ('Collect tax', 'Revenue.'), ('Provide roads and services', 'Support.')], 'Protect, tax, provide'),
 ('A business earns Ksh 100 000 and pays 30% tax. Find the tax.', [('30/100 x 100 000', 'Percentage.'), ('= 30 000', 'Calculate.')], 'Ksh 30 000')]
WORKED[(G9, '5-2', 2)] = [
 ('List ways the government is involved.', [('Licences and permits', 'Control.'), ('Taxes', 'Revenue.'), ('Support like loans for youth', 'Help.')], 'Licences, taxes, support'),
 ('A business licence costs Ksh 5 000 a year. Find the monthly equivalent.', [('5 000 / 12', 'Divide.'), ('= 416.67', 'Per month.')], 'About Ksh 417')]
WORKED[(G9, '5-2', 4)] = [
 ('Name e-Government services.', [('eCitizen for licences', 'Online.'), ('KRA iTax for tax', 'Online.'), ('Business registration', 'Online.')], 'eCitizen, iTax, registration'),
 ('Why is online service better?', [('Saves time', 'No queues.'), ('Reduces bribery', 'Transparent.')], 'Saves time and is transparent')]
WORKED[(G9, '5-2', 5)] = [
 ('Why comply with government regulations?', [('Avoid fines', 'Cost.'), ('Customers trust licensed businesses', 'Reputation.')], 'Avoid penalties'),
 ('A trader is fined Ksh 20 000 for having no licence costing Ksh 5 000. How much more is the fine?', [('20 000 - 5 000', 'Subtract.'), ('= 15 000', 'Difference.')], 'Ksh 15 000')]
WORKED[(G9, '5-3', 1)] = [
 ('Give two reasons why a business plan is important.', [('Guides the owner', 'Direction.'), ('Helps get loans', 'Convincing lenders.')], 'Direction and loans'),
 ('A business needs Ksh 50 000, the owner has 20 000. How much loan?', [('50 000 - 20 000', 'Subtract.'), ('= 30 000', 'Needed.')], 'Ksh 30 000')]
WORKED[(G9, '5-3', 2)] = [
 ('List components of a business plan.', [('Business idea', 'What you do.'), ('Market plan', 'Customers.'), ('Financial plan', 'Money.'), ('Operations plan', 'How.')], 'Idea, market, finance, operations'),
 ('Start-up costs: equipment 15 000, stock 10 000, licence 5 000. Find the total.', [('15 000 + 10 000 + 5 000', 'Add.'), ('= 30 000', 'Total.')], 'Ksh 30 000')]
WORKED[(G9, '5-3', 4)] = [
 ('Why use a business plan during operation?', [('Compare results with plan', 'Monitor.'), ('Adjust when things change', 'Flexible.')], 'To monitor and adjust'),
 ('Planned sales Ksh 40 000, actual Ksh 34 000. Find the percentage shortfall.', [('Shortfall = 6 000', 'Subtract.'), ('6 000 / 40 000 x 100', 'Percentage.'), ('= 15%', 'Result.')], '15% below plan')]
