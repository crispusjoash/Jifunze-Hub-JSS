"""Grade 9 Creative Arts and Sports 2.12 Kenyan Indigenous Games (optional): board games (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-12', 'Kenyan Indigenous Games (optional)'
KIQ = ['How do indigenous board games enhance mental relaxation?', 'Why are board games considered indigenous?']
OUT = [('a', 'Identify types of indigenous board games played in Kenya'), ('b', 'Perform different indigenous board games'), ('c', 'Perform indigenous board games to background music for enjoyment'), ('d', 'Appreciate the role played by indigenous board games for mental health')]
GLOSS = [('Indigenous', 'Belonging to a place and its people from long ago, handed down through generations.'), ('Board game', 'A game played on a marked board or on the ground with pieces, stones or seeds.'), ('Bao', 'A well-known board game of the Swahili coast, played with seeds or stones in rows of pits.'), ('Shisima', 'A Luhya board game of Western Kenya played with three pieces each on an eight-point board.'),
         ('Strategy', 'A plan for how to win.'), ('Mental relaxation', 'Calming the mind and relieving stress.'), ('Fair play', 'Playing by the rules and being honest and respectful.'), ('Turn', 'Your chance to make a move before it passes to the other player.')]

def shisima(cx=400, cy=320, r=150):
    pts = POLYGON(cx, cy, r, 8, -90); o = [LN(pts[i], pts[(i + 1) % 8], WH, width=4) for i in range(8)] + [LN((cx, cy), p, GY, width=3) for p in pts] + [CI(cx, cy, 14, Y)]
    for i, p in enumerate(pts): o.append(CI(p[0], p[1], 11, WH, fill=(BL if i in (0, 1, 7) else OR if i in (3, 4, 5) else None)))
    return o + [W('centre = nyonyi', cx, cy + 52, s=30, c=Y, k='center')]

def bao(x=110, y=210, w=900, rows=2, cols=8):
    o = [BX(x, y, w, 40 + rows * 70, '#c9a86b')]
    for r in range(rows):
        for c in range(cols): o.append(CI(x + 60 + c * (w - 120) / (cols - 1), y + 55 + r * 70, 26, WH, fill='#6b4f2a'))
    return o

def notes():
    a = board('Indigenous board games', [
        B('An indigenous board game belongs to a place and its people, and has been played there for generations. Board games are played on a marked board, or on lines drawn on the ground, with pieces, stones or seeds. They are cheap and need little space.', head('What are they?'), steps(['belong to the people and place', 'handed down through generations', 'played on a board or on the ground', 'stones, seeds or pieces'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Bao is a well-known game of the Swahili coast. It is played on a board with rows of pits, with seeds or stones that players pick up and sow one by one into the pits, and capture from the opponent. It needs counting and planning.', head('Bao'), *bao(), W('rows of pits, seeds sown one by one', 560, 440, s=38, c=Y, k='center'), clear=True),
        B('Shisima is a game of the Luhya people of Western Kenya. The board is an eight-pointed shape with a centre. Each player has three pieces, and tries to line them up through the centre. The centre is called the nyonyi, the water insect.', head('Shisima'), *shisima(), steps(['8 points and a centre', '3 pieces each', '3 in a line wins'], 720, 240, dy=80, s=36, colors=[BL, GR, OR]), clear=True),
        B('Other mancala-type games are played in many parts of Kenya and Africa, using pits in the ground or on a board with seeds. When we watch these games we notice skills such as counting, planning ahead, concentration, patience and fair play.', head('Skills in the games'), steps(['counting and mental maths', 'strategy: planning ahead', 'concentration and patience', 'fair play and respect'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    b = board('Playing the games', [
        B('Playing Shisima. Each player puts three pieces on the points on their side. Players take turns to move one piece to a neighbouring empty point along a line, including the centre. You win when your three pieces are in a line through the centre.', head('Shisima rules'), *shisima(), steps(['3 pieces each', 'one move per turn', 'win: 3 in a line'], 720, 240, dy=90, s=38, colors=[BL, GR, OR]), clear=True),
        B('Playing Bao and other pit games. Players take turns to pick up the seeds from a pit and sow them one by one into the next pits. Captured seeds go to the capturer. The player with more seeds when no moves remain wins. Count carefully.', head('Pit games'), steps(['take turns', 'pick up and sow seeds one by one', 'capture opponent\'s seeds by the rules', 'count carefully'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Safety and fair play. Sit comfortably, in a space free of hazards, keep small seeds and stones away from small children, and wash your hands after play. Follow the rules, take turns, do not cheat, and do not bet. Congratulate the winner.', head('Safety and fair play'), steps(['sit safely, wash hands after', 'keep small seeds from small children', 'follow the rules, no cheating', 'no betting, congratulate the winner'], 200, 225, dy=80, s=44, colors=[RD, OR, GR, BL]), clear=True),
    ])
    c = board('Games with music', [
        B('Many indigenous games are played with songs and rhythm. Background music adds fun and helps us to keep a steady pace. A rhythm can mark each turn, such as a clap or a drum beat, and a song can be sung between moves.', head('Music and games'), steps(['songs and rhythm add fun', 'a beat to mark each turn', 'clap or drum between moves'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Choose music that is calm and not too loud, so that players can think. Play a short rhythm on a drum or with claps, take a move on each beat, and sing together. Use a digital device to play music only at a safe volume.', head('Playing with background music'), steps(['calm music, not too loud', 'a move on each beat', 'sing or clap together', 'safe volume on devices'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Games and mental health', [
        B('Board games help the mind to relax and relieve stress, because we focus on the game and forget our worries. They also exercise the brain through counting and planning, build friendships, and keep us busy in a healthy way.', head('Mental relaxation'), steps(['relax and relieve stress', 'exercise the brain', 'build friendships', 'healthy way to spend time'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Board games are called indigenous because they come from our communities, were made with local materials, such as stones, seeds and lines in the sand, and carry our culture. Keeping them alive helps us respect and value our heritage.', head('Why indigenous?'), steps(['from our communities', 'local materials: stones, seeds', 'carry our culture', 'keep our heritage alive'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each game to a fact about it', [('Bao', 'Pits and seeds on the Swahili coast'), ('Shisima', 'Luhya game: three pieces each on an eight-point board'), ('Indigenous game', 'Belongs to the people and place, handed down'), ('Nyonyi', 'The centre of the Shisima board')]),
                   SORT('Which skill do board games build?', [('y', 'Built by board games'), ('n', 'Not built by board games')], [('Counting and mental maths', 'y'), ('Planning ahead (strategy)', 'y'), ('Concentration and patience', 'y'), ('Running speed', 'n'), ('Swimming', 'n')])],
            't2': [ORDER('Put the steps of a Shisima game in order', ['Each player places three pieces on their side', 'Take turns to move one piece along a line', 'Move to a neighbouring empty point', 'Try to line up three pieces through the centre', 'The player who lines up three wins']),
                   SCEN('Fair play', 'During a board game you see your opponent look away. You could secretly move a stone. What should you do?', ('Not cheat: play by the rules and be honest', 'Correct! Fair play and honesty are part of the game.'), [('Move the stone quickly', 'Cheating spoils the game.'), ('Stop playing and go away', 'You can keep playing honestly.')]),
                   ACT('Play Shisima', 'Play Shisima in pairs.', ['Draw an eight-point board on paper or the ground.', 'Take three different stones each and set them on your side.', 'Take turns to move one piece to an empty neighbouring point.', 'Try to line up three through the centre and play again.'], 'Keep small stones from small children and wash your hands afterwards.')],
            't3': [SORT('Does it help the game with music?', [('y', 'Helps'), ('n', 'Does not help')], [('A steady drum beat for each turn', 'y'), ('Calm songs between moves', 'y'), ('Clapping together', 'y'), ('Very loud shouting', 'n'), ('Music so loud nobody can think', 'n')]),
                   ACT('Games with rhythm', 'Play a board game with background music.', ['Choose a calm song or a rhythm to clap.', 'Make one move on each beat.', 'Sing together between moves.', 'Keep the sound at a safe volume.'], 'Use music at a safe volume.')],
            't4': [SCEN('Stressed before exams', 'A friend feels very stressed before exams. How can an indigenous board game help?', ('It can help them relax and focus, and gives time with friends', 'Correct! Board games relieve stress and build friendships.'), [('It cannot help at all', 'Games can relax the mind.'), ('They should play all night', 'Balance is important: rest and study too.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Why are board games considered indigenous, and which are played in Kenya?', TB(['Game', 'About it'], ['Bao', 'Swahili coast; seeds or stones sown one by one in rows of pits'], ['Shisima', 'Luhya; three pieces each on an eight-point board with a centre (nyonyi)'], ['Other mancala-type games', 'Pits and seeds, played across Kenya and Africa']), P('They are <b>indigenous</b> because they come from our communities, use <b>local materials</b> (stones, seeds, lines in the sand) and carry our culture.'), kiq=True)]
    EX['t1'] = [('Name two indigenous board games played in Kenya. (2 marks)', 'Bao and Shisima.')]
    RV['t2'] = [Q('How are indigenous board games performed safely?', OL('Learn and agree on the <b>rules</b>.', 'Take <b>turns</b> and count carefully.', 'Play <b>fairly</b>: no cheating, no betting.', 'Sit safely, keep small seeds away from small children, <b>wash hands</b> afterwards.'))]
    EX['t2'] = [('State how a player wins at Shisima. (2 marks)', 'By lining up three pieces in a line through the centre.')]
    RV['t3'] = [Q('How do we play board games with background music?', UL('Choose <b>calm music</b>, not too loud.', 'Make a move on each <b>beat</b>; clap, drum or sing between moves.', 'Keep a <b>safe volume</b> on digital devices.'))]
    EX['t3'] = [('Give one way music can be used in a board game. (1 mark)', 'A drum beat marking each turn.')]
    RV['t4'] = [Q('How do indigenous board games enhance mental relaxation and health?', UL('They help us <b>relax</b> and relieve stress.', 'They <b>exercise the brain</b> through counting and planning.', 'They build <b>friendships</b> and keep our <b>heritage</b> alive.'), kiq=True)]
    EX['t4'] = [('State two ways board games support mental health. (2 marks)', 'They relieve stress; they build friendships.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Shisima is a game of the:', 'Luhya', ['Maasai only', 'Chess clubs', 'Olympics']), mcq(T[0], 'Bao is played with:', 'Seeds or stones in pits', ['A football', 'A racket', 'Paint']), mcq(T[0], 'Indigenous means:', 'Belonging to the people and place', ['Brought from space', 'New and invented yesterday', 'Made only of plastic']), tf(T[0], 'Board games can be played with seeds and stones.', True)]
    Q_['t2'] = [mcq(T[1], 'In Shisima each player has:', 'Three pieces', ['One piece', 'Ten pieces', 'No pieces']), mcq(T[1], 'To win Shisima you line up three pieces:', 'Through the centre', ['At the edge only', 'Behind the board', 'On the table']), tf(T[1], 'We should not cheat in games.', True), tf(T[1], 'We should bet money on games.', False, wrong='Betting is not part of fair play.')]
    Q_['t3'] = [mcq(T[2], 'The best background music for board games is:', 'Calm and not too loud', ['As loud as possible', 'Frightening', 'None allowed']), tf(T[2], 'A steady beat can mark each turn.', True)]
    Q_['t4'] = [mcq(T[3], 'Board games help the mind to:', 'Relax', ['Panic', 'Sleep all day', 'Stop thinking for ever']), tf(T[3], 'Board games can build friendships.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Belonging to a place and its people', 'indigenous'), ('A Luhya game with three pieces each', 'shisima'), ('A Swahili coast game of pits and seeds', 'bao'), ('A plan for winning', 'strategy')], hero='baraka')
