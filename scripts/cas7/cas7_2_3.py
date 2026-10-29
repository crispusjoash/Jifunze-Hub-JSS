"""Creative Arts and Sports Grade 7: 2.3 Composing Melody"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from c7 import topic

ID, TITLE = "2-3", "Composing Melody"
KIQ = ["How do music, Visual Arts and physical fitness skills contribute to composing melody?"]
OUT = [("a", "Outline the qualities of a good melody"), ("b", "Compose and notate four-bar melodies in C major"), ("c", "Create a window card design inspired by the melody"), ("d", "Perform simple pieces in C major with movement and appreciate melody")]
GLOSS = [("Melody", "A tune: a line of musical notes of different pitch and length."), ("Contour", "The shape a melody makes as it rises and falls."), ("Phrase", "A short musical idea, like a sentence in speech; here two bars long."), ("Question and answer phrase", "A first phrase that feels unfinished, answered by a phrase that sounds finished."), ("Curwen hand signs", "Hand shapes that show the notes of the scale, such as doh and soh."), ("Calligraphy", "Beautiful, decorative handwriting.")]
T = [
 topic("Qualities of a Good Melody",
  ("A melody is a tune. A good melody can be sung easily, so most steps are small and the leaps are mostly of a third. It has a clear shape or contour, rising and falling in a way that pleases the ear. It has symmetry, meaning one part balances another, like a question and an answer. Sing familiar tunes and notice these qualities.", "Singable, shaped, balanced", ["singable, with small leaps", "clear shape (contour)", "symmetry: parts balance", "sing known tunes to notice"]),
  ("A good melody in C major usually starts on doh, mi or soh (C, E or G) and ends on doh (C), the home note, so it sounds finished. Tunes that begin and end on different, odd notes feel unfinished. Test a melody by singing it: does it start well, move smoothly and end on doh?", "Starting and ending", ["start on doh, mi or soh", "end on doh, the home note", "move smoothly", "test by singing it"]),
  [("sort", "Quality of a good melody or not?", [("y", "Good quality"), ("n", "Poor quality")], [("Easy to sing", "y"), ("Wild leaps all the time", "n"), ("Ends on doh", "y"), ("Has no shape at all", "n"), ("Starts on mi or soh", "y")])],
  ("ul", "What makes a good melody?", ["<b>Singable</b> with leaps of a third.", "Clear <b>contour</b> and <b>symmetry</b>.", "Starts on <b>doh, mi or soh</b>; ends on <b>doh</b>."], False),
  ("State three qualities of a good melody. (3 marks)", "It is singable, has a clear shape and ends on doh."),
  [("m", "A melody in C major usually ends on:", "doh (C)", ["ray (D)", "te (B)", "fa (F)"]), ("m", "The shape of a melody is its:", "contour", ["time signature", "rest", "tone"]), ("t", "A good melody is easy to sing.", True)]),
 topic("Composing and Notating Four-Bar Melodies",
  ("Compose a melody as two phrases of two bars each: a question phrase and an answer phrase. The question phrase ends on a note that feels unfinished, such as re or soh. The answer phrase may begin like the question but ends on doh. Together they make a four-bar melody. Choose a time signature such as 2/4 or 4/4 and write the rhythm first.", "Question and answer", ["two bars question + two bars answer", "question ends unfinished", "answer ends on doh", "choose time signature first"]),
  ("Notate the melody on the treble staff in C major: put the clef at the start, then the time signature, then the notes with correct note values and bar lines, ending with a double bar line. Check that every bar adds up. Sing it and play it on a keyboard or recorder. Change a note or two if it is hard to sing and sing it again.", "Writing it down", ["clef, time signature, notes", "correct note values and bar lines", "double bar line at the end", "sing and improve it"]),
  [("order", "Order the steps of composing", ["Choose the time signature", "Write the rhythm", "Compose the 2-bar question", "Compose the 2-bar answer", "Notate, sing and check"]), ("act", "Compose", "Compose and write a four-bar melody in C major, then sing it.", ["Rhythm first.", "Question phrase.", "Answer phrase ending on doh.", "Sing it."])],
  ("ol", "How do we compose a four-bar melody?", ["Choose the <b>time signature</b>.", "Make a <b>2-bar question</b>.", "Make a <b>2-bar answer</b> ending on <b>doh</b>.", "<b>Notate</b> it on the treble staff.", "<b>Sing</b> and improve it."], False),
  ("Explain a question and answer phrase. (2 marks)", "The question phrase sounds unfinished; the answer phrase follows and ends on doh to sound finished."),
  [("m", "A four-bar melody has:", "two 2-bar phrases", ["one 8-bar phrase", "no phrases", "ten bars"]), ("m", "The answer phrase usually ends on:", "doh", ["te", "fa", "a rest only"]), ("t", "We write the clef at the start of the staff.", True)]),
 topic("A Window Card Inspired by the Melody",
  ("A one-fold window card is made from a piece of card folded in half. Cut a window shape in the front page. Inside the window, draw or paint a picture inspired by the melody, such as the mood or the story of the tune. Keep the picture colourful and neat. Use scissors carefully.", "Making the window", ["fold card in half", "cut a window in the front", "illustrate the mood of the tune", "use scissors carefully"]),
  ("Decorate around the window with found objects such as paper, buttons, beads and straws, and add music signs like clefs and notes. Write your melody inside the card, and sign the card with calligraphy. Use found materials to conserve the environment. Display the cards and give each other feedback.", "Decorating and signing", ["decorate with found objects", "add notes and clefs", "write the melody inside", "sign in calligraphy"]),
  [("order", "Order the card-making steps", ["Fold the card", "Cut a window", "Illustrate inside the window", "Decorate with found objects", "Write the melody and sign it"])],
  ("ol", "How do we make the window card?", ["<b>Fold</b> the card in half.", "<b>Cut</b> a window in the front.", "<b>Illustrate</b> inside the window.", "<b>Decorate</b> with found objects.", "Add the <b>melody</b> and sign."], False),
  ("Name two found objects you can use to decorate a card. (2 marks)", "Buttons and beads (or straws, paper)."),
  [("m", "A window card has a:", "cut-out window on the front", ["drum", "ball", "net"]), ("m", "Calligraphy is:", "decorative handwriting", ["a scale", "a dance", "a javelin"]), ("t", "We can use found objects to decorate the card.", True)]),
 topic("Performing Melodies in C Major",
  ("Sight read four-bar melodies in C major using your voice, a descant recorder or another Western instrument. Look at the time signature and key, find doh, and check the rhythm first. Sing or play steadily, breathe at the end of phrases and keep to the beat. Practise slowly, then faster.", "Singing and playing", ["find doh and the time signature", "check the rhythm first", "breathe at the end of phrases", "practise slowly, then faster"]),
  ("Perform melodies with Curwen hand signs and body movements such as clapping, tapping, marching, swaying and swinging to make a warm-up routine. Perform for the class and appreciate how melody expresses feelings. Give kind feedback on pitch, rhythm and expression.", "Hand signs and movement", ["use Curwen hand signs", "clap, tap, march, sway, swing", "perform for the class", "feedback on pitch and rhythm"]),
  [("act", "Perform", "Sing your four-bar melody with Curwen hand signs and a clapped beat.", ["Find doh.", "Sing steadily.", "Use hand signs.", "Give feedback."]), ("sort", "Good performance habit or not?", [("g", "Good habit"), ("n", "Not helpful")], [("Checking the rhythm first", "g"), ("Rushing the beat", "n"), ("Breathing at phrase ends", "g"), ("Giving rude comments", "n")])],
  ("ul", "How do we perform a melody?", ["<b>Sight read</b> in C major, rhythm first.", "Use <b>hand signs</b> and <b>movements</b>.", "Give <b>kind feedback</b>."], False),
  ("State two things to check before sight reading a melody. (2 marks)", "The time signature and the key (where doh is); also the rhythm."),
  [("m", "Curwen hand signs show:", "notes of the scale", ["scores in a match", "colours", "rests only"]), ("m", "Before singing a new melody we:", "check the rhythm", ["run away", "close the book", "change the key"]), ("t", "We should breathe at the end of phrases.", True)]),
]
GAME = [("A tune of notes of different pitch", "melody"), ("The shape a melody makes", "contour"), ("A short musical idea", "phrase"), ("Hand shapes for notes of the scale", "curwen hand signs")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='baraka')
