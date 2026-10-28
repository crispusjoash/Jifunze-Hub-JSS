"""Grade 9 Social Studies 3.5 Peaceful Conflict Resolution (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-5', 'Peaceful Conflict Resolution'
KIQ = ['How can we promote peace in the community?']
OUT = [('a', 'Explain types of peace for sustainable social interactions'), ('b', 'Identify barriers to conflict resolution in day-to-day lives'), ('c', 'Explore ways of managing emotions in promotion of peace in the community'), ('d', 'Apply emotional intelligence for peaceful conflict resolutions in the community'), ('e', 'Embrace peace initiatives and agreements at the community level for harmonious living')]
GLOSS = [('Peace', 'A state of calm, harmony and freedom from fear and violence.'), ('Conflict', 'A disagreement or struggle between people or groups.'), ('Emotional intelligence', 'The ability to understand and manage your own feelings and to understand the feelings of others.'), ('Mediation', 'Helping two sides in a conflict talk and reach an agreement.'), ('Negotiation', 'Talking to reach an agreement that both sides accept.'),
         ('Peace agreement', 'A written or spoken promise to end a conflict.'), ('Forgiveness', 'Letting go of anger towards someone who has wronged you.'), ('Barrier', 'Something that stops or blocks progress.')]

def notes():
    a = board('Types of peace', [
        B('Peace is more than the absence of fighting. It means calm, harmony and respect among people. There are several types of peace, and each one helps people to live well together.', head('What is peace?'), steps(['calm and harmony', 'respect among people', 'more than no fighting'], 160, 240, dy=95, s=50, colors=[GR, BL, Y]), clear=True),
        B('Personal peace, or inner peace, is peace within yourself: feeling calm and in control of your feelings. Social peace is peace among people in families, schools and communities. Cultural peace is respect for different cultures, languages and beliefs.', head('Personal, social, cultural'), steps(['personal: peace within yourself', 'social: peace among people', 'cultural: respect for differences'], 160, 240, dy=95, s=46, colors=[PK, BL, OR]), clear=True),
        B('Political peace comes when leaders rule fairly and follow the law. Economic peace comes when people have jobs and share resources fairly. Environmental peace comes when people care for nature together. Sustainable peace needs all of these.', head('More types'), steps(['political: fair rule', 'economic: jobs, fair sharing', 'environmental: care for nature', 'all together: sustainable peace'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, PK]), clear=True),
    ])
    b = board('Barriers to resolving conflict', [
        B('Conflicts happen in homes, schools and communities. But some things stop people from resolving them. These are barriers. Knowing the barriers helps us to overcome them.', head('Barriers'), steps(['conflict is part of life', 'barriers block a solution', 'know them to overcome them'], 160, 240, dy=95, s=50, colors=[RD, OR, GR]), clear=True),
        B('Common barriers include poor communication, not listening, anger and other strong emotions, pride and unwillingness to forgive, stereotypes and prejudice, selfishness, rumours and the wrong kind of friends or leaders who encourage violence.', head('Common barriers'), steps(['poor communication; not listening', 'anger and strong emotions', 'pride; refusing to forgive', 'prejudice, rumours, selfishness'], 160, 225, dy=80, s=46, colors=[RD, OR, PK, BL]), clear=True),
    ])
    c = board('Managing emotions', [
        B('Emotions such as anger, fear and jealousy are normal. They become a problem when they control what we do. Managing emotions means noticing how you feel and choosing how to act, so that you do not hurt anyone.', head('Feelings are normal'), steps(['anger, fear, jealousy are normal', 'notice how you feel', 'choose how to act', 'do not hurt others'], 160, 225, dy=80, s=46, colors=[RD, OR, BL, GR]), clear=True),
        B('Ways to manage emotions: stop and take deep breaths, count to ten, walk away to cool down, talk to a trusted person, pray or reflect, play sport or do something you enjoy, and speak calmly with I-messages such as I feel upset when you take my things.', head('Ways to stay calm'), steps(['stop; deep breaths; count to ten', 'walk away and cool down', 'talk to a trusted person', 'use calm I-messages'], 160, 225, dy=80, s=46, colors=[BL, GR, PK, Y]), clear=True),
    ])
    d = board('Emotional intelligence', [
        B('Emotional intelligence has four parts. Self-awareness: knowing your own feelings. Self-control: managing them. Empathy: understanding how others feel. Social skills: building good relationships. These help us to solve conflicts peacefully.', head('Four parts'), steps(['self-awareness', 'self-control', 'empathy', 'social skills'], 160, 225, dy=80, s=48, colors=[BL, GR, PK, Y]), clear=True),
        B('Steps for peaceful resolution. Stay calm. Listen to each side without interrupting. Say how you feel. Think of solutions together. Agree on one fair solution and shake hands. If you cannot agree, ask a neutral person to mediate, such as a teacher or an elder.', head('Resolve it'), steps(['stay calm; listen to each side', 'say how you feel', 'think of solutions together', 'agree; or ask a mediator'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    e = board('Peace initiatives and agreements', [
        B('Communities build peace through initiatives: peace committees, elders councils, interfaith groups, sports and cultural events, and youth peace clubs. In Kenya, the Nyumba Kumi initiative brings neighbours together to keep their area safe and peaceful.', head('Peace initiatives'), steps(['peace committees; elders councils', 'interfaith groups', 'sports and cultural events', 'Nyumba Kumi: neighbours together'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Peace agreements are promises to end a conflict. A good agreement is made freely by all sides, is fair, is clear and is kept. Communities can also use songs, poems and role plays to teach peace, and everyone has a part to play in living in harmony.', head('Agreements'), steps(['made freely by all sides', 'fair and clear', 'kept by everyone', 'songs, poems and role plays teach peace'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, PK]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each type of peace to its meaning', [('Personal peace', 'Calm within yourself'), ('Social peace', 'Harmony among people'), ('Cultural peace', 'Respect for different cultures'), ('Environmental peace', 'Caring for nature together')])],
            't2': [SORT('Is it a barrier to resolving conflict or a help?', [('b', 'Barrier'), ('h', 'Help')], [('Not listening', 'b'), ('Refusing to forgive', 'b'), ('Spreading rumours', 'b'), ('Speaking calmly', 'h'), ('Using a mediator', 'h')])],
            't3': [SORT('Is it a good or a poor way to manage anger?', [('g', 'Good way'), ('p', 'Poor way')], [('Take deep breaths and count to ten', 'g'), ('Walk away to cool down', 'g'), ('Shout and hit', 'p'), ('Talk to a trusted person', 'g'), ('Break things', 'p')]),
                   ACT('Calm down', 'Practise a way of managing emotions.', ['Think of a time you felt angry.', 'Try deep breathing for one minute.', 'Write an I-message to say how you felt.', 'Share what helped you.'])],
            't4': [ORDER('Put the steps of peaceful conflict resolution in order', ['Stay calm', 'Listen to each side', 'Say how you feel', 'Think of solutions together', 'Agree on a fair solution']),
                   SCEN('Broken pencil case', 'Your friend broke your pencil case by accident and you feel angry. What should you do?', ('Take a breath, tell your friend how you feel, and agree on how to fix it', 'Correct! You use self-control and talk calmly.'), [('Hit your friend', 'Violence makes the conflict worse.'), ('Stop talking to them forever', 'Talking calmly solves the problem.')])],
            't5': [ACT('Peace poem or song', 'Compose a song or poem on non-violent conflict resolution.', ['Choose a message, such as talk, do not fight.', 'Write four lines that rhyme.', 'Perform it for the class.']),
                   ACT('Role play', 'Role play a peace agreement in your community.', ['Choose roles: two sides and a mediator.', 'Let each side speak and listen.', 'Agree on a fair solution and shake hands.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the types of peace for sustainable social interactions?', TB(['Type', 'Meaning'], ['Personal', 'Calm within yourself'], ['Social', 'Harmony among people'], ['Cultural', 'Respect for different cultures'], ['Political and economic', 'Fair rule; jobs and fair sharing'], ['Environmental', 'Caring for nature together']))]
    EX['t1'] = [('Explain two types of peace. (4 marks)', 'Personal peace is calm within yourself; social peace is harmony among people.')]
    RV['t2'] = [Q('What are the barriers to conflict resolution in day-to-day life?', UL('Poor communication and <b>not listening</b>.', '<b>Anger</b> and strong emotions.', '<b>Pride</b> and refusing to forgive.', 'Prejudice, rumours and selfishness.'))]
    EX['t2'] = [('State three barriers to conflict resolution. (3 marks)', 'Not listening, anger, refusing to forgive.')]
    RV['t3'] = [Q('How can we manage emotions to promote peace?', UL('Stop, take <b>deep breaths</b> and count to ten.', '<b>Walk away</b> and cool down.', 'Talk to a <b>trusted person</b>.', 'Use calm <b>I-messages</b>.'))]
    EX['t3'] = [('Give two ways of managing anger. (2 marks)', 'Deep breaths; walking away.')]
    RV['t4'] = [Q('How do we apply emotional intelligence to resolve conflict peacefully?', TB(['Part', 'Meaning'], ['Self-awareness', 'Knowing your feelings'], ['Self-control', 'Managing them'], ['Empathy', 'Understanding others'], ['Social skills', 'Building good relationships']), OL('Stay calm and listen.', 'Say how you feel.', 'Think of solutions together.', 'Agree, or ask a mediator.'))]
    EX['t4'] = [('What is empathy? (1 mark)', 'Understanding how others feel.')]
    RV['t5'] = [Q('How can we promote peace in the community?', UL('<b>Peace initiatives</b>: peace committees, elders councils, youth clubs, Nyumba Kumi.', '<b>Peace agreements</b>: made freely, fair, clear and kept.', 'Songs, poems and role plays teach peace.'), kiq=True)]
    EX['t5'] = [('Name one peace initiative in Kenya. (1 mark)', 'Nyumba Kumi.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Personal peace is peace:', 'Within yourself', ['Between countries', 'In a market', 'On a map']), mcq(T[0], 'Respect for different cultures is:', 'Cultural peace', ['Personal peace', 'War', 'Conflict']), tf(T[0], 'Peace means more than no fighting.', True)]
    Q_['t2'] = [mcq(T[1], 'A barrier to resolving conflict is:', 'Not listening', ['Listening', 'Forgiveness', 'Mediation']), mcq(T[1], 'Rumours:', 'Make conflicts worse', ['Solve conflicts', 'Bring peace', 'Show empathy']), tf(T[1], 'Pride can stop people from forgiving.', True)]
    Q_['t3'] = [mcq(T[2], 'A good way to manage anger is to:', 'Take deep breaths', ['Shout', 'Hit', 'Break things']), mcq(T[2], 'An I-message says:', 'How I feel', ['Who is to blame', 'Nothing', 'A threat']), tf(T[2], 'Feeling angry is normal.', True)]
    Q_['t4'] = [mcq(T[3], 'Empathy is:', 'Understanding how others feel', ['Being angry', 'Being loud', 'Being proud']), mcq(T[3], 'A mediator is:', 'A neutral person who helps two sides agree', ['A winner', 'A judge only', 'An enemy']), tf(T[3], 'We should listen to each side without interrupting.', True)]
    Q_['t5'] = [mcq(T[4], 'Nyumba Kumi brings together:', 'Neighbours', ['Airlines', 'Footballers only', 'Foreign leaders']), tf(T[4], 'A good peace agreement is made freely by all sides.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Calm and harmony among people', 'peace'), ('Understanding how others feel', 'empathy'), ('A neutral person who helps two sides agree', 'mediator'), ('A disagreement between people', 'conflict')], hero='amani')
