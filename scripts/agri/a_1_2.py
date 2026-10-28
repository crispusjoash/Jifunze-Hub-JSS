"""Grade 9 Agriculture and Nutrition 1.2 Conserving Leftover Foods (KICD design: 11 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '1-2', 'Conserving Leftover Foods'
KIQ = ['How is leftover food prepared for use to prevent food wastage?']
OUT = [('a', 'Explain the importance of conserving leftover foods at home'), ('b', 'Prepare leftover foods to avoid wastage'), ('c', 'Embrace the use of leftover foods to avoid food wastage')]
GLOSS = [('Leftover food', 'Cooked food that remains after a meal and was not eaten.'), ('Food wastage', 'Throwing away food that could have been eaten.'), ('Reheating', 'Heating cooked food again until it is very hot all the way through.'), ('Recipe', 'A list of ingredients and steps for preparing a dish.'), ('Food contamination', 'When food is made unsafe by germs, dirt or chemicals.'),
         ('Food security', 'Having enough safe and nutritious food at all times.'), ('Spoilage', 'When food goes bad and is no longer safe to eat.')]

def notes():
    a = board('Why conserve leftovers?', [
        B('Every day, food is thrown away that could have been eaten. Leftover foods are good food, so conserving them avoids waste. When we use leftovers well, we save money, feed more people, and protect the environment.', head('Leftover food'), steps(['saves money', 'feeds more people', 'less waste in the environment', 'good for food security'], 160, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Wasted food also wastes the water, fuel, time and land used to grow and cook it. Rotting food in dustbins attracts flies and gives bad smells. Using leftovers is a responsible and honest use of resources.', head('What is lost when food is wasted?'), steps(['water, fuel and time wasted', 'flies and smells from rotting food', 'honest use of resources'], 160, 240, dy=95, s=48, colors=[BL, RD, GR]), clear=True),
    ])
    b = board('Preparing leftovers', [
        B('Handle leftovers safely. Cool the food quickly, within about two hours, cover it, and store it in a clean container in a cool place or a refrigerator. Never leave cooked food in the sun or on a hot day, because germs grow fast.', head('Store safely'), steps(['cool quickly, cover it', 'clean container', 'refrigerator or cool place', 'never leave it in the heat'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, RD]), clear=True),
        B('To use leftovers, reheat them until they are steaming hot all the way through, and eat them soon. Reheat only the amount you need, and only once. If food smells bad or looks wrong, throw it away. When in doubt, throw it out.', head('Reheat properly'), steps(['heat until steaming hot', 'reheat only once', 'only the amount needed', 'smells bad? throw it out'], 160, 225, dy=80, s=48, colors=[OR, Y, BL, RD]), clear=True),
        B('Make new recipes from leftovers. Leftover ugali can be fried or made into porridge. Leftover rice makes fried rice. Leftover vegetables go into a stew or omelette. Leftover chapati can be cut and fried with eggs. Be creative!', head('New dishes'), TBL([['leftover', 'new dish'], ['ugali', 'fried ugali or porridge'], ['rice', 'fried rice'], ['vegetables', 'stew or omelette'], ['chapati', 'chapati pieces with eggs']], 180, 170, 290, 56, s=34, cws=[300, 560]), clear=True),
        B('Hygiene matters. Wash your hands before handling food, use clean utensils, and keep leftovers covered away from flies and pets. Clean food storage and good habits prevent contamination and food poisoning.', head('Keep it hygienic'), steps(['wash hands first', 'clean utensils', 'cover food, keep flies away', 'prevents food poisoning'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    c = board('Using leftovers every day', [
        B('Embrace the use of leftovers. Plan meals so that you cook the right amounts, serve small portions first, and use up what is left. Share recipes with friends and family, and present your leftover recipes to the class.', head('Avoid waste'), steps(['cook the right amount', 'serve small portions first', 'use up leftovers', 'share your recipes'], 160, 225, dy=80, s=48, colors=[GR, BL, OR, Y]), clear=True),
        B('Be honest and careful with food. Do not waste food while others go hungry. Compost vegetable peelings that cannot be eaten, and give safe food scraps to animals. Waste not, want not.', head('Respect food'), steps(['do not waste food', 'compost peelings', 'safe scraps for animals', 'waste not, want not'], 160, 225, dy=80, s=48, colors=[GR, OR, BL, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [SORT('Is it a benefit of using leftover food?', [('y', 'Benefit'), ('n', 'Not a benefit')], [('Saves money', 'y'), ('Reduces waste', 'y'), ('Feeds more people', 'y'), ('Attracts flies to dustbins', 'n'), ('Wastes water and fuel', 'n')])],
            't2': [ORDER('Put the steps of safely using leftovers in order', ['Cool and cover the food quickly', 'Store it in a clean container in a cool place', 'Wash your hands', 'Reheat until steaming hot', 'Eat it soon']),
                   MATCH('Match each leftover to a new dish', [('Ugali', 'Fried ugali or porridge'), ('Rice', 'Fried rice'), ('Vegetables', 'Stew or omelette'), ('Chapati', 'Chapati pieces with eggs')]),
                   ACT('Leftover recipe', 'Prepare a dish from leftovers.', ['Wash your hands and check that the leftover food is safe.', 'Choose a recipe, such as fried rice from leftover rice.', 'Reheat until steaming hot.', 'Present the dish and say how it avoids wastage.'], 'Be careful with hot cooking fuel and oil.')],
            't3': [SCEN('Cooked too much', 'After lunch there is a lot of cooked rice left. What is the best choice?', ('Cool it, store it safely and make fried rice the next day', 'Correct! Safe storage and reuse avoids wastage.'), [('Throw it away', 'That is food wastage.'), ('Leave it in the sun', 'Germs will grow and spoil it.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Why is it important to conserve leftover foods at home?', UL('It <b>saves money</b> and avoids waste.', 'It helps to <b>feed more people</b> and supports food security.', 'It reduces rubbish, <b>flies and smells</b>.', 'It saves the <b>water, fuel and time</b> used to grow and cook food.'))]
    EX['t1'] = [('Give three reasons for conserving leftover food. (3 marks)', 'Saves money; reduces waste; feeds more people.')]
    RV['t2'] = [Q('How is leftover food prepared for use to prevent food wastage?', OL('<b>Cool</b> the food quickly and cover it.', 'Store it in a clean container in a cool place.', '<b>Reheat</b> until steaming hot, only once.', 'Make a <b>new recipe</b>, e.g. fried rice from leftover rice.'), TB(['Leftover', 'New dish'], ['Ugali', 'Fried ugali, porridge'], ['Rice', 'Fried rice'], ['Vegetables', 'Stew, omelette'], ['Chapati', 'Fried with eggs']), kiq=True)]
    EX['t2'] = [('Describe how to use leftover food safely. (4 marks)', 'Cool and cover it, store it cleanly, reheat until steaming hot, and eat it soon.')]
    RV['t3'] = [Q('Why should we embrace the use of leftover foods?', UL('Plan meals and <b>cook the right amount</b>.', '<b>Share recipes</b> and be creative.', 'Be <b>honest and careful</b> with food and compost what cannot be eaten.'))]
    EX['t3'] = [('State two ways to avoid food wastage at home. (2 marks)', 'Cook the right amount; use leftovers in new recipes.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Using leftover food:', 'Saves money', ['Wastes money', 'Causes hunger', 'Attracts pests']), mcq(T[0], 'Food wastage means:', 'Throwing away food that could be eaten', ['Eating all the food', 'Cooking food', 'Growing food']), tf(T[0], 'Wasted food also wastes water and fuel.', True)]
    Q_['t2'] = [mcq(T[1], 'Leftovers should be reheated until:', 'Steaming hot', ['Lukewarm', 'Cold', 'Slightly warm']), mcq(T[1], 'Leftover rice can be made into:', 'Fried rice', ['Concrete', 'Paper', 'Soap']), mcq(T[1], 'Cooked food should be:', 'Covered and stored in a clean container', ['Left in the sun', 'Left open', 'Given to flies']), tf(T[1], 'Food that smells bad should be thrown away.', True)]
    Q_['t3'] = [mcq(T[2], 'To avoid wasting food we should:', 'Cook the right amount', ['Cook as much as possible', 'Throw leftovers away', 'Buy more']), tf(T[2], 'Sharing recipes helps others use leftovers well.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Cooked food not eaten', 'leftover'), ('Throwing away food that could be eaten', 'wastage'), ('Heating food again', 'reheating'), ('Food made unsafe by germs or dirt', 'contamination')], hero='zuri')
