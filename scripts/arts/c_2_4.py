"""Grade 9 Creative Arts and Sports 2.4 Melody (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-4', 'Melody'
KIQ = ['How can a melody be made interesting?']
OUT = [('a', 'Describe the use of rhythmic, melodic and dynamic variation in composing a melody'), ('b', 'Compose a four-bar melody in F major and 4/4 time'), ('c', 'Notate four-bar melodies in 4/4 time'), ('d', 'Perform melodies in F major and 4/4 time'), ('e', 'Value the use of melody in Creative Arts and Sports')]
GLOSS = [('Melody', 'A tune: a series of notes of different pitches and lengths that make a musical line.'), ('Phrase', 'A short musical sentence, usually two or four bars long.'), ('Variation', 'Changing a phrase a little, for example its rhythm, its pitches or its loudness.'), ('Dynamics', 'How loud or soft the music is.'), ('Opening phrase', 'The first phrase of a melody, which asks a musical question.'),
         ('Answering phrase', 'A phrase that follows the opening phrase and answers it, often ending on the home note.'), ('Tonic', 'The home note of a key, such as F in F major.'), ('Sight reading', 'Reading and playing or singing music you have not seen before.')]
BOT = 190

def melody_row(poss, kinds=None, x0=150, step=64, top=BOT, bars=(4, 8, 12), labels=None, cols=None):
    o = STAVE(110, top, 1060); n = len(poss)
    for i, ps in enumerate(poss):
        x = x0 + i * step + (30 if i >= bars[0] else 0) + (30 if i >= bars[1] else 0) + (30 if i >= bars[2] else 0)
        if ps <= -2: o.append(LEDGER(x, top, -2))
        if ps >= 10: o.append(LEDGER(x, top, 10))
        o += NOTE(x, top, (kinds or ['crotchet'] * n)[i], ps, (cols or [WH] * n)[i], up=ps < 6)
        if labels: o.append(W(labels[i], x, top + 4 * GAP + 56, s=30, c=GY, k='center'))
    for b in bars:
        if b < n: o.append(BARLINE(x0 + (b - 1) * step + step / 2 + 30 * sum(1 for q in bars if q < b) + 18, top))
    return o

M1 = [1, 2, 3, 1, 3, 4, 3, 2, 1, 3, 5, 3, 3, 2, 1]
K1 = ['crotchet'] * 14 + ['minim']
L1 = ['F', 'G', 'A', 'F', 'A', 'Bb', 'A', 'G', 'F', 'A', 'C', 'A', 'A', 'G', 'F']

def notes():
    a = board('Variation in a melody', [
        B('A melody is a tune made of notes of different pitches and lengths. To make it interesting we use variation, which means changing something a little each time. There are three kinds: rhythmic, melodic and dynamic variation.', head('Making a melody interesting'), steps(['rhythmic: change the rhythm', 'melodic: change the pitches', 'dynamic: change loud and soft'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
        B('Rhythmic variation keeps the same notes but changes the lengths. Melodic variation keeps the rhythm but changes some pitches, moving up where the first phrase went down. Dynamic variation plays one phrase loud and the next soft.', head('Three variations'), W('RHYTHM', 220, 210, s=46, c=BL, k='center'), W('same notes,', 220, 275, s=36, c=GY, k='center'), W('new lengths', 220, 325, s=36, c=GY, k='center'), W('PITCH', 640, 210, s=46, c=GR, k='center'), W('same rhythm,', 640, 275, s=36, c=GY, k='center'), W('new notes', 640, 325, s=36, c=GY, k='center'), W('LOUDNESS', 1060, 210, s=46, c=OR, k='center'), W('loud phrase,', 1060, 275, s=36, c=GY, k='center'), W('soft phrase', 1060, 325, s=36, c=GY, k='center'), clear=True),
        B('Phrases work like question and answer. The opening phrase is the question. The answering phrase repeats part of it with a variation, and ends on the home note, F, so the tune sounds finished.', head('Question and answer'), *melody_row(M1[:8] + [], K1[:8], bars=(4, 99, 99), labels=L1[:8]), LN((150, 175), (440, 175), BL, width=4, ctrl=(295, 150)), LN((480, 175), (780, 175), GR, width=4, ctrl=(630, 150)), W('opening phrase', 300, 140, s=36, c=BL, k='center'), W('answering phrase', 640, 140, s=36, c=GR, k='center'), clear=True),
    ])
    b = board('Composing a four-bar melody in F major', [
        B('To compose a melody in F major, use the notes of the F major scale: F, G, A, B flat, C, D, E. Write it in 4/4 time with four bars. Plan two phrases of two bars each, so that you have an opening phrase and an answering phrase.', head('Plan the melody'), steps(['notes of F major scale only', '4/4 time, four bars', 'two phrases, two bars each', 'end on F'], 200, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Here is an example. Bar one: F, G, A, F. Bar two: A, B flat, A, G. Bar three repeats the idea higher: F, A, C, A. Bar four ends with A, G and a minim F. Each bar has four beats.', head('An example melody'), *melody_row(M1, K1, labels=L1), W('4 beats in every bar', 640, 420, s=40, c=Y, k='center'), clear=True),
        B('Add phrase marks, which are curved lines over each phrase, and dynamics. Mark the first phrase f for loud and the second phrase p for soft. Be original: make your own tune and do not copy someone else.', head('Phrases and dynamics'), *melody_row(M1, K1), LN((150, 175), (565, 175), BL, width=4, ctrl=(357, 150)), LN((620, 175), (1060, 175), GR, width=4, ctrl=(840, 150)), W('f', 360, 130, s=52, c=BL, k='center'), W('p', 840, 130, s=52, c=GR, k='center'), W('integrity: your own tune', 640, 420, s=38, c=Y, k='center'), clear=True),
    ])
    c = board('Writing a melody down', [
        B('To notate a melody, write the clef, the key signature and the time signature at the start. For F major this means a treble clef, one flat, B flat, and the numbers 4 over 4. Then write the notes bar by bar.', head('Start of the stave'), steps(['treble clef', 'key signature: one flat', 'time signature: 4/4', 'notes bar by bar, bar lines'], 200, 225, dy=80, s=48, colors=[BL, OR, GR, Y]), clear=True),
        B('Check your work. Does each bar have four beats? Are the notes on the right lines and spaces? Is every B written as B flat? Finish with a double bar line. Then sight read the melody to check it sounds as you planned.', head('Check it'), steps(['four beats in each bar?', 'notes on the right line or space?', 'B flat used?', 'double bar line at the end', 'sing or play it to check'], 200, 205, dy=64, s=44, colors=[BL, GR, OR, PK, Y]), clear=True),
    ])
    d = board('Performing melodies', [
        B('Before you perform, sing or play the scale of F major and its tonic arpeggio F, A, C, F, to warm up and set the key. Then sight read the melody slowly, one phrase at a time, and keep the beat steady.', head('Prepare and perform'), steps(['sing the F major scale', 'tonic arpeggio F A C F', 'read one phrase at a time', 'keep a steady beat'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Listen to melodies written by yourself and others and give kind feedback. Say what is interesting, and what could change: the rhythm, the pitches or the dynamics. Your friends are your audience and your helpers.', head('Listen and give feedback'), steps(['listen carefully', 'say what is interesting', 'suggest a variation', 'be kind and honest'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, PK]), clear=True),
    ])
    e = board('Melody in life', [
        B('Melody is part of songs, dances, drama, sports chants and ceremonies. A good tune helps people feel together and remember messages, such as songs about values and peace. Value melodies from your own culture and from others.', head('Why melody matters'), steps(['songs with messages about values', 'dance, drama and sport', 'brings people together', 'value all cultures'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each kind of variation to what changes', [('Rhythmic variation', 'The lengths of the notes'), ('Melodic variation', 'The pitches of some notes'), ('Dynamic variation', 'How loud or soft it is')]),
                   SORT('Is it the opening phrase or the answering phrase?', [('o', 'Opening phrase'), ('a', 'Answering phrase')], [('Starts the tune, like a question', 'o'), ('Repeats part with a variation', 'a'), ('Ends on the home note F', 'a'), ('Sets up the main idea', 'o')])],
            't2': [ORDER('Put the steps of composing a melody in order', ['Choose the F major scale notes', 'Plan two phrases of two bars', 'Write the opening phrase', 'Write the answering phrase with a variation', 'End on F and add dynamics']),
                   SCEN('Whose tune?', 'A classmate says: "Just copy a famous song and change one note." What is the best advice?', ('Make your own original tune, and do not copy', 'Correct! Integrity means making your own work.'), [('Copy it exactly', 'Copying someone\'s work is plagiarism.'), ('Do not compose at all', 'Everyone can try composing.')]),
                   ACT('Compose a melody', 'Compose a four-bar melody in F major.', ['Write the notes of F major on a treble stave.', 'Compose four bars in 4/4 with two phrases.', 'Add f and p marks, and a phrase mark over each phrase.', 'Play or sing it to a partner.'])],
            't3': [SORT('Does it belong at the start of a melody in F major?', [('y', 'Yes'), ('n', 'No')], [('Treble clef', 'y'), ('One flat (B flat)', 'y'), ('Time signature 4/4', 'y'), ('Three sharps', 'n'), ('A drum symbol', 'n')]),
                   ORDER('Put the steps of notating a melody in order', ['Write clef, key signature and time signature', 'Write the notes bar by bar', 'Check each bar has four beats', 'Add the double bar line', 'Sight read to check'])],
            't4': [ACT('Perform and listen', 'Perform melodies and give feedback.', ['Sing the F major scale and the arpeggio F A C F.', 'Sight read your melody, one phrase at a time.', 'Listen to a friend\'s melody and say what is interesting.', 'Suggest one rhythmic, melodic or dynamic change.'])],
            't5': [SCEN('A song with a message', 'Your class wants to use a tune to teach about peace. Why is melody a good choice?', ('A tune is easy to remember and brings people together', 'Correct! Melody helps people remember messages and unite.'), [('Because melodies are quiet', 'Melodies can be loud or soft.'), ('Because words are never needed', 'Songs often combine words and melody.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do we use variation to make a melody interesting?', TB(['Variation', 'What changes', 'Example'], ['Rhythmic', 'Lengths of notes', 'Same notes, new rhythm'], ['Melodic', 'Pitches', 'Move up instead of down'], ['Dynamic', 'Loudness', 'Loud phrase then soft phrase']), P('An <b>opening phrase</b> asks the question; the <b>answering phrase</b> is a variation that ends on the home note.'), kiq=True)]
    EX['t1'] = [('Name the three kinds of variation in a melody. (3 marks)', 'Rhythmic, melodic and dynamic.')]
    RV['t2'] = [Q('How do we compose a four-bar melody in F major in 4/4 time?', OL('Use the notes of the <b>F major scale</b>.', 'Write <b>four bars</b> of four beats.', 'Plan <b>two phrases</b>: opening and answering.', 'Add <b>phrase marks</b> and dynamics (f and p).', 'End on <b>F</b>.'), P('Be <b>original</b>: do not copy other peoples tunes.'))]
    EX['t2'] = [('Compose a four-bar melody in F major in 4/4 time. (5 marks)', 'Notes from F major, four bars of 4 beats, two phrases, ending on F.')]
    RV['t3'] = [Q('How do we notate a melody?', UL('Start with the <b>treble clef</b>, <b>key signature</b> (one flat for F major) and <b>time signature</b> (4/4).', 'Write the notes <b>bar by bar</b> with bar lines and a <b>double bar line</b> at the end.', 'Check every bar totals <b>4 beats</b>.'))]
    EX['t3'] = [('State what is written at the start of a melody in F major in 4/4. (3 marks)', 'Treble clef, B flat key signature, 4/4.')]
    RV['t4'] = [Q('How do we perform melodies in F major?', UL('Warm up with the <b>F major scale</b> and the <b>arpeggio F A C F</b>.', '<b>Sight read</b> one phrase at a time and keep a steady beat.', 'Give kind <b>feedback</b> on rhythm, pitch and dynamics.'))]
    EX['t4'] = [('Give two things to do before performing a melody. (2 marks)', 'Sing the scale and arpeggio; read slowly phrase by phrase.')]
    RV['t5'] = [Q('Why is melody important in Creative Arts and Sports?', UL('It helps us <b>remember messages</b> and values in songs.', 'It adds interest to <b>dance, drama and sport</b>.', 'It <b>brings people together</b> and shows our cultures.'), kiq=True)]
    EX['t5'] = [('State two uses of melody. (2 marks)', 'Songs with messages; accompanying dance or sports.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Changing the loudness of a phrase is:', 'Dynamic variation', ['Rhythmic variation', 'Melodic variation', 'A key change']), mcq(T[0], 'The opening phrase is like a:', 'Question', ['Answer', 'Rest', 'Title']), mcq(T[0], 'The answering phrase usually ends on:', 'The home note', ['A rest', 'The highest note', 'A random note']), tf(T[0], 'Variation makes a melody more interesting.', True)]
    Q_['t2'] = [mcq(T[1], 'A four-bar melody in 4/4 has:', '16 beats', ['4 beats', '8 beats', '12 beats']), mcq(T[1], 'In F major the flat note is:', 'B flat', ['E flat', 'A flat', 'D flat']), mcq(T[1], 'f means:', 'Loud', ['Soft', 'Fast', 'Slow']), mcq(T[1], 'Composing with integrity means:', 'Making your own tune', ['Copying a song', 'Never composing', 'Using no notes']), tf(T[1], 'A melody in F major usually ends on F.', True)]
    Q_['t3'] = [mcq(T[2], 'The time signature 4/4 means:', 'Four crotchet beats in a bar', ['Four bars in a song', 'Four flats', 'Four singers']), mcq(T[2], 'The key signature of F major has:', 'One flat', ['No flats', 'Two sharps', 'Three flats']), tf(T[2], 'A double bar line shows the end of the piece.', True)]
    Q_['t4'] = [mcq(T[3], 'Sight reading means:', 'Reading and playing music you have not seen before', ['Copying by ear only', 'Writing music', 'Only listening']), mcq(T[3], 'The tonic arpeggio in F major is:', 'F A C F', ['F G A B', 'F E D C', 'F F F F']), tf(T[3], 'Feedback should be kind and honest.', True)]
    Q_['t5'] = [mcq(T[4], 'Melody helps people to:', 'Remember messages and feel together', ['Stay silent', 'Forget values', 'Avoid songs']), tf(T[4], 'Songs often carry messages about values.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A tune', 'melody'), ('A short musical sentence', 'phrase'), ('Changing a phrase a little', 'variation'), ('How loud or soft', 'dynamics'), ('The home note of a key', 'tonic')], hero='baraka')
