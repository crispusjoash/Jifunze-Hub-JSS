"""Code-drawn boards for Grade 8 Creative Arts and Sports: courts, staff notation, strokes, dance formations, figure drawing, play and craft steps.
Every function returns a finished board (autofit keeps it on the board).  Coordinates are board units; figures stay within 1220 x 370."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathdraw import *
from mathboard import OV, PG, CI, ARC

def stick(cx, top, s=1.0, la=-25, ra=25, ll=-12, rl=12, col=WH, hc=None):
    """a stick figure; limb angles are degrees from straight down (positive swings right on the screen)"""
    hr = 18 * s; neck = (cx, top + 2 * hr); hip = (cx, neck[1] + 70 * s); sh = (cx, neck[1] + 8 * s)
    def limb(p, a, L): return (p[0] + L * math.sin(math.radians(a)), p[1] + L * math.cos(math.radians(a)))
    return [CI(cx, top + hr, hr, hc or col), LN(neck, hip, col), LN(sh, limb(sh, la, 55 * s), col), LN(sh, limb(sh, ra, 55 * s), col), LN(hip, limb(hip, ll, 80 * s), col), LN(hip, limb(hip, rl, 80 * s), col)]

def ball(p, r=14, col=OR): return CI(p[0], p[1], r, col, col)

# ------------------------------------------------------------ 1.1 / 1.2 foundations
def storyboard():
    x0, y0 = 120, 150
    fr = [(x0 + i * 330, y0) for i in range(3)]
    return autofit(seq('Making a photographic storyboard', [
        ('Step 1. Choose a firm board or card and mark a frame for the storyboard. A storyboard tells a story with pictures, one picture in each panel.', [BX(x0 - 20, y0 - 20, 1020, 280, WH)]),
        ('Step 2. Prepare the surface by painting it: splatter paint with a brush, or wash it with thin colour. Let it dry completely.', [BX(fr[0][0], y0, 300, 240, BL), BX(fr[1][0], y0, 300, 240, GR), BX(fr[2][0], y0, 300, 240, OR)]),
        ('Step 3. Collect pictures of Creative Arts and Sports activities and cut them out carefully. Sort them in the order of your story: roles, events, effects.', [W('sing', fr[0][0] + 150, y0 + 130, s=40, c=Y, k='center'), W('run', fr[1][0] + 150, y0 + 130, s=40, c=Y, k='center'), W('play', fr[2][0] + 150, y0 + 130, s=40, c=Y, k='center')]),
        ('Step 4. Paste each picture in its panel and write a short caption: cohesion, identity, health, entertainment, employment. Decorate the edges with found beads.', [W('Panel 1', fr[0][0] + 150, y0 + 40, s=30, c=PK, k='center'), W('Panel 2', fr[1][0] + 150, y0 + 40, s=30, c=PK, k='center'), W('Panel 3', fr[2][0] + 150, y0 + 40, s=30, c=PK, k='center'), DT(fr[0][0] + 20, y0 + 220, PK, 6), DT(fr[1][0] + 20, y0 + 220, PK, 6), DT(fr[2][0] + 20, y0 + 220, PK, 6)]),
        ('Step 5. Display the storyboard in class, look at each other\'s work and give kind feedback on the story, the neatness and the use of colour.', [W('Display and feedback', 640, 450, s=38, c=GR, k='center')])]))

def roles_map():
    c = (640, 300)
    soc = ['cohesion', 'identity', 'culture', 'health', 'citizenship', 'patriotism', 'entertainment']
    steps = [('Creative Arts and Sports play many roles in society. We place the subject in the centre and add the roles around it.', [CI(c[0], c[1], 70, PU, PU), W('Arts and', c[0], c[1] - 6, s=28, c=WH, k='center'), W('Sports', c[0], c[1] + 28, s=28, c=WH, k='center')])]
    pts = [(160, 160), (160, 300), (160, 440), (640, 150), (1120, 160), (1120, 300), (1120, 440)]
    ops = []
    for t, p in zip(soc, pts): ops += [LN(c, p, BL), W(t, p[0], p[1], s=32, c=BL, k='center')]
    steps.append(('Social roles: cohesion (people unite), identity (who we are), culture preservation, health, citizenship, patriotism and entertainment.', ops))
    eco = [('poverty', (640, 460)), ('employment', (400, 470))]
    ops2 = []
    for t, p in eco: ops2 += [LN(c, p, OR), W(t, p[0], p[1], s=32, c=OR, k='center')]
    steps.append(('Economic roles: eradicating poverty by selling art, music and sports services, and creating employment for artists, coaches, referees and sellers.', ops2))
    return autofit(seq('Roles of Creative Arts and Sports', steps))

def proportion_dominance():
    return autofit(seq('Dominance and proportion in a picture', [
        ('Dominance means one part of a picture stands out more than the rest. It can be bigger, brighter or placed in the centre. Draw one large circle first.', [CI(500, 300, 110, OR, OR), W('dominant', 500, 440, s=34, c=OR, k='center')]),
        ('Now add smaller shapes around it. The eye goes first to the large orange circle, so it is the dominant part of the picture.', [CI(760, 230, 40, BL), CI(830, 340, 28, BL), CI(740, 400, 22, BL), CI(300, 200, 30, GR), CI(260, 360, 25, GR)]),
        ('Proportion is the size relationship between parts. On a human figure the whole body is about seven to eight heads tall. Draw eight equal sections on a tall box.', [BX(1000, 140, 70, 340, WH)] + [LN((1000, 140 + 340 / 8 * i), (1070, 140 + 340 / 8 * i), GY) for i in range(1, 8)]),
        ('If the head is too big or the legs are too short, the proportion looks wrong. Check the size of each part against the others as you sketch.', [W('1 head', 1130, 160, s=28, c=PK, k='center'), W('8 heads', 1130, 480, s=28, c=PK, k='center')])]))

def play_plot():
    p = [(200, 440), (380, 380), (560, 300), (720, 190), (880, 300), (1040, 420)]
    ops = [LN((160, 460), (1100, 460), WH)]
    steps = [('The elements of a play are theme, characters, plot, language and setting. The plot is the story line, shaped like a hill. Draw the base line.', ops)]
    names = ['beginning', 'problem', 'rising action', 'climax', 'falling action', 'resolution']
    for i in range(5): steps.append(('%s. %s.' % (names[i].capitalize() if i else 'The beginning', ['Introduces characters and setting', 'The problem or conflict starts', 'Tension builds as the characters struggle', 'The turning point: the most exciting moment', 'The problem begins to be solved'][i]), [AR(p[i], p[i + 1], [BL, GR, OR, PK, Y][i], width=5), W(names[i], p[i][0] + 10, p[i][1] + 44, s=28, c=[BL, GR, OR, PK, Y][i], k='center')]))
    steps.append(('The ending, or resolution, shows how the problem ends. Theme is the main message, characters are the people, language is the words they use, setting is the place and time.', [W(names[5], p[5][0], p[5][1] + 44, s=28, c=GR, k='center')]))
    return autofit(seq('Plot of a play', steps))

def agility_drill():
    cones = [(250, 420), (450, 270), (650, 420), (850, 270), (1050, 420)]
    ops = [PG([(c[0], c[1] - 24), (c[0] - 16, c[1]), (c[0] + 16, c[1])], OR, OR) for c in cones]
    steps = [('Agility is the ability to change direction quickly while keeping balance. A cone zigzag drill tests it. Set five cones in a zigzag, about two metres apart.', ops)]
    for i in range(4): steps.append(('Run around cone %d, staying low, pushing off the outside foot and turning quickly.' % (i + 1) if i else 'Start at the first cone and run to the second, keeping the knees bent.', [AR((cones[i][0] + 20, cones[i][1] - 20), (cones[i + 1][0] - 20, cones[i + 1][1] - 20), GR, width=4)]))
    steps.append(('Endurance is the ability to keep going for a long time, like jogging round a track. Time yourself on the drill, rest, and try to improve.', [W('agility = quick turns; endurance = keep going', 640, 480, s=34, c=Y, k='center')]))
    return autofit(seq('An agility drill', steps))

def heart_rate_card():
    return autofit(seq('Counting your pulse', [
        ('Heart rate is the number of heartbeats in one minute. Find your pulse with two fingers on the inside of the wrist or on the side of the neck.', [BX(440, 170, 400, 190, WH), W('wrist', 640, 150, s=34, c=PK, k='center'), CI(640, 260, 18, RD, RD), W('pulse here', 640, 330, s=30, c=RD, k='center')]),
        ('Count the beats for 15 seconds, then multiply by 4 to get beats per minute.', [W('beats in 15 s  x  4  =  beats per minute', 640, 420, s=40, c=Y, k='center')]),
        ('Example: 20 beats in 15 seconds is 20 x 4 = 80 beats per minute, a normal resting rate. After running it is higher, for example 35 x 4 = 140.', [W('20 x 4 = 80 at rest', 640, 465, s=34, c=GR, k='center')])]))

# ------------------------------------------------------------ music
LINES = [200, 236, 272, 308, 344]
def bass_staff(x0=140, x1=1100):
    return [LN((x0, y), (x1, y), WH) for y in LINES] + [W('bass clef', x0 + 70, 170, s=30, c=BL, k='center')]
BASS = {'G': 344, 'A': 326, 'B': 308, 'C': 290, 'D': 272, 'E': 254, 'F': 236, 'G2': 218, 'A2': 200}
def note(x, y, col=Y, filled=True, stem=True, up=True):
    o = [CI(x, y, 13, col, col if filled else None)]
    if stem: o.append(LN((x + 13, y), (x + 13, y - 70), col) if up else LN((x - 13, y), (x - 13, y + 70), col))
    return o

def bass_notes():
    names = ['G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A']; ys = [BASS[k] for k in ['G', 'A', 'B', 'C', 'D', 'E', 'F', 'G2', 'A2']]
    steps = [('Pitch is how high or low a sound is. We write pitch on the staff, five lines and four spaces. The bass staff has the bass clef at the start. Draw the five lines.', bass_staff()),
             ('The bottom line is G and the notes climb: G on the first line, A in the first space, B on the second line, C in the second space.', [ops for i in range(4) for ops in (note(260 + i * 90, ys[i], BL, True, False), W(names[i], 260 + i * 90, 405, s=32, c=BL, k='center'))]),
             ('Continue: D on the third line, E in the third space, F on the fourth line, G in the fourth space and A on the top line.', [ops for i in range(4, 9) for ops in (note(260 + i * 90, ys[i], GR, True, False), W(names[i], 260 + i * 90, 405, s=32, c=GR, k='center'))]),
             ('Middle C is written on a short extra line below the treble staff and above the bass staff, called a ledger line. Here it sits just above the top line of the bass staff.', [LN((1040, 164), (1095, 164), WH), note(1068, 164, PK, True, False), W('middle C', 1068, 130, s=28, c=PK, k='center')])]
    bd = seq('Notes on the bass staff', steps)
    return autofit(bd)

def note_values():
    xs = [220, 420, 620, 820, 1020]
    steps = [('Rhythm is shown by note values: how long each note lasts. We count in crotchet beats. Draw a semibreve first: an open oval with no stem. It lasts four beats.', [CI(xs[0], 260, 17, WH), W('semibreve', xs[0], 400, s=30, c=WH, k='center'), W('4 beats', xs[0], 440, s=30, c=Y, k='center')]),
             ('The minim is an open oval with a stem. It lasts two beats. The crotchet is a filled oval with a stem and lasts one beat.', [CI(xs[1], 290, 15, BL), LN((xs[1] + 15, 290), (xs[1] + 15, 210), BL), W('minim', xs[1], 400, s=30, c=BL, k='center'), W('2 beats', xs[1], 440, s=30, c=Y, k='center'), CI(xs[2], 290, 15, GR, GR), LN((xs[2] + 15, 290), (xs[2] + 15, 210), GR), W('crotchet', xs[2], 400, s=30, c=GR, k='center'), W('1 beat', xs[2], 440, s=30, c=Y, k='center')]),
             ('The quaver is a filled oval with a stem and one tail. It lasts half a beat. The semiquaver has two tails and lasts a quarter of a beat.', [CI(xs[3], 290, 15, OR, OR), LN((xs[3] + 15, 290), (xs[3] + 15, 210), OR), LN((xs[3] + 15, 210), (xs[3] + 40, 235), OR), W('quaver', xs[3], 400, s=30, c=OR, k='center'), W('1/2 beat', xs[3], 440, s=30, c=Y, k='center'), CI(xs[4], 290, 15, PK, PK), LN((xs[4] + 15, 290), (xs[4] + 15, 210), PK), LN((xs[4] + 15, 210), (xs[4] + 40, 235), PK), LN((xs[4] + 15, 225), (xs[4] + 40, 250), PK), W('semiquaver', xs[4], 400, s=30, c=PK, k='center'), W('1/4 beat', xs[4], 440, s=30, c=Y, k='center')])]
    return autofit(seq('Note values', steps))

def bars_34():
    x0 = 160
    steps = [('Three-four time means three crotchet beats in every bar. Draw four bars, each divided by a bar line. A bar is one box of beats.', [LN((x0, 300), (1120, 300), WH)] + [LN((x0 + i * 240, 240), (x0 + i * 240, 360), WH) for i in range(5)] + [W('3/4', 100, 330, s=50, c=BL, k='center')]),
             ('Bar one: three crotchets. We clap and say the French rhythm name, Ta, for each. Bar two: a minim and a crotchet, said Taa-aa, Ta.', [ops for i in range(3) for ops in (CI(x0 + 50 + i * 60, 310, 12, GR, GR), LN((x0 + 62 + i * 60, 310), (x0 + 62 + i * 60, 250), GR))] + [CI(x0 + 290, 310, 12, BL), LN((x0 + 302, 310), (x0 + 302, 250), BL), CI(x0 + 380, 310, 12, GR, GR), LN((x0 + 392, 310), (x0 + 392, 250), GR)]),
             ('Bar three: two pairs of quavers and a crotchet, said Ta-te, Ta-te, Ta. Bar four: a dotted minim, said Taa-aa-aa, which fills the whole bar.', [o for px in (x0 + 520, x0 + 590) for o in (CI(px, 310, 10, OR, OR), LN((px + 10, 310), (px + 10, 250), OR), CI(px + 36, 310, 10, OR, OR), LN((px + 46, 310), (px + 46, 250), OR), LN((px + 10, 250), (px + 46, 250), OR, width=5))] + [CI(x0 + 690, 310, 12, GR, GR), LN((x0 + 702, 310), (x0 + 702, 250), GR), CI(x0 + 800, 310, 12, PK), LN((x0 + 812, 310), (x0 + 812, 250), PK), CI(x0 + 840, 310, 4, PK, PK)]),
             ('Check each bar adds up to three beats: 1 + 1 + 1 = 3; 2 + 1 = 3; 1/2 + 1/2 + 1/2 + 1/2 + 1 = 3; and a dotted minim 2 + 1 = 3.', [W('count: 1 2 3 | 1 2 3 | 1 2 3 | 1 2 3', 640, 430, s=38, c=Y, k='center')])]
    return autofit(seq('Rhythm in 3/4 time', steps))

def treble_g_major():
    ys = [296, 278, 260, 242, 224, 206, 188, 170]
    tl = [188, 224, 260, 296, 332]
    line = lambda: [LN((140, y), (1100, y), WH) for y in tl] + [W('treble clef', 200, 150, s=30, c=BL, k='center')]
    pos = {'G': 296, 'A': 278, 'B': 260, 'C': 242, 'D': 224, 'E': 206, 'F#': 188, 'G2': 170}
    names = ['G', 'A', 'B', 'C', 'D', 'E', 'F#', 'G']
    steps = [('The scale of G major has eight notes: G, A, B, C, D, E, F sharp, G. Draw the treble staff and place the clef. The key signature of G major has one sharp, F sharp.', line() + [W('#', 250, 205, s=44, c=PK, k='center')]),
             ('Place the notes from G on the second line up the staff, one note on each line or space, keeping them evenly spaced.', [o for i, nm in enumerate(names) for o in (CI(320 + i * 90, ys[i], 12, GR, GR), W(nm, 320 + i * 90, 380, s=30, c=GR, k='center'))]),
             ('The pattern of tones (T) and semitones (S) in a major scale is T T S T T T S. The semitones fall between B and C, and between F sharp and G.', [W('T T S T T T S', 640, 440, s=40, c=Y, k='center')])]
    return autofit(seq('The scale of G major', steps))

def melody_phrase():
    steps = [('A melody is a tune made of notes of different pitch and length. A four-bar melody can be built as a question phrase and an answer phrase.', [BX(160, 220, 460, 120, BL), BX(660, 220, 460, 120, GR), W('question (bars 1-2)', 390, 190, s=32, c=BL, k='center'), W('answer (bars 3-4)', 890, 190, s=32, c=GR, k='center')]),
             ('The question phrase ends on a note that sounds unfinished, such as D. The answer phrase ends on the home note, G, so the tune sounds finished.', [W('ends on D', 390, 290, s=40, c=BL, k='center'), W('ends on G', 890, 290, s=40, c=GR, k='center')]),
             ('Make melodies interesting by exact repetition (the same phrase again), varied repetition (the same shape with a changed note) and contrast (a new idea).', [W('repeat', 300, 430, s=36, c=PK, k='center'), W('vary', 640, 430, s=36, c=OR, k='center'), W('contrast', 980, 430, s=36, c=Y, k='center')])]
    return autofit(seq('Question and answer phrases', steps))

def recorder_chart():
    holes = ['T', '1', '2', '3', '4', '5', '6', '7']
    notes = [('G', '11110000'), ('A', '11100000'), ('B', '11000000'), ("C'", '10100000'), ("D'", '00100000')]
    steps = [('The descant recorder has a thumb hole at the back and seven finger holes in front. Close a hole with a finger pad and the sound gets lower; open it and the sound gets higher.', [BX(150, 150, 70, 270, WH), W('mouthpiece', 185, 140, s=28, c=GY, k='center')] + [CI(185, 180 + i * 32, 12, WH) for i in range(8)] + [W(h, 250, 188 + i * 32, s=26, c=GY, k='center') for i, h in enumerate(holes)])]
    for k, (nm, code) in enumerate(notes):
        x = 420 + k * 170
        steps.append(('Note %s: black circles are covered holes and empty circles are open holes. Blow gently and keep the breath steady.' % nm, [BX(x - 35, 150, 70, 270, WH), W(nm, x, 140, s=40, c=Y, k='center')] + [CI(x, 180 + i * 32, 12, GR if code[i] == '1' else WH, GR if code[i] == '1' else None) for i in range(8)]))
    steps.append(('Practise G, A, B, then the higher C and D, tonguing each note with "tu". Sit tall, hold the recorder at an angle and use the finger pads, not the tips.', [W('posture, fingering, breath', 640, 446, s=34, c=PK, k='center')]))
    return autofit(seq('Fingering chart for the descant recorder', steps))

# ------------------------------------------------------------ dance
def dance_elements():
    return autofit(seq('Elements of dance', [
        ('Dance is made of four elements: body, action, space and time. The body is the dancer: head, arms, torso and legs, the whole instrument of dance.', stick(220, 160, 1.5, -40, 40, -15, 15, GR)),
        ('Action is what the body does: jumping, turning, stamping, swaying, clapping. Here the dancer jumps with arms raised and legs apart.', stick(520, 120, 1.5, -150, 150, -35, 35, BL)),
        ('Space is where the dance happens: the direction, the level (high, medium, low) and the pathway on the floor.', [AR((780, 400), (780, 180), OR, width=4), AR((780, 400), (950, 330), OR, width=4), AR((780, 400), (600, 330), OR, ctrl=(660, 420), width=4), W('space', 780, 470, s=32, c=OR, k='center')]),
        ('Time is the speed and rhythm of the movements: fast, slow, steady. Energy is how strong or soft they are. Keep time with the beat of the drum.', [W('| | | |  fast', 1050, 220, s=34, c=PK, k='center'), W('|   |   |  slow', 1050, 300, s=34, c=PK, k='center'), W('time', 1050, 370, s=32, c=PK, k='center')])]))

def folk_formations():
    c = (330, 300)
    import math as m
    circle = [DT(c[0] + 110 * m.cos(i * m.pi / 4), c[1] + 110 * m.sin(i * m.pi / 4), GR, 11) for i in range(8)]
    return autofit(seq('Folk dance formations', [
        ('A formation is the shape the dancers make on the floor. The circle is common in folk dances: dancers face the centre and move around, as in many community dances.', circle + [W('circle', c[0], c[1] + 160, s=32, c=GR, k='center')]),
        ('Two lines facing each other: men and women, or two groups, move forwards and backwards and answer each other with songs and steps.', [DT(620 + i * 50, 200, BL, 11) for i in range(5)] + [DT(620 + i * 50, 340, OR, 11) for i in range(5)] + [W('two lines', 740, 410, s=32, c=BL, k='center')]),
        ('A semicircle with a soloist: dancers stand in a curve and one dancer enters the middle, as in the jumping dance of the Maasai, adumu.', [DT(960 + 100 * m.cos(a), 300 - 100 * m.sin(a), PK, 11) for a in [m.pi * k / 6 for k in range(7)]] + [DT(960, 290, Y, 14), W('soloist', 960, 330, s=28, c=Y, k='center')])]))

def body_makeup():
    return autofit(seq('Body make-up with improvised paint', [
        ('Body make-up in folk dance shows identity and mood. Make safe paint from natural materials: chalk or clay mixed with a little water, or charcoal ground and mixed with oil. Test on the back of the hand.', [CI(420, 280, 100, WH), LN((420, 180), (420, 380), GY)]),
        ('Plan the design on paper first: lines on the cheeks, dots on the forehead, rings round the eyes. Use clean fingers or a soft brush.', [LN((350, 270), (390, 290), OR, width=6), LN((350, 300), (390, 320), OR, width=6), LN((450, 290), (490, 270), OR, width=6), LN((450, 320), (490, 300), OR, width=6), DT(420, 215, Y, 7), DT(400, 225, Y, 7), DT(440, 225, Y, 7)]),
        ('Keep the paint away from the eyes, mouth and cuts. Wash it off with soap and water after the performance, and never share brushes.', [W('safe, clean, removable', 800, 280, s=36, c=GR, k='center')])]))

# ------------------------------------------------------------ sports: courts and skills
def netball_court(x0=150, y0=160, sc=20):
    L, Wd = 30.5 * sc, 15.25 * sc
    th = [x0 + L / 3, x0 + 2 * L / 3]
    steps = [('A netball court is a rectangle 30.5 metres long and 15.25 metres wide. Draw it to a scale of 1 centimetre for each metre, then label the lines.', [BX(x0, y0, L, Wd, WH), W('30.5 m', x0 + L / 2, y0 - 16, s=30, c=Y, k='center'), W('15.25 m', x0 + L + 55, y0 + Wd / 2 + 60, s=30, c=Y)]),
             ('Divide the court into three equal thirds with two lines: the goal third, the centre third and the other goal third. Each third is about 10.17 metres.', [LN((th[0], y0), (th[0], y0 + Wd), BL), LN((th[1], y0), (th[1], y0 + Wd), BL)]),
             ('Mark the centre circle in the middle of the centre third. It is a small circle of 0.9 metres across where the game begins with a centre pass.', [CI(x0 + L / 2, y0 + Wd / 2, 10, PK)]),
             ('At each end draw the goal circle, a semicircle of radius 4.9 metres, and put the goal post at the middle of the goal line.', [ARC(x0, y0 + Wd / 2, 4.9 * sc, -math.pi / 2, math.pi / 2, GR), ARC(x0 + L, y0 + Wd / 2, 4.9 * sc, math.pi / 2, 3 * math.pi / 2, GR), LN((x0, y0 + Wd / 2), (x0 - 18, y0 + Wd / 2), OR, width=6), LN((x0 + L, y0 + Wd / 2), (x0 + L + 18, y0 + Wd / 2), OR, width=6)]),
             ('Seven players in each team have positions: GS, GA, WA, C, WD, GD and GK. Only the shooters, GS and GA, can score and only inside their goal circle.', [W('GS GA', x0 + 70, y0 + Wd / 2 + 30, s=24, c=GR, k='center'), W('WA C WD', x0 + L / 2, y0 + 30, s=24, c=OR, k='center'), W('GD GK', x0 + L - 70, y0 + Wd / 2 + 30, s=24, c=GR, k='center')])]
    return autofit(seq('The netball court', steps))

def netball_passes():
    return autofit(seq('Netball passes', [
        ('Chest pass: hold the ball with both hands at chest height, fingers spread. Step towards the receiver and push the ball straight out, extending the arms.', stick(200, 170, 1.4, 70, 70, -10, 18, BL) + [ball((330, 266)), AR((350, 266), (560, 266), BL, width=4)]),
        ('The ball travels flat and fast at chest height to the receiver, who calls and shows a clear target with both hands.', stick(660, 170, 1.4, -70, -70, -10, 10, GR) + [W('chest pass', 400, 440, s=34, c=BL, k='center')]),
        ('Overhead pass: raise the ball above the head with both hands, elbows slightly bent. Step forward and throw by snapping the wrists, releasing the ball above the head.', stick(840, 170, 1.4, 160, 160, -10, 18, OR) + [ball((905, 210)), AR((930, 205), (1180, 205), OR, width=4), W('overhead pass', 1040, 440, s=34, c=OR, k='center')])]))

def netball_footwork():
    return autofit(seq('Footwork in netball', [
        ('Landing: you may land on one foot or both feet together. If you land on one foot you may step with the other, but you must pass or shoot before the landing foot moves again.', stick(240, 200, 1.4, -20, 20, 0, 24, BL) + [AR((330, 300), (330, 420), PK, width=3), W('land and balance', 260, 470, s=30, c=PK, k='center')]),
        ('Pivoting: keep one foot fixed on the floor, the pivot foot, and turn on it with the other foot to protect the ball and find a free player. Lifting the pivot foot too early is a foul.', [CI(560, 440, 20, OR), ARC(560, 440, 60, math.pi, 2 * math.pi, OR), AR((510, 400), (500, 450), OR, width=4), W('pivot foot stays', 600, 490, s=28, c=OR, k='center')] + stick(560, 200, 1.4, -30, 30, 0, 18, OR)),
        ('Dodging: step one way and quickly move the other, to lose the defender. Marking: stay about one metre (three feet) from the player with the ball, arms ready, without touching.', [DT(900, 250, GR, 12), DT(1000, 250, RD, 12), AR((900, 250), (960, 330), GR, width=4), W('attacker', 900, 215, s=26, c=GR, k='center'), W('defender', 1000, 215, s=26, c=RD, k='center'), LN((900, 400), (1000, 400), Y), W('about 1 m', 950, 440, s=26, c=Y, k='center')])]))

def volleyball_court(x0=200, y0=180, sc=26):
    L, Wd = 18 * sc, 9 * sc
    steps = [('A volleyball court is 18 metres long and 9 metres wide. Draw it to a scale of 1 centimetre for each metre. A net divides it into two equal halves of 9 metres by 9 metres.', [BX(x0, y0, L, Wd, WH), LN((x0 + L / 2, y0 - 25), (x0 + L / 2, y0 + Wd + 25), OR, width=5), W('net', x0 + L / 2, y0 - 36, s=28, c=OR, k='center'), W('18 m', x0 + L / 2 - 120, y0 + Wd + 50, s=28, c=Y, k='center'), W('9 m', x0 - 50, y0 + Wd / 2, s=28, c=Y, k='center')]),
             ('Draw the attack lines 3 metres from the net on each side. Front-row players can attack from in front of this line.', [LN((x0 + L / 2 - 90, y0), (x0 + L / 2 - 90, y0 + Wd), BL), LN((x0 + L / 2 + 90, y0), (x0 + L / 2 + 90, y0 + Wd), BL), W('attack line', x0 + L / 2 - 90, y0 + Wd + 28, s=24, c=BL, k='center')]),
             ('Mark the service zone behind the right end line, 9 metres wide. The server stands there to serve, an overarm serve or a jump serve, over the net.', [BX(x0 + L, y0 + Wd - 60, 50, 60, GR), W('serve', x0 + L + 25, y0 + Wd + 24, s=24, c=GR, k='center'), AR((x0 + L + 25, y0 + Wd - 60), (x0 + L / 2 + 20, y0 + 60), PK, ctrl=(x0 + L - 100, y0 - 70), width=4)]),
             ('Six players stand on each side in two rows of three: front row 4, 3, 2 and back row 5, 6, 1. After winning the serve the team rotates clockwise.', [W('4  3  2', x0 + L / 2 + 150, y0 + 70, s=30, c=Y, k='center'), W('5  6  1', x0 + L / 2 + 270, y0 + 70, s=30, c=Y, k='center')])]
    return autofit(seq('The volleyball court', steps))

def volleyball_serve():
    return autofit(seq('Serving in volleyball', [
        ('Overarm serve: stand facing the net with the left foot forward, hold the ball in the left hand. Toss it up in front of the hitting shoulder.', stick(220, 170, 1.4, -10, 150, -10, 14, BL) + [ball((290, 180))]),
        ('Swing the right arm back and then forward, hitting the centre of the ball with the heel of the open hand. Follow through towards the target.', stick(560, 170, 1.4, -20, 120, -10, 20, BL) + [ball((660, 225)), AR((680, 225), (900, 150), BL, ctrl=(780, 140), width=4)]),
        ('Jump serve: toss the ball higher, take two or three steps, jump and hit the ball at the top of the jump, so it travels fast and flat over the net.', stick(1000, 150, 1.3, -10, 160, -35, 35, OR) + [ball((1075, 150)), W('jump serve', 1000, 450, s=30, c=OR, k='center')]),
        ('The volley (overhead pass): hands above the forehead forming a triangle, knees bent, and push the ball with the finger pads using the legs and arms together.', [W('volley: triangle hands, bent knees', 640, 465, s=34, c=GR, k='center')])]))

def human_figure_steps():
    top, h = 150, 320
    hd = h / 8
    steps = [('To draw a volleyball player serving, start with proportion: the figure is about eight heads tall. Draw a light vertical line and mark eight equal sections.', [LN((300, top), (300, top + h), GY)] + [LN((280, top + i * hd), (320, top + i * hd), GY) for i in range(9)]),
             ('Draw an oval for the head in the top section, then a line for the spine down to the hips, about three heads long.', [OV(300, top + hd / 2, hd * 0.35, hd * 0.5, WH), LN((300, top + hd), (300, top + 4 * hd), WH)]),
             ('Add the action: the serving arm is stretched high above the head and the other arm holds the ball. The legs are apart and balanced.', [LN((300, top + 1.3 * hd), (340, top - 10), WH), LN((300, top + 1.3 * hd), (250, top + 2.2 * hd), WH), LN((300, top + 4 * hd), (270, top + 8 * hd), WH), LN((300, top + 4 * hd), (345, top + 7.6 * hd), WH), ball((350, top - 22), 12)]),
             ('Build the body shapes round the lines: a bigger shape for the chest and hips, tubes for the arms and legs. Add the shorts, top and shoes.', [OV(300, top + 2.3 * hd, 38, 60, BL), OV(300, top + 4.3 * hd, 32, 36, OR)]),
             ('Shade with pointillism: use many small dots of the pencil or pen. Make the dots close together for dark parts and wide apart for light parts.', [DT(268 + (i * 37) % 60, top + 2 * hd + (i * 53) % 90, GY, 3) for i in range(24)] + [W('close dots = dark; far dots = light', 760, 300, s=34, c=Y, k='center')]),
             ('Finish by checking the proportion and cleaning stray lines. Display the drawing and ask classmates to critique the action, the proportion and the shading.', [W('exhibit and critique', 760, 400, s=34, c=GR, k='center')])]
    return autofit(seq('Drawing a volleyball player', steps))

def middle_distance_track():
    return autofit(seq('A middle distance race', [
        ('Middle distance races such as the 800 metres and 1 500 metres are run on a 400 metre track. Draw the oval with two straights and two curves.', [OV(640, 290, 380, 125, WH), OV(640, 290, 300, 80, WH)]),
        ('The 800 m uses a curved (staggered) start so that every runner covers the same distance. Runners break from their lanes after the first bend into the inside lane.', [LN((590, 170), (590, 210), OR, width=5), LN((560, 168), (560, 210), PK, width=5), LN((530, 170), (530, 214), BL, width=5), W('staggered start', 560, 150, s=28, c=OR, k='center')]),
        ('Pace is running at an even speed. Use a strong start, a smooth middle, and a fast finish. Stride length is the distance from one footprint to the next.', [AR((300, 430), (980, 430), GR, width=4), W('pace: steady, then kick', 640, 470, s=32, c=GR, k='center')])]))

def runner_form():
    return autofit(seq('Running form for middle distance', [
        ('Stand tall with a slight forward lean from the ankles. Keep the head up and the shoulders relaxed.', stick(200, 150, 1.5, -20, 20, 0, 0, BL)),
        ('Drive the arms forwards and backwards, elbows bent at about ninety degrees, hands relaxed. The arms and legs move in opposite pairs.', stick(520, 150, 1.5, -50, 45, -35, 30, GR)),
        ('Land softly on the middle of the foot, under the body, and push off strongly. This is stride length and cadence working together.', stick(840, 150, 1.5, 50, -45, -30, 35, OR))]))

def photomontage():
    return autofit(seq('Making a photomontage of a runner', [
        ('A photomontage is a picture made by joining parts of many photographs. Collect photos of athletes running, in newspapers or magazines, or print them.', [BX(150, 160, 280, 200, WH), BX(480, 160, 280, 200, WH), BX(810, 160, 280, 200, WH), W('photo 1', 290, 270, s=30, c=GY, k='center'), W('photo 2', 620, 270, s=30, c=GY, k='center'), W('photo 3', 950, 270, s=30, c=GY, k='center')]),
        ('Trim each photo creatively, keeping the runner, the posture and the part that shows movement. Cut round the shape with scissors, with care.', [LN((200, 180), (390, 180), PK), LN((390, 180), (390, 340), PK), LN((390, 340), (200, 340), PK)]),
        ('Prepare the support (a card or board) and plan the centre of interest: the main runner is largest and in the focus. Superimpose smaller runners behind.', [BX(300, 160, 680, 300, WH), CI(640, 310, 90, OR, OR), CI(450, 260, 45, BL, BL), CI(840, 260, 45, GR, GR)]),
        ('Paste the pieces with glue, pressing out air bubbles. Finish with paint or drawn lines. Present it, and discuss its message and effect with your class.', [W('focus, posture, centre of interest', 640, 500, s=34, c=Y, k='center')])]))

def collage_prop():
    return autofit(seq('Making a prop with collage', [
        ('Collage is gluing different materials, such as paper, cloth, bottle tops, seeds and plastic, onto a surface. Choose materials that match the theme of the play.', [BX(200, 160, 300, 300, WH), W('base card', 350, 480, s=28, c=GY, k='center')]),
        ('Tear or cut shapes and arrange them before pasting. Overlapping them is called superimposition and gives depth.', [PG([(230, 200), (370, 200), (370, 300), (230, 300)], BL, BL), PG([(300, 250), (460, 250), (460, 380), (300, 380)], OR, OR)]),
        ('Paste each piece, press firmly, and paint over parts to join the colours. Let it dry, and check that the prop is light and safe for the actors.', [PG([(580, 220), (780, 220), (780, 380), (580, 380)], GR, GR), W('painted and dry', 680, 430, s=30, c=GR, k='center')]),
        ('A decorated prop, such as a crown, a mask, a shield or a food basket, helps the audience believe the story. Use it in the play performance.', [W('use it in the play', 940, 300, s=38, c=Y, k='center')])]))

def stage_plan():
    return autofit(seq('Parts of the stage', [
        ('A stage is the place where actors perform. Draw a rectangle for the stage and mark the audience below. Divide the stage into nine areas.', [BX(240, 150, 720, 270, WH), LN((480, 150), (480, 420), GY), LN((720, 150), (720, 420), GY), LN((240, 240), (960, 240), GY), LN((240, 330), (960, 330), GY), W('audience', 600, 470, s=34, c=GY, k='center')]),
        ('Upstage is the back of the stage, away from the audience. Downstage is the front, nearest the audience. Centre stage is the middle.', [W('upstage', 600, 205, s=30, c=BL, k='center'), W('centre', 600, 300, s=30, c=GR, k='center'), W('downstage', 600, 395, s=30, c=OR, k='center')]),
        ('Stage left and stage right are from the actor\'s point of view, facing the audience. Stage directions in a script use these words to tell the actor where to move.', [W('stage right', 360, 300, s=28, c=PK, k='center'), W('stage left', 840, 300, s=28, c=PK, k='center')])]))

def script_format():
    return autofit(seq('Format of a play script', [
        ('A play script has a title, the name of the playwright, a list of characters, acts and scenes, the setting, stage directions and dialogue.', [BX(300, 130, 680, 350, WH), W('TITLE: The Lost Goat', 640, 175, s=36, c=Y, k='center'), W('By: playwright', 640, 215, s=28, c=GY, k='center')]),
        ('Characters are listed at the start. The setting says where and when the scene happens. Stage directions are in brackets and tell the actor what to do.', [W('Characters: Wanjiru, Otieno', 640, 275, s=30, c=BL, k='center'), W('Setting: a village market, morning', 640, 315, s=30, c=GR, k='center'), W('(Wanjiru enters, looking worried.)', 640, 355, s=28, c=PK, k='center')]),
        ('Dialogue is written as the speaker\'s name followed by the words spoken. One act is a large part of a play, and a scene is a smaller part set in one place.', [W('WANJIRU: Have you seen my goat?', 640, 400, s=30, c=OR, k='center'), W('OTIENO: Yes, near the river.', 640, 440, s=30, c=OR, k='center')])]))

# ------------------------------------------------------------ swimming
def breaststroke():
    water = [LN((130, 360), (1150, 360), BL, width=3)]
    return autofit(seq('The breaststroke', [
        ('Breaststroke is a swimming stroke on the front, where the arms and legs move in the same way on both sides. Draw the water line and a swimmer in the glide position: body flat, arms stretched forwards.', water + [LN((200, 340), (440, 340), WH, width=5), LN((440, 340), (520, 340), WH, width=5), CI(185, 335, 14, WH)]),
        ('Pull: sweep the hands out and back in a heart shape, bending the elbows. Lift the head to breathe in as the hands come together under the chin.', [LN((560, 340), (780, 340), GR, width=5), CI(545, 330, 14, GR), AR((780, 340), (730, 400), GR, width=4), AR((780, 340), (730, 280), GR, width=4)]),
        ('Kick: bring the heels up towards the buttocks, turn the feet outward, then kick round and back together in a circle, like a frog.', [LN((850, 340), (1070, 340), OR, width=5), CI(835, 330, 14, OR), AR((1070, 340), (1120, 410), OR, ctrl=(1130, 360), width=4)]),
        ('Glide: stretch out again, face down, and hold for a moment. The order is pull, breathe, kick, glide. Practise it on the poolside and in shallow water with a coach.', [W('pull - breathe - kick - glide', 640, 450, s=38, c=Y, k='center')])]))

def water_treading():
    return autofit(seq('Treading water', [
        ('Treading water keeps the body upright with the head above water, without touching the bottom. It is an important survival skill. Draw the water surface.', [LN((250, 220), (1030, 220), BL, width=4), W('water surface', 1100, 215, s=26, c=BL, k='center')]),
        ('The body is upright, the head above the water, and the shoulders at the surface. The arms sculpt, moving the hands in small flat circles in front.', [CI(450, 190, 20, WH), LN((450, 210), (450, 340), WH), LN((450, 245), (400, 262), GR, width=4), LN((450, 245), (500, 262), GR, width=4), AR((420, 275), (420, 235), GR, width=3), AR((480, 275), (480, 235), GR, width=3)]),
        ('The legs do an eggbeater kick: they move in alternate circles, one leg clockwise and the other anti-clockwise, to hold the body up.', [LN((450, 340), (410, 430), WH), LN((450, 340), (500, 420), WH), ARC(410, 440, 25, 0, 2 * math.pi, OR), ARC(500, 430, 25, 0, 2 * math.pi, OR)]),
        ('Stay calm and breathe regularly. If you are tired, float on your back and signal for help. Always swim with a lifeguard or an adult nearby.', [W('swim only where it is safe', 880, 360, s=34, c=PK, k='center')])]))

def pool_safety():
    return autofit(seq('Swimming safety rules', [
        ('Swim only when a lifeguard or trained adult is present, and learn the depth of the water first.', [BX(250, 160, 780, 140, BL), W('shallow end', 400, 240, s=30, c=WH, k='center'), W('deep end', 880, 240, s=30, c=WH, k='center')]),
        ('Never run on the poolside, never push others, and never swim alone, after a heavy meal or when you are ill.', [W('walk, do not run', 640, 380, s=38, c=Y, k='center')]),
        ('Know the rescue rule: reach, throw, do not go. Reach with a pole or throw a rope or a float, rather than jump in.', [W('reach - throw - do not go', 640, 450, s=38, c=GR, k='center')])]))

# ------------------------------------------------------------ analysis
def analysis_grid():
    return autofit(seq('Analysing a performance', [
        ('Analysis means looking carefully at a performance and judging it by clear criteria. Draw a table with the criteria in rows and marks in columns.', [BX(170, 150, 940, 60, WH), W('Criteria', 330, 195, s=32, c=Y, k='center'), W('Marks', 780, 195, s=32, c=Y, k='center'), W('Comment', 980, 195, s=32, c=Y, k='center')]),
        ('For a netball game the criteria are passing, footwork, dodging and marking, teamwork and fair play. Score each out of five.', [W('passing', 330, 255, s=30, c=BL, k='center'), W('footwork', 330, 300, s=30, c=BL, k='center'), W('teamwork', 330, 345, s=30, c=BL, k='center'), W('fair play', 330, 390, s=30, c=BL, k='center')]),
        ('For a folk dance the criteria are community of origin, occasion, movements, singing, costume, mood and message. For a play: plot, characters, language, acting and set.', [W('Dance: movement, song, costume, mood', 640, 450, s=32, c=GR, k='center'), W('Play: plot, characters, acting, set', 640, 495, s=32, c=OR, k='center')])]))

BOARDS = {n: f for n, f in globals().items() if callable(f) and n not in ('stick', 'ball', 'bass_staff', 'note', 'netball_court', 'volleyball_court') and getattr(f, '__module__', None) == __name__}

def poster_layout():
    return autofit(seq('Designing a technique poster', [
        ('A poster shares information quickly using a big title, a picture and short labels. Draw the border of the poster and write a bold title at the top.', [BX(300, 130, 680, 350, WH), W('How to play the recorder', 640, 180, s=40, c=Y, k='center')]),
        ('Draw a clear picture in the middle, for example a pair of hands on a recorder, and keep it large so that it is seen from far.', [BX(470, 215, 340, 120, BL), W('picture: hands and recorder', 640, 285, s=30, c=BL, k='center')]),
        ('Add short labels with arrows: posture, fingering, breathing and tonguing. Use bright but readable colours, neat lettering and little text.', [W('posture', 380, 370, s=30, c=GR, k='center'), W('fingering', 540, 370, s=30, c=OR, k='center'), W('breath', 720, 370, s=30, c=PK, k='center'), W('tonguing', 890, 370, s=30, c=BL, k='center'), W('big title + picture + short labels', 640, 440, s=30, c=Y, k='center')])]))

def music_signs():
    return autofit(seq('Performance directions in music', [
        ('Dynamic signs tell us how loudly to play. The letter f means forte, loud. The letter p means piano, soft. Mf is moderately loud and mp is moderately soft.', [W('f', 300, 260, s=90, c=OR, k='center'), W('forte: loud', 300, 330, s=30, c=OR, k='center'), W('p', 640, 260, s=90, c=BL, k='center'), W('piano: soft', 640, 330, s=30, c=BL, k='center')]),
        ('A crescendo, a long opening sign, means get gradually louder. A diminuendo, a closing sign, means get gradually softer.', [LN((820, 220), (1060, 190), GR, width=3), LN((820, 220), (1060, 250), GR, width=3), W('crescendo', 940, 300, s=30, c=GR, k='center'), LN((820, 380), (1060, 350), PK, width=3), LN((820, 380), (1060, 410), PK, width=3)]),
        ('A slur is a curved line over notes of different pitch: play them smoothly joined. A dot over or under a note is staccato: play it short and detached.', [ARC(420, 440, 80, math.pi, 2 * math.pi, Y), CI(380, 440, 10, WH, WH), CI(460, 440, 10, WH, WH), W('slur: smooth', 420, 490, s=30, c=Y, k='center'), CI(760, 440, 10, WH, WH), DT(760, 470, PK, 5), W('staccato: short', 760, 500, s=30, c=PK, k='center')])]))

def sculpture_views():
    def fig(x, y, k=1.0, col=WH):
        return [BX(x, y + 110 * k, 120 * k, 50 * k, col), BX(x + 25 * k, y + 40 * k, 70 * k, 70 * k, col), CI(x + 60 * k, y + 15 * k, 28 * k, col)]
    return autofit(seq('Looking at a 3-D artwork', [
        ('A 3-D artwork, such as a sculpture, has height, width and depth, so it can be seen from all sides. Draw it from the front first. This sculpture has a base, a body and a round head.', fig(180, 180)),
        ('Now look at it from the side. The depth is different from the front, and some parts that were hidden are now seen. Walk round the work to see every view.', fig(500, 180, 1.0, GR) + [W('side view', 560, 400, s=30, c=GR, k='center')]),
        ('From the top, a different shape shows: a circle on a square. Analysis uses every view to judge the form, the materials, the texture, the balance and the message.', [BX(820, 200, 140, 140, BL), CI(890, 270, 45, BL), W('top view', 890, 400, s=30, c=BL, k='center'), W('form, material, texture, balance, message', 640, 460, s=34, c=Y, k='center')])]))
