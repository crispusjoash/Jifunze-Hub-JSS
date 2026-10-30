"""Arabic Grade 9: 2.6 Reading for Information, Food and Drinks"""
from _h import *

ID, TITLE = "2-6", "Reading for Information: Food and Drinks"
KIQ = ["How does reading about food and drink help your learning?"]
OUT = [("a", "Identify vocabulary on food and drinks from a text and read phrases aloud"), ("b", "Relate events in a text to characters and to real life"), ("c", "Develop interest in reading about food")]
GLOSS = [("طعام (ta'am)", "Food."), ("شراب (sharab)", "Drink."), ("قائمة الطعام (qa'imat at-ta'am)", "The menu."), ("Character", "A person or animal in a story."), ("Event", "Something that happens in a text."), ("مطعم (mat'am)", "Restaurant.")]

T = [
 tp("Food and Drink Vocabulary",
    ("Read: عَلَى الْمَائِدَةِ خُبْزٌ وَأَرُزٌّ وَلَحْمٌ وَسَمَكٌ. نَشْرَبُ الْمَاءَ وَالْعَصِيرَ وَالْحَلِيبَ. Foods: خبز bread, أرز rice, لحم meat, سمك fish, بيض eggs, فاكهة fruit, خضروات vegetables. Drinks: ماء water, عصير juice, حليب milk, شاي tea.", "On the table", "خبز: bread|أرز: rice|فاكهة: fruit|عصير: juice"),
    ("Read a menu aloud. قائمة الطعام: الغداء lunch, العشاء dinner, الفطور breakfast. Practise phrases for ordering: أريد أرزا ولحما من فضلك, I would like rice and meat, please; ما قيمة الفاتورة؟ ma qimat al-fatura, how much is the bill?", "A menu", "الفطور: breakfast|الغداء: lunch|العشاء: dinner|ما قيمة الفاتورة؟: how much is the bill"),
    ("Item", [("فاكهة", "Fruit"), ("خضروات", "Vegetables"), ("شاي", "Tea"), ("عصير", "Juice")]),
    ("Menu reading", "Read a menu and find the words.", "Read each line aloud.|Underline foods.|Circle drinks.|Order two items politely."),
    ("How does reading about food and drink help your learning?", "You learn <b>everyday</b> words.|You can <b>order</b> politely.|You see words in <b>real</b> use."),
    ("Write the Arabic word for juice. (1 mark)", "عصير ('asir)."),
    (("Which word means rice?", "أرز", "خبز|سمك|لحم"), ("الغداء is:", "lunch", "breakfast|dinner|a drink"), ("خضروات means vegetables.", True))),
 tp("Characters and Events",
    ("Read a short story: ذَهَبَ سَعِيدٌ مَعَ أُمِّهِ إِلَى السُّوقِ. اشْتَرَتْ أُمُّهُ خُبْزاً وَفَاكِهَةً. قَالَ سَعِيدٌ: شُكْراً يَا أُمِّي. The characters are سعيد and his mother. The events are going to the market, buying food and saying thanks.", "A short story", "characters: Said and his mother|event 1: they go to the market|event 2: mother buys food|event 3: Said says thanks"),
    ("List the events in order: first they go to market, then they buy, finally Said thanks his mother. Ask what each character is like. Said is polite and grateful. Name the setting: السوق. The story shows kindness, so say what lesson it gives.", "Order and character", "list the events in order|describe each character|name the setting|state the lesson"),
    ("Item", [("سعيد", "A character"), ("السوق", "The setting"), ("اشترت", "An event, she bought"), ("شكرا", "Shows the character is grateful")]),
    ("Story map", "Make a map of the story.", "Name the characters.|Name the setting.|List three events.|State the lesson."),
    ("What do we find out from a story's characters and events?", "Who is in it and what they <b>do</b>.|The <b>order</b> of events.|A <b>lesson</b> about life."),
    ("Name the setting of the story. (1 mark)", "The market (السوق)."),
    (("سعيد's mother bought:", "bread and fruit", "a car|a house|nothing"), ("An event is:", "something that happens", "a place|a colour|a word class"), ("A story can teach a lesson.", True))),
 tp("Relating the Story to Real Life",
    ("Compare the story with your own life. Do you go to the market with a parent? What do you say when someone gives you food? In Kenya, markets and shared meals are important, and thanking the cook is good manners.", "My life and the story", "have you been to a market|who buys food in your home|what do you say to thank|link in two sentences"),
    ("Keep reading about food, in menus, recipes and stories. Recipes use commands: اغسل الأرز wash the rice; أضف الماء add the water; اطبخ cook. Read a simple recipe aloud and act out the steps. The more you read, the more words you know.", "Read more about food", "read menus|read recipes|act out the steps|notice commands"),
    ("Command", [("اغسل", "Wash"), ("أضف", "Add"), ("اطبخ", "Cook"), ("قدم", "Serve")]),
    ("Recipe", "Read and act out a simple recipe.", "Read the steps.|Underline the commands.|Act each step.|Say شكرا to the cook."),
    ("Why should we relate a story to real life?", "We <b>understand</b> it better.|We <b>learn</b> manners and values.|We remember words in <b>context</b>."),
    ("Which Arabic command means cook? (1 mark)", "اطبخ (utbukh)."),
    (("اغسل means:", "wash", "cook|serve|add"), ("Linking a text to real life helps you:", "understand it better", "forget it|skip it|hide it"), ("Thanking the cook is good manners.", True))),
]
GAME = [("Food, in Arabic", "ta'am"), ("Menu, in Arabic", "qa'imat at-ta'am"), ("Something that happens in a story", "event"), ("Bread, in Arabic", "khubz")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
