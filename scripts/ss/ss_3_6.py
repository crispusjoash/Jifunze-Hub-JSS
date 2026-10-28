"""Grade 9 Social Studies 3.6 Healthy Relationships (KICD design: 4 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-6', 'Healthy Relationships'
KIQ = ['How can we promote healthy relationships in the community?']
OUT = [('a', 'Explain ways of sustaining healthy relationships in the community'), ('b', 'Explore barriers to harmonious relationships'), ('c', 'Design strategies to overcome barriers to healthy relationships'), ('d', 'Appreciate the need for healthy relationships in the community')]
GLOSS = [('Relationship', 'The way two or more people are connected and behave towards each other.'), ('Effective communication', 'Speaking and listening so that the message is clearly understood.'), ('Negotiation', 'Talking to reach an agreement that both sides accept.'), ('Empathy', 'Understanding and sharing the feelings of another person.'), ('Assertiveness', 'Saying what you think and feel firmly and politely, while respecting others.'), ('Harmony', 'Living together peacefully and in agreement.')]

def notes():
    a = board('Sustaining healthy relationships', [
        B('A healthy relationship is based on respect, trust and honesty. Good relationships with family, friends, classmates and neighbours make us happy and help communities live in harmony. Four skills sustain them.', head('Healthy relationships'), steps(['effective communication', 'negotiation skills', 'empathy', 'assertiveness'], 160, 225, dy=80, s=48, colors=[BL, GR, PK, Y]), clear=True),
        B('Effective communication: speak clearly and politely, listen carefully and ask questions. Negotiation: discuss, give a little, take a little and reach an agreement both sides accept. Empathy: put yourself in the other person\'s shoes. Assertiveness: say what you think firmly and politely, without hurting anyone.', head('The skills'), TBL([['skill', 'what you do'], ['communication', 'speak clearly, listen well'], ['negotiation', 'give and take; agree'], ['empathy', 'understand feelings'], ['assertiveness', 'firm but polite']], 150, 175, 290, 62, s=30, cws=[420, 700]), clear=True),
    ])
    b = board('Barriers to harmony', [
        B('Barriers to harmonious relationships are things that damage trust and respect. They include poor communication, jealousy, selfishness, gossip, bullying, peer pressure, stereotypes, dishonesty and differences in opinion handled badly.', head('What gets in the way'), steps(['poor communication; gossip', 'jealousy and selfishness', 'bullying; peer pressure', 'dishonesty; stereotypes'], 160, 225, dy=80, s=46, colors=[RD, OR, PK, BL]), clear=True),
    ])
    c = board('Overcoming the barriers', [
        B('Strategies to overcome barriers: talk openly and politely, listen to understand, apologise and forgive, be honest, respect differences, say no firmly to peer pressure, and ask a teacher, parent or counsellor for help when needed.', head('Strategies'), steps(['talk openly; listen to understand', 'apologise and forgive', 'respect differences; be honest', 'say no firmly; ask for help'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, OR]), clear=True),
        B('Role play shows how it works. If a friend spreads a rumour about you, stay calm, speak assertively: I feel hurt when you say things that are not true. Listen to their reason, negotiate a way forward and rebuild trust.', head('Role play'), steps(['stay calm', 'speak assertively', 'listen and show empathy', 'negotiate and rebuild trust'], 160, 225, dy=80, s=46, colors=[BL, GR, PK, Y]), clear=True),
    ])
    d = board('Why relationships matter', [
        B('Healthy relationships bring peace, cooperation and support. People work together, share, help each other in times of need and feel safe. They are the foundation of strong families, schools and communities.', head('The need'), steps(['peace and cooperation', 'support in times of need', 'a feeling of safety', 'strong communities'], 160, 225, dy=80, s=48, colors=[GR, BL, Y, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each skill to what it means', [('Effective communication', 'Speak clearly and listen well'), ('Negotiation', 'Give and take to reach agreement'), ('Empathy', 'Understand how others feel'), ('Assertiveness', 'Say what you think firmly and politely')])],
            't2': [SORT('Does it build or damage a relationship?', [('b', 'Builds'), ('d', 'Damages')], [('Honesty', 'b'), ('Gossip', 'd'), ('Bullying', 'd'), ('Listening carefully', 'b'), ('Jealousy', 'd')])],
            't3': [SCEN('Peer pressure', 'Your friends want you to skip class. What is the assertive thing to do?', ('Politely but firmly say no and explain why', 'Correct! Assertiveness respects yourself and others.'), [('Go along so they stay friends', 'Giving in is not assertive.'), ('Insult them', 'Assertiveness is firm but polite.')]),
                   ACT('Role play', 'Role play a scenario that shows communication, negotiation, empathy and assertiveness.', ['Choose a conflict, such as a borrowed item not returned.', 'Show each skill in turn.', 'Discuss what worked.'])],
            't4': [ACT('Class report', 'Write a short report on why healthy relationships matter.', ['Watch or recall a story of a good relationship.', 'List three benefits to the community.', 'Share your report.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How can we sustain healthy relationships in the community?', TB(['Skill', 'Meaning'], ['Effective communication', 'Speak clearly, listen well'], ['Negotiation', 'Give and take to agree'], ['Empathy', 'Understand feelings'], ['Assertiveness', 'Firm but polite']), kiq=True)]
    EX['t1'] = [('Name three skills that sustain healthy relationships. (3 marks)', 'Communication, empathy, negotiation.')]
    RV['t2'] = [Q('What are the barriers to harmonious relationships?', UL('Poor communication and <b>gossip</b>.', '<b>Jealousy</b> and selfishness.', '<b>Bullying</b> and peer pressure.', 'Dishonesty and stereotypes.'))]
    EX['t2'] = [('State two barriers to harmonious relationships. (2 marks)', 'Gossip and bullying.')]
    RV['t3'] = [Q('What strategies overcome barriers to healthy relationships?', UL('Talk openly and <b>listen</b> to understand.', '<b>Apologise</b> and forgive.', 'Be honest and respect differences.', 'Say <b>no</b> firmly to peer pressure; ask for help.'))]
    EX['t3'] = [('Give two strategies to overcome barriers. (2 marks)', 'Listen to understand; apologise and forgive.')]
    RV['t4'] = [Q('Why do we need healthy relationships in the community?', UL('They bring <b>peace and cooperation</b>.', 'They give <b>support</b> in times of need.', 'They make families and communities <b>strong</b>.'))]
    EX['t4'] = [('Why are healthy relationships important? (2 marks)', 'They bring peace and give support.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Assertiveness means:', 'Saying what you think firmly and politely', ['Being rude', 'Staying silent always', 'Giving in']), mcq(T[0], 'Empathy is:', 'Understanding how others feel', ['Being jealous', 'Arguing', 'Gossip']), tf(T[0], 'Negotiation involves give and take.', True)]
    Q_['t2'] = [mcq(T[1], 'A barrier to healthy relationships is:', 'Gossip', ['Honesty', 'Respect', 'Listening']), tf(T[1], 'Bullying damages relationships.', True)]
    Q_['t3'] = [mcq(T[2], 'To overcome a barrier we should:', 'Talk openly and listen', ['Gossip', 'Fight', 'Ignore everyone']), tf(T[2], 'Saying sorry can rebuild trust.', True)]
    Q_['t4'] = [mcq(T[3], 'Healthy relationships bring:', 'Peace and cooperation', ['Conflict', 'Fear', 'Loneliness']), tf(T[3], 'Healthy relationships make communities strong.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Understanding how others feel', 'empathy'), ('Saying what you think firmly and politely', 'assertiveness'), ('Giving and taking to agree', 'negotiation'), ('Speaking clearly and listening well', 'communication')], hero='baraka')
