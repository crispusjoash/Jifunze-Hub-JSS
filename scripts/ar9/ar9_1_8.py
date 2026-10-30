"""Arabic Grade 9: 1.8 Active Listening, Weather and Environment"""
from _h import *

ID, TITLE = "1-8", "Weather and Environment: Active Listening"
KIQ = ["Which listening habit helps you to remember key ideas?"]
OUT = [("a", "Outline the key aspects to consider when listening to a talk on weather"), ("b", "Summarise the key ideas from a recording on weather and the environment"), ("c", "Develop interest in caring for the environment")]
GLOSS = [("طقس (taqs)", "Weather."), ("بيئة (bi'a)", "The environment."), ("مطر (matar)", "Rain."), ("Key idea", "The most important point in what you hear."), ("Summarise", "To give the main points briefly."), ("Climate", "The usual weather of a place over many years.")]

T = [
 tp("Words About Weather",
    ("Weather words: طقس taqs, weather; شمس shams, sun; مطر matar, rain; غيم ghaym, clouds; ريح rih, wind; حار harr, hot; بارد barid, cold. Say الطقس حار اليوم, the weather is hot today, and الطقس بارد, it is cold.", "Weather vocabulary", "شمس: sun|مطر: rain|ريح: wind|حار وبارد: hot and cold"),
    ("Weather adjectives: مشمس mushmis, sunny; ممطر mumtir, rainy; غائم gha'im, cloudy; عاصف asif, windy. Listen to a weather report and tick the words you hear.", "Types of weather", "مشمس: sunny|ممطر: rainy|غائم: cloudy|عاصف: windy"),
    ("Weather", [("مشمس", "Sunny"), ("ممطر", "Rainy"), ("غائم", "Cloudy"), ("بارد", "Cold")]),
    ("Weather log", "Record a weather report you hear.", "Note the place.|Note the day.|Write the weather words.|Compare with a partner."),
    ("Which listening habit helps you to remember key ideas?", "Note <b>place and day</b>.|Listen for weather <b>words</b>.|Listen to the end before you <b>write</b>."),
    ("Write the Arabic word for rain. (1 mark)", "مطر (matar)."),
    (("Which word means sunny?", "مشمس", "ممطر|غائم|بارد"), ("الطقس بارد means:", "the weather is cold", "the weather is hot|it is night|it is a school"), ("غيم means clouds.", True))),
 tp("Summarising a Talk on Weather",
    ("To summarise what you hear, listen for the key ideas and keep them short. Ask who, what, where and when. Write a few key words, not whole sentences. Then join the words into two or three sentences of your own.", "Steps", "listen for key ideas|note key words only|join them in your own words|check the meaning"),
    ("Practise with a short Arabic report such as: في الصيف الطقس حار والشمس قوية. في الشتاء المطر كثير. A summary could be: summer is hot and sunny, winter is rainy.", "Practice", "summer: الصيف|winter: الشتاء|hot: حار|rainy: ممطر"),
    ("Step", [("Listen", "Hear the whole report"), ("Note", "Write key words"), ("Join", "Make short sentences"), ("Check", "Compare with the report")]),
    ("Summarise it", "Summarise a weather report in two sentences.", "Listen to the report.|Write key words.|Say the summary aloud.|Ask a partner to check."),
    ("How do you summarise a recording?", "Note only the <b>key ideas</b>.|Use <b>your own</b> words.|Keep it <b>short</b>."),
    ("What is a summary? (1 mark)", "A short account of the main points."),
    (("A good summary is:", "short and accurate", "very long|full of new ideas|copied word for word"), ("الصيف means:", "summer", "winter|rain|school"), ("A summary should keep the speaker's meaning.", True))),
 tp("Caring for the Environment",
    ("The بيئة bi'a, environment, is our home. Care for it by planting a شجرة shajara, tree, keeping the school clean, saving water and not burning rubbish. Say: أحافظ على البيئة uhafizu ala al-bi'a, I protect the environment.", "Protect the environment", "plant a tree|keep places clean|save water|do not burn rubbish"),
    ("Listen to a talk on how people look after their surroundings and write the key ideas. In pairs, give a short oral message such as أحافظ على البيئة, I protect the environment.", "Action plan", "أحافظ على البيئة: I protect the environment|plan a tree-planting day|share your role|report back to the class"),
    ("Action", [("شجرة", "Tree"), ("ماء", "Water"), ("نظافة", "Cleanliness"), ("بيئة", "Environment")]),
    ("Plan it", "Plan a clean-up for your school.", "Choose a place.|Say what to do.|Share the jobs.|Say it in a short oral report."),
    ("Why should we care for the environment?", "It is our <b>home</b> and our future.|Trees and clean water give <b>life</b>.|Everyone can <b>help</b>."),
    ("Give one way to protect the environment. (1 mark)", "Plant trees (or keep places clean, or save water)."),
    (("شجرة means:", "tree", "house|rain|road"), ("One way to care for the environment is:", "planting trees", "burning rubbish|wasting water|dropping litter"), ("Caring for the environment is everyone's job.", True))),
]
GAME = [("Weather, in Arabic", "taqs"), ("Rain, in Arabic", "matar"), ("Tree, in Arabic", "shajara"), ("The main points of a talk, kept short", "summary")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
