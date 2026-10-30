"""Arabic Grade 9: 1.3 Active Listening, My Surrounding (animals)"""
from _h import *

ID, TITLE = "1-3", "Active Listening: Animals"
KIQ = ["What are the strategies of active listening?"]
OUT = [("a", "Identify pets, farm animals and wild animals from a recording"), ("b", "Describe animals by size and colour"), ("c", "Acknowledge the role animals play in the environment")]
GLOSS = [("حيوان (hayawan)", "Animal."), ("Adjective", "A word that describes a noun, such as big or red."), ("Agreement", "In Arabic an adjective matches its noun in gender."), ("Pet", "An animal kept at home for company."), ("Wild animal", "An animal that lives free in nature."), ("Flashcard", "A small card with a word on one side and its meaning on the other.")]

T = [
 tp("Pets, Farm and Wild Animals",
    ("Pets live with us: قطة qitta, cat, and كلب kalb, dog. Farm animals give food and work: بقرة baqara, cow, خروف kharuf, sheep, ماعز ma'z, goat, and دجاجة dajaja, hen.", "Three groups", "pets: قطة، كلب|farm: بقرة، خروف، ماعز|wild: أسد، فيل، زرافة|birds: طائر، دجاجة"),
    ("Listen to a recording about animals and birds, and write each word you recognise on a flashcard: Arabic on one side, picture or English on the other. Place the cards in a class portfolio, grouped as pets, farm and wild.", "Flashcards", "write the Arabic word|add a picture|group the cards|keep them in a portfolio"),
    ("Animal", [("قطة", "Cat"), ("بقرة", "Cow"), ("أسد", "Lion"), ("زرافة", "Giraffe")]),
    ("Group them", "Sort animals you hear into groups.", "Listen to the recording.|Write each animal's name.|Mark pet, farm or wild.|Check with a partner."),
    ("What are the strategies of active listening?", "Listen for <b>names</b> of animals.|Note them on <b>flashcards</b>.|Group them by <b>kind</b>."),
    ("Write the Arabic word for lion. (1 mark)", "أسد (asad)."),
    (("Which is a farm animal?", "بقرة", "أسد|فيل|زرافة"), ("كلب is a:", "dog", "cow|lion|hen"), ("A giraffe is a wild animal.", True))),
 tp("Describing Size and Colour",
    ("An Arabic adjective follows its noun. Size: كبير kabir, big, and صغير saghir, small. Colour: أحمر ahmar, red, أسود aswad, black, أبيض abyad, white. Say الأسد كبير, the lion is big, and الكلب أسود, the dog is black.", "Adjectives after nouns", "كبير: big|صغير: small|أحمر: red|أسود وأبيض: black and white"),
    ("The adjective matches the noun in gender. For a female noun add a ta marbuta or use the feminine form: القطة صغيرة, the cat is small, البقرة بيضاء, the cow is white. Feminine colours change shape: حمراء, سوداء, بيضاء.", "Masculine and feminine", "القطة صغيرة: the cat is small|البقرة بيضاء: the cow is white|feminine: حمراء، سوداء|adjective matches the noun"),
    ("Description", [("الفيل كبير", "The elephant is big"), ("القطة صغيرة", "The cat is small"), ("الكلب أسود", "The dog is black"), ("البقرة بيضاء", "The cow is white")]),
    ("Describe it", "Describe an animal in two sentences.", "Pick an animal.|Say its size.|Say its colour.|Check that the adjective matches."),
    ("How do we describe animals in Arabic?", "The adjective comes <b>after</b> the noun.|It matches the noun's <b>gender</b>.|Use <b>size</b> and colour words."),
    ("Say in Arabic: The cat is small. (1 mark)", "القطة صغيرة (al-qitta saghira)."),
    (("The word for white (masculine) is:", "أبيض", "أحمر|أسود|كبير"), ("The cow is white, feminine:", "البقرة بيضاء", "البقرة أبيض|البقرة كبير|البقرة أسود"), ("An Arabic adjective comes after its noun.", True))),
 tp("The Role of Animals",
    ("Animals matter in the environment. Cows, goats and hens give milk, meat and eggs. Some, like donkeys and camels (جمل jamal), carry loads. Bees pollinate flowers, and wild animals attract tourists to Kenya.", "Why animals matter", "food: milk, meat and eggs|work: carrying loads|pollination by bees|tourism and balance in nature"),
    ("We must look after animals. Give them food, water and shelter, and do not harm wildlife. In a group, make a mosaic of a farm animal from paper pieces and write its Arabic name and colour under it. Display it at the class exhibition.", "Animal welfare", "feed and give water|give shelter|never harm wildlife|make and display a mosaic"),
    ("Benefit", [("بقرة", "Gives milk"), ("دجاجة", "Gives eggs"), ("جمل", "Carries loads"), ("نحلة", "Helps flowers to make fruit")]),
    ("Mosaic", "Make a mosaic of a farm animal.", "Choose an animal.|Cut and stick paper pieces.|Write its Arabic name.|Display it in class."),
    ("What roles do animals play?", "They give <b>food</b> and work.|They keep <b>nature</b> in balance.|We must protect their <b>welfare</b>."),
    ("State one role animals play in the environment. (1 mark)", "They give milk, meat or eggs (or carry loads, or pollinate)."),
    (("A hen gives us:", "eggs", "wool|petrol|bricks"), ("جمل is a:", "camel", "cat|cow|lion"), ("We should care for animals' welfare.", True))),
]
GAME = [("Cat, in Arabic", "qitta"), ("Big, in Arabic", "kabir"), ("A word that describes a noun", "adjective"), ("A small card used to learn words", "flashcard")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
