"""Grade 9 Creative Arts and Sports 2.2 Rhythm (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-2', 'Rhythm'
KIQ = ['How can various note combinations be used to form rhythms in simple time?', 'How can one improvise accompaniment patterns for sports?']
OUT = [('a', 'Describe the effect of note extension on rhythmic patterns'), ('b', 'Compose a four-bar rhythmic pattern in 4/4 time'), ('c', 'Notate four-bar rhythms in 4/4 time from dictation'), ('d', 'Appreciate rhythmic patterns as a means of creating interest in Creative Arts and Sports')]
GLOSS = [('Rhythm', 'A pattern of long and short sounds and silences in music.'), ('Beat', 'The steady pulse of the music, like a heartbeat.'), ('Bar', 'One group of beats, shown between two bar lines. In 4/4 time a bar has four crotchet beats.'), ('Rest', 'A sign for a silence of a certain length.'), ('Accent', 'A stronger beat. In 4/4 time the first beat of the bar is the strongest.'),
         ('Dotted note', 'A note followed by a dot, which makes it half as long again.'), ('Improvise', 'To make up music on the spot.'), ('Body percussion', 'Making rhythms with the body, such as clapping, stamping, patting and clicking.')]
Y0 = 190          # top line of the rhythm stave

def bar(x0, items, step=125, y=Y0):
    """notes in a bar: items = (kind, dot) on the middle line, or ('rest', kind)"""
    o = []; x = x0
    for it in items:
        k, d = it
        if k == 'rest': o += {'crotchet': REST_CROTCHET, 'minim': REST_MINIM, 'quaver': REST_QUAVER}[d](x, y)
        else: o += NOTE(x, y, k, 4, dot=d)
        x += step * ({'minim': 1.5, 'semibreve': 2}.get(k if k != 'rest' else d, 1) + (0.6 if d is True else 0))
    return o

def notes():
    a = board('Note extension and rhythm', [
        B('Rhythm is the pattern of long and short sounds in music. A dot after a note makes it half as long again, so a dotted minim lasts 3 beats, and a dotted crotchet lasts one and a half. Dots make rhythms more interesting.', head('Dots change rhythm'), *STAVE(110, Y0, 1060), *bar(200, [('crotchet', False), ('crotchet', False), ('minim', False)]), BARLINE(560, Y0), *bar(680, [('minim', True), ('crotchet', False)]), BARLINE(1060, Y0), W('4 beats', 400, 340, s=42, c=GR, k='center'), W('3 + 1 = 4 beats', 860, 340, s=42, c=Y, k='center'), clear=True),
        B('A dotted crotchet followed by a quaver gives a long-short, swinging rhythm: one and a half beats, then half a beat. Say it with the rhythm names: ta-a, ti.', head('Long-short rhythm'), *STAVE(110, Y0, 1060), *bar(250, [('crotchet', True), ('quaver', False), ('crotchet', False), ('crotchet', False)], step=130), BARLINE(780, Y0), W('ta-a ti  ta  ta', 500, 350, s=48, c=Y, k='center'), W('1½ + ½ + 1 + 1 = 4', 880, 350, s=40, c=GR, k='center'), clear=True),
        B('Rests are silences. A crotchet rest is one beat of silence, a minim rest is two beats, and a quaver rest is half a beat. A dotted note may be followed by its matching rest. Silences are part of the rhythm.', head('Rests'), *STAVE(110, Y0, 1060), *REST_CROTCHET(220, Y0), *REST_MINIM(450, Y0), *REST_QUAVER(700, Y0), W('crotchet rest: 1 beat', 220, 340, s=36, c=BL, k='center'), W('minim rest: 2 beats', 470, 400, s=36, c=GR, k='center'), W('quaver rest: ½ beat', 740, 340, s=36, c=OR, k='center'), clear=True),
    ])
    b = board('Composing a four-bar rhythm', [
        B('To compose a rhythm in 4/4 time, write four bars. Each bar must add up to four crotchet beats. Start with a strong first beat, and end on a long note so the pattern feels finished. Use the notes and rests you know.', head('Four bars, four beats'), steps(['4 bars, each with 4 beats', 'beat 1 is the strongest', 'end on a long note', 'use notes and rests'], 220, 225, dy=80, s=50, colors=[BL, GR, OR, Y]), clear=True),
        B('Here is a four-bar pattern. Bar one: crotchet, crotchet, minim. Bar two: dotted crotchet, quaver, minim. Bar three: crotchet, crotchet, crotchet, crotchet rest. Bar four: a dotted minim and a crotchet rest to end.', head('An example'), *STAVE(110, 170, 1090), *bar(170, [('crotchet', False), ('crotchet', False), ('minim', False)], step=70), BARLINE(430, 170), *bar(480, [('crotchet', True), ('quaver', False), ('minim', False)], step=70), BARLINE(780, 170), *bar(820, [('crotchet', False), ('crotchet', False), ('crotchet', False), ('rest', 'crotchet')], step=60), BARLINE(1080, 170), *bar(1100, [('minim', True)], step=30), W('ta ta ta-a   ta-a ti ta-a   ta ta ta (rest)   ta-a-a', 640, 330, s=36, c=Y, k='center'), clear=True),
        B('Play your rhythm with body percussion: clap for the strong beats and pat the knees for the rest. In two-part rhythm, one group claps the pattern while another keeps the steady beat by stamping. Then try an echo, where the second group copies.', head('Perform it'), steps(['clap the pattern', 'stamp the steady beat', 'two parts together', 'echo: copy the leader'], 220, 225, dy=80, s=50, colors=[BL, GR, OR, PK]), clear=True),
        B('Rhythm can accompany sports too. Make up a pattern for a skipping game, a warm-up jog or a team chant, and keep the beat steady so everyone moves together. Improvise by changing one bar each time.', head('Rhythm for sports'), steps(['skipping game rhythm', 'warm-up jog beat', 'team chant pattern', 'improvise: change one bar'], 220, 225, dy=80, s=50, colors=[BL, GR, OR, Y]), clear=True),
    ])
    c = board('Writing rhythm from dictation', [
        B('In dictation you listen to a rhythm and write it down. Listen first without writing. Find the steady beat, and count how many beats are in each bar. Then listen again and write the notes, one bar at a time.', head('Listen first'), steps(['listen without writing', 'find the steady beat', 'count beats in a bar', 'listen again, write the notes'], 200, 225, dy=80, s=50, colors=[Y, BL, GR, OR]), clear=True),
        B('Check each bar adds up to four beats. Say the rhythm names to yourself, such as ta, ti-ti, ta-a, and match them to notes: ta is a crotchet, ti-ti is two quavers, ta-a is a minim. Add bar lines and a double bar line at the end.', head('Check your bars'), TBL([['say', 'write'], ['ta', 'crotchet'], ['ti-ti', 'two quavers'], ['ta-a', 'minim'], ['ta-a-a', 'dotted minim']], 330, 190, 310, 56, s=36, cws=[300, 400]), clear=True),
    ])
    d = board('Rhythm adds interest', [
        B('Rhythm patterns make music, dance, drama and sport more interesting and fun. When we make a portfolio of the rhythms we explore, we can see how our skill grows. Appreciate the rhythms made by yourself and others.', head('Why rhythm?'), steps(['makes music interesting', 'helps dance and sport', 'a portfolio shows growth', 'respect each other\'s patterns'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each note or rest to its length in beats', [('Dotted minim', '3 beats'), ('Dotted crotchet', '1 and a half beats'), ('Crotchet rest', '1 beat of silence'), ('Minim rest', '2 beats of silence'), ('Quaver', 'Half a beat')]),
                   SCEN('Count the bar', 'A bar in 4/4 time has a dotted minim only. How many beats are missing?', ('One beat: a crotchet or crotchet rest finishes it', 'Correct! 3 + 1 = 4.'), [('None, it is complete', 'A dotted minim is only 3 beats.'), ('Two beats', 'Only one beat is missing.')])],
            't2': [ORDER('Put the steps for composing a four-bar rhythm in order', ['Decide the time signature: 4/4', 'Draw four bars', 'Fill each bar with four beats of notes and rests', 'End on a long note', 'Clap the rhythm to check it']),
                   SORT('Which part of the rhythm group does each action belong to?', [('a', 'Pattern'), ('b', 'Steady beat')], [('Clap the composed rhythm', 'a'), ('Stamp every crotchet', 'b'), ('Click the rhythm with fingers', 'a'), ('Pat knees on each beat', 'b')]),
                   ACT('Compose and perform', 'Make a four-bar rhythm.', ['Write a four-bar rhythm in 4/4 with at least one dotted note.', 'Check each bar adds up to four beats.', 'Clap it, then perform it with a partner in two parts.', 'Make a rhythm to accompany a warm-up jog.'], 'Use your body gently and keep noise at a safe level.')],
            't3': [MATCH('Match each rhythm name to the note', [('ta', 'Crotchet'), ('ti-ti', 'Two quavers'), ('ta-a', 'Minim'), ('ta-a-a', 'Dotted minim')]),
                   ORDER('Put the dictation steps in order', ['Listen without writing', 'Find the steady beat', 'Count the beats in each bar', 'Write the notes bar by bar', 'Check that each bar adds up to four beats'])],
            't4': [ACT('My rhythm portfolio', 'Collect the rhythms you made.', ['Stick or copy your four-bar rhythms into a portfolio.', 'Write one thing you like about a friend\'s rhythm.', 'Choose your favourite pattern and perform it for the class.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do dotted notes and rests change rhythmic patterns?', TB(['Note or rest', 'Beats'], ['Dotted minim', '3'], ['Dotted crotchet', '1 1/2'], ['Crotchet rest', '1'], ['Minim rest', '2'], ['Quaver rest', '1/2']), UL('A <b>dot</b> makes a note half as long again.', 'A dotted crotchet followed by a quaver gives a <b>long-short</b> rhythm.', 'Rests are <b>silences</b> that are part of the rhythm.'))]
    EX['t1'] = [('State the length of a dotted crotchet. (1 mark)', 'One and a half beats.'), ('A bar of 4/4 has a dotted crotchet and a quaver. What notes finish it? (2 marks)', 'Two crotchets or a minim (2 beats).')]
    RV['t2'] = [Q('How do we compose a four-bar rhythm in 4/4 time, and how can we improvise accompaniment for sports?', OL('Draw <b>four bars</b>; each must add up to <b>4 beats</b>.', 'Start on a strong beat and <b>end on a long note</b>.', 'Perform with <b>body percussion</b>, alone or in two parts.'), UL('Make rhythms for a <b>skipping game</b>, <b>warm-up jog</b> or <b>team chant</b>.', 'Keep a <b>steady beat</b> and improvise by changing one bar.'), kiq=True)]
    EX['t2'] = [('Compose a four-bar rhythm in 4/4 time using a dotted note. (4 marks)', 'Each bar totals 4 beats, e.g. crotchet crotchet minim / dotted crotchet quaver minim / ...')]
    RV['t3'] = [Q('How do we notate a four-bar rhythm from dictation?', OL('<b>Listen</b> without writing and find the steady beat.', 'Count the beats in a bar.', 'Write the notes <b>bar by bar</b> using the rhythm names.', 'Check each bar totals <b>4 beats</b>.'), TB(['Say', 'Write'], ['ta', 'Crotchet'], ['ti-ti', 'Two quavers'], ['ta-a', 'Minim'], ['ta-a-a', 'Dotted minim']))]
    EX['t3'] = [('Write the rhythm names for a crotchet, a minim and two quavers. (3 marks)', 'ta, ta-a, ti-ti.')]
    RV['t4'] = [Q('Why do we appreciate rhythmic patterns?', UL('They make music, dance, drama and sport <b>interesting</b>.', 'A <b>portfolio</b> of rhythms shows how we improve.', 'We <b>respect</b> each others patterns.'))]
    EX['t4'] = [('Give one use of rhythm in sports. (1 mark)', 'Keeping a team chant or warm-up in time.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A dotted minim lasts:', '3 beats', ['2 beats', '4 beats', '1 beat']), mcq(T[0], 'A rest is a sign for:', 'Silence', ['A loud sound', 'A new bar', 'A high note']), mcq(T[0], 'A dot makes a note:', 'Half as long again', ['Twice as long', 'Shorter', 'Louder']), tf(T[0], 'A quaver rest lasts half a beat.', True)]
    Q_['t2'] = [mcq(T[1], 'Each bar in 4/4 time has:', 'Four crotchet beats', ['Two beats', 'Eight crotchets', 'Any number of beats']), mcq(T[1], 'Which is body percussion?', 'Clapping', ['Writing', 'Painting', 'Reading']), mcq(T[1], 'To improvise a rhythm we:', 'Make it up on the spot', ['Copy exactly', 'Stay silent', 'Draw a picture']), tf(T[1], 'We should end a rhythm on a long note.', True)]
    Q_['t3'] = [mcq(T[2], 'The rhythm name ta-a is a:', 'Minim', ['Crotchet', 'Quaver', 'Semibreve']), mcq(T[2], 'In dictation, we first:', 'Listen without writing', ['Write fast', 'Clap loudly', 'Leave the room']), mcq(T[2], 'ti-ti means:', 'Two quavers', ['A minim', 'A rest', 'A crotchet']), tf(T[2], 'We check that every bar adds up to four beats.', True)]
    Q_['t4'] = [mcq(T[3], 'Rhythm patterns make performances:', 'More interesting', ['Dull', 'Silent', 'Shorter']), tf(T[3], 'A portfolio can show how our rhythm skills grow.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A pattern of long and short sounds', 'rhythm'), ('The steady pulse of music', 'beat'), ('A sign for silence', 'rest'), ('A group of beats between bar lines', 'bar'), ('Make up music on the spot', 'improvise')], hero='baraka')
