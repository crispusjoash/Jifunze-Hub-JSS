"""Arabic Grade 9: 1.6 Oral Expression, Food and Drinks (etiquette, harf)"""
from _h import *

ID, TITLE = "1-6", "Etiquette: Polite Words and Particles"
KIQ = ["How do particles (huruf) help us to build correct sentences?"]
OUT = [("a", "Identify words used to express etiquette at a meal"), ("b", "Apply polite language and particles in sentences"), ("c", "Develop interest in using polite language")]
GLOSS = [("حرف (harf)", "A particle: a small word such as in, on, from or to."), ("آداب (adab)", "Manners or etiquette."), ("تفضل (tafaddal)", "Please, go ahead or here you are."), ("بسم الله (bismillah)", "In the name of God, said before eating."), ("طعام (ta'am)", "Food."), ("Preposition", "A word showing how a noun relates to another word, such as in or with.")]

T = [
 tp("Etiquette at the Table",
    ("Good manners at a meal are called آداب الطعام adab at-ta'am. Wash your hands, say بسم الله bismillah before you start, eat with the right hand and take small bites. When you finish, say الحمد لله al-hamdu lillah, praise be to God.", "Table manners", "wash your hands first|بسم الله before eating|eat with the right hand|الحمد لله after eating"),
    ("Words to offer and thank: تفضل tafaddal, please, here you are; شكرا, thank you; عفوا, you are welcome; بالهناء والشفاء bil-hana' wa ash-shifa', enjoy your meal and good health. Offer food to others first, and do not talk with your mouth full.", "Polite words", "تفضل: please, here you are|شكرا: thank you|عفوا: you are welcome|بالهناء والشفاء: enjoy your meal"),
    ("Phrase", [("بسم الله", "Said before eating"), ("الحمد لله", "Said after eating"), ("تفضل", "Please, here you are"), ("شكرا", "Thank you")]),
    ("Role-play", "Act a polite family meal.", "Wash your hands.|Say بسم الله.|Offer food with تفضل.|Say الحمد لله and شكرا."),
    ("How does etiquette show respect at a meal?", "Start with <b>bismillah</b>.|Offer to <b>others</b> first.|Finish with <b>thanks</b>."),
    ("What do we say before eating? (1 mark)", "بسم الله (bismillah)."),
    (("We say الحمد لله:", "after eating", "before eating|never|only at school"), ("تفضل is used to:", "offer something politely", "refuse|insult|say goodbye"), ("Offering food to others first is good manners.", True))),
 tp("Particles (Huruf) in Sentences",
    ("A harf is a small particle that links words. في fi, in: الماء في الكأس, the water is in the glass. على ala, on: الخبز على الطاولة, the bread is on the table. من min, from; إلى ila, to; مع ma'a, with.", "Common particles", "في: in|على: on|من: from|مع: with"),
    ("Use particles to build sentences about food. آكل مع أسرتي, I eat with my family. أشرب الحليب من الكأس, I drink milk from the glass. أذهب إلى المطعم, I go to the restaurant.", "Particles in use", "آكل مع أسرتي: I eat with my family|أشرب من الكأس: I drink from the glass|أذهب إلى المطعم: I go to the restaurant|pick out the particle"),
    ("Particle", [("في", "In"), ("على", "On"), ("من", "From"), ("مع", "With")]),
    ("Fill the gap", "Choose the particle for each sentence.", "الخبز ___ الطاولة (on)|أشرب الماء ___ الكأس (from)|آكل ___ أسرتي (with)|أذهب ___ المطعم (to)"),
    ("How do particles help us build sentences?", "They <b>link</b> words.|They show <b>place</b>, source or company.|The noun after them takes a <b>kasra</b>."),
    ("Write the Arabic particle that means with. (1 mark)", "مع (ma'a)."),
    (("The particle for on is:", "على", "في|مع|من"), ("آكل مع أسرتي means I eat:", "with my family", "in my house|on a table|from a shop"), ("إلى shows movement towards a place.", True))),
 tp("Polite Sentences About Food",
    ("Combine etiquette and particles. هل تريد ماء؟ hal turid ma', do you want water? نعم، من فضلك, yes please. لا، شكرا, no, thank you. أريد عصيرا من فضلك, I would like juice, please.", "Food words", "خبز: bread|حليب: milk|أرز: rice|لحم وسمك: meat and fish"),
    ("Make a chart of foods and drinks and display it. Then act a short dialogue at a table or a shop using at least three polite words and two particles. Choose a partner and use kind words. Using polite language makes people want to help you.", "Dialogue and chart", "make a food chart|use three polite words|use two particles|display the chart"),
    ("Food", [("خبز", "Bread"), ("حليب", "Milk"), ("أرز", "Rice"), ("سمك", "Fish")]),
    ("Role-play", "Order and offer food politely.", "Greet with السلام عليكم.|Ask هل تريد ...؟|Answer with من فضلك or شكرا.|Use مع or من in a sentence."),
    ("Why should we use polite language when speaking about food?", "It shows <b>respect</b> to the host.|Polite words make people <b>kind</b>.|Particles make sentences <b>correct</b>."),
    ("Say in Arabic: Yes, please. (1 mark)", "نعم، من فضلك (na'am, min fadlika)."),
    (("Milk in Arabic is:", "حليب", "خبز|أرز|سمك"), ("To refuse politely we say:", "لا، شكرا", "نعم، من فضلك|السلام عليكم|صباح الخير"), ("خبز means bread.", True))),
]
GAME = [("A small particle such as in, on or from", "harf"), ("Say this before eating", "bismillah"), ("Please, here you are", "tafaddal"), ("Bread in Arabic", "khubz")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
