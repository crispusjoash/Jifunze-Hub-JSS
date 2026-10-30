"""Mandarin Grade 9: Theme 6 Foods and Drinks, Speaking"""
from _h import *

ID, TITLE = "6-1", "Speaking: In the Restaurant"
KIQ = ["How does articulation of words influence communication?"]
OUT = [("a", "Recognise and say the words for utensils, dishes and measure words used in a restaurant"), ("b", "Order food politely and clearly in a role-play")]
GLOSS = [("Measure word", "A word placed between a number and a noun, such as 碗 in 一碗饭."), ("菜单 càidān", "Menu."), ("点菜 diǎn cài", "To order dishes."), ("买单 mǎidān", "To pay the bill."), ("Polite expression", "Words that show respect, such as please and thank you."), ("Utensil", "A tool for eating or serving food.")]

T = [
 tp("Utensils and Measure Words",
    ("Say the table items: 杯子 (bēizi, cup), 盘子 (pánzi, plate), 碗 (wǎn, bowl), 刀 (dāo, knife), 叉子 (chāzi, fork), 勺子 (sháozi, spoon), 筷子 (kuàizi, chopsticks) and 酒杯 (jiǔbēi, glass). Repeat after the recording.", "Table items", "碗 wǎn: bowl|刀 dāo, 叉子 chāzi|勺子 sháozi: spoon|筷子 kuàizi: chopsticks"),
    ("Chinese uses measure words between number and noun: 一碗饭 (yì wǎn fàn, a bowl of rice), 一杯水 (yì bēi shuǐ, a cup of water), 一瓶水 (yì píng shuǐ, a bottle), 一双筷子 (yì shuāng kuàizi, a pair of chopsticks) and 一份菜 (yí fèn cài, a portion).", "Measure words", "碗 wǎn: bowl of|杯 bēi: cup of|瓶 píng: bottle of|双 shuāng: pair of"),
    ("Item", [("一碗饭 yì wǎn fàn", "A bowl of rice"), ("一杯水 yì bēi shuǐ", "A cup of water"), ("一双筷子 yì shuāng kuàizi", "A pair of chopsticks"), ("一瓶水 yì píng shuǐ", "A bottle of water")]),
    ("Flashcards", "Match a measure word to an item.", "Pick a flashcard.|Say the measure word.|Say the item.|Check with a partner."),
    ("How does articulation of words influence communication?", "A measure word goes <b>between</b> number and noun.|Say each <b>tone</b> clearly.|Use the right word for the <b>item</b>."),
    ("Which measure word goes with chopsticks? (1 mark)", "双 (shuāng, a pair)."),
    (("叉子 (chāzi) means:", "fork", "knife|spoon|bowl"), ("一杯水 (yì bēi shuǐ) means:", "a cup of water", "a bowl of rice|a bottle of milk|a plate of meat"), ("In Mandarin a measure word is used between a number and a noun.", True))),
 tp("Ordering Food Politely",
    ("At the restaurant look at the 菜单 (càidān, menu) and 点菜 (diǎn cài, order). Say: 请问 (qǐngwèn, excuse me), 我想要一碗米饭 (wǒ xiǎng yào yì wǎn mǐfàn, I would like a bowl of rice) and 请给我一杯水 (qǐng gěi wǒ yì bēi shuǐ, please give me a cup of water).", "Ordering", "请问 qǐngwèn: excuse me|我想要… wǒ xiǎng yào|请给我… qǐng gěi wǒ|麻烦你 máfan nǐ: sorry to trouble"),
    ("The waiter says 请慢用 (qǐng màn yòng, enjoy your meal). At the end say 我们要买单 (wǒmen yào mǎidān, we want the bill) or 结账 (jiézhàng), and ask 多少钱? (duōshao qián, how much?). For healthy choices order 蔬菜 (shūcài, vegetables), 鱼 (yú, fish) and 水果 (shuǐguǒ, fruit).", "Paying and healthy choices", "请慢用 qǐng màn yòng|买单 mǎidān: pay the bill|多少钱? duōshao qián|蔬菜, 鱼, 水果: healthy"),
    ("Phrase", [("我想要… wǒ xiǎng yào", "I would like …"), ("请给我… qǐng gěi wǒ", "Please give me …"), ("请慢用 qǐng màn yòng", "Enjoy your meal"), ("多少钱? duōshao qián", "How much is it?")]),
    ("Restaurant role-play", "Order a meal in a group.", "One is the waiter.|Ask for the menu.|Order healthy food.|Pay the bill."),
    ("How does articulation of words influence communication?", "<b>Polite words</b> show respect.|<b>Clear speech</b> gets the right dish.|Choose <b>healthy</b> food."),
    ("How do you ask for the bill in Mandarin? (1 mark)", "我们要买单 (wǒmen yào mǎidān) or 结账 (jiézhàng)."),
    (("请慢用 (qǐng màn yòng) is said by the:", "waiter", "customer paying|police|doctor"), ("鱼 (yú) means:", "fish", "rice|water|fruit"), ("Saying 请 and 谢谢 is polite when ordering.", True))),
]
GAME = [("Chinese 菜单 (càidān) in English", "menu"), ("A word between a number and a noun", "measure word"), ("A tool for eating or serving food", "utensil"), ("Chinese 筷子 (kuàizi) in English", "chopsticks")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
