"""Grade 9 Creative Arts and Sports 2.7 Descant Recorder (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-7', 'Descant Recorder'
KIQ = ['What is the importance of applying technique when playing instrumental music?']
OUT = [('a', 'Identify the fingering of notes in the scale of F major'), ('b', 'Play the scale of F major from staff notation on a descant recorder'), ('c', 'Perform a solo piece in F major applying correct playing techniques'), ('d', 'Value playing music on the descant recorder')]
GLOSS = [('Descant recorder', 'A small wind instrument played by blowing into a mouthpiece and covering holes with the fingers.'), ('Fingering', 'Which holes are covered to play a note.'), ('Pinching', 'Opening the thumb hole just a little by bending the thumb, used for some high notes.'), ('Tonguing', 'Starting each note by saying "tu" or "du" with the tongue.'),
         ('Breath control', 'Blowing a steady, gentle stream of air.'), ('Crescendo', 'Getting gradually louder.'), ('Diminuendo', 'Getting gradually softer.'), ('Dynamics', 'How loud or soft the music is.')]
PATS = {'F': [1, 1, 1, 1, 1, 0, 1, 1], 'G': [1, 1, 1, 1, 0, 0, 0, 0], 'A': [1, 1, 1, 0, 0, 0, 0, 0], 'B flat': [1, 1, 0, 1, 1, 0, 0, 0], 'C': [1, 0, 1, 0, 0, 0, 0, 0]}

def finger(x, y, pat, name, c=WH):
    """a fingering chart column: the thumb hole (0) then holes 1 to 7; filled = covered, empty = open"""
    o = [W(name, x, y - 28, s=40, c=Y, k='center')]
    for i, v in enumerate(pat):
        cy = y + i * 38 + (0 if i == 0 else 14)
        o.append(CI(x, cy, 13, c, fill=c if v else None))
    return o

def charts(names, y=190):
    o = []
    for i, n in enumerate(names): o += finger(340 + i * 190, y, PATS[n], n)
    return o + [W('thumb', 130, y + 6, s=30, c=GY, k='center'), W('holes 1-7', 130, y + 80, s=28, c=GY, k='center'), W('filled =', 130, y + 140, s=26, c=GR, k='center'), W('covered', 130, y + 170, s=26, c=GR, k='center')]

def notes():
    a = board('The descant recorder', [
        B('The descant recorder is a small wind instrument. You blow gently into the mouthpiece and cover the holes with your fingers. It has one thumb hole at the back and seven finger holes at the front. Covering different holes gives different notes.', head('Parts and holes'), LN((640, 140), (640, 470), WH, width=8), *[CI(640, 250 + i * 32, 11, WH) for i in range(7)], CI(560, 200, 11, GR), W('mouthpiece', 640, 128, s=34, c=BL, k='center'), W('thumb hole (back)', 480, 205, s=32, c=GR, k='center'), W('7 finger holes (front)', 860, 360, s=34, c=OR, k='center'), clear=True),
        B('A fingering chart shows which holes to cover. A filled circle means cover the hole, an empty circle means leave it open. The thumb hole is number 0, then holes 1 to 7 from the top. Left hand on top, right hand below.', head('Reading a chart'), *finger(500, 190, PATS['G'], 'G'), *finger(780, 190, PATS['A'], 'A'), W('filled = covered', 1030, 280, s=36, c=GR, k='center'), W('empty = open', 1030, 340, s=36, c=BL, k='center'), clear=True),
        B('Here are the fingerings for the lower notes of F major. F covers the thumb and holes 1 to 4 and 6 and 7, leaving hole 5 open. G covers 0 to 3. A covers 0 to 2. B flat covers 0, 1, 3 and 4. C covers the thumb and hole 2.', head('Fingerings: F, G, A, B flat, C'), *charts(['F', 'G', 'A', 'B flat', 'C']), clear=True),
        B('The scale of F major is F, G, A, B flat, C, D, E, F. For the high notes at the end of the scale, such as D and E, follow your teacher and the fingering chart, as these notes often need the thumb hole pinched.', head('The F major scale'), W('F  G  A  B flat  C  D  E  F', 640, 250, s=60, c=Y, k='center'), W('B is lowered to B flat', 640, 350, s=44, c=OR, k='center'), W('high notes: use the chart, pinch the thumb', 640, 430, s=38, c=GR, k='center'), clear=True),
    ])
    b = board('Playing the scale of F major', [
        B('To play from staff notation, read the note on the treble stave, find its fingering, and play it. F is in the first space, G on the second line, A in the second space, B flat on the third line, and C in the third space.', head('From staff to recorder'), *STAVE(110, 180, 900), *NOTES_ROW(200, 180, [1, 2, 3, 4, 5], ['F', 'G', 'A', 'B flat', 'C'], 150, 'crotchet', [Y, WH, WH, OR, WH]), clear=True),
        B('Hold the recorder with the left hand on top and the right hand below, and the thumb supporting the back. Sit or stand tall. Cover the holes with the middle of the finger pads, so that there are no air leaks.', head('How to hold it'), steps(['left hand on top, right below', 'cover holes with finger pads', 'no air leaks: no squeaks', 'sit or stand tall'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Play the scale slowly, ascending then descending, one note at a time, with each note a crotchet. Say "tu" to start each note. Listen to the pitch, and repeat any note that squeaks. Speed up only when it is clean.', head('Ascending and descending'), *STAVE(110, 180, 900), *NOTES_ROW(170, 180, [1, 2, 3, 4, 5, 4, 3, 2, 1], ['F', 'G', 'A', 'Bb', 'C', 'Bb', 'A', 'G', 'F'], 100, 'crotchet', [Y, WH, WH, OR, WH, OR, WH, WH, Y]), clear=True),
    ])
    c = board('Playing techniques', [
        B('Good technique makes the music sound beautiful. It includes posture, breath control, tonguing and finger movement. Without technique the recorder squeaks and the tune is hard to hear. With technique, the music is clear and pleasant.', head('Why technique?'), steps(['good posture', 'steady breath', 'tonguing: "tu"', 'neat finger movement'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Breath control: blow gently and steadily, as if blowing on hot tea. Blowing too hard makes the note squeak and go too high. Tonguing: touch the tongue lightly behind the front teeth as if saying "tu" to start each note clearly.', head('Breath and tonguing'), steps(['blow gently, like warm breath', 'too hard = squeak', 'tongue: say "tu" for each note'], 200, 240, dy=95, s=48, colors=[BL, OR, GR]), clear=True),
        B('Pinching means bending the thumb to open the thumb hole just a little to play some high notes. Dynamics are controlled by the breath: a crescendo means gradually louder, and a diminuendo means gradually softer.', head('Pinching and dynamics'), W('PINCH', 330, 215, s=56, c=Y, k='center'), W('thumb hole opened a little', 330, 290, s=36, c=GY, k='center'), W('crescendo', 950, 215, s=48, c=GR, k='center'), W('gradually louder', 950, 280, s=34, c=GY, k='center'), W('diminuendo', 950, 345, s=48, c=OR, k='center'), W('gradually softer', 950, 410, s=34, c=GY, k='center'), clear=True),
        B('To perform a solo piece in F major: warm up with the scale, read the piece through, play it slowly in phrases, then at the correct speed, showing the crescendo and diminuendo marks. Record your performance to listen and improve.', head('Perform a solo'), steps(['warm up with the F major scale', 'read the piece through', 'slowly in phrases, then at speed', 'show the dynamics', 'record and listen back'], 200, 215, dy=66, s=44, colors=[BL, GR, OR, PK, Y]), clear=True),
    ])
    d = board('Valuing the recorder', [
        B('Playing the recorder is enjoyable, cheap and easy to carry, and it helps us learn to read music, control our breath and share music with others. Keep the instrument clean, do not share the mouthpiece, and keep recordings safe and used politely.', head('Why play?'), steps(['enjoyable and easy to carry', 'learn to read music', 'breath and finger control', 'keep it clean, do not share', 'use recordings responsibly'], 200, 215, dy=66, s=44, colors=[BL, GR, OR, PK, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each note to its fingering', [('G', 'Thumb and holes 1, 2, 3 covered'), ('A', 'Thumb and holes 1, 2 covered'), ('B flat', 'Thumb, holes 1, 3 and 4 covered'), ('C', 'Thumb and hole 2 covered')]),
                   SORT('Is each statement about the recorder true or false?', [('t', 'True'), ('f', 'False')], [('It has a thumb hole at the back', 't'), ('It has seven finger holes in front', 't'), ('A filled circle on a chart means the hole is open', 'f'), ('Different holes covered give different notes', 't')])],
            't2': [ORDER('Put the notes of the F major scale in order on the recorder', ['F', 'G', 'A', 'B flat', 'C', 'D', 'E', 'F']),
                   SCEN('A squeak', 'When you play a note on the recorder it squeaks loudly. What is the most likely cause?', ('Blowing too hard, or not covering the holes fully', 'Correct! Gentle breath and covered holes give a clear note.'), [('The recorder is too big', 'Descant recorders are the right size for you.'), ('It is a sign you play well', 'A squeak means a problem with breath or fingers.')]),
                   ACT('Scale practice', 'Play the F major scale.', ['Hold the recorder correctly and cover the holes with finger pads.', 'Play F, G, A, B flat and C slowly, saying "tu" for each.', 'Check with a partner that every note is clear.'])],
            't3': [SORT('Is it breath, tonguing or dynamics?', [('b', 'Breath control'), ('t', 'Tonguing'), ('d', 'Dynamics')], [('Blow gently and steadily', 'b'), ('Say "tu" to start a note', 't'), ('Crescendo', 'd'), ('Diminuendo', 'd'), ('Avoid blowing too hard', 'b')]),
                   MATCH('Match each term to its meaning', [('Crescendo', 'Gradually louder'), ('Diminuendo', 'Gradually softer'), ('Pinching', 'Opening the thumb hole a little'), ('Tonguing', 'Starting a note with "tu"')]),
                   ACT('Solo performance', 'Prepare a solo piece in F major.', ['Warm up with the F major scale.', 'Play your piece slowly in phrases, then at speed.', 'Show crescendo and diminuendo with your breath.', 'Record yourself safely and listen back.'], 'Do not share the mouthpiece and keep recordings private unless you have permission.')],
            't4': [SCEN('Sharing a recorder', 'A friend asks to borrow your recorder mouthpiece. What is the best answer?', ('Politely say no and offer your friend a clean recorder of their own to use', 'Correct! Sharing mouthpieces spreads germs.'), [('Share it without cleaning', 'That can spread infections.'), ('Say nothing and walk away', 'A kind, clear answer is better.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do we identify the fingering of notes in the scale of F major?', TB(['Note', 'Thumb (0)', 'Holes covered'], ['F', 'covered', '1, 2, 3, 4, 6, 7 (5 open)'], ['G', 'covered', '1, 2, 3'], ['A', 'covered', '1, 2'], ['B flat', 'covered', '1, 3, 4'], ['C', 'covered', '2']), UL('A <b>filled circle</b> on a chart means the hole is <b>covered</b>.', 'The scale of F major is <b>F G A B flat C D E F</b>.', 'Follow the chart for the high notes, where the thumb may be <b>pinched</b>.'))]
    EX['t1'] = [('State the fingering for the note A on the descant recorder. (2 marks)', 'Thumb hole and holes 1 and 2 covered.')]
    RV['t2'] = [Q('How do we play the scale of F major from staff notation?', OL('Read the note on the stave.', 'Find its <b>fingering</b>.', 'Cover the holes fully with finger pads.', 'Say <b>"tu"</b> and blow gently.', 'Play ascending then descending, slowly first.'))]
    EX['t2'] = [('Write the notes of the F major scale. (4 marks)', 'F G A B flat C D E F.')]
    RV['t3'] = [Q('Why is it important to apply technique when playing instrumental music, and what are the techniques?', TB(['Technique', 'What it means'], ['Breath control', 'Blow gently and steadily'], ['Tonguing', 'Say "tu" to start each note'], ['Pinching', 'Open the thumb hole a little for some high notes'], ['Crescendo', 'Gradually louder'], ['Diminuendo', 'Gradually softer']), P('Good technique makes the music <b>clear, pleasant and expressive</b>; without it the instrument squeaks.'), kiq=True)]
    EX['t3'] = [('Explain two techniques used when playing the descant recorder. (4 marks)', 'Breath control: blow gently; tonguing: say tu to start each note.')]
    RV['t4'] = [Q('Why do we value playing the descant recorder?', UL('It is <b>enjoyable</b>, cheap and easy to carry.', 'It helps us <b>read music</b> and control breath and fingers.', 'Keep it <b>clean</b>, do not share the mouthpiece, and use recordings responsibly.'))]
    EX['t4'] = [('Give two ways to care for the recorder. (2 marks)', 'Keep it clean; do not share the mouthpiece.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The thumb hole of the recorder is:', 'At the back', ['At the front', 'Near the bell', 'Not present']), mcq(T[0], 'A filled circle on a fingering chart means:', 'Cover the hole', ['Leave it open', 'Blow harder', 'Stop']), mcq(T[0], 'The flat note in F major is:', 'B flat', ['E flat', 'A flat', 'D flat']), mcq(T[0], 'How many finger holes are at the front?', 'Seven', ['Three', 'Five', 'Ten']), tf(T[0], 'The scale of F major starts on F.', True)]
    Q_['t2'] = [mcq(T[1], 'To start each note clearly we say:', 'tu', ['mm', 'ah only', 'sh']), mcq(T[1], 'A squeaky note is often caused by:', 'Blowing too hard', ['Blowing gently', 'Covering holes well', 'Sitting tall']), tf(T[1], 'We play the scale slowly at first.', True)]
    Q_['t3'] = [mcq(T[2], 'Crescendo means:', 'Gradually louder', ['Gradually softer', 'Stop', 'Faster']), mcq(T[2], 'Diminuendo means:', 'Gradually softer', ['Gradually louder', 'Higher', 'Repeat']), mcq(T[2], 'Breath control means blowing:', 'Gently and steadily', ['As hard as possible', 'Not at all', 'In bursts only']), mcq(T[2], 'Pinching is done with the:', 'Thumb', ['Tongue', 'Elbow', 'Foot']), tf(T[2], 'Good technique makes music clear and pleasant.', True)]
    Q_['t4'] = [mcq(T[3], 'We should not share the recorder\'s:', 'Mouthpiece', ['Music sheet', 'Case', 'Stand']), tf(T[3], 'Playing the recorder helps us learn to read music.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A small wind instrument', 'recorder'), ('Which holes are covered', 'fingering'), ('Gradually louder', 'crescendo'), ('Gradually softer', 'diminuendo'), ('Starting a note with tu', 'tonguing')], hero='baraka')
