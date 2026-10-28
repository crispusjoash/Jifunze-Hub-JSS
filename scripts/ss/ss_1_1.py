"""Grade 9 Social Studies 1.1 Pathway Choices (KICD design: 4 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '1-1', 'Pathway Choices'
KIQ = ['Why is it important to learn about career paths?']
OUT = [('a', 'Identify factors to consider in the selection of a pathway'), ('b', 'Examine the requirements for the Social Sciences pathway at senior school'), ('c', 'Choose a possible track within a pathway at senior school'), ('d', 'Appreciate the need for choosing a pathway in senior school')]
GLOSS = [('Career', 'The work a person trains for and does for most of their working life.'), ('Pathway', 'A route of related subjects at senior school that prepares a learner for a group of careers. The three pathways are Social Sciences, STEM, and Arts and Sports Science.'), ('Track', 'A group of subjects within a pathway, such as Languages and Literature.'), ('Talent', 'A natural gift or ability.'), ('Interest', 'Something you enjoy doing or learning about.'),
         ('Aptitude', 'A natural ability to do certain things well.'), ('Resource person', 'Someone with knowledge or experience who is invited to share it with learners.'), ('Journal', 'A notebook in which you record your thoughts, plans and experiences.')]

def notes():
    a = board('Choosing a pathway', [
        B('A career path is the route a person follows, through learning and work, to a career. At senior school you choose one of three pathways: Social Sciences, STEM, or Arts and Sports Science. The pathway you choose prepares you for your future career.', head('Three pathways'), *HUB('Senior school pathways', ['Social Sciences', 'STEM', 'Arts and Sports Science'], size=40, cs=40), clear=True),
        B('Several factors help us choose a pathway. First, your interests: what you enjoy doing. Second, your talents and abilities. Third, your values and personality. Fourth, how you perform in the learning areas at school, which shows your strengths.', head('Know yourself'), steps(['interests: what you enjoy', 'talents and abilities', 'values and personality', 'performance in school subjects'], 160, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Also think about the world around you. What jobs are needed in the country? What advice do parents, teachers and mentors give? Which schools offer the pathway, and what will it cost? Talk to a resource person who works in a career that interests you.', head('Look outside'), steps(['jobs needed in the country', 'advice from parents, teachers, mentors', 'schools offering the pathway; cost', 'talk to a resource person'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    b = board('The Social Sciences pathway', [
        B('The Social Sciences pathway is for learners who enjoy studying people, society, languages, the past, the environment and business. It leads to careers such as teaching, law, journalism, business, administration, social work, tourism and the civil service.', head('Who is it for?'), steps(['people, society and communication', 'careers: teacher, lawyer, journalist', 'business, administration, tourism', 'social work, civil service'], 160, 225, dy=80, s=44, colors=[Y, BL, GR, OR]), clear=True),
        B('The pathway has tracks. The Languages and Literature track includes English, Kiswahili and literature. The Humanities and Business Studies track includes history and citizenship, geography, religious education and business studies.', *TWO('Tracks', 'LANGUAGES, LITERATURE', ['English', 'Kiswahili', 'literature'], 'HUMANITIES, BUSINESS', ['history, citizenship', 'geography, religion', 'business studies'], lc=BL, rc=GR, s=34), clear=True),
        B('To join the pathway, a learner needs good results in the junior school assessment, especially in English, Kiswahili, Social Studies and Mathematics, as well as interest in the subjects and the skills of reading, writing and speaking well. Check the exact requirements with your school and the Ministry of Education.', head('Requirements'), steps(['good junior school results', 'English, Kiswahili, Social Studies', 'reading, writing, speaking skills', 'check exact requirements'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
    ])
    c = board('Choosing a track', [
        B('Choose a track by matching it to yourself. List your interests and your best subjects. Read about the tracks and the careers they lead to, and compare them. Ask your teachers and a resource person for advice, and then decide on a track that fits you.', head('Match yourself to a track'), steps(['list interests and best subjects', 'read about the tracks', 'compare careers each leads to', 'ask for advice, then decide'], 160, 225, dy=80, s=46, colors=[Y, BL, OR, GR]), clear=True),
        B('Keep a journal. Write the tracks you are considering, the reasons for your choice, and the steps you will take, such as improving your English or joining a debate club. Review your journal as you grow, because plans can change.', head('Journal your choice'), steps(['write the tracks you consider', 'give reasons for the choice', 'list steps to prepare', 'review as you grow'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Why choose a pathway?', [
        B('Choosing a pathway early gives direction. You focus your effort on the subjects you need, prepare for the career you want, and avoid wasting time and money. A good choice makes learning more enjoyable and leads to a satisfying career.', head('Why it matters'), steps(['gives direction', 'focus on needed subjects', 'saves time and money', 'a satisfying career'], 160, 225, dy=80, s=48, colors=[Y, GR, BL, OR]), clear=True),
        B('Poems and posters can share what we learn about pathways. Compose a poem about choosing your path, or make a poster showing the pathways and their requirements, and display it for others. Respect that each learner\'s choice is their own.', head('Share what you learn'), steps(['compose a poem on choosing a path', 'make a poster of the pathways', 'display it for others', 'respect each learner\'s choice'], 160, 225, dy=80, s=44, colors=[PK, BL, GR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Is it a personal or an outside factor in choosing a pathway?', [('p', 'Personal'), ('o', 'Outside')], [('Your interests', 'p'), ('Your talents', 'p'), ('Your values', 'p'), ('Jobs needed in the country', 'o'), ('Advice from teachers', 'o'), ('Cost of the school', 'o')]),
                   MATCH('Match each term to its meaning', [('Pathway', 'A route of subjects at senior school'), ('Track', 'A group of subjects within a pathway'), ('Talent', 'A natural ability'), ('Journal', 'A notebook for recording plans and thoughts')])],
            't2': [SORT('Does the subject belong to the Languages and Literature or the Humanities and Business track?', [('l', 'Languages and Literature'), ('h', 'Humanities and Business')], [('English', 'l'), ('Kiswahili', 'l'), ('Literature', 'l'), ('Geography', 'h'), ('Business studies', 'h'), ('History and citizenship', 'h')]),
                   ACT('Pathway chart', 'Make a chart of the Social Sciences pathway.', ['List the tracks in the pathway and their subjects.', 'Write the requirements for joining it.', 'List three careers it leads to.', 'Display your chart and explain it to a friend.'])],
            't3': [ACT('My pathway journal', 'Choose a possible track and journal it.', ['List your interests, talents and best subjects.', 'Write the track you may choose and your reasons.', 'List three steps to prepare for it.', 'Share your journal with a trusted adult.'])],
            't4': [SCEN('Following a friend', 'Your friend says: "Just choose the same pathway as me." What is the best response?', ('Choose the pathway that matches my own interests, talents and goals', 'Correct! A good choice is based on you, not on a friend.'), [('Copy my friend without thinking', 'Your friend may have different interests.'), ('Refuse to choose any pathway', 'You need a pathway to prepare for a career.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What factors do we consider in the selection of a pathway, and why learn about career paths?', UL('<b>Personal:</b> interests, talents and abilities, values and personality, school performance.', '<b>Outside:</b> jobs needed, advice from parents, teachers and mentors, school and cost.'), P('Learning about career paths gives <b>direction</b> and helps us choose wisely.'), kiq=True)]
    EX['t1'] = [('List four factors to consider when choosing a pathway. (4 marks)', 'Interests, talents, school performance, job opportunities.')]
    RV['t2'] = [Q('What are the requirements for the Social Sciences pathway?', TB(['Track', 'Subjects'], ['Languages and Literature', 'English, Kiswahili, literature'], ['Humanities and Business Studies', 'History and citizenship, geography, religious education, business studies']), UL('Good junior school results, especially in languages and Social Studies.', 'Interest and skills in reading, writing and speaking.'))]
    EX['t2'] = [('Name two tracks of the Social Sciences pathway. (2 marks)', 'Languages and Literature; Humanities and Business Studies.')]
    RV['t3'] = [Q('How do we choose a possible track within a pathway?', OL('List your <b>interests and best subjects</b>.', 'Read about the tracks and <b>careers</b> they lead to.', 'Ask teachers and a <b>resource person</b>.', 'Decide and record it in a <b>journal</b> with reasons and steps.'))]
    EX['t3'] = [('Describe how a learner can choose a track. (3 marks)', 'List interests, compare the tracks, ask for advice, then decide and journal it.')]
    RV['t4'] = [Q('Why is it necessary to choose a pathway at senior school?', UL('It gives <b>direction</b> and focus.', 'It <b>saves time and money</b>.', 'It prepares you for a <b>satisfying career</b>.'))]
    EX['t4'] = [('Give two reasons for choosing a pathway. (2 marks)', 'It gives direction; it prepares for a career.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Which is a personal factor in choosing a pathway?', 'Interests', ['The weather', 'The price of bread', 'A friend\'s shoes']), mcq(T[0], 'A talent is:', 'A natural ability', ['A job', 'A school', 'A subject name']), mcq(T[0], 'Advice from a mentor is a:', 'Outside factor', ['Personal factor only', 'Subject', 'Track']), tf(T[0], 'Our school performance helps show our strengths.', True)]
    Q_['t2'] = [mcq(T[1], 'Which is in the Languages and Literature track?', 'Kiswahili', ['Business studies', 'Geography', 'History']), mcq(T[1], 'Which is a career in Social Sciences?', 'Teacher', ['Surgeon only', 'Pilot only', 'None']), mcq(T[1], 'The Social Sciences pathway is for learners who enjoy:', 'People, society and languages', ['Only machines', 'Only sports', 'Only farming']), tf(T[1], 'Business studies is in the Humanities and Business track.', True)]
    Q_['t3'] = [mcq(T[2], 'A journal is used to:', 'Record plans and reasons', ['Sell goods', 'Hide plans', 'Play games']), mcq(T[2], 'When choosing a track we should ask:', 'Teachers and a resource person', ['No one', 'Only strangers', 'Only the youngest']), tf(T[2], 'Plans can change as we grow.', True)]
    Q_['t4'] = [mcq(T[3], 'Choosing a pathway helps us to:', 'Prepare for a career', ['Avoid learning', 'Waste time', 'Stop studying']), tf(T[3], 'Each learner\'s choice is their own.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The work a person trains for', 'career'), ('A route of subjects at senior school', 'pathway'), ('A group of subjects within a pathway', 'track'), ('A natural ability', 'talent')], hero='baraka')
