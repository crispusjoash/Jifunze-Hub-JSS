"""Arabic Grade 9: 1.1 Interactive Speaking, Greetings and Introduction"""
from _h import *

ID, TITLE = "1-1", "Greetings in Formal Settings"
KIQ = ["Why should we use polite language when interacting with others?", "How do your face and body show that you are listening?"]
OUT = [("a", "Identify basic Arabic greetings used in formal situations"), ("b", "Apply non-verbal cues that show active listening"), ("c", "Appreciate active listening for effective communication")]
GLOSS = [("تحية (tahiyya)", "A greeting."), ("Formal context", "A serious or official setting, such as meeting a teacher or an elder."), ("Non-verbal cue", "A message sent without words, such as eye contact or a smile."), ("Active listening", "Listening carefully and showing the speaker that you are paying attention."), ("شكرا (shukran)", "Thank you."), ("Etiquette", "Polite behaviour that shows respect.")]

T = [
 tp("Formal Greetings",
    ("Arabic greetings begin with السلام عليكم, assalamu alaykum, meaning peace be upon you. The reply is وعليكم السلام, wa alaykumu s-salam. Morning is صباح الخير, answered by صباح النور. Evening is مساء الخير, answered by مساء النور.", "Greeting and reply", "السلام عليكم: peace be upon you|وعليكم السلام: and upon you peace|صباح الخير: good morning|مساء الخير: good evening"),
    ("To introduce yourself formally, ask and answer politely. ما اسمك؟ ma ismuka, means what is your name. Answer اسمي ... ismi, my name is ... Then ask كيف حالك؟ kayfa haluka, how are you, and answer أنا بخير ana bi-khayr, I am well, شكرا.", "Name and wellbeing", "ما اسمك؟: what is your name|اسمي أمينة: my name is Amina|كيف حالك؟: how are you|أنا بخير، شكرا: I am well, thank you"),
    ("Greeting", [("السلام عليكم", "Peace be upon you"), ("صباح الخير", "Good morning"), ("مساء الخير", "Good evening"), ("شكرا", "Thank you")]),
    ("Role-play", "Greet your teacher in Arabic.", "Say السلام عليكم.|Wait for the reply.|Ask كيف حالك؟|Answer أنا بخير، شكرا."),
    ("Why should we use polite language when interacting with others?", "Greet first with <b>assalamu alaykum</b>.|Reply with <b>wa alaykumu s-salam</b>.|Polite words show <b>respect</b>."),
    ("Write the Arabic greeting that means good morning. (1 mark)", "صباح الخير (sabah al-khayr)."),
    (("The Arabic reply to صباح الخير is:", "صباح النور", "مساء الخير|شكرا|ما اسمك؟"), ("ما اسمك؟ asks for your:", "name", "age|school|town"), ("السلام عليكم means peace be upon you.", True))),
 tp("Non-verbal Cues in Listening",
    ("Listening shows in the body too. Face the speaker, keep gentle eye contact and nod to show you follow. A friendly smile says you are glad to meet them. Greeting an elder with a handshake and a slight bow of the head is a sign of respect.", "Body language", "face the speaker|keep gentle eye contact|nod and smile|stand or sit up straight"),
    ("Cues must match your words. A cheerful السلام عليكم with a frown sends a mixed message. Do not look at your phone or interrupt. Watch a role-play and say which cues you saw and whether they showed respect.", "Matching words and cues", "match face to words|do not interrupt|put the phone away|give feedback to a partner"),
    ("Cue", [("Eye contact", "Shows you are paying attention"), ("Smile", "Shows a friendly welcome"), ("Nodding", "Shows you understand"), ("Facing the speaker", "Shows respect")]),
    ("Spot the cues", "Watch a pair role-play a greeting.", "List the cues you notice.|Say which show respect.|Say which to improve.|Swap roles and repeat."),
    ("How do your face and body show that you are listening?", "<b>Face</b> the speaker.|Keep gentle <b>eye contact</b>.|<b>Nod</b> and smile."),
    ("Give one non-verbal cue that shows active listening. (1 mark)", "Eye contact."),
    (("A cue that shows you are listening is:", "facing the speaker", "turning away|playing with a phone|yawning"), ("Looking at your phone while someone greets you is:", "disrespectful", "polite|expected|helpful"), ("Non-verbal cues are messages sent without words.", True))),
 tp("Active Listening and Polite Words",
    ("Active listening means you hear, think and respond. Listen to the whole greeting before you answer. Use polite words: من فضلك min fadlika, please; عفوا afwan, excuse me or you are welcome; آسف asif, sorry. Say شكرا when someone helps you.", "Polite words", "من فضلك: please|عفوا: excuse me, you are welcome|آسف: sorry|شكرا: thank you"),
    ("Practise a short formal talk in pairs. A greets, B replies and asks the name, A answers and asks how B is. Then B says شكرا. Use the right cues. Afterwards, tell your partner one thing they did well and one thing to improve.", "Formal conversation", "greet and reply|ask the name|ask how they are|thank and say goodbye"),
    ("Polite word", [("من فضلك", "Please"), ("عفوا", "Excuse me or you are welcome"), ("آسف", "Sorry"), ("شكرا", "Thank you")]),
    ("Role-play", "Practise a formal conversation in pairs.", "Greet with السلام عليكم.|Reply وعليكم السلام.|Ask ما اسمك؟|Say شكرا and goodbye."),
    ("Why is active listening important?", "You <b>hear</b> the whole message.|You answer with <b>polite</b> words.|Speakers feel <b>respected</b>."),
    ("Which Arabic word means please? (1 mark)", "من فضلك (min fadlika)."),
    (("The Arabic word for thank you is:", "شكرا", "آسف|عفوا|صباح الخير"), ("Active listening means:", "hearing, thinking and responding", "talking over others|ignoring the speaker|looking away"), ("آسف is said when you are sorry.", True))),
]
GAME = [("Peace be upon you, in Arabic", "assalamu alaykum"), ("Thank you in Arabic", "shukran"), ("A message without words", "non-verbal cue"), ("Listening carefully and showing it", "active listening")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
