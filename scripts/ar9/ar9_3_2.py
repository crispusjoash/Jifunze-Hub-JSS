"""Arabic Grade 9: 3.2 Guided Writing, Handwriting (family)"""
from _h import *

ID, TITLE = "3-2", "Handwriting: Family"
KIQ = ["How can you improve your Arabic handwriting?", "What makes a story well written?"]
OUT = [("a", "Identify the features of good Arabic handwriting and writing styles"), ("b", "Write a short story about the family neatly"), ("c", "Develop interest in writing Arabic by hand")]
GLOSS = [("خط (khatt)", "Handwriting or calligraphy."), ("خط النسخ (khatt an-naskh)", "A clear, rounded style used in books and schools."), ("خط الرقعة (khatt ar-ruq'a)", "A quick, simple style used in everyday handwriting."), ("Baseline", "The invisible line along which letters sit."), ("Connected letters", "Letters joined to the next letter in a word."), ("Dots (نقاط)", "Dots above or below letters that separate letters of similar shape.")]

T = [
 tp("Features of Good Arabic Handwriting",
    ("Arabic is written from right to left, with letters joined along a line. Most letters join to the next, and each has up to four shapes: alone, at the start, in the middle and at the end.", "Right to left and joined", "write right to left|letters join on a line|each letter has up to four shapes|ع، عـ، ـعـ، ـع"),
    ("Six letters join only to the letter before them and never to the next: ا د ذ ر ز و. After one of these, start the next letter in its first shape, as in the word والد. Dots must be placed correctly, because ب ت ث differ only in their dots.", "The non-joiners", "ا د ذ ر ز و do not join forward|dots must be correct|keep to the baseline|keep letters even"),
    ("Feature", [("ا د ذ ر ز و", "Do not join to the next letter"), ("نقاط", "Dots that separate letters"), ("خط النسخ", "Clear style for books"), ("خط الرقعة", "Quick everyday style")]),
    ("Copy it", "Copy a line of Arabic neatly.", "Sit upright and hold the pen lightly.|Write from right to left.|Keep to the baseline.|Check the dots."),
    ("How can you improve your Arabic handwriting?", "Keep to the <b>baseline</b>.|Place the <b>dots</b> carefully.|Practise <b>every</b> day."),
    ("Name two features of Arabic writing. (1 mark)", "It is written from right to left and the letters are joined."),
    (("Which letter does NOT join to the next letter?", "د", "ب|ع|س"), ("Dots on letters are important because they:", "separate similar letters", "decorate only|slow writing|are optional"), ("Arabic is written from right to left.", True))),
 tp("Writing a Family Story",
    ("Write a short story about your family. Begin with an opening: في يوم الجمعة زرنا جدتي. Add what happened: تناولنا الغداء معا، ولعبت مع ابن عمي. End with a closing: كان يوما جميلا. A story has a beginning, middle and end.", "Beginning, middle, end", "opening: who and when|middle: what happened|ending: how you felt|keep sentences short"),
    ("Before writing, plan with a few words: who, where, when, what. Write a first draft, then check spelling and dots. Write your final copy slowly. Check that the story is clear, the order is logical and the characters are named.", "Plan, draft, write", "plan who, where, when, what|write a draft|check spelling and dots|copy neatly with a title"),
    ("Part", [("البداية", "Beginning"), ("الوسط", "Middle"), ("النهاية", "End"), ("العنوان", "Title")]),
    ("Write a story", "Write a four-sentence family story.", "Plan who, where and when.|Write the opening sentence.|Write what happened.|End with a closing sentence."),
    ("What makes a story well written?", "A clear <b>beginning</b>, middle and end.|Sentences in <b>order</b>.|Neat, <b>correct</b> writing."),
    ("Give a title in Arabic for a story about a visit to your grandmother. (1 mark)", "زيارة الجدة (ziyarat al-jadda)."),
    (("A story has:", "a beginning, middle and end", "only an end|only a title|no order"), ("البداية means:", "the beginning", "the end|the title|the line"), ("A plan helps before writing a story.", True))),
 tp("Styles of Arabic Writing",
    ("Arabic is written in beautiful styles. خط النسخ, naskh, is round and clear and is used in books and the Quran. خط الرقعة, ruq'a, is quick and simple and is used for everyday notes. Look at samples of both.", "Two everyday styles", "نسخ: round and clear|رقعة: quick and simple|compare samples|same letters, different look"),
    ("Practise a short family phrase in a style you like, such as أسرتي أجمل ما عندي, my family is the best I have. Use a pen with a flat tip or a pencil with a gentle slant. Display your best work on the class wall.", "Practise a style", "choose a phrase|use a flat pen or pencil|write slowly|display your best"),
    ("Style", [("نسخ", "Round and clear"), ("رقعة", "Quick and simple"), ("خط", "Handwriting or calligraphy"), ("لوحة", "A framed piece of writing")]),
    ("Calligraphy", "Write a family phrase in a chosen style.", "Pick the phrase.|Choose a style.|Write slowly.|Display the work."),
    ("Why is it good to know different writing styles?", "Each style has a <b>use</b>.|Calligraphy is an <b>art</b>.|It makes writing <b>interesting</b>."),
    ("Which style is quick and everyday? (1 mark)", "خط الرقعة (ruq'a)."),
    (("Which style is quick and used for everyday notes?", "رقعة", "نسخ|ثلث|كوفي"), ("أسرة means:", "family", "school|friend|town"), ("Handwriting can be an art.", True))),
]
GAME = [("Handwriting or calligraphy, in Arabic", "khatt"), ("A round, clear style used in books", "naskh"), ("The invisible line letters sit on", "baseline"), ("Dots on letters, in Arabic", "nuqat")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
