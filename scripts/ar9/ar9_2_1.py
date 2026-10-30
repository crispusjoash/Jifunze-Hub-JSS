"""Arabic Grade 9: 2.1 Guided Reading, Reading Fluency (greetings)"""
from _h import *

ID, TITLE = "2-1", "Reading Greetings Fluently"
KIQ = ["How can you ensure fluency in reading Arabic?"]
OUT = [("a", "Read a text on formal greetings and observe correct pronunciation"), ("b", "Apply an appropriate reading speed"), ("c", "Develop interest in reading Arabic")]
GLOSS = [("حركات (harakat)", "The short vowel marks written above or below Arabic letters."), ("فتحة (fatha)", "A small stroke above a letter that gives the sound a."), ("ضمة (damma)", "A small loop above a letter that gives the sound u."), ("كسرة (kasra)", "A small stroke below a letter that gives the sound i."), ("سكون (sukun)", "A small circle showing that a letter has no vowel."), ("Fluency", "Reading smoothly, correctly and at a comfortable speed.")]

T = [
 tp("Reading Greetings Correctly",
    ("Arabic is read from right to left. Read this exchange aloud: السَّلامُ عَلَيْكُمْ. وَعَلَيْكُمُ السَّلامُ. How are you? كَيْفَ حالُكَ؟ I am well: أَنا بِخَيْرٍ.", "Right to left", "start at the right|follow the vowel marks|say each word fully|read the exchange aloud"),
    ("The three short vowels are fatha, a small stroke above the letter (بَ ba); damma, a small loop above (بُ bu); and kasra, a small stroke below (بِ bi). A sukun, a small circle (بْ), shows no vowel. Practise reading كَتَبَ، كُتُبٌ، كِتابٌ.", "Short vowels", "فتحة: a (بَ)|ضمة: u (بُ)|كسرة: i (بِ)|سكون: no vowel (بْ)"),
    ("Mark", [("فتحة", "Short vowel a"), ("ضمة", "Short vowel u"), ("كسرة", "Short vowel i"), ("سكون", "No vowel")]),
    ("Read aloud", "Read a greeting dialogue between two people.", "Find the first word on the right.|Say each vowel mark.|Read the whole line.|Swap with a partner."),
    ("How can you ensure fluency in reading Arabic?", "Read from <b>right to left</b>.|Watch the <b>vowel marks</b>.|Practise <b>aloud</b> every day."),
    ("In which direction is Arabic read? (1 mark)", "From right to left."),
    (("The small stroke above a letter giving the sound a is the:", "fatha", "kasra|damma|sukun"), ("بِ is read:", "bi", "ba|bu|b"), ("Arabic is read from left to right.", False))),
 tp("Reading Speed and Pace",
    ("Reading speed should match the text. Read greetings and names slowly so that every sound is clear, and read familiar phrases a little faster. Do not rush: fast but wrong reading is of no use. Do not read so slowly that the sentence breaks apart.", "Finding the right pace", "slow for new words|faster for known phrases|never rush|pause at the end of a sentence"),
    ("Try the same text at three speeds with a partner: too slow, too fast and just right. Which speed was easiest to follow? Use a finger or ruler under the line to keep your place and move from right to left.", "Test your pace", "read slowly|read too fast|find the best pace|use a ruler under the line"),
    ("Speed", [("Too slow", "Words break apart"), ("Too fast", "Sounds are lost"), ("Just right", "Clear and smooth"), ("Pause", "Rest at the end of a sentence")]),
    ("Pace test", "Read a greeting text at three speeds.", "Read slowly.|Read quickly.|Choose the best pace.|Ask your partner which was clearest."),
    ("How should you choose a reading speed?", "Slow for <b>new</b> words.|Faster for <b>known</b> phrases.|Always keep the words <b>clear</b>."),
    ("Why should you not read too fast? (1 mark)", "The sounds are lost and the listener cannot follow."),
    (("The best reading pace is:", "clear and steady", "as fast as possible|as slow as possible|different every word"), ("A ruler under the line helps you:", "keep your place", "find rhymes|draw|count"), ("Pausing at the end of a sentence helps.", True))),
 tp("Enjoying Reading in Arabic",
    ("Reading Arabic is rewarding. It connects you to the Quran, to books, newspapers and the many people who speak Arabic across the world. Choose short, simple texts at first, such as a dialogue between a pupil and a teacher: مَرْحَباً يا مُعَلِّمُ.", "Why read Arabic", "it opens a rich culture|it links to many countries|start with short texts|read about topics you like"),
    ("Make reading a habit. Read a little each day, share new words with a friend and keep a list in a notebook. مَرْحَباً marhaban, hello; أَهْلاً ahlan, welcome. Celebrate each new text you can read. Interest grows when you succeed.", "Build a habit", "read a little every day|share new words|keep a word list|celebrate progress"),
    ("Greeting", [("مرحبا", "Hello"), ("أهلا", "Welcome"), ("يا معلم", "O teacher"), ("إلى اللقاء", "Goodbye, until we meet")]),
    ("Reading plan", "Plan how you will read Arabic each day.", "Pick a short text.|Read it aloud.|Note three new words.|Share them with a friend."),
    ("Why should we enjoy reading Arabic?", "It builds <b>fluency</b>.|It connects us with other <b>people</b>.|A daily <b>habit</b> makes it easy."),
    ("Give one way to build a reading habit. (1 mark)", "Read a little each day (or keep a word list)."),
    (("أهلا means:", "welcome", "goodbye|thank you|sorry"), ("A good way to begin reading is with:", "short simple texts", "long hard texts|no texts|only pictures"), ("Reading daily improves fluency.", True))),
]
GAME = [("The short vowel a, written above a letter", "fatha"), ("The mark showing no vowel", "sukun"), ("Reading smoothly and correctly", "fluency"), ("Hello, in Arabic", "marhaban")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
