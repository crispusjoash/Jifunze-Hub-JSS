"""Arabic Grade 9: 2.9 Extensive Reading, Library skills (getting around)"""
from _h import *

ID, TITLE = "2-9", "Extensive Reading: Getting Around"
KIQ = ["How do you find interesting reading materials?"]
OUT = [("a", "Identify reading resources from a wider range of sources"), ("b", "Track reading progress with a reading log"), ("c", "Develop a positive attitude towards reading")]
GLOSS = [("مكتبة (maktaba)", "A library."), ("قصة (qissa)", "A story."), ("مجلة (majalla)", "A magazine."), ("Reading log", "A record of the texts you read, with dates and short notes."), ("Extensive reading", "Reading many texts for pleasure and general understanding."), ("Catalogue", "A list of all the books in a library.")]

T = [
 tp("Finding Reading Materials",
    ("Many sources have Arabic texts: مكتبة maktaba, a library; كتاب kitab, a book; مجلة majalla, a magazine; جريدة jarida, a newspaper; قصة qissa, a story; and the internet.", "Sources", "مكتبة: library|مجلة: magazine|جريدة: newspaper|قصة: story"),
    ("In the library, the books are arranged by subject. Use the catalogue and the shelf labels to find an Arabic story. Ask the librarian, أمين المكتبة, for help politely.", "In the library", "use the catalogue|read the shelf labels|ask the librarian politely|return books on time"),
    ("Source", [("مكتبة", "Library"), ("مجلة", "Magazine"), ("جريدة", "Newspaper"), ("قصة", "Story")]),
    ("Library visit", "Find an Arabic book in the library.", "Look in the catalogue.|Find the shelf.|Check a page for difficulty.|Borrow it politely."),
    ("How do you find interesting reading materials?", "Look in <b>libraries</b> and online.|Choose the right <b>level</b>.|Pick a <b>topic</b> you like."),
    ("Write the Arabic word for library. (1 mark)", "مكتبة (maktaba)."),
    (("A newspaper in Arabic is:", "جريدة", "مكتبة|قصة|مجلة"), ("A library catalogue is:", "a list of its books", "a kind of chair|a game|a story"), ("Library books should be returned on time.", True))),
 tp("Tracking Reading with a Log",
    ("A reading log is a record of what you read. Draw a table with columns: التاريخ date, العنوان title, الكاتب author, عدد الصفحات pages, ملاحظة note. After each text, add a line.", "Reading log", "التاريخ: date|العنوان: title|الكاتب: author|ملاحظة: note"),
    ("Set a goal such as one short Arabic text a week and mark it when done. Write a note on what you liked or learnt, or a new word with its meaning. Share your log with a friend and compare. Increase the difficulty as you progress.", "Goals and notes", "set a weekly goal|write a short note|add a new word|share and compare"),
    ("Column", [("التاريخ", "Date"), ("العنوان", "Title"), ("الكاتب", "Author"), ("ملاحظة", "Note")]),
    ("My log", "Start a reading log.", "Draw the columns.|Write your first text.|Add a new word.|Set a weekly goal."),
    ("Why do we keep a reading log?", "It shows our <b>progress</b>.|It records new <b>words</b>.|Goals keep us <b>motivated</b>."),
    ("Name one column in a reading log. (1 mark)", "Date, title, author or note."),
    (("The Arabic for author is:", "الكاتب", "العنوان|التاريخ|الصفحة"), ("A reading goal can be:", "one text a week", "no reading at all|lose the book|never write"), ("A log can show how much we have read.", True))),
 tp("A Positive Attitude to Reading",
    ("A positive attitude makes reading a pleasure. Read where it is quiet and comfortable, at a fixed time each day. Read stories about travel, such as a journey by bus or train: ركبت الحافلة إلى المدينة, I rode the bus to the city.", "Make time for reading", "quiet comfortable place|fixed time each day|stories about travel|read what you enjoy"),
    ("Share what you read. Hold a reading club where learners recommend an Arabic text and say why. Encourage each other: ما شاء الله, wonderful, and أحسنت, well done. Reading widely makes you a better speaker and writer, and it can help you for life.", "Reading club", "recommend a text|give a reason|encourage each other|keep reading every week"),
    ("Word", [("أحسنت", "Well done"), ("ما شاء الله", "How wonderful"), ("حافلة", "Bus"), ("رحلة", "Journey")]),
    ("Reading club", "Hold a short reading club.", "Choose a text.|Tell the group about it.|Say why it is good.|Encourage others with أحسنت."),
    ("Why should we have a positive attitude to reading?", "It makes reading a <b>pleasure</b>.|Wide reading builds <b>language</b>.|It supports lifelong <b>learning</b>."),
    ("Say in Arabic: Well done. (1 mark)", "أحسنت (ahsant)."),
    (("حافلة means:", "bus", "train|house|town"), ("A reading club lets learners:", "share what they read", "stop reading|forget books|play only"), ("Reading widely improves speaking and writing.", True))),
]
GAME = [("Library, in Arabic", "maktaba"), ("Newspaper, in Arabic", "jarida"), ("A record of the texts you have read", "reading log"), ("Well done, in Arabic", "ahsanta")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
