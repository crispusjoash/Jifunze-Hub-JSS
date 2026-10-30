"""Arabic Grade 9: 3.9 Guided Writing, Essay writing (getting around)"""
from _h import *

ID, TITLE = "3-9", "Writing an Essay: Getting Around"
KIQ = ["How do we write directions to school facilities?", "What are the parts of a good essay?"]
OUT = [("a", "Outline the characteristics of a good essay"), ("b", "Compose an essay on locating school facilities"), ("c", "Develop a positive attitude towards writing essays")]
GLOSS = [("موضوع (mawdu')", "A topic or subject."), ("مقدمة (muqaddima)", "An introduction."), ("عرض (ard)", "The body, the main part of an essay."), ("خاتمة (khatima)", "A conclusion."), ("مرافق المدرسة (marafiq)", "School facilities."), ("Essay", "A longer piece of writing on one topic, with an introduction, body and conclusion.")]

T = [
 tp("Characteristics of a Good Essay",
    ("A good essay has three parts. The مقدمة muqaddima introduces the topic. The عرض 'ard is the body with the main ideas, each in its own paragraph. The خاتمة khatima sums up and ends.", "Three parts", "مقدمة: introduction|عرض: body|خاتمة: conclusion|stay on the topic"),
    ("Plan before you write. Write the topic: موضوع. List the main ideas for the body. Plan one paragraph for each idea. Use linking words like أولا، ثانيا، ثم، لذلك. Keep sentences clear and avoid repeating ideas.", "Planning", "write the topic|list main ideas|one paragraph each idea|use linking words"),
    ("Part", [("مقدمة", "Introduction"), ("عرض", "Body"), ("خاتمة", "Conclusion"), ("موضوع", "Topic")]),
    ("Plan it", "Plan an essay on your school.", "Write the topic.|List three ideas.|Plan the introduction.|Plan the conclusion."),
    ("What are the parts of a good essay?", "An <b>introduction</b>.|A <b>body</b> with main ideas.|A <b>conclusion</b>."),
    ("Write the Arabic word for conclusion. (1 mark)", "خاتمة (khatima)."),
    (("The body of an essay is called:", "عرض", "مقدمة|خاتمة|عنوان"), ("An essay should keep to the:", "topic", "weather|price|colour"), ("An essay has three main parts.", True))),
 tp("Locating School Facilities",
    ("Facilities: مرافق المدرسة. فصل classroom; مكتبة library; مختبر laboratory; ملعب playground; مسجد mosque or prayer room; مقصف canteen; إدارة office; مرحاض toilets. Locations: المكتبة بجانب الإدارة, the library is next to the office.", "Facilities", "مكتبة: library|مختبر: laboratory|ملعب: playground|مقصف: canteen"),
    ("Write an essay called مدرستي, my school. Introduction: مدرستي جميلة وكبيرة. Body: في المدرسة مكتبة ومختبر وملعب. المكتبة على اليمين والملعب على اليسار. Conclusion: أحب مدرستي.", "Essay on my school", "introduction about the school|body: where things are|use يمين and يسار|conclusion: how you feel"),
    ("Place", [("مكتبة", "Library"), ("مختبر", "Laboratory"), ("ملعب", "Playground"), ("مقصف", "Canteen")]),
    ("Write it", "Write a short essay on your school.", "Write the introduction.|Describe three facilities.|Give directions to one.|Write the conclusion."),
    ("How do we write directions to school facilities?", "Name the <b>facility</b>.|Say <b>where</b> it is.|Give <b>steps</b> with يمين and يسار."),
    ("Write the Arabic word for playground. (1 mark)", "ملعب (mal'ab)."),
    (("المكتبة بجانب الإدارة means the library is:", "next to the office", "far from the office|behind the road|inside the toilet"), ("مختبر means:", "laboratory", "library|canteen|office"), ("An essay on my school can include directions.", True))),
 tp("A Positive Attitude to Essays",
    ("Essay writing is a skill that grows with practice. Do not be afraid of long pieces: plan, write one paragraph at a time and check. Read model essays to learn good phrases.", "Practice and phrases", "plan well|write one paragraph at a time|read model essays|keep useful phrases"),
    ("Edit and share. Read your essay aloud, correct mistakes and write a final copy with a title and neat handwriting. Read it to a partner and thank them for suggestions. Essays help you to organise your thoughts and to share them well.", "Edit and share", "read aloud|correct mistakes|final neat copy|thank your partner"),
    ("Phrase", [("في البداية", "In the beginning"), ("وفي الختام", "In conclusion"), ("أولا", "Firstly"), ("ثانيا", "Secondly")]),
    ("Edit it", "Edit your essay.", "Read aloud.|Fix mistakes.|Write a final copy.|Share it."),
    ("Why should we have a positive attitude to essay writing?", "Practice builds <b>skill</b>.|It helps us organise our <b>thoughts</b>.|Feedback makes us <b>better</b>."),
    ("Say in Arabic: In conclusion. (1 mark)", "وفي الختام (wa fi al-khitam)."),
    (("في البداية means:", "in the beginning", "in conclusion|nowhere|always"), ("A good habit for essays is to:", "read model essays", "never edit|copy others|write only one line"), ("Writing improves with practice.", True))),
]
GAME = [("Introduction, in Arabic", "muqaddima"), ("Conclusion, in Arabic", "khatima"), ("Playground, in Arabic", "mal'ab"), ("A longer piece of writing on one topic", "essay")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
