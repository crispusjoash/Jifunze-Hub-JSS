"""Grade 9 Social Studies 1.2 Pre-career Support Systems (KICD design: 4 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '1-2', 'Pre-career Support Systems'
KIQ = ['Why does a learner need pre-career support?']
OUT = [('a', 'Explore and use support systems for pre-career and other needs'), ('b', 'Analyse challenges arising from existing support systems for pre-career and other needs'), ('c', 'Design solutions to challenges arising from support systems'), ('d', 'Explain the significance of pre-career mapping for individual growth'), ('e', 'Appreciate the value of pre-career support systems')]
GLOSS = [('Support system', 'The people, groups and services that help a person with their needs.'), ('Psychosocial support', 'Help with feelings, thinking and relationships, such as counselling.'), ('Mentor', 'An experienced person who guides and advises a younger person.'), ('Coaching', 'Guiding a person step by step to improve a skill.'), ('Confidentiality', 'Keeping a person\'s private matters secret.'),
         ('Pre-career mapping', 'Planning, before choosing a career, what you want to become and the steps to get there.'), ('Peer pressure', 'The push to do something because friends do it.'), ('Resilience', 'The ability to recover and keep going after a problem.')]

def notes():
    a = board('Support systems', [
        B('A support system is made up of the people and services that help us. For pre-career needs, these help a learner to plan a career. There are psychosocial support, social support, mentorship and coaching, spiritual support, and career support.', head('Five support systems'), *(HUB('Support systems', ['Psychosocial', 'Social', 'Mentorship and coaching', 'Spiritual'], size=36, cs=40, ry=130) + [LN((640, 344), (640, 510), BL, width=4), W('Career support', 640, 558, s=36, c=BL, k='center')]), clear=True),
        B('Psychosocial support is counselling and guidance that helps with feelings and decisions. Social support comes from family, friends and community groups. Mentorship and coaching is guidance from an experienced person who shows you the way.', head('Psychosocial, social, mentors'), steps(['psychosocial: counselling, guidance', 'social: family, friends, groups', 'mentorship: an experienced guide', 'coaching: step-by-step improvement'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Spiritual support comes from faith leaders and religious groups, giving hope and values. Career support comes from teachers, guidance and counselling departments, career days, career talks and visits to workplaces. Learners can use all of these to plan.', head('Spiritual and career support'), steps(['spiritual: faith leaders, values', 'teachers and counsellors', 'career days and talks', 'visits to workplaces'], 160, 225, dy=80, s=46, colors=[PK, BL, OR, GR]), clear=True),
    ])
    b = board('Challenges of support systems', [
        B('Support systems do not always work well. Challenges include a lack of confidentiality, so learners fear to share; limited access in some places; a shortage of trained counsellors and mentors; stigma about seeking help; wrong advice; and peer pressure.', head('Challenges'), steps(['lack of confidentiality', 'few trained counsellors and mentors', 'stigma about asking for help', 'wrong advice, peer pressure', 'limited access and resources'], 160, 205, dy=62, s=44, colors=[RD, OR, PK, BL, Y]), clear=True),
        B('Analyse each challenge. If private matters are shared, learners stop trusting counsellors. If there are few mentors, many learners go without help. If advice is wrong, a learner may choose badly. Challenges can stop learners from getting the help they need.', head('What do they cause?'), steps(['no confidentiality → loss of trust', 'few mentors → no help', 'wrong advice → poor choices', 'stigma → silence'], 160, 225, dy=80, s=44, colors=[RD, OR, BL, PK]), clear=True),
    ])
    c = board('Designing solutions', [
        B('We can design solutions. Keep what learners say private, and explain the rules of confidentiality. Train more teachers, peer counsellors and community mentors. Run career talks and clubs, and use digital tools to reach more learners.', head('Solutions'), steps(['keep information confidential', 'train counsellors and mentors', 'career talks and clubs', 'use digital tools'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
        B('Reduce stigma by talking openly that asking for help is a sign of strength. Check advice with more than one trusted person. Build resilience, so that learners can face challenges and keep going. Each solution should match the challenge it addresses.', head('Match solutions to challenges'), TBL([['challenge', 'solution'], ['no confidentiality', 'private sessions, clear rules'], ['few mentors', 'train mentors and peers'], ['stigma', 'open talks: help is strength'], ['wrong advice', 'check with several trusted adults']], 130, 170, 290, 56, s=30, cws=[400, 740]), clear=True),
    ])
    d = board('Pre-career mapping', [
        B('Pre-career mapping means planning, before choosing a career, what you want to become and the steps to get there. Write down your strengths, interests and goals. Then list short-term goals for this year, and long-term goals for the years ahead.', head('What is it?'), steps(['write your strengths and interests', 'set short-term goals', 'set long-term goals', 'list the steps to reach them'], 160, 225, dy=80, s=46, colors=[Y, BL, GR, OR]), clear=True),
        B('Mapping is important for growth. It gives direction, helps you choose subjects wisely, shows the support you will need, and helps you measure your progress. Review your map often, because your interests and the world change.', head('Why map?'), steps(['gives direction', 'helps you choose subjects', 'shows the support you need', 'measures progress; review often'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
    ])
    e = board('The value of support', [
        B('Support systems help learners to make good decisions, stay motivated, cope with stress, and succeed. Everyone needs help at some time. We should respect those who support us, and also support others, for example as peer mentors.', head('Why they matter'), steps(['good decisions', 'motivation and hope', 'coping with stress', 'support others in turn'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Poems can express the value of support. Compose and recite a poem about a person who guided you. Thank your mentors and teachers, and encourage others to use the support available.', head('Thank your supporters'), steps(['compose a poem of thanks', 'thank mentors and teachers', 'encourage others to seek help'], 160, 240, dy=95, s=48, colors=[PK, GR, BL]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each support system to an example', [('Psychosocial', 'Counselling and guidance'), ('Social', 'Family, friends and community groups'), ('Mentorship', 'An experienced person who guides you'), ('Spiritual', 'Faith leaders and religious groups'), ('Career support', 'Career days and talks')])],
            't2': [SORT('Is it a challenge of support systems?', [('c', 'Challenge'), ('n', 'Not a challenge')], [('Counsellor shares private matters', 'c'), ('Too few trained mentors', 'c'), ('Stigma about asking for help', 'c'), ('A trusted teacher listens carefully', 'n'), ('Career talks held every term', 'n')])],
            't3': [MATCH('Match each challenge to a solution', [('Lack of confidentiality', 'Private sessions and clear rules'), ('Few mentors', 'Train peer and community mentors'), ('Stigma', 'Talk openly that asking for help is strength'), ('Wrong advice', 'Check with several trusted adults')])],
            't4': [ACT('My career map', 'Make a pre-career map.', ['Write your strengths, interests and values.', 'Set a short-term goal and a long-term goal.', 'List the steps and the support you will need.', 'Share your map with a mentor.'])],
            't5': [SCEN('A worried friend', 'A friend is worried about the future but refuses to talk to anyone. What can you do?', ('Encourage them to talk to a trusted adult or counsellor and offer to go with them', 'Correct! Support systems help, and you can be a supporter too.'), [('Laugh at them', 'That is unkind.'), ('Ignore them', 'They need help.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Why does a learner need pre-career support?', TB(['Support system', 'Examples'], ['Psychosocial', 'Counselling and guidance'], ['Social', 'Family, friends, community groups'], ['Mentorship and coaching', 'Experienced guides'], ['Spiritual', 'Faith leaders'], ['Career support', 'Teachers, career days and talks, workplace visits']), P('Pre-career support helps learners <b>plan, decide and cope</b>.'), kiq=True)]
    EX['t1'] = [('Name four support systems for learners. (4 marks)', 'Psychosocial, social, mentorship and spiritual.')]
    RV['t2'] = [Q('What challenges arise from existing support systems?', UL('Lack of <b>confidentiality</b>.', 'Few trained <b>counsellors and mentors</b> and limited access.', '<b>Stigma</b> about seeking help.', '<b>Wrong advice</b> and peer pressure.'))]
    EX['t2'] = [('State two challenges of pre-career support systems. (2 marks)', 'Lack of confidentiality; few trained counsellors.')]
    RV['t3'] = [Q('How can we design solutions to the challenges?', TB(['Challenge', 'Solution'], ['No confidentiality', 'Private sessions, clear rules'], ['Few mentors', 'Train mentors and peer counsellors'], ['Stigma', 'Open talks: asking for help is strength'], ['Wrong advice', 'Check with several trusted adults']))]
    EX['t3'] = [('Suggest a solution to a shortage of mentors. (1 mark)', 'Train peer and community mentors.')]
    RV['t4'] = [Q('What is the significance of pre-career mapping for individual growth?', UL('It gives <b>direction</b> and helps choose subjects.', 'It shows the <b>support needed</b> and measures <b>progress</b>.', 'It should be <b>reviewed</b> as we grow.'))]
    EX['t4'] = [('Give two benefits of pre-career mapping. (2 marks)', 'It gives direction; it helps measure progress.')]
    RV['t5'] = [Q('What is the value of pre-career support systems?', UL('They help us make <b>good decisions</b> and stay motivated.', 'They help us <b>cope with stress</b>.', 'We should <b>thank and support</b> others in turn.'))]
    EX['t5'] = [('State one value of pre-career support. (1 mark)', 'It helps learners make good decisions.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A mentor is:', 'An experienced guide', ['A stranger only', 'A subject', 'A school']), mcq(T[0], 'Counselling is a form of:', 'Psychosocial support', ['Spiritual support only', 'Entertainment', 'Games']), mcq(T[0], 'Career days are part of:', 'Career support', ['Sports', 'Farming', 'Banking']), tf(T[0], 'Faith leaders can give spiritual support.', True)]
    Q_['t2'] = [mcq(T[1], 'Lack of confidentiality causes:', 'Loss of trust', ['More trust', 'Better advice', 'Fewer problems']), mcq(T[1], 'Stigma makes learners:', 'Afraid to ask for help', ['Seek help early', 'Talk openly', 'Feel proud']), tf(T[1], 'Wrong advice can lead to poor choices.', True)]
    Q_['t3'] = [mcq(T[2], 'A solution to few mentors is to:', 'Train more mentors', ['Close the programme', 'Ignore it', 'Stop career talks']), tf(T[2], 'We should check advice with more than one trusted person.', True)]
    Q_['t4'] = [mcq(T[3], 'Pre-career mapping means:', 'Planning the steps to a career', ['Drawing a map of roads', 'Buying a map', 'Avoiding goals']), tf(T[3], 'We should review our career map as we grow.', True)]
    Q_['t5'] = [mcq(T[4], 'Support systems help us to:', 'Make good decisions', ['Avoid learning', 'Stop trying', 'Hide']), tf(T[4], 'We should thank those who support us.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('People and services that help us', 'support system'), ('An experienced person who guides you', 'mentor'), ('Keeping private matters secret', 'confidentiality'), ('Planning the steps to a career', 'mapping')], hero='zuri')
