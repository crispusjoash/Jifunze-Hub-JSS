"""Grade 9 Social Studies 5.2 Civic Engagement in Governance (KICD design)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '5-2', 'Civic Engagement in Governance'
KIQ = ['How does civic engagement promote good governance in the country?', 'How can we participate in democratic processes in the society?']
OUT = [('a', 'Identify individual and collective civic engagement activities in Kenya'), ('b', 'Illustrate the role of political parties in democratic governance'), ('c', 'Outline positions vied for in a general election in Kenya'), ('d', 'Exhibit values that promote ethical civic engagement in the community')]
GLOSS = [('Civic engagement', 'Taking part in activities that improve the community and the way the country is governed.'), ('Democracy', 'A system of government in which the people choose their leaders by voting.'), ('Political party', 'An organised group of people who share ideas on how to govern and who seek to win elections.'), ('General election', 'An election held every five years to choose leaders at all levels.'), ('Governance', 'The way in which a country or community is managed and led.'),
         ('Manifesto', 'A document in which a party or candidate sets out what they will do if elected.'), ('Ethical', 'Based on what is right and wrong, such as honesty and fairness.'), ('Public participation', 'Giving citizens a chance to give views on decisions.')]

def notes():
    a = board('Civic engagement', [
        B('Civic engagement means taking part in activities that improve your community and how the country is governed. It can be done by a person alone, which is individual, or by people together, which is collective.', *TWO('Civic engagement', 'INDIVIDUAL', ['vote', 'pay taxes', 'obey the law', 'keep your area clean'], 'COLLECTIVE', ['community clean-ups', 'peace committees', 'public meetings', 'joining a group or party'], lc=BL, rc=GR, s=32), clear=True),
        B('Civic engagement promotes good governance. Citizens who take part hold leaders accountable, make sure decisions reflect the needs of the people, build trust, reduce corruption and strengthen peace and democracy. Slogans and posters can spread the message.', head('Why it helps'), steps(['leaders are accountable', 'decisions fit people\'s needs', 'less corruption', 'stronger peace and democracy'], 160, 225, dy=80, s=46, colors=[BL, GR, RD, Y]), clear=True),
    ])
    b = board('Political parties', [
        B('A political party is an organised group of people who share ideas about how to govern the country and who try to win elections. Article 91 of the Constitution says a party must have a national character, respect human rights and democracy, and must not use violence or be based on tribe, religion or gender.', head('What is a party?'), steps(['organised group with shared ideas', 'seeks to win elections', 'Article 91: national character', 'no violence; no tribe or religion basis'], 160, 225, dy=80, s=44, colors=[BL, GR, Y, RD]), clear=True),
        B('Parties have a role in democracy. They present candidates and manifestos, educate voters, give people a choice, form the government if they win, and act as the opposition to check the government if they lose. They also take citizens\' views to Parliament.', head('Roles of parties'), steps(['present candidates and manifestos', 'educate voters; give a choice', 'form the government if they win', 'opposition checks the government'], 160, 225, dy=80, s=44, colors=[BL, GR, Y, OR]), clear=True),
    ])
    c = board('Positions in a general election', [
        B('Kenya holds a general election every five years. Voters choose leaders at both national and county level. At the national level they vote for the President, who is elected with a deputy, and for Members of the National Assembly, Senators and Women Representatives.', head('National positions'), steps(['President (with deputy)', 'Member of the National Assembly', 'Senator', 'Women Representative'], 160, 225, dy=80, s=48, colors=[RD, BL, GR, PK]), clear=True),
        B('At the county level voters choose the Governor, who is elected with a deputy, and Members of the County Assembly, called MCAs, one for each ward. Each position has its own duties, set out in the Constitution.', head('County positions'), steps(['Governor (with deputy)', 'Member of the County Assembly (MCA)', 'one MCA for each ward', 'duties set out in the Constitution'], 160, 225, dy=80, s=46, colors=[OR, BL, GR, Y]), clear=True),
    ])
    d = board('Ethical civic engagement', [
        B('Ethical civic engagement is guided by good values. Honesty and integrity: do what is right. Social justice: treat everyone fairly. Peace: settle differences without violence. Respect: listen to others. Responsibility: obey the law and take part.', head('Good values'), steps(['honesty and integrity', 'social justice and fairness', 'peace', 'respect and responsibility'], 160, 225, dy=80, s=48, colors=[BL, GR, PK, Y]), clear=True),
        B('Show these values. Vote without being bribed, do not spread rumours or hate speech, accept the results peacefully, take part in public participation, and encourage others to join. Role play a school election to practise the values.', head('Show it'), steps(['vote freely; never take bribes', 'no rumours or hate speech', 'accept results peacefully', 'role play a school election'], 160, 225, dy=80, s=46, colors=[BL, RD, GR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Is it individual or collective civic engagement?', [('i', 'Individual'), ('c', 'Collective')], [('Voting', 'i'), ('A community clean-up', 'c'), ('Paying taxes', 'i'), ('Attending a public meeting together', 'c'), ('Joining a peace committee', 'c'), ('Obeying the law', 'i')]),
                   ACT('Slogan', 'Develop a slogan on civic engagement.', ['Choose a message, such as My vote, my voice.', 'Make it short and catchy.', 'Put it on a poster.'])],
            't2': [SORT('Is it a role of a political party?', [('y', 'Role of a party'), ('n', 'Not a role of a party')], [('Presenting candidates', 'y'), ('Educating voters', 'y'), ('Acting as opposition', 'y'), ('Collecting rubbish', 'n'), ('Teaching mathematics', 'n')])],
            't3': [SORT('National or county position?', [('n', 'National'), ('c', 'County')], [('President', 'n'), ('Governor', 'c'), ('Senator', 'n'), ('MCA', 'c'), ('Women Representative', 'n'), ('Member of the National Assembly', 'n')]),
                   ACT('Chart', 'Design a chart on the elective positions in Kenya.', ['Draw two columns: national and county.', 'List each position and its duties.', 'Display and peer assess.'])],
            't4': [SCEN('Bribery', 'A candidate offers you money to vote for them. What should you do?', ('Refuse and vote for the candidate you believe is best', 'Correct! Integrity means voting freely.'), [('Take the money and vote for them', 'That is corruption.'), ('Tell others to take money too', 'That spreads corruption.')]),
                   ACT('School election', 'Role play a school election.', ['Choose candidates and officials.', 'Hold campaigns without insults.', 'Vote in secret and accept the results.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the civic engagement activities in Kenya?', TB(['Type', 'Examples'], ['Individual', 'Voting, paying taxes, obeying the law'], ['Collective', 'Clean-ups, peace committees, public meetings, joining a party']), kiq=True)]
    EX['t1'] = [('Give two examples of collective civic engagement. (2 marks)', 'Community clean-up and public meetings.')]
    RV['t2'] = [Q('What is the role of political parties in democratic governance?', UL('Present <b>candidates</b> and manifestos.', '<b>Educate</b> voters and give a choice.', '<b>Form</b> the government if they win.', 'Act as the <b>opposition</b> if they lose.'), UL('<b>Article 91</b>: national character; respect human rights; no violence; not based on tribe, religion or gender.'))]
    EX['t2'] = [('State two roles of political parties. (2 marks)', 'Presenting candidates and educating voters.')]
    RV['t3'] = [Q('What positions are vied for in a general election in Kenya?', TB(['Level', 'Positions'], ['National', 'President, Member of the National Assembly, Senator, Women Representative'], ['County', 'Governor, Member of the County Assembly (MCA)']))]
    EX['t3'] = [('List three elective positions in Kenya. (3 marks)', 'President, Governor, MCA.')]
    RV['t4'] = [Q('What values promote ethical civic engagement?', UL('<b>Honesty</b> and integrity.', '<b>Social justice</b> and fairness.', '<b>Peace</b> and respect.', '<b>Responsibility</b>: obey the law and take part.'), kiq=True)]
    EX['t4'] = [('Name two values that promote ethical civic engagement. (2 marks)', 'Honesty and peace.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Voting is:', 'Individual civic engagement', ['A crime', 'A sport', 'A tax']), mcq(T[0], 'A community clean-up is:', 'Collective civic engagement', ['Individual only', 'A crime', 'A tax']), tf(T[0], 'Civic engagement promotes good governance.', True)]
    Q_['t2'] = [mcq(T[1], 'A manifesto is:', 'A plan of what a party will do', ['A prize', 'A map', 'A tax']), mcq(T[1], 'The party that loses may act as:', 'The opposition', ['The president', 'The police', 'The army']), mcq(T[1], 'Article 91 concerns:', 'Political parties', ['Taxes', 'Land', 'Health']), tf(T[1], 'A political party should not be based on tribe or religion.', True)]
    Q_['t3'] = [mcq(T[2], 'General elections in Kenya are held every:', 'Five years', ['Year', 'Ten years', 'Month']), mcq(T[2], 'The head of a county is the:', 'Governor', ['President', 'Senator', 'MCA']), mcq(T[2], 'An MCA represents a:', 'Ward', ['Country', 'Continent', 'Village school']), tf(T[2], 'Women Representatives are elected at the national level.', True)]
    Q_['t4'] = [mcq(T[3], 'An ethical voter:', 'Refuses bribes', ['Takes bribes', 'Spreads rumours', 'Uses violence']), tf(T[3], 'We should accept election results peacefully.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Choosing leaders by voting', 'democracy'), ('An organised group that seeks to win elections', 'political party'), ('A plan of what a party will do', 'manifesto'), ('Taking part in community and governance', 'civic engagement')], hero='baraka')
