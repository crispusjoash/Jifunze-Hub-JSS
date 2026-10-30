"""Mandarin Grade 9: Theme 6 Foods and Drinks, Reading"""
from _h import *

ID, TITLE = "6-2", "Reading: Restaurant Texts"
KIQ = ["How can we read short texts in a given context fluently?"]
OUT = [("a", "Identify food, drink, utensil and measure words in restaurant texts"), ("b", "Read short restaurant texts with correct intonation and polite expressions")]
GLOSS = [("Quantifier", "A measure word that tells how much or how many."), ("Intonation", "The rise and fall of the voice that carries meaning."), ("打包 dǎbāo", "To pack leftover food to take away."), ("Etiquette", "Polite manners expected in a place."), ("Recommendation", "A suggestion about what is good to choose."), ("Crossword puzzle", "A word puzzle where answers cross in a grid.")]

T = [
 tp("Food Words and Quantifiers in a Text",
    ("Solve a crossword with the foods: 米饭 (mǐfàn, rice), 面条 (miàntiáo, noodles), 鸡蛋 (jīdàn, egg), 牛肉 (niúròu, beef), 蔬菜 (shūcài, vegetables), 水果 (shuǐguǒ, fruit), 牛奶 (niúnǎi, milk) and 果汁 (guǒzhī, juice). Read each aloud.", "Food words", "米饭 mǐfàn: rice|面条 miàntiáo: noodles|牛奶 niúnǎi: milk|果汁 guǒzhī: juice"),
    ("Underline the quantifiers in sentences: 一份 (yí fèn), 一碗 (yì wǎn), 一杯 (yì bēi), 一瓶 (yì píng), 一双 (yì shuāng) and 一个 (yí gè). Rearrange the jumbled cutlery words 筷子, 勺子, 叉子, 菜单, 服务员 (fúwùyuán, waiter) and 老板 (lǎobǎn, boss) and read the correct word.", "Quantifiers", "份 fèn: portion|碗 wǎn: bowl|杯 bēi: cup|个 gè: general one"),
    ("Food", [("面条 miàntiáo", "Noodles"), ("鸡蛋 jīdàn", "Egg"), ("果汁 guǒzhī", "Juice"), ("老板 lǎobǎn", "Owner or boss")]),
    ("Crossword", "Solve a food crossword.", "Read the clue.|Find the word.|Write it in the grid.|Read the answers aloud."),
    ("How can we read short texts in a given context fluently?", "Know the <b>food words</b> by sight.|Notice the <b>quantifier</b> before a noun.|Read each word with its <b>tone</b>."),
    ("What does 面条 (miàntiáo) mean? (1 mark)", "Noodles."),
    (("牛奶 (niúnǎi) means:", "milk", "beef|juice|rice"), ("服务员 (fúwùyuán) is the:", "waiter", "owner|cook|customer"), ("份 (fèn) is a quantifier for a portion.", True))),
 tp("Polite Expressions and Restaurant Etiquette",
    ("Practise action words: 点菜 (diǎn cài, order), 打包 (dǎbāo, pack to take away), 带走 (dàizǒu, take away) and 买单 (mǎidān, pay). Read polite expressions with a friendly voice: 请问，有没有鱼? (Qǐngwèn, yǒu méiyǒu yú?), 可以打包吗? (Kěyǐ dǎbāo ma?) and 谢谢 (xièxie).", "Action and polite words", "点菜 diǎn cài|打包 dǎbāo|请问，有没有…? qǐngwèn, yǒu méiyǒu|可以…吗? kěyǐ … ma"),
    ("Use 我想要 + number + quantifier + dish to role-play: 我想要两碗面条 (wǒ xiǎng yào liǎng wǎn miàntiáo, I would like two bowls of noodles). To ask politely for a suggestion say 请问，你推荐什么? (qǐngwèn, nǐ tuījiàn shénme, what do you recommend?).", "Make an order", "我想要 + number|+ measure word + dish|两 liǎng for two|你推荐什么? nǐ tuījiàn shénme"),
    ("Expression", [("请问 qǐngwèn", "Excuse me, may I ask"), ("可以打包吗? kěyǐ dǎbāo ma", "May I take it away?"), ("你推荐什么? nǐ tuījiàn shénme", "What do you recommend?"), ("谢谢 xièxie", "Thank you")]),
    ("Order and read", "Read an order with the right intonation.", "Read the polite phrase.|Add the number.|Add the dish.|Read it to a partner."),
    ("How can we read short texts in a given context fluently?", "Read polite words in a <b>friendly</b> voice.|Follow the pattern <b>number + measure word + dish</b>.|Ask for a <b>recommendation</b>."),
    ("Say \"two bowls of noodles\" in Mandarin. (1 mark)", "两碗面条 (liǎng wǎn miàntiáo)."),
    (("打包 (dǎbāo) means to:", "pack food to take away", "pay the bill|order food|cook rice"), ("Use 两 (liǎng) instead of 二 when you:", "count two items before a measure word", "say 10|say hello|say goodbye"), ("A friendly tone is part of good restaurant manners.", True))),
]
GAME = [("A measure word that tells how many", "quantifier"), ("Polite manners expected in a place", "etiquette"), ("Chinese 鸡蛋 (jīdàn) in English", "egg"), ("A suggestion about what to choose", "recommendation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
