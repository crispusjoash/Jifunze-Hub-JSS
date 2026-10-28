"""Grade 9 Social Studies 5.1 The Constitution of Kenya (KICD design)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '5-1', 'The Constitution of Kenya'
KIQ = ['Why is the constitution-making process in Kenya important?']
OUT = [('a', 'Identify the stages in the constitution-making process in Kenya'), ('b', 'Examine the role of Parliament in the constitution-making process'), ('c', 'Explore the role of citizens in the constitution-making process'), ('d', 'Participate in the constitution-making process in the community'), ('e', 'Desire to defend and promote the Constitution of Kenya')]
GLOSS = [('Constitution', 'The supreme law of a country that sets out how it is governed and the rights of its people.'), ('Referendum', 'A vote in which all registered voters say yes or no to a proposal such as a new constitution.'), ('Parliament', 'The National Assembly and the Senate, which make laws.'), ('Civic education', 'Teaching citizens about their rights, duties and how they are governed.'), ('Promulgation', 'The official announcement that a new law or constitution is in force.'),
         ('Public participation', 'Giving citizens a chance to give their views before decisions are made.'), ('Sovereignty', 'The power of the people to govern themselves.'), ('Amendment', 'A change made to a law or constitution.')]

def notes():
    a = board('Stages of making the constitution', [
        B('A constitution is the supreme law of a country. Kenya has had a long journey to its current constitution, which was promulgated on 27 August 2010. The process went through clear stages.', head('Kenya\'s journey'), steps(['constitution: the supreme law', 'long journey of reform', 'promulgated on 27 August 2010'], 160, 240, dy=95, s=48, colors=[BL, OR, GR]), clear=True),
        B('The stages. 1: Civic education and collecting views from the people. 2: Drafting by a team of experts or a committee. 3: Debate and discussion of the draft by delegates and Parliament. 4: A referendum, in which citizens vote. 5: Promulgation, when the new constitution comes into force.', head('The stages'), steps(['1 civic education; people\'s views', '2 drafting by experts', '3 debate in a conference and Parliament', '4 referendum; 5 promulgation'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Kenya held a referendum in 2005, when voters rejected a draft. After disputes and the post-election violence of 2007 and 2008, the people were asked again. On 4 August 2010 a majority voted yes in the referendum, and the new constitution came into force on 27 August 2010.', head('Two referendums'), TBL([['year', 'event'], ['2005', 'draft rejected'], ['2007-08', 'post-election violence'], ['4 Aug 2010', 'referendum: yes'], ['27 Aug 2010', 'promulgation']], 150, 175, 290, 62, s=30, cws=[420, 700]), clear=True),
    ])
    b = board('The role of Parliament', [
        B('Parliament has an important role in making a constitution. It made the laws that set up the review process, appointed a committee of experts, debated the draft, suggested changes and agreed on a final draft to be put to the people.', head('Parliament and the draft'), steps(['made the review laws', 'set up a committee of experts', 'debated the draft', 'agreed the final draft for the vote'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Parliament also represents the people, so members speak for their voters and bring their views to the debate. After the constitution came into force, Parliament passes laws to put it into effect. A change to the constitution is called an amendment and must follow strict rules.', head('Parliament today'), steps(['members speak for voters', 'laws to put the constitution into effect', 'amendments follow strict rules'], 160, 240, dy=95, s=46, colors=[BL, GR, OR]), clear=True),
    ])
    c = board('The role of citizens', [
        B('Citizens are the owners of the constitution. They give their views in meetings and submissions, attend civic education, read and discuss the draft, and vote in the referendum. All the power belongs to the people, which is called sovereignty.', head('Citizens decide'), steps(['give views in meetings', 'attend civic education', 'read and discuss the draft', 'vote in the referendum'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Good values should guide the process: honesty, respect for different views, peace, patriotism, fairness and inclusion of women, youth, the elderly and people with disabilities. Citizens should avoid hate speech and violence.', head('Values'), steps(['honesty and respect', 'peace and patriotism', 'fairness and inclusion', 'no hate speech or violence'], 160, 225, dy=80, s=46, colors=[BL, GR, PK, RD]), clear=True),
    ])
    d = board('Taking part in your community', [
        B('You can take part in the constitution-making process in your community. Learn about it, join civic education sessions, give your views, respect the views of others, and encourage adults to vote. Role play a mock referendum in class to see how it works.', head('Take part'), steps(['learn about it', 'join civic education', 'respect other views', 'role play a mock referendum'], 160, 225, dy=80, s=46, colors=[BL, GR, PK, Y]), clear=True),
    ])
    e = board('Defend the Constitution', [
        B('The Constitution protects our rights, shares power fairly, limits the power of leaders and guides how we live together. We defend and promote it by obeying the law, respecting the rights of others, voting, taking part in public affairs, and learning and teaching others about it.', head('Why defend it?'), steps(['protects our rights', 'limits leaders\' power', 'obey the law; respect rights', 'vote; teach others'], 160, 225, dy=80, s=46, colors=[BL, RD, GR, Y]), clear=True),
        B('Patriotic songs, poems and the national anthem remind us of our duty to the nation. Sing them with pride, and let them inspire you to promote unity, peace and justice for all Kenyans.', head('Patriotism'), steps(['patriotic songs and poems', 'the national anthem', 'unity, peace and justice'], 160, 240, dy=95, s=48, colors=[RD, GR, BL]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [ORDER('Put the stages of making a constitution in order', ['Civic education and collecting views', 'Drafting by experts', 'Debate of the draft', 'Referendum', 'Promulgation']),
                   ACT('Poster', 'Create a poster on the stages of the constitution-making process.', ['Draw five boxes in order.', 'Write one stage in each box.', 'Add the dates 4 August 2010 and 27 August 2010.', 'Display it in class.'])],
            't2': [SORT('Does Parliament or the citizens do this?', [('p', 'Parliament'), ('c', 'Citizens')], [('Debates the draft', 'p'), ('Votes in the referendum', 'c'), ('Passes the review laws', 'p'), ('Gives views in meetings', 'c')])],
            't3': [SORT('Is it a good value in the process?', [('g', 'Good value'), ('b', 'Not a good value')], [('Respecting other views', 'g'), ('Hate speech', 'b'), ('Honesty', 'g'), ('Violence', 'b'), ('Including women and youth', 'g')])],
            't4': [ACT('Mock referendum', 'Role play a referendum in class.', ['Choose a simple question to vote on.', 'Choose officials and voters.', 'Vote in secret.', 'Count the votes and announce the result.'])],
            't5': [SCEN('Defending the Constitution', 'A friend says rules do not matter and wants to ignore them. What is the best reply?', ('The Constitution protects all of us, so we should respect it', 'Correct! Defending the Constitution begins with respect.'), [('You are right, ignore them', 'That would harm everyone.'), ('Do nothing', 'We should speak up.')]),
                   ACT('Patriotic song', 'Sing or compose a patriotic song to promote the Constitution.', ['Choose a tune you know.', 'Write words about unity and respect.', 'Perform it for the class.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the stages in the constitution-making process in Kenya?', OL('<b>Civic education</b> and collecting views.', '<b>Drafting</b> by experts.', '<b>Debate</b> of the draft.', '<b>Referendum</b> (4 August 2010).', '<b>Promulgation</b> (27 August 2010).'), kiq=True)]
    EX['t1'] = [('When was the current Constitution of Kenya promulgated? (1 mark)', '27 August 2010.')]
    RV['t2'] = [Q('What is the role of Parliament in making a constitution?', UL('Makes the <b>review laws</b>.', 'Sets up a <b>committee of experts</b>.', '<b>Debates</b> the draft and agrees on a final draft.', 'Passes laws to put the constitution into effect.'))]
    EX['t2'] = [('State two roles of Parliament in constitution making. (2 marks)', 'Debating the draft and passing review laws.')]
    RV['t3'] = [Q('What is the role of citizens?', UL('Give their <b>views</b>.', 'Attend <b>civic education</b>.', 'Read and discuss the draft.', '<b>Vote</b> in the referendum.'))]
    EX['t3'] = [('What is a referendum? (2 marks)', 'A vote by citizens on a proposal such as a new constitution.')]
    RV['t4'] = [Q('How can we take part in constitution making in the community?', UL('Learn and join <b>civic education</b>.', 'Give views and respect other views.', 'Role play a <b>mock referendum</b>.'))]
    EX['t4'] = [('Give one way of taking part in the constitution-making process. (1 mark)', 'Attend civic education.')]
    RV['t5'] = [Q('Why should we defend and promote the Constitution?', UL('It protects our <b>rights</b>.', 'It <b>limits</b> the power of leaders.', 'We defend it by <b>obeying</b> the law, <b>voting</b> and teaching others.'))]
    EX['t5'] = [('Suggest two ways of defending the Constitution. (2 marks)', 'Obey the law and respect the rights of others.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The current Constitution of Kenya was promulgated in:', '2010', ['1963', '2005', '2022']), mcq(T[0], 'A referendum is:', 'A vote on a proposal by all voters', ['A court case', 'A school exam', 'A parade']), mcq(T[0], 'Which stage comes just before promulgation?', 'Referendum', ['Drafting', 'Civic education', 'Election of a president']), tf(T[0], 'The 2005 draft was rejected in a referendum.', True)]
    Q_['t2'] = [mcq(T[1], 'Parliament does this in constitution making:', 'Debates the draft', ['Draws maps', 'Builds roads', 'Sells land']), mcq(T[1], 'A change to the constitution is called:', 'An amendment', ['A referendum', 'A cabinet', 'A census']), tf(T[1], 'Parliament makes laws.', True)]
    Q_['t3'] = [mcq(T[2], 'Citizens give their views in:', 'Meetings and submissions', ['Football matches', 'Weather reports', 'Markets only']), mcq(T[2], 'Sovereignty belongs to:', 'The people', ['The army only', 'Foreigners', 'Nobody']), tf(T[2], 'Hate speech should be avoided in the process.', True)]
    Q_['t4'] = [mcq(T[3], 'A mock referendum helps learners to:', 'See how a vote works', ['Avoid learning', 'Waste time', 'Make noise']), tf(T[3], 'We should respect the views of others.', True)]
    Q_['t5'] = [mcq(T[4], 'We defend the Constitution by:', 'Obeying the law', ['Ignoring rules', 'Hate speech', 'Violence']), tf(T[4], 'Patriotic songs can promote the Constitution.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The supreme law of a country', 'constitution'), ('A vote on a proposal by all voters', 'referendum'), ('The body that makes laws', 'parliament'), ('The people\'s power to govern themselves', 'sovereignty')], hero='amani')
