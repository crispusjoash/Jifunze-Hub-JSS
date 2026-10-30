"""Arabic Grade 9: 3.7 Guided Writing, Poetry (my body)"""
from _h import *

ID, TITLE = "3-7", "Writing a Simple Poem: My Body"
KIQ = ["How can you compose a simple poem?"]
OUT = [("a", "Construct simple sentences with descriptive words about health and the body"), ("b", "Compose a simple poem"), ("c", "Develop interest in reciting and reviewing poems")]
GLOSS = [("قصيدة (qasida)", "A poem."), ("قافية (qafiya)", "Rhyme, the repeated ending sound of lines."), ("وزن (wazn)", "Rhythm, the beat of a poem."), ("شعر (shi'r)", "Poetry."), ("Descriptive word", "A word that tells how something looks, sounds or feels."), ("Recite", "To say a poem aloud, usually from memory.")]

T = [
 tp("Descriptive Sentences About the Body",
    ("Describe parts of your body and how you feel using adjectives. عيناي واسعتان, my eyes are wide. يداي نظيفتان, my hands are clean. أنا نشيط, I am active; أنا قوي, I am strong; أنا مريض اليوم, I am sick today.", "Describing me", "عيناي: my two eyes|يداي: my two hands|نشيط: active|قوي: strong"),
    ("Listen to a recording and write sentences with the words you hear. Put the feeling first and the body part second: أشعر بألم في رأسي. جسمي سليم, my body is healthy. أغسل يدي قبل الأكل, I wash my hands before eating.", "Sentences from listening", "listen and write|feeling and body part|health habits|keep a word list"),
    ("Word", [("نشيط", "Active"), ("سليم", "Healthy"), ("نظيف", "Clean"), ("قوي", "Strong")]),
    ("Write it", "Write four sentences about your body.", "Name a body part.|Add a describing word.|Write a health habit.|Read them aloud."),
    ("How do descriptive words help in a poem?", "They show <b>how</b> something is.|They give <b>pictures</b> in the mind.|They carry <b>feeling</b>."),
    ("Write the Arabic word for clean. (1 mark)", "نظيف (nazif)."),
    (("Which word means healthy?", "سليم", "مريض|متعب|جائع"), ("يداي نظيفتان means:", "my hands are clean", "my head hurts|my eyes are red|my legs are long"), ("A describing word tells how something is.", True))),
 tp("Composing a Simple Poem",
    ("A poem uses rhythm and rhyme. In Arabic poetry the ending sound is the قافية qafiya. Lines end alike: عيني ترى الجمال / وأذني تسمع الكلام. A simple poem about the body: عيني ترى، أذني تسمع، فمي يقول، يدي تعمل، ورجلي تمشي.", "A simple poem", "عيني ترى: my eye sees|أذني تسمع: my ear hears|فمي يقول: my mouth speaks|يدي تعمل: my hand works"),
    ("To compose, choose a theme (my body), list words, then find words that rhyme. Rhyming endings: الصحة / الراحة, health / rest; جسمي / علمي. Write four lines with a similar beat, read them aloud, and change words that do not sound right.", "Make it rhyme", "choose a theme|list words|find rhymes الصحة / الراحة|read aloud to check the beat"),
    ("Term", [("قافية", "Rhyme"), ("وزن", "Rhythm"), ("عنوان", "Title"), ("بيت", "A line of poetry")]),
    ("Compose", "Compose a four-line poem about the body.", "Pick a theme.|List words that rhyme.|Write four lines.|Give it a title."),
    ("How can you compose a simple poem?", "Choose a <b>theme</b>.|Find <b>rhyming</b> words.|Keep a steady <b>beat</b>."),
    ("Write the Arabic word for rhyme. (1 mark)", "قافية (qafiya)."),
    (("A line of poetry in Arabic is called a:", "بيت", "قصة|رسالة|خبر"), ("Rhyme is the repeated:", "ending sound", "first letter|title|colour"), ("A poem can be short.", True))),
 tp("Reviewing and Reciting",
    ("After writing, review your poem. Is each line clear? Do the lines rhyme and keep the beat? Is each word spelled correctly? Swap poems with a partner, who gives one comment for each line. Make changes and write the final copy neatly.", "Review", "is each line clear|do lines rhyme|check spelling|swap and comment"),
    ("Recite your poem to the class. Speak clearly, use your voice to show feeling, and pause at the end of each line. Use gestures such as pointing to the eye or ear. Hold a poetry reading and applaud each reader, saying أحسنت.", "Recite", "speak clearly|show feeling with your voice|use gestures|applaud with أحسنت"),
    ("Step", [("Write", "Compose the poem"), ("Review", "Check rhyme and spelling"), ("Recite", "Say it aloud"), ("Applaud", "Say أحسنت")]),
    ("Poetry reading", "Recite your poem.", "Practise aloud.|Add gestures.|Recite to the class.|Listen to others."),
    ("Why do we review and recite poems?", "Reviewing makes the poem <b>better</b>.|Reciting builds <b>confidence</b>.|It helps us remember <b>words</b>."),
    ("What do we say to praise a reader? (1 mark)", "أحسنت (ahsanta)."),
    (("To recite a poem we say it:", "aloud, with feeling", "in silence only|without words|backwards"), ("قصيدة means:", "poem", "recipe|doctor|map"), ("Poems should be reviewed before the final copy.", True))),
]
GAME = [("Poem, in Arabic", "qasida"), ("Rhyme, in Arabic", "qafiya"), ("Clean, in Arabic", "nazif"), ("To say a poem aloud", "recite")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
