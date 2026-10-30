"""Arabic Grade 9: 1.9 Interactive Speaking, Getting Around (directions)"""
from _h import *

ID, TITLE = "1-9", "Giving Directions"
KIQ = ["Why should instructions be clear and simple?"]
OUT = [("a", "Outline words used to describe places and directions"), ("b", "Give instructions on how to get to a place"), ("c", "Appreciate clear instructions when helping others")]
GLOSS = [("اتجاه (ittijah)", "Direction."), ("يمين (yamin)", "Right."), ("يسار (yasar)", "Left."), ("شارع (shari')", "Street or road."), ("Instruction", "Words telling someone what to do."), ("Landmark", "A well-known place that helps you find your way, such as a mosque or school.")]

T = [
 tp("Places and Direction Words",
    ("Places: مدرسة madrasa, school; مسجد masjid, mosque; مستشفى mustashfa, hospital; سوق suq, market; محطة mahatta, station; شارع shari', street. Use them as landmarks. Listen to a recording that gives directions and name the place at the end.", "Places", "مدرسة: school|مسجد: mosque|سوق: market|محطة: station"),
    ("Direction words: يمين yamin, right; يسار yasar, left; أمام amam, in front; خلف khalf, behind; بجانب bijanib, next to; قريب qarib, near; بعيد ba'id, far. Example: المسجد بجانب السوق, the mosque is next to the market.", "Where is it", "يمين: right|يسار: left|أمام وخلف: in front, behind|قريب وبعيد: near and far"),
    ("Direction", [("يمين", "Right"), ("يسار", "Left"), ("بجانب", "Next to"), ("بعيد", "Far")]),
    ("Map talk", "Describe places on a map.", "Draw a small map.|Name three places.|Say where each is.|Let a partner point to them."),
    ("Why should instructions be clear and simple?", "The listener may be <b>new</b> to the place.|Landmarks make the way <b>easy</b>.|Short steps are easy to <b>follow</b>."),
    ("Write the Arabic word for left. (1 mark)", "يسار (yasar)."),
    (("The word for right is:", "يمين", "يسار|أمام|خلف"), ("المسجد بجانب السوق means the mosque is:", "next to the market", "far from the market|inside the market|behind a school"), ("مستشفى means hospital.", True))),
 tp("Giving Instructions",
    ("Use commands to give directions. اذهب idhhab, go; انعطف in'atif, turn; قف qif, stop; استمر istamirr, continue straight. Example: اذهب إلى الأمام ثم انعطف يمينا, go forward then turn right. Use ثم to join the steps and say each step slowly.", "Commands", "اذهب: go|انعطف: turn|قف: stop|استمر: continue"),
    ("Ask politely first: لو سمحت، أين المستشفى؟ law samaht, ayna al-mustashfa, excuse me, where is the hospital? A helper answers: اذهب مباشرة، ثم انعطف يسارا, go straight, then turn left. The asker says شكرا and the helper replies عفوا.", "Asking the way", "لو سمحت، أين ...؟: excuse me, where is ...|اذهب مباشرة: go straight|ثم انعطف يسارا: then turn left|شكرا: thank you"),
    ("Command", [("اذهب", "Go"), ("انعطف", "Turn"), ("قف", "Stop"), ("استمر", "Continue")]),
    ("Role-play", "Ask for and give directions.", "Say لو سمحت.|Ask أين ...؟|Give two clear steps.|Say شكرا and عفوا."),
    ("How do we give directions in Arabic?", "Use <b>commands</b> such as اذهب.|Join steps with <b>ثم</b>.|Name a <b>landmark</b>."),
    ("Which command means turn? (1 mark)", "انعطف (in'atif)."),
    (("لو سمحت is said to:", "get attention politely", "say goodbye|refuse|shout"), ("قف means:", "stop", "go|turn|run"), ("أين asks where.", True))),
 tp("Clear Instructions: A Treasure Hunt",
    ("In a treasure hunt, teams give each other instructions to find a hidden object. Write clues such as ابحث بجانب الباب, search next to the door, and انعطف يسارا ثم اذهب إلى الأمام. Give the clues one at a time and wait until the team follows them.", "Clues", "plan three clues|use direction words|give one clue at a time|check the team follows"),
    ("After the game, discuss. Were the instructions short? Did the team stay safe? Did they listen carefully and ask when they did not understand? Good directions and kind helpers make travelling easier for strangers.", "Review the game", "were clues clear|did the team stay safe|did they ask when unsure|thank your team"),
    ("Clue", [("ابحث", "Search"), ("بجانب الباب", "Next to the door"), ("إلى الأمام", "Forward"), ("وجدنا", "We found it")]),
    ("Treasure hunt", "Give a team a treasure hunt.", "Hide an object.|Write three clues.|Give them one at a time.|Say شكرا when it is found."),
    ("Why do we value clear instructions?", "People reach their goal <b>safely</b>.|Short clues <b>save</b> time.|Kindness to <b>strangers</b> builds community."),
    ("Say in Arabic: Turn left. (1 mark)", "انعطف يسارا (in'atif yasaran)."),
    (("ابحث means:", "search", "sleep|give|stop"), ("In a treasure hunt, clues should be:", "short and clear", "hidden|very long|rude"), ("A helper should give directions kindly.", True))),
]
GAME = [("Right, in Arabic", "yamin"), ("Turn, in Arabic", "in'atif"), ("Hospital, in Arabic", "mustashfa"), ("A well-known place that helps you find the way", "landmark")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
