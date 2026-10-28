"""Grade 9 Social Studies 5.3 Kenya's Bill of Rights (KICD design)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '5-3', 'Kenya\'s Bill of Rights'
KIQ = ['How can we protect the special groups in the community?']
OUT = [('a', 'Explore Kenya\'s Bill of Rights for mutual social well-being'), ('b', 'Examine human rights of special groups for promotion of social justice and inclusivity'), ('c', 'Apply the Bill of Rights for harmonious living'), ('d', 'Develop assertiveness necessary in standing up for human rights'), ('e', 'Cultivate empathy and solidarity with special groups in society for mutual social responsibility'), ('f', 'Embrace respect for human rights in society')]
GLOSS = [('Bill of Rights', 'The part of the Constitution (Chapter Four) that lists the rights and freedoms of every person in Kenya.'), ('Human rights', 'Basic freedoms and protections that belong to every person.'), ('Special groups', 'People who need extra protection, such as the elderly, refugees and migrants.'), ('Refugee', 'A person who has fled their country because of war or danger.'), ('Migrant', 'A person who moves from one place or country to another to live or work.'),
         ('Discrimination', 'Unfair treatment of people because of who they are.'), ('Inclusivity', 'Making sure that everyone is included and has a chance to take part.'), ('Solidarity', 'Standing together and supporting one another.')]

def notes():
    a = board('The Bill of Rights', [
        B('The Bill of Rights is in Chapter Four of the Constitution of Kenya. It sets out the rights and freedoms of every person, and it belongs to everyone, whatever their age, sex, religion, tribe or ability. It is the base of social justice and mutual well-being.', head('Our rights'), steps(['Chapter Four of the Constitution', 'rights for every person', 'base of justice and well-being'], 160, 240, dy=95, s=48, colors=[BL, GR, Y]), clear=True),
        B('Some of the rights: the right to life, equality and freedom from discrimination, human dignity, freedom and security, freedom of religion and expression, privacy, property, education, health care, food and clean water, and the right to a fair trial.', head('Some rights'), steps(['life; equality; dignity', 'freedom of religion and expression', 'education, health care, food, water', 'a fair trial'], 160, 225, dy=80, s=46, colors=[RD, BL, GR, Y]), clear=True),
        B('Rights come with duties. We must respect the rights of others, obey the law, and use our rights responsibly. The Bill of Rights may be limited only by law, and only when it is fair and reasonable to do so.', head('Rights and duties'), steps(['respect the rights of others', 'obey the law', 'use rights responsibly'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
    ])
    b = board('Special groups', [
        B('Some people need special protection so that they can enjoy their rights equally. They include the elderly, refugees and migrants. The Constitution and other laws recognise them, so that they are treated with fairness and dignity.', head('Who they are'), steps(['the elderly', 'refugees', 'migrants', 'need extra protection'], 160, 225, dy=80, s=48, colors=[BL, OR, GR, Y]), clear=True),
        B('The elderly have the right to live in dignity, to be free from abuse and neglect, to take part in community life and to get care. They also have the right to pensions and health care from the state and from their families.', head('The elderly'), steps(['live in dignity', 'free from abuse and neglect', 'take part in community life', 'care, health and pensions'], 160, 225, dy=80, s=46, colors=[BL, RD, GR, Y]), clear=True),
        B('Refugees and migrants have rights as well. Refugees flee from war and danger and have the right to safety, protection from being forced back, shelter, food, health care and education. Migrants have the right to fair treatment, safe working conditions and respect.', head('Refugees and migrants'), steps(['refugees: safety and protection', 'shelter, food, health, education', 'migrants: fair treatment', 'safe work and respect'], 160, 225, dy=80, s=44, colors=[OR, BL, GR, Y]), clear=True),
    ])
    c = board('Living in harmony', [
        B('The Bill of Rights helps us to live in harmony. When we respect everyone\'s rights, there is less conflict, more fairness, and people can use their talents. Schools, families and communities can apply it every day.', head('Harmony'), steps(['respect everyone\'s rights', 'less conflict, more fairness', 'apply it every day'], 160, 240, dy=95, s=48, colors=[BL, GR, Y]), clear=True),
        B('Examples. Welcome new classmates, including refugees and migrants. Help elderly neighbours. Never bully or tease anyone because of who they are. Share what you have, and report the abuse of anyone\'s rights to a trusted adult or the authorities.', head('In practice'), steps(['welcome new classmates', 'help elderly neighbours', 'never bully or tease', 'report abuse of rights'], 160, 225, dy=80, s=46, colors=[GR, BL, RD, Y]), clear=True),
    ])
    d = board('Standing up for rights', [
        B('Assertiveness means saying firmly and politely what your rights are, without hurting anyone. An assertive person looks the other person in the eye, speaks clearly and calmly, says what they need, and listens too.', head('Be assertive'), steps(['firm and polite', 'eye contact; calm voice', 'say what you need', 'listen too'], 160, 225, dy=80, s=48, colors=[BL, GR, Y, PK]), clear=True),
        B('Not all responses are the same. A passive person gives in and stays quiet. An aggressive person shouts and threatens. An assertive person stands up for rights and respects others. Practise assertiveness in role plays at school.', head('Three ways to respond'), TBL([['style', 'what it looks like'], ['passive', 'gives in, stays quiet'], ['aggressive', 'shouts, threatens'], ['assertive', 'firm, polite, respectful']], 150, 190, 290, 66, s=30, cws=[420, 700]), clear=True),
    ])
    e = board('Empathy and solidarity', [
        B('Empathy is understanding how another person feels. Solidarity is standing together with others. When we show both for special groups, we help them to feel safe and welcome and share our social responsibility.', head('Empathy and solidarity'), steps(['empathy: understand feelings', 'solidarity: stand together', 'help them feel safe and welcome', 'share responsibility'], 160, 225, dy=80, s=46, colors=[PK, BL, GR, Y]), clear=True),
        B('We can show it by listening to their stories, helping with food, clothes or lessons, giving them a voice, speaking up against hate, and joining campaigns. Posters and role plays can spread awareness about their rights.', head('Showing it'), steps(['listen to their stories', 'help with food, clothes, lessons', 'speak up against hate', 'posters and campaigns'], 160, 225, dy=80, s=46, colors=[PK, GR, RD, BL]), clear=True),
    ])
    f = board('Respect human rights', [
        B('Respect for human rights is the duty of every person. A country that respects rights has peace, trust and progress. Take responsibility for the nation by learning your rights, respecting those of others and promoting them in your school and community.', head('Duty to all'), steps(['learn your rights', 'respect others\' rights', 'promote them at school', 'a country at peace'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e], 't6': [f]}

def practice():
    return {'t1': [MATCH('Match each right to what it protects', [('Right to life', 'Protection of every person\'s life'), ('Freedom of religion', 'Choosing and practising a faith'), ('Right to education', 'Being able to go to school'), ('Right to a fair trial', 'A just hearing in court')])],
            't2': [MATCH('Match each group to a right they enjoy', [('The elderly', 'Live in dignity and free from abuse'), ('Refugees', 'Safety and protection from being forced back'), ('Migrants', 'Fair treatment and safe working conditions'), ('Every person', 'Freedom from discrimination')])],
            't3': [SORT('Does it respect or violate rights?', [('r', 'Respects rights'), ('v', 'Violates rights')], [('Welcoming a refugee classmate', 'r'), ('Bullying a new student', 'v'), ('Helping an elderly neighbour', 'r'), ('Refusing to hear someone because of their tribe', 'v'), ('Sharing school resources fairly', 'r')])],
            't4': [SORT('Is the response passive, aggressive or assertive?', [('p', 'Passive'), ('a', 'Aggressive'), ('s', 'Assertive')], [('Stays quiet when treated unfairly', 'p'), ('Shouts and threatens', 'a'), ('Calmly states their right and listens', 's'), ('Gives in to everything', 'p')]),
                   ACT('Role play', 'Role play standing up for your rights assertively.', ['Choose a situation, such as being left out of a game.', 'Show passive, aggressive and assertive responses.', 'Discuss which works best.'])],
            't5': [ACT('Poster on rights', 'Design a poster on the human rights of special groups.', ['Choose one group.', 'List three rights they have.', 'Add a slogan about empathy.', 'Display it.']),
                   SCEN('Refugee classmate', 'A new classmate is a refugee and is sitting alone. What should you do?', ('Greet them, invite them to join, and include them', 'Correct! Empathy and inclusion.'), [('Ignore them', 'That excludes them.'), ('Tease them about their accent', 'That violates their rights.')])],
            't6': [ACT('Rights campaign', 'Plan a short campaign for promoting human rights at school.', ['Choose a right to promote.', 'Plan a slogan, song and poster.', 'Present it to the school.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What is Kenya\'s Bill of Rights?', UL('<b>Chapter Four</b> of the Constitution.', 'Lists the rights and freedoms of <b>every person</b>.', 'Rights include life, equality, dignity, education, health, a fair trial.', 'Rights come with <b>duties</b>.'))]
    EX['t1'] = [('In which chapter of the Constitution is the Bill of Rights? (1 mark)', 'Chapter Four.')]
    RV['t2'] = [Q('What are the human rights of special groups?', TB(['Group', 'Rights'], ['The elderly', 'Dignity, freedom from abuse, care, pensions, take part in community life'], ['Refugees', 'Safety, protection, shelter, food, health, education'], ['Migrants', 'Fair treatment, safe work, respect']), kiq=True)]
    EX['t2'] = [('Name three special groups in the community. (3 marks)', 'The elderly, refugees, migrants.')]
    RV['t3'] = [Q('How can we apply the Bill of Rights for harmonious living?', UL('<b>Welcome</b> newcomers.', '<b>Help</b> the elderly.', 'Never <b>bully</b> or tease.', '<b>Report</b> the abuse of rights.'))]
    EX['t3'] = [('Give two ways of applying the Bill of Rights at school. (2 marks)', 'Welcome new learners; do not bully.')]
    RV['t4'] = [Q('What is assertiveness?', UL('Saying <b>firmly and politely</b> what your rights are.', 'Calm voice, eye contact, listen too.'), TB(['Style', 'Behaviour'], ['Passive', 'Gives in'], ['Aggressive', 'Shouts, threatens'], ['Assertive', 'Firm, polite, respectful']))]
    EX['t4'] = [('Define assertiveness. (2 marks)', 'Standing up for your rights firmly and politely.')]
    RV['t5'] = [Q('How do we show empathy and solidarity with special groups?', UL('<b>Listen</b> to their stories.', '<b>Help</b> with food, clothes, lessons.', '<b>Speak up</b> against hate.', 'Join campaigns.'))]
    EX['t5'] = [('What is solidarity? (1 mark)', 'Standing together to support one another.')]
    RV['t6'] = [Q('How can we protect special groups in the community?', UL('<b>Know</b> and respect their rights.', '<b>Include</b> and help them.', 'Speak up against discrimination.'), kiq=True)]
    EX['t6'] = [('Why should we respect human rights? (2 marks)', 'It brings peace and fairness.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The Bill of Rights is in Chapter:', 'Four', ['One', 'Ten', 'Thirteen']), mcq(T[0], 'The Bill of Rights belongs to:', 'Every person', ['Only adults', 'Only leaders', 'Only citizens of one tribe']), tf(T[0], 'Rights come with duties.', True)]
    Q_['t2'] = [mcq(T[1], 'A refugee is someone who:', 'Has fled war or danger', ['Went on holiday', 'Sells goods', 'Plays sport']), mcq(T[1], 'Special groups include:', 'The elderly', ['Only athletes', 'Only teachers', 'Only drivers']), tf(T[1], 'Migrants have the right to fair treatment.', True)]
    Q_['t3'] = [mcq(T[2], 'Which respects rights?', 'Welcoming a new classmate', ['Bullying', 'Excluding', 'Teasing']), tf(T[2], 'We should report the abuse of rights.', True)]
    Q_['t4'] = [mcq(T[3], 'An assertive person:', 'Speaks firmly and politely', ['Shouts', 'Stays silent always', 'Runs away']), mcq(T[3], 'A passive person:', 'Gives in', ['Threatens', 'Speaks calmly', 'Leads']), tf(T[3], 'Assertive people also listen.', True)]
    Q_['t5'] = [mcq(T[4], 'Empathy is:', 'Understanding how others feel', ['Ignoring others', 'Being proud', 'Gossip']), mcq(T[4], 'Solidarity is:', 'Standing together', ['Standing alone', 'Fighting', 'Hiding']), tf(T[4], 'Posters can spread awareness of rights.', True)]
    Q_['t6'] = [mcq(T[5], 'A country that respects rights has:', 'Peace and trust', ['Conflict', 'Fear', 'Hunger']), tf(T[5], 'Respect for rights is the duty of every person.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Rights and freedoms of every person', 'Bill of Rights'), ('A person who has fled war or danger', 'refugee'), ('Saying what you need firmly and politely', 'assertiveness'), ('Standing together with others', 'solidarity')], hero='amani')
