"""Grade 9 Agriculture and Nutrition 2.3 Cooking: Using Flour Mixtures (KICD design: 14 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '2-3', 'Cooking: Using Flour Mixtures'
KIQ = ['How can we make products from flour mixtures?']
OUT = [('a', 'Identify types of flour mixtures used in food production'), ('b', 'Prepare flour mixtures for food production'), ('c', 'Make products from various flour mixtures'), ('d', 'Appreciate products made from various flour mixtures')]
GLOSS = [('Flour mixture', 'A mixture of flour with liquid and other ingredients, used to make foods such as pancakes, mandazi and chapati.'), ('Batter', 'A thin flour mixture that can be poured, used for pancakes.'), ('Dough', 'A thick flour mixture that can be shaped by hand, used for chapati and mandazi.'), ('Kneading', 'Pressing and stretching dough with the hands to make it smooth.'), ('Raising agent', 'An ingredient such as baking powder that makes a mixture rise.'),
         ('Ingredient', 'A food that is one of the things used to make a dish.'), ('Shallow frying', 'Cooking food in a little hot oil in a pan.'), ('Deep frying', 'Cooking food in plenty of hot oil.')]

def pour(x=300, y=200):
    return [PG([(x - 80, y), (x + 80, y), (x + 60, y + 110), (x - 60, y + 110)], WH, fill='#f1e3b5'), W('batter', x, y + 160, s=40, c=Y, k='center'), PG([(x + 330, y + 40), (x + 470, y + 40), (x + 460, y + 110), (x + 340, y + 110)], WH, fill='#e8c98a'), OV(x + 400, y + 40, 70, 18, OR), W('dough', x + 400, y + 160, s=40, c=Y, k='center')]

def notes():
    a = board('Types of flour mixtures', [
        B('Many foods are made from flour mixtures. A flour mixture is flour mixed with liquid and other ingredients. There are two main types: batters and doughs. They differ in how much liquid they contain.', head('Batters and doughs'), *pour(), clear=True),
        B('A batter is thin and can be poured. It has a lot of liquid, such as milk or water, with flour, eggs and a little fat, and makes pancakes. A dough is thick, with less liquid, and is shaped by hand: chapati and mandazi.', head('Compare them'), TBL([['', 'batter', 'dough'], ['thickness', 'thin, pourable', 'thick, shaped by hand'], ['liquid', 'a lot', 'less'], ['products', 'pancakes', 'chapati, mandazi']], 130, 180, 290, 62, s=30, cws=[250, 440, 440]), clear=True),
        B('Flour can be wheat, maize, millet, sorghum or cassava flour. Wheat flour makes the stretchy dough used for chapati and mandazi. Other ingredients are salt, sugar, fat or oil, eggs, milk or water, and a raising agent such as baking powder.', head('Ingredients'), steps(['flour: wheat, maize, millet...', 'liquid: water or milk', 'salt, sugar, fat or oil', 'eggs, baking powder (raising agent)'], 160, 225, dy=80, s=46, colors=[Y, BL, OR, GR]), clear=True),
    ])
    b = board('Preparing flour mixtures', [
        B('Prepare before you start. Wash your hands, tie your hair, and wear an apron. Gather all the ingredients and equipment. Measure the ingredients exactly, using cups, spoons or a scale. Use the correct quantities for the number of people.', head('Get ready'), steps(['wash hands, apron on', 'gather ingredients and tools', 'measure exactly', 'right amounts for the number of people'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('To make a batter, put the flour in a bowl, make a well in the middle, add the egg and a little liquid, and mix to a smooth mixture without lumps. Add the rest of the liquid slowly. Let the batter rest for a few minutes before cooking.', head('Making a batter'), steps(['flour in a bowl, make a well', 'add egg and a little liquid', 'mix smooth, no lumps', 'add more liquid slowly; rest it'], 160, 225, dy=80, s=44, colors=[Y, BL, GR, OR]), clear=True),
        B('To make a dough, mix the dry ingredients, rub in the fat, and add the liquid a little at a time. Knead by pressing, folding and turning for several minutes until smooth and elastic. Cover it and let it rest before shaping.', head('Making a dough'), steps(['mix the dry ingredients', 'rub in fat, add liquid slowly', 'knead until smooth and elastic', 'cover and rest'], 160, 225, dy=80, s=44, colors=[Y, BL, GR, OR]), clear=True),
    ])
    c = board('Making the products', [
        B('Pancakes. Mix one cup of flour, one egg, one cup of milk, a pinch of salt and a little oil into a smooth batter. Pour a thin layer into a hot, lightly oiled pan, and cook until golden on both sides. Turn it carefully.', head('Pancakes'), steps(['1 cup flour, 1 egg, 1 cup milk', 'pinch of salt, a little oil', 'pour a thin layer into a hot pan', 'cook until golden, turn once'], 160, 225, dy=80, s=44, colors=[Y, BL, OR, GR]), clear=True),
        B('Chapati. Mix two cups of flour with a pinch of salt and a little oil, and add warm water for a soft dough. Knead and rest it. Divide into balls, roll each round, brush with oil, and cook in a hot pan, turning until brown spots appear.', head('Chapati'), steps(['2 cups flour, salt, oil', 'warm water: soft dough, knead, rest', 'divide into balls, roll round', 'cook, turn: brown spots'], 160, 225, dy=80, s=44, colors=[Y, BL, OR, GR]), clear=True),
        B('Mandazi. Mix three cups of flour, half a cup of sugar, a teaspoon of baking powder and a little cardamom. Add milk or water to make a dough. Knead, rest, roll, cut into triangles, deep fry until golden, and drain.', head('Mandazi'), steps(['3 cups flour, ½ cup sugar', '1 tsp baking powder, cardamom', 'milk or water: dough, knead, rest', 'roll, cut, deep fry, drain'], 160, 225, dy=80, s=44, colors=[Y, BL, OR, GR]), clear=True),
        B('Be safe. Handle hot oil and fuel with great care: keep handles turned inwards, never leave frying unattended, keep water away from hot oil, and keep children back. Keep the kitchen clean, and wash all utensils afterwards.', head('Safety and hygiene'), steps(['hot oil: handles turned in', 'never leave frying alone', 'keep water away from hot oil', 'keep children away; clean up'], 160, 225, dy=80, s=44, colors=[RD, OR, BL, GR]), clear=True),
    ])
    d = board('Appreciating the products', [
        B('Products from flour mixtures are enjoyed by many people at home and in markets. Making and selling mandazi, chapati and pancakes can earn an income. Appreciate the skill, the culture and the effort behind each product.', head('Why they matter'), steps(['enjoyed by many people', 'can earn an income', 'part of our culture', 'respect the cooks'], 160, 225, dy=80, s=48, colors=[Y, GR, BL, OR]), clear=True),
        B('Measure carefully, because accurate quantities give good results, a skill you also use in mathematics. Follow procedures honestly and safely, share your recipes, and taste and evaluate your products kindly with your classmates.', head('Evaluate and share'), steps(['accurate measuring: mathematics', 'follow procedures honestly and safely', 'share recipes', 'evaluate kindly'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Is it a batter or a dough?', [('b', 'Batter'), ('d', 'Dough')], [('Thin and pourable', 'b'), ('Thick, shaped by hand', 'd'), ('Pancakes', 'b'), ('Chapati', 'd'), ('Mandazi', 'd'), ('Contains a lot of liquid', 'b')]),
                   MATCH('Match each ingredient to its job', [('Flour', 'Forms the body of the mixture'), ('Baking powder', 'Makes the mixture rise'), ('Oil or fat', 'Makes it soft and helps cooking'), ('Salt', 'Adds flavour')])],
            't2': [ORDER('Put the steps of making a dough in order', ['Wash hands and gather the ingredients', 'Measure the ingredients exactly', 'Mix dry ingredients and rub in the fat', 'Add liquid a little at a time', 'Knead until smooth, then rest']),
                   ACT('Prepare a batter and a dough', 'Make a batter and a dough.', ['Wash hands and measure the ingredients.', 'Make a smooth batter and let it rest.', 'Make a dough and knead it until smooth.', 'Compare how they look and feel.'], 'Tie back hair, wear an apron and use utensils safely.')],
            't3': [ORDER('Put the steps of making chapati in order', ['Mix flour, salt and oil', 'Add warm water and make a soft dough', 'Knead and rest', 'Divide into balls and roll round', 'Cook in a hot pan, turning once']),
                   SCEN('Hot oil', 'While frying mandazi, a little water splashes into the hot oil and it spits. What should you do?', ('Keep your distance, keep water away, and stay careful with the hot oil', 'Correct! Water in hot oil spits dangerously.'), [('Pour more water in', 'That is dangerous.'), ('Leave the pan and walk away', 'Never leave hot oil unattended.')]),
                   ACT('Make a product', 'Make pancakes, chapati or mandazi.', ['Choose a recipe and gather the ingredients.', 'Prepare the batter or dough and measure carefully.', 'Cook the product safely.', 'Serve, taste and evaluate it with your group.'], 'Keep children and water away from hot oil and fuel.')],
            't4': [SCEN('A small business', 'A neighbour sells chapati by the roadside. What can we learn?', ('Products from flour mixtures can earn an income if made well and hygienically', 'Correct! Skill and hygiene bring customers.'), [('Nobody buys chapati', 'Many people buy chapati.'), ('Hygiene does not matter', 'Hygiene is very important.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What types of flour mixtures are used in food production?', TB(['', 'Batter', 'Dough'], ['Thickness', 'Thin, pourable', 'Thick, shaped by hand'], ['Liquid', 'A lot', 'Less'], ['Examples', 'Pancakes', 'Chapati, mandazi']), P('Other ingredients: salt, sugar, fat or oil, eggs, milk or water and a <b>raising agent</b> such as baking powder.'))]
    EX['t1'] = [('Differentiate a batter from a dough. (2 marks)', 'A batter is thin and pourable; a dough is thick and shaped by hand.')]
    RV['t2'] = [Q('How do we prepare flour mixtures?', UL('Wash your hands, <b>measure exactly</b> and gather everything first.', '<b>Batter:</b> make a well, add egg and liquid, mix without lumps, rest.', '<b>Dough:</b> rub in fat, add liquid slowly, <b>knead</b> until smooth, rest.'))]
    EX['t2'] = [('Describe how to make a dough. (3 marks)', 'Mix dry ingredients, add liquid slowly, knead until smooth and rest.')]
    RV['t3'] = [Q('How do we make products from flour mixtures?', TB(['Product', 'Method'], ['Pancake', 'Pour thin batter into a hot oiled pan; cook both sides'], ['Chapati', 'Soft dough, rest, roll round, cook in a pan, turn'], ['Mandazi', 'Dough with sugar and baking powder, cut, deep fry']), P('<b>Safety:</b> hot oil handles inwards, never leave frying, keep water and children away.'), kiq=True)]
    EX['t3'] = [('List the steps of making mandazi. (4 marks)', 'Mix dry ingredients, add liquid to make a dough, knead and rest, roll, cut and deep fry.')]
    RV['t4'] = [Q('Why do we appreciate products made from flour mixtures?', UL('They are <b>enjoyed</b> and are part of our culture.', 'They can earn an <b>income</b>.', 'Accurate <b>measurement</b> (mathematics), hygiene and safety give good results.'))]
    EX['t4'] = [('Give one way flour products can earn income. (1 mark)', 'Selling mandazi or chapati.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A batter is:', 'Thin and pourable', ['Thick and hard', 'Solid', 'A gas']), mcq(T[0], 'Chapati is made from:', 'Dough', ['Batter', 'Soup', 'Syrup']), mcq(T[0], 'Baking powder is a:', 'Raising agent', ['Liquid', 'Fuel', 'Flavour only']), tf(T[0], 'Pancakes are made from batter.', True)]
    Q_['t2'] = [mcq(T[1], 'Kneading is:', 'Pressing and folding dough', ['Frying', 'Boiling', 'Cooling']), mcq(T[1], 'We measure ingredients:', 'Exactly', ['Roughly', 'Never', 'After cooking']), mcq(T[1], 'Before starting we should:', 'Wash our hands', ['Skip washing', 'Run away', 'Switch off the lights']), tf(T[1], 'A dough is rested before shaping.', True)]
    Q_['t3'] = [mcq(T[2], 'Mandazi are cooked by:', 'Deep frying', ['Boiling', 'Freezing', 'Steaming only']), mcq(T[2], 'To be safe with hot oil we keep:', 'Water and children away', ['Water close', 'The pan unattended', 'Handles sticking out']), mcq(T[2], 'Pancake batter is poured into a:', 'Hot oiled pan', ['Cold pan', 'Bucket', 'Bowl of water']), tf(T[2], 'Chapati is turned while cooking.', True)]
    Q_['t4'] = [mcq(T[3], 'Selling mandazi can:', 'Earn an income', ['Cause hunger', 'Waste money always', 'Stop cooking']), tf(T[3], 'Hygiene is important when making food for sale.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A thin pourable flour mixture', 'batter'), ('A thick flour mixture shaped by hand', 'dough'), ('Pressing and folding dough', 'kneading'), ('Makes a mixture rise', 'raising agent')], hero='zuri')
