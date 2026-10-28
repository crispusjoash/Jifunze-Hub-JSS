"""Grade 9 Creative Arts and Sports 2.5 Rugby (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-5', 'Rugby'
KIQ = ['What are the best ways to advance a ball in Rugby?']
OUT = [('a', 'Distinguish passes in Rugby'), ('b', 'Perform passing skills in Rugby'), ('c', 'Perform kick techniques in Rugby'), ('d', 'Value own and others efforts in applying passing and kicking skills for enjoyment')]
GLOSS = [('Pass', 'Moving the ball to a team mate by hand.'), ('Spin pass', 'A long pass in which the ball spins like a bullet, so it travels far and straight.'), ('Pop pass', 'A short, quick pass, flicked up to a team mate right beside you.'), ('Basic pass', 'The standard pass: swing the ball across the body and release it to the receiver\'s chest.'),
         ('Place kick', 'A kick at a ball set on the ground or on a tee, used for goals and restarts.'), ('Drop kick', 'A kick in which the ball is dropped and kicked just as it bounces.'), ('Forward pass', 'A pass that moves ahead of the passer, which is not allowed in Rugby.'), ('Touch rugby', 'A safe modified game in which a touch with the hands replaces the tackle.')]

def pitch(x=90, y=170, w=1100, h=300):
    o = [BX(x, y, w, h, WH), LN((x + w * 0.5, y), (x + w * 0.5, y + h), GY), LN((x + w * 0.1, y), (x + w * 0.1, y + h), GY), LN((x + w * 0.9, y), (x + w * 0.9, y + h), GY)]
    for px in (x + w * 0.1, x + w * 0.9):
        o += [LN((px, y + h * 0.4), (px, y + h * 0.6), Y, width=6)]
    return o

def notes():
    a = board('Passes in Rugby', [
        B('In Rugby the ball is advanced by running with it, by passing it and by kicking it. A pass moves the ball to a team mate by hand, and it must never go forward. Three passes to learn are the basic pass, the spin pass and the pop pass.', head('Moving the ball'), steps(['run with the ball', 'pass: never forward', 'kick', 'three passes: basic, spin, pop'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('The basic pass is the standard pass. Hold the ball in both hands, swing it across your body and release it towards the receiver\'s chest, following through with your hands to the target. It is used over short and medium distances.', head('Basic pass'), STICK(330, 330, 110, 0, -25, 35, (-12, -12), (12, 12), ball=(380, 240, 22)), STICK(790, 330, 110, 0, -30, -15, (-12, -12), (12, 12)), AR((420, 235), (730, 235), OR), W('to the chest', 640, 195, s=40, c=Y, k='center'), GROUND(100, 1000, 430), W('swing across, release to chest', 640, 470, s=36, c=GR, k='center'), clear=True),
        B('The spin pass is a long pass. Hold the ball with your fingers along the laces, and twist your wrists as you release so that the ball spins like a bullet. It flies straight and far, but needs practice.', head('Spin pass'), steps(['fingers along the laces', 'twist the wrists on release', 'the ball spins and flies far', 'long and fast'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('The pop pass is a short, quick pass. The receiver runs right beside you, and you flick the ball upward with your hands to them. It is used in close play to keep the ball moving.', head('Pop pass'), steps(['short distance, close support', 'flick the ball up with both hands', 'quick: no big swing'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
    ])
    b = board('Performing passes', [
        B('Practise passing in pairs, standing a few steps apart, and then while jogging. Always pass sideways or backwards. Face your partner, call their name, watch the ball into your hands, and give a good target.', head('Pair practice'), steps(['pairs, a few steps apart', 'then jogging', 'pass sideways or backwards', 'call, watch, give a target'], 200, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('In a line drill, players run in a line, the ball is passed along the line, and the line moves up the pitch. The ball always goes backwards relative to the direction of running. Repeat the drill for each type of pass.', head('Running line'), *pitch(), STICK(300, 330, 60, 0, -20, 20, (-12, -12), (12, 12)), STICK(420, 330, 60, 0, -20, 20, (-12, -12), (12, 12)), STICK(540, 330, 60, 0, -20, 20, (-12, -12), (12, 12)), STICK(660, 330, 60, 0, -20, 20, (-12, -12), (12, 12)), AR((300, 275), (680, 275), OR), W('direction of attack', 480, 215, s=34, c=Y, k='center'), W('ball goes backwards', 480, 445, s=34, c=GR, k='center'), clear=True),
        B('Safety first. Warm up well, use a soft ball at first, wear a mouth guard and suitable shoes, and play on soft ground. Respect the rules and your team mates. Practise passing before any contact.', head('Safety'), steps(['warm up, soft ball at first', 'mouth guard and shoes', 'soft ground', 'follow the rules'], 200, 225, dy=80, s=48, colors=[RD, OR, GR, BL]), clear=True),
    ])
    c = board('Kicking in Rugby', [
        B('There are two kicks to learn: the place kick and the drop kick. The place kick is used for goal kicks and restarts, with the ball set on the ground. The drop kick is used to restart play, and in some situations to score.', head('Two kicks'), W('PLACE KICK', 330, 220, s=54, c=Y, k='center'), W('ball set on the ground', 330, 300, s=38, c=BL, k='center'), W('DROP KICK', 950, 220, s=54, c=Y, k='center'), W('ball dropped, kicked on the bounce', 950, 300, s=34, c=GR, k='center'), clear=True),
        B('Place kick steps: set the ball on a tee or the ground, step back and aside, look at the target, run in, plant your non-kicking foot beside the ball, and strike the ball with the top of your kicking foot, following through.', head('Place kick'), steps(['set the ball, look at the target', 'step back and aside, run in', 'plant the other foot beside the ball', 'strike, follow through'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Drop kick steps: hold the ball in both hands, drop it pointing slightly forward so it bounces on its point, and kick it at the moment it rises from the ground, with the top of the foot. Keep your eye on the ball and follow through.', head('Drop kick'), steps(['hold with both hands', 'drop the ball point down', 'kick just as it bounces up', 'eyes on the ball, follow through'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Play a modified game, such as touch Rugby, to use your skills. A touch with two hands replaces the tackle. Pass backwards, kick only when allowed, and respect the rules and the referee. Safety comes first.', head('Modified game'), *pitch(), W('touch Rugby', 640, 330, s=60, c=Y, k='center'), W('safe, fun and fair', 640, 400, s=44, c=GR, k='center'), clear=True),
    ])
    d = board('Valuing effort', [
        B('Rugby is a team sport, and every player\'s effort counts. Praise good passes and good kicks, encourage players who miss, and play fairly for fun. Playing games also keeps our bodies fit and helps prevent lifestyle diseases.', head('Value effort'), steps(['praise good effort', 'encourage players who miss', 'play fairly and enjoy', 'stay fit and healthy'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each pass to its description', [('Basic pass', 'Swing across the body, release to the chest'), ('Spin pass', 'Long pass with a spinning ball'), ('Pop pass', 'Short quick flick to a player beside you'), ('Forward pass', 'Not allowed in Rugby')]),
                   SORT('Is it a short pass or a long pass?', [('s', 'Short pass'), ('l', 'Long pass')], [('Pop pass', 's'), ('Spin pass', 'l'), ('Flick up to a close player', 's'), ('Fingers along the laces, wrist twist', 'l')])],
            't2': [ORDER('Put the steps of a basic pass in order', ['Hold the ball in both hands', 'Face the receiver and look at them', 'Swing the ball across the body', 'Release towards the chest', 'Follow through to the target']),
                   SCEN('Which way?', 'Your team is attacking towards the right. Your team mate is on your right, a few steps ahead. Can you pass the ball to them?', ('No: that is a forward pass, so pass sideways or backwards', 'Correct! A pass must never go forward in Rugby.'), [('Yes, forward is faster', 'A forward pass is against the rules.'), ('Yes, if the referee looks away', 'Rules and fair play always apply.')]),
                   ACT('Passing drill', 'Practise the three passes.', ['Warm up and stretch your arms, legs and back.', 'Practise the basic pass in pairs, then jogging.', 'Try the spin pass and pop pass, each five times.', 'Give your partner feedback.'], 'Use a soft ball, a mouth guard and soft ground.')],
            't3': [SORT('Is it a place kick or a drop kick?', [('p', 'Place kick'), ('d', 'Drop kick')], [('The ball is set on a tee', 'p'), ('The ball is dropped and kicked on the bounce', 'd'), ('Plant the other foot beside the ball', 'p'), ('Drop it with the point down', 'd')]),
                   ORDER('Put the steps of a place kick in order', ['Set the ball on the ground or a tee', 'Look at the target and step back', 'Run in and plant your non-kicking foot', 'Strike with the top of the foot', 'Follow through']),
                   ACT('Kicking practice', 'Practise the place kick and drop kick.', ['Warm up your legs.', 'Practise ten place kicks at a target.', 'Practise the drop kick, kicking as the ball bounces.', 'Play a short touch Rugby game using your skills.'], 'Touch replaces the tackle. Kick away from other players.')],
            't4': [SCEN('A missed kick', 'A team mate misses an easy kick and feels sad. What should you do?', ('Encourage them and say they will get the next one', 'Correct! Valuing effort builds the team.'), [('Laugh at the miss', 'That is unkind.'), ('Tell them to leave the team', 'Everyone learns by trying.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the passes in Rugby, and how do we advance the ball?', TB(['Pass', 'How it is done', 'Used for'], ['Basic pass', 'Swing across the body, release to the chest', 'Short and medium distance'], ['Spin pass', 'Fingers along the laces, wrists twist, ball spins', 'Long distance'], ['Pop pass', 'Quick flick up to a player beside you', 'Close play']), P('We advance the ball by <b>running, passing and kicking</b>. A pass must <b>never go forward</b>.'), kiq=True)]
    EX['t1'] = [('Name three passes in Rugby. (3 marks)', 'Basic pass, spin pass and pop pass.')]
    RV['t2'] = [Q('How do we perform passing skills safely?', OL('Warm up; use a soft ball at first.', 'Practise in pairs, then jogging.', 'Pass sideways or backwards, never forward.', 'Call, watch the ball into your hands and give a target.'), UL('Wear a <b>mouth guard</b> and shoes; play on <b>soft ground</b>.'))]
    EX['t2'] = [('Describe how to make a basic pass. (3 marks)', 'Hold with both hands, swing across the body, release to the receivers chest, follow through.')]
    RV['t3'] = [Q('How are the place kick and drop kick performed?', TB(['Kick', 'Steps'], ['Place kick', 'Set the ball; step back; run in; plant the other foot beside it; strike with the top of the foot; follow through'], ['Drop kick', 'Hold with both hands; drop it point down; kick as it bounces up; eyes on the ball; follow through']), P('Use the skills in a <b>modified game</b> such as touch Rugby, with the rules and safety observed.'))]
    EX['t3'] = [('Differentiate a place kick from a drop kick. (2 marks)', 'A place kick is taken with the ball set on the ground; a drop kick is made as a dropped ball bounces.')]
    RV['t4'] = [Q('Why do we value own and others efforts in Rugby?', UL('It builds <b>teamwork</b> and enjoyment.', 'Encouragement helps players <b>improve</b>.', 'Playing keeps us <b>fit</b> and helps prevent lifestyle diseases.'))]
    EX['t4'] = [('State one benefit of playing Rugby for fun. (1 mark)', 'It keeps the body fit.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A pass in Rugby must go:', 'Sideways or backwards', ['Forward', 'Only upwards', 'Only to the referee']), mcq(T[0], 'The long pass in which the ball spins is the:', 'Spin pass', ['Pop pass', 'Basic pass', 'Drop kick']), mcq(T[0], 'A short, quick flick to a close player is the:', 'Pop pass', ['Spin pass', 'Place kick', 'Drop kick']), tf(T[0], 'A forward pass is allowed in Rugby.', False, wrong='Passes must go sideways or backwards.')]
    Q_['t2'] = [mcq(T[1], 'In a basic pass we release the ball to the receivers:', 'Chest', ['Feet', 'Head', 'Back']), mcq(T[1], 'Before passing practice we should:', 'Warm up', ['Skip warming up', 'Run on rough ground', 'Remove our shoes']), tf(T[1], 'A mouth guard helps keep players safe.', True)]
    Q_['t3'] = [mcq(T[2], 'A drop kick is kicked:', 'As the ball bounces', ['While it is in the air only', 'Without looking', 'With the hands']), mcq(T[2], 'A place kick is taken with the ball:', 'Set on the ground or a tee', ['Dropped from the head', 'Thrown to a partner', 'Held by the referee']), mcq(T[2], 'In touch Rugby a touch replaces the:', 'Tackle', ['Pass', 'Kick', 'Referee']), tf(T[2], 'We follow through after kicking.', True)]
    Q_['t4'] = [mcq(T[3], 'When a team mate fails, we should:', 'Encourage them', ['Laugh at them', 'Ignore them', 'Take their place']), tf(T[3], 'Playing games helps keep us fit.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A long pass in which the ball spins', 'spin pass'), ('A short quick flick pass', 'pop pass'), ('A kick at a ball set on the ground', 'place kick'), ('A pass ahead of the passer', 'forward pass')], hero='amani')
