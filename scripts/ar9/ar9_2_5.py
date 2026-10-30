"""Arabic Grade 9: 2.5 Reading for Information, Vocabulary meaning (fun and enjoyment)"""
from _h import *

ID, TITLE = "2-5", "Reading for Information: Fun and Plans"
KIQ = ["Why is it good to make plans before carrying out activities?", "How can you infer the meaning of new words?"]
OUT = [("a", "Identify vocabulary from a text about plans and appointments"), ("b", "Infer the meaning of unfamiliar words from context and word roots"), ("c", "Embrace new vocabulary")]
GLOSS = [("مفردات (mufradat)", "Vocabulary, a set of words."), ("جذر (jadhr)", "The root, usually three letters, from which related words come."), ("Context", "The words around a word that help you guess its meaning."), ("خطة (khutta)", "A plan."), ("Infer", "To work out a meaning from clues."), ("Word wall", "A display of words you have learnt.")]

T = [
 tp("Vocabulary in Texts on Plans",
    ("Read: يَوْمُ الْجُمُعَةِ عُطْلَةٌ. سَنَذْهَبُ فِي رِحْلَةٍ إِلَى الْحَدِيقَةِ. لَدَيْنَا مَوْعِدٌ مَعَ الْمُعَلِّمِ الْأَسْبُوعَ الْقَادِمَ. Underline the words about plans: عطلة holiday, رحلة trip, موعد appointment, الأسبوع القادم next week.", "Plan words", "عطلة: holiday|رحلة: trip|موعد: appointment|الأسبوع القادم: next week"),
    ("List the new words in your notebook with their meaning and one sentence of your own. Add words for fun: لعبة game, حديقة park, صديق friend, مباراة match. Group the words under headings such as places, activities and time.", "Word list", "write the word|write its meaning|add your own sentence|group by topic"),
    ("Word", [("عطلة", "Holiday"), ("حديقة", "Park"), ("صديق", "Friend"), ("مباراة", "Match")]),
    ("Word list", "Make a vocabulary list from a text.", "Underline new words.|Write meanings.|Add your own sentence.|Group by topic."),
    ("Why is it good to make plans before carrying out activities?", "Plans <b>save</b> time.|Everyone knows what to <b>do</b>.|Words like موعد help us <b>talk</b> about plans."),
    ("Write the Arabic word for holiday. (1 mark)", "عطلة ('utla)."),
    (("Which word means a trip?", "رحلة", "موعد|عطلة|صديق"), ("حديقة means:", "park", "friend|match|plan"), ("A word list helps you remember vocabulary.", True))),
 tp("Guessing Meaning from Context and Roots",
    ("When you meet an unknown word, read the whole sentence. Which words are around it? Which words does it agree with?", "Using context", "read the whole sentence|look at nearby words|make a guess|check in a dictionary"),
    ("Arabic words come from roots, usually three letters. The root ك ت ب gives the idea of writing: كَتَبَ he wrote, كِتَابٌ a book, كَاتِبٌ a writer, مَكْتَبَةٌ a library, مَكْتُوبٌ written. Finding the root helps you guess the family of meanings.", "The root", "كتب: write|كتاب: a book|كاتب: a writer|مكتبة: a library"),
    ("Word", [("كتاب", "Book"), ("كاتب", "Writer"), ("مكتبة", "Library"), ("كتب", "He wrote")]),
    ("Root hunt", "Find words from one root.", "Find the three root letters.|List related words.|Guess the shared idea.|Check in a dictionary."),
    ("How can you infer the meaning of new words?", "Read the <b>context</b>.|Find the three-letter <b>root</b>.|Then <b>check</b> in a dictionary."),
    ("Give the root idea of كتاب, كاتب and مكتبة. (1 mark)", "Writing (the root ك ت ب)."),
    (("A writer in Arabic is:", "كاتب", "مكتبة|كتاب|كتب"), ("Many Arabic words come from a root of:", "three letters", "one letter|nine letters|no letters"), ("Context helps you guess a word's meaning.", True))),
 tp("Building a Word Wall",
    ("Embrace new vocabulary by using it. Put each new word on a card with the Arabic on one side and the meaning on the other. Display them on a word wall in the classroom and add a picture where you can.", "Word wall", "write Arabic on one side|meaning on the other|add a picture|add the root"),
    ("Use new words in a conversation or a paragraph in the same week. Words you use stay in your memory. Play a game with the cards: one learner says the Arabic, the other the meaning, then swap.", "Use the words", "use new words in speech|use them in writing|play a card game|celebrate progress"),
    ("Method", [("Cards", "Arabic and meaning"), ("Wall", "Display for all to see"), ("Game", "Say and match"), ("Use", "Speak and write with them")]),
    ("Card game", "Learn words with cards.", "Make ten cards.|Say the Arabic.|Your partner gives the meaning.|Swap roles."),
    ("Why should we embrace new vocabulary?", "It lets us say <b>more</b>.|Using words keeps them in <b>memory</b>.|A word wall is <b>shared</b> learning."),
    ("Give one way to remember new words. (1 mark)", "Use them in speech or writing (or make cards)."),
    (("A word wall is:", "a display of learnt words", "a tall fence|a test paper|a dictionary only"), ("To remember a word you should:", "use it often", "never say it|hide it|forget it"), ("Playing card games can help you learn words.", True))),
]
GAME = [("Holiday, in Arabic", "'utla"), ("The three-letter source of many Arabic words", "root"), ("A book, in Arabic", "kitab"), ("The words around a word that help you guess", "context")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
