"""Mandarin Grade 9: Theme 6 Foods and Drinks, Writing"""
from _h import *

ID, TITLE = "6-3", "Writing: Word Order and Orders"
KIQ = ["How does one articulate their thoughts clearly when communicating in writing?"]
OUT = [("a", "Spell restaurant words correctly and match foods with their measure words"), ("b", "Use correct word order to write an ordering dialogue and a healthy-eating poster")]
GLOSS = [("Word order", "The order in which words are placed in a sentence."), ("Dialogue", "A written conversation between two or more people."), ("Healthy food", "Food that helps your body grow and stay well."), ("Poster", "A large picture with short words that tells people a message."), ("Dish", "A prepared food served at a meal; 菜 cài in Chinese."), ("Dictation", "Writing down what someone reads aloud.")]

T = [
 tp("Spelling Restaurant Words",
    ("Write the polite words you hear in a dictation: 我想要 (wǒ xiǎng yào), 请问 (qǐngwèn), 有没有… (yǒu méiyǒu), 可以…吗? (kěyǐ … ma) and 请给我… (qǐng gěi wǒ). List the cutlery: 酒杯, 杯子, 盘, 碗, 刀, 叉子, 勺子, 筷子 with correct strokes.", "Dictation", "我想要 wǒ xiǎng yào|请问 qǐngwèn|请给我 qǐng gěi wǒ|筷子 kuàizi"),
    ("Match foods with measure words: 一份菜 (yí fèn cài), 一碗汤 (yì wǎn tāng, a bowl of soup), 一杯茶 (yì bēi chá, a cup of tea), 一瓶水 (yì píng shuǐ), 一块蛋糕 (yí kuài dàngāo, a piece of cake). Then sort dishes into healthy and unhealthy foods.", "Foods and measure words", "一碗汤 yì wǎn tāng|一杯茶 yì bēi chá|一块蛋糕 yí kuài dàngāo|healthy or unhealthy"),
    ("Food and measure word", [("一碗汤 yì wǎn tāng", "A bowl of soup"), ("一杯茶 yì bēi chá", "A cup of tea"), ("一块蛋糕 yí kuài dàngāo", "A piece of cake"), ("一份菜 yí fèn cài", "A portion of a dish")]),
    ("Match and sort", "Match measure words, then sort foods.", "Read the food.|Pick its measure word.|Write the phrase.|Sort healthy and unhealthy."),
    ("How does one articulate their thoughts clearly when communicating in writing?", "Spell with the <b>right strokes</b>.|Pair each food with a <b>measure word</b>.|Sort food into <b>healthy</b> and unhealthy."),
    ("Write \"a cup of tea\" in Chinese. (1 mark)", "一杯茶 (yì bēi chá)."),
    (("一块蛋糕 (yí kuài dàngāo) means:", "a piece of cake", "a bowl of soup|a cup of tea|a bottle of water"), ("Which food is healthy?", "蔬菜 (shūcài)", "糖 (táng, sugar sweets)|薯片 (shǔpiàn, crisps)|汽水 (qìshuǐ, fizzy drink)"), ("The measure word for tea in a cup is 杯 (bēi).", True))),
 tp("Writing a Dialogue and a Healthy-Eating Poster",
    ("Word order matters: 我想要 + number + 份 + dish. Write a dialogue. A: 请问，有没有鱼? (Qǐngwèn, yǒu méiyǒu yú?) B: 有。 (Yǒu.) A: 我想要两份鱼，请给我一杯水。 (Wǒ xiǎng yào liǎng fèn yú, qǐng gěi wǒ yì bēi shuǐ.) B: 请慢用。 (Qǐng màn yòng.)", "A short dialogue", "A asks 请问，有没有…|B answers 有|A orders with 我想要…|B says 请慢用"),
    ("Create a poster for your school to encourage healthy eating. Use a short slogan such as 多吃蔬菜水果 (duō chī shūcài shuǐguǒ, eat more vegetables and fruit) and a picture. Keep the words short, the characters big and the colours bright.", "A healthy-eating poster", "short slogan: 多吃蔬菜水果|add a clear picture|big, neat characters|show it in school"),
    ("Poster word", [("多吃 duō chī", "Eat more"), ("蔬菜 shūcài", "Vegetables"), ("水果 shuǐguǒ", "Fruit"), ("健康 jiànkāng", "Healthy")]),
    ("Dialogue and poster", "Write an order dialogue and a poster.", "Write the greeting.|Write the order.|Write the reply.|Make a healthy poster."),
    ("How does one articulate their thoughts clearly when communicating in writing?", "Keep to the correct <b>word order</b>.|Use <b>short</b> clear lines.|A <b>poster</b> sends a message to many people."),
    ("Complete: 我想要两___鱼 (use the measure word for portion). (1 mark)", "份 (fèn)."),
    (("健康 (jiànkāng) means:", "healthy", "tired|hungry|noisy"), ("A good poster slogan is:", "short and clear", "very long|written in tiny letters|without a picture"), ("A poster can help your school eat healthily.", True))),
]
GAME = [("The order in which words are placed in a sentence", "word order"), ("A written conversation", "dialogue"), ("Chinese 健康 (jiànkāng) in English", "healthy"), ("A large picture with a short message", "poster")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
