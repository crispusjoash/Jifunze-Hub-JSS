"""Grade 9 Agriculture and Nutrition 3.2 Disinfecting Clothing and Household Articles (KICD design: 12 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-2', 'Disinfecting Clothing and Household Articles'
KIQ = ['How can we disinfect clothing and household articles for hygiene purposes?']
OUT = [('a', 'Describe methods of disinfecting clothing and household articles'), ('b', 'Carry out disinfection of clothing and household articles'), ('c', 'Appreciate the importance of disinfecting clothing and household articles')]
GLOSS = [('Disinfect', 'To kill germs on an article so that it is safe to use.'), ('Germs', 'Tiny living things such as bacteria and viruses that can cause disease.'), ('Disinfectant', 'A chemical liquid, such as bleach, that kills germs.'), ('Boiling', 'Heating water until it bubbles hard, to kill germs on articles placed in it.'), ('Ironing', 'Pressing clothes with a hot iron, which kills germs and removes creases.'),
         ('Sunlight', 'The light of the Sun, whose ultraviolet rays help to kill germs on dried articles.'), ('Personal articles', 'Things used by one person, such as socks, towels and handkerchiefs.'), ('Communicable disease', 'A disease that spreads from one person to another.')]

def line_():
    o = [LN((140, 190), (1100, 190), WH, width=5)]
    for i, (c, w) in enumerate([(BL, 90), (OR, 70), (GR, 100), (PK, 80)]): o.append(PG([(220 + i * 220, 195), (220 + i * 220 + w, 195), (220 + i * 220 + w - 8, 300), (220 + i * 220 + 8, 300)], c, fill=['#2a8fe0', '#e8761e', '#2eab4f', '#d56fa6'][i]))
    return o + [CI(1060, 110, 36, Y, fill='#f7b500'), W('sunlight', 1060, 170, s=28, c=Y, k='center')]

def notes():
    a = board('Methods of disinfecting', [
        B('Disinfecting is killing germs on clothing and household articles so that they are safe to use. Germs on aprons, gloves, towels, dust coats, handkerchiefs and socks can spread communicable diseases. Disinfecting prevents their spread.', head('Why disinfect?'), steps(['kills germs', 'prevents disease spreading', 'aprons, gloves, towels', 'dust coats, handkerchiefs, socks'], 160, 225, dy=80, s=48, colors=[RD, GR, BL, OR]), clear=True),
        B('Five methods: use sunlight, boil the article, iron it, use a disinfectant such as bleach, and use salt. Each method kills germs in a different way and suits different kinds of articles. We choose the best method for each article.', head('Five methods'), steps(['sunlight', 'boiling', 'ironing', 'disinfectants', 'salting'], 330, 215, dy=62, s=52, colors=[Y, BL, OR, GR, PK]), clear=True),
        B('Sunlight: wash the article first, then dry it in strong sun. The heat and ultraviolet rays kill many germs. It is cheap and good for towels and clothes. Boiling: put white cotton articles in boiling water for about ten minutes.', head('Sunlight and boiling'), *line_(), steps(['sun: wash, then dry in strong sunshine', 'boil white cotton items about 10 minutes'], 640, 380, dy=60, s=34, colors=[Y, BL], k='center'), clear=True),
        B('Ironing: a hot iron kills germs, so use the right heat for the cloth. Disinfectants such as bleach are diluted as directed, the article is soaked for the time on the label, then rinsed well. A salt solution can also be used to soak some items.', head('Ironing, disinfectants, salt'), steps(['iron with the right heat', 'bleach: dilute, soak, rinse', 'salt solution soak for some items', 'follow the instructions'], 160, 225, dy=80, s=44, colors=[OR, GR, PK, BL]), clear=True),
    ])
    b = board('Disinfecting in practice', [
        B('Choose the method to suit the article. Boil white cotton items such as handkerchiefs and towels. Iron cotton and linen clothes, and dry coloured and woollen items in the sun. Use disinfectant for gloves and aprons that cannot be boiled.', head('Choose the method'), TBL([['article', 'method'], ['handkerchief, white towel', 'boil, iron, sun'], ['socks, coloured clothes', 'sunlight, ironing'], ['rubber gloves', 'disinfectant, rinse'], ['apron, dust coat', 'wash, iron, sun']], 130, 170, 290, 56, s=30, cws=[480, 640]), clear=True),
        B('Disinfecting with bleach. Wear gloves, and measure the bleach and water as the label says, as too strong a mix can damage cloth and skin. Soak for the right time, rinse well with clean water, and dry in the sun.', head('Using a disinfectant'), steps(['wear gloves; read the label', 'mix with the right amount of water', 'soak for the time stated', 'rinse well; dry in the sun'], 160, 225, dy=80, s=46, colors=[RD, BL, OR, GR]), clear=True),
        B('Safety rules. Keep disinfectants in labelled containers, away from children. Never mix different chemicals, because dangerous gases can form. Take care with hot water and a hot iron. Wash your hands after the work, and keep fire safety in mind.', head('Be safe'), steps(['label containers; keep from children', 'never mix chemicals', 'careful with hot water and iron', 'wash your hands after'], 160, 225, dy=80, s=46, colors=[RD, RD, OR, BL]), clear=True),
    ])
    c = board('Why disinfecting matters', [
        B('Disinfecting protects our health and our family. It prevents the spread of communicable diseases, skin infections and smells. Be responsible for your own personal articles, such as socks, towels and handkerchiefs, and do not share them.', head('Protect health'), steps(['prevents the spread of disease', 'prevents skin infections and smells', 'look after your personal articles', 'do not share towels and socks'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, RD]), clear=True),
        B('Make short presentations to share what you learned. Explain the methods and why disinfecting matters, and encourage others at home and at school. Good habits keep us healthy and keep our homes clean.', head('Share what you learn'), steps(['explain the methods', 'explain why it matters', 'encourage others', 'make it a habit'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [MATCH('Match each method to how it works', [('Sunlight', 'Heat and ultraviolet rays kill germs'), ('Boiling', 'Hot water kills germs on white cotton items'), ('Ironing', 'A hot iron kills germs on cloth'), ('Disinfectant', 'A diluted chemical that kills germs')]),
                   SORT('Which method suits the article?', [('b', 'Boiling'), ('d', 'Disinfectant soak'), ('s', 'Sun-drying and ironing')], [('White cotton handkerchief', 'b'), ('Rubber gloves', 'd'), ('Coloured shirt', 's'), ('White towel', 'b'), ('Apron that cannot be boiled', 'd')])],
            't2': [ORDER('Put the steps of disinfecting a towel with boiling in order', ['Wash the towel with soap', 'Place it in a pot of boiling water', 'Boil for about ten minutes', 'Lift it out carefully', 'Dry it in the sun']),
                   ACT('Disinfect articles', 'Disinfect clothing and household articles.', ['Choose three articles, such as a handkerchief, socks and a towel.', 'Pick the best method for each and carry it out.', 'Rinse and dry the articles in the sun.', 'Write what you did and why you chose the method.'], 'Take care with hot water, bleach and the iron; never mix chemicals.')],
            't3': [SCEN('Shared towel', 'A family shares one towel and many get skin infections. What is the best advice?', ('Give each person a towel, and wash and disinfect them regularly', 'Correct! Personal articles should not be shared and must be disinfected.'), [('Keep sharing', 'Germs spread by sharing.'), ('Never wash the towel', 'Dirty towels spread germs.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What methods are used to disinfect clothing and household articles?', TB(['Method', 'How it works'], ['Sunlight', 'Dry washed items in strong sun; heat and UV rays kill germs'], ['Boiling', 'Boil white cotton items about ten minutes'], ['Ironing', 'A hot iron kills germs on cloth'], ['Disinfectants', 'Dilute as directed, soak, rinse'], ['Salting', 'Soak in a salt solution (for some items)']), kiq=True)]
    EX['t1'] = [('Name three methods of disinfecting clothes. (3 marks)', 'Sunlight, boiling, ironing.')]
    RV['t2'] = [Q('How do we disinfect clothing and household articles?', OL('<b>Choose</b> the method to suit the article.', 'Wash the article first.', 'Use the method: boil, iron, dry in the <b>sun</b> or soak in a <b>disinfectant</b>.', 'Rinse and dry.'), UL('<b>Safety:</b> label chemicals, keep from children, never mix chemicals, care with hot water and iron.'))]
    EX['t2'] = [('State two safety rules when using disinfectants. (2 marks)', 'Never mix chemicals; keep them from children.')]
    RV['t3'] = [Q('Why is it important to disinfect clothing and household articles?', UL('It prevents the spread of <b>communicable diseases</b>.', 'It prevents skin infections and smells.', 'It builds good <b>personal hygiene</b> and responsibility.'))]
    EX['t3'] = [('Give one reason for disinfecting personal articles. (1 mark)', 'To prevent the spread of germs and disease.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Disinfecting means:', 'Killing germs', ['Making dirt', 'Making noise', 'Painting']), mcq(T[0], 'Which is a method of disinfecting?', 'Boiling', ['Freezing paint', 'Hiding', 'Folding']), mcq(T[0], 'Sunlight helps because its rays:', 'Kill germs', ['Make clothes dirty', 'Spread germs', 'Cause rust']), tf(T[0], 'Ironing can kill germs on cloth.', True)]
    Q_['t2'] = [mcq(T[1], 'We should never:', 'Mix different chemicals', ['Read the label', 'Wear gloves', 'Rinse well']), mcq(T[1], 'White cotton handkerchiefs can be:', 'Boiled', ['Burnt', 'Eaten', 'Painted']), mcq(T[1], 'After soaking in disinfectant we:', 'Rinse well', ['Wear them wet', 'Never rinse', 'Throw away']), tf(T[1], 'Disinfectants should be kept away from children.', True)]
    Q_['t3'] = [mcq(T[2], 'Disinfecting prevents:', 'Spread of disease', ['Growth', 'Sleep', 'Learning']), tf(T[2], 'We should not share personal articles like socks and towels.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Killing germs on an article', 'disinfect'), ('Tiny living things that cause disease', 'germs'), ('A chemical that kills germs', 'disinfectant'), ('Pressing cloth with a hot iron', 'ironing')], hero='zuri')
