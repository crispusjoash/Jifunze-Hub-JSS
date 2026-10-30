"""Arabic Grade 9: 3.6 Guided Writing, Summary writing (food and drinks)"""
from _h import *

ID, TITLE = "3-6", "Summary Writing: Food and Drinks"
KIQ = ["Why do we reduce a text to its key ideas?"]
OUT = [("a", "Outline the key ideas of a text on food and drinks"), ("b", "Summarise a text for a given purpose"), ("c", "Appreciate the value of summary writing")]
GLOSS = [("ملخص (mulakhkhas)", "A summary."), ("فكرة رئيسة (fikra ra'isa)", "A main idea."), ("تفاصيل (tafasil)", "Details."), ("Key word", "A word that carries the main meaning of a sentence."), ("Utensil", "A tool used in cooking or eating, such as a spoon."), ("Paraphrase", "To say something in your own words.")]

T = [
 tp("Finding the Key Ideas",
    ("Read: نأكل ثلاث وجبات في اليوم. في الفطور نشرب الحليب ونأكل الخبز والبيض. في الغداء نأكل الأرز واللحم أو السمك مع الخضروات. في العشاء نتناول وجبة خفيفة. The key idea is three meals a day, each with its own foods. Ask: who, what, when?", "A short text", "three meals a day|breakfast: milk, bread, eggs|lunch: rice, meat or fish, vegetables|dinner: a light meal"),
    ("To find key ideas, read the whole text, underline the key words, and cross out examples and repeated details. Each paragraph usually has one main idea, often in its first sentence. List the main ideas in a few words.", "Key words", "read it all|underline key words|cross out examples|list main ideas"),
    ("Meal", [("الفطور", "Breakfast"), ("الغداء", "Lunch"), ("العشاء", "Dinner"), ("وجبة", "A meal")]),
    ("List ideas", "List the key ideas of a food text.", "Read the whole text.|Underline key words.|Cross out examples.|List three main ideas."),
    ("Why do we reduce a text to its key ideas?", "We learn the <b>main</b> point fast.|We leave out small <b>details</b>.|It helps us <b>remember</b>."),
    ("Write the Arabic word for a meal. (1 mark)", "وجبة (wajba)."),
    (("In the text, how many meals are eaten in a day?", "three", "one|five|seven"), ("The key idea of a paragraph is often in its:", "first sentence", "last word only|title only|margin"), ("Examples can be left out of a summary.", True))),
 tp("Writing a Summary",
    ("A summary is a short account of the main points in your own words. Steps: read, find key ideas, write them in short sentences and join them. A good summary is about a third of the length of the text.", "How to summarise", "read and find key ideas|write in your own words|join in short sentences|about a third of the length"),
    ("A purpose guides the summary. A summary for a cook lists foods. A summary for a nurse lists nutritious items. Choose words for your reader. Check that the summary has all the main ideas, no new ideas and correct Arabic.", "Purpose and reader", "know who will read it|choose the right details|add no new ideas|check the Arabic"),
    ("Step", [("Read", "Understand the text"), ("Find", "Pick key ideas"), ("Write", "In your own words"), ("Check", "Main ideas, no extras")]),
    ("Summarise", "Summarise a short text in two sentences.", "Read the text twice.|Underline key words.|Write two sentences.|Compare with the text."),
    ("How do you summarise a text?", "Find the <b>key ideas</b>.|Use your <b>own</b> words.|Keep it <b>short</b> and accurate."),
    ("What is a summary? (1 mark)", "A short account of the main points in your own words."),
    (("A summary should:", "keep only the main ideas", "add your opinions|copy all the text|be longer than the text"), ("ملخص means:", "summary", "story|menu|bill"), ("A summary uses your own words.", True))),
 tp("The Value of Summaries",
    ("Summaries save time and help you to study. Before an exam, a summary of each topic is quick to read. In everyday life we summarise when we tell a friend what a long film was about. Summary notes help you to see how ideas connect.", "Why summarise", "saves time|helps in revision|used in daily life|shows how ideas connect"),
    ("Share your summaries. Read yours to a partner and ask if every main idea is there. Display summaries on a poster headed ملخص. Use the summary skill in other subjects too, such as science or social studies.", "Share and apply", "read to a partner|check the main ideas|make a poster|use it in other subjects"),
    ("Use", [("مراجعة", "Revision"), ("ملاحظات", "Notes"), ("وصفة", "Recipe"), ("ملخص", "Summary")]),
    ("Poster", "Make a summary poster.", "Choose a text.|Write a short summary.|Add a title ملخص.|Display it."),
    ("Why is summary writing valuable?", "It <b>saves</b> time.|It helps <b>revision</b>.|It trains clear <b>thinking</b>."),
    ("Say in Arabic: revision. (1 mark)", "مراجعة (muraja'a)."),
    (("Summaries help you most before:", "an exam", "sleeping|eating|travelling"), ("وصفة means:", "recipe", "summary|notes|revision"), ("Summarising is useful in other subjects.", True))),
]
GAME = [("A summary, in Arabic", "mulakhkhas"), ("A main idea, in Arabic", "fikra ra'isa"), ("Breakfast, in Arabic", "futur"), ("To say it in your own words", "paraphrase")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
