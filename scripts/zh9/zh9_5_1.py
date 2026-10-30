"""Mandarin Grade 9: Theme 5 Fun and Enjoyment, Speaking"""
from _h import *

ID, TITLE = "5-1", "Speaking: Fun and Turn Taking"
KIQ = ["How do you take turns appropriately in conversations?"]
OUT = [("a", "Recall the vocabulary for fun activities and the places where they happen"), ("b", "Make plans with 打算, 要 and 请 and take turns in a conversation")]
GLOSS = [("Turn taking", "Letting each person speak in turn without interrupting."), ("Word pyramid", "A list that grows one word longer on each line."), ("打算 dǎsuàn", "To plan or intend to."), ("Leisure", "Free time spent on enjoyable activities."), ("Peer pressure", "Influence from friends to act in a certain way."), ("Intention", "What you plan or want to do.")]

T = [
 tp("Fun Activities and Places",
    ("Fun activities: 游泳 (yóuyǒng, swim), 散步 (sànbù, take a walk), 跑步 (pǎobù, run), 骑自行车 (qí zìxíngchē, cycle), 徒步旅行 (túbù lǚxíng, hike) and 看动物 (kàn dòngwù, watch animals). Listen and match each to its picture.", "Activities", "游泳 yóuyǒng: swim|跑步 pǎobù: run|骑自行车 qí zìxíngchē|看动物 kàn dòngwù"),
    ("Places for fun: 公园 (gōngyuán, park), 商场 (shāngchǎng, mall), 动物园 (dòngwùyuán, zoo) and 朋友的家 (péngyou de jiā). Build a word pyramid: 看动物 → 去看动物 → 去公园看动物 → 我去公园看动物.", "Word pyramid", "看动物 kàn dòngwù|去公园看动物 qù gōngyuán|我去公园看动物|add one word each line"),
    ("Place", [("公园 gōngyuán", "Park"), ("动物园 dòngwùyuán", "Zoo"), ("商场 shāngchǎng", "Shopping mall"), ("散步 sànbù", "Take a walk")]),
    ("Word pyramid", "Grow a sentence one word at a time.", "Start with 看动物.|Add a place.|Add 我 and a friend.|Add the day."),
    ("How do you take turns appropriately in conversations?", "List <b>activities</b> and <b>places</b> together.|Add one word to <b>grow</b> a sentence.|Wait for your <b>turn</b> to speak."),
    ("What does 动物园 (dòngwùyuán) mean? (1 mark)", "Zoo."),
    (("跑步 (pǎobù) means:", "run", "swim|cycle|cook"), ("公园 (gōngyuán) is a:", "park", "zoo|school|hospital"), ("A word pyramid adds one word each line.", True))),
 tp("Making Plans and Taking Turns",
    ("To say what you plan, use 打算 (dǎsuàn, plan to), 要 (yào, want to) or 请 (qǐng, please or invite). Ask 你打算做什么? (nǐ dǎsuàn zuò shénme, what do you plan to do?), 什么时候? (shénme shíhou, when?) and 去哪儿? (qù nǎr, where to?).", "Plan words", "打算 dǎsuàn: plan to|要 yào: want to|什么时候? shénme shíhou|去哪儿? qù nǎr"),
    ("Take turns to speak: 我星期一跟朋友去公园看动物。 (Wǒ xīngqīyī gēn péngyou qù gōngyuán kàn dòngwù.) Name three fun things you would do with friends. Talk about how friends can influence your choices, and choose activities that are good for you.", "Share plans", "time + with whom + where + what|listen while a partner speaks|one voice at a time|choose positive fun"),
    ("Question", [("你打算做什么? nǐ dǎsuàn zuò shénme", "What do you plan to do?"), ("什么时候? shénme shíhou", "When?"), ("去哪儿? qù nǎr", "Where to?"), ("跟朋友 gēn péngyou", "With friends")]),
    ("Plan interview", "Ask a partner about a plan.", "Ask what they plan.|Ask when.|Ask where.|Swap and tell the class."),
    ("How do you take turns appropriately in conversations?", "Let one person <b>speak</b> at a time.|Use <b>打算</b> to share plans.|Choose <b>positive</b> fun with friends."),
    ("How do you ask \"Where are you going?\" in Mandarin? (1 mark)", "去哪儿? (qù nǎr)."),
    (("打算 (dǎsuàn) means:", "plan to", "forget to|refuse to|finish"), ("什么时候? (shénme shíhou) asks:", "when", "where|who|how much"), ("Good friends respect your choices.", True))),
]
GAME = [("Letting each person speak in turn", "turn taking"), ("Free time for enjoyable activities", "leisure"), ("Chinese 打算 (dǎsuàn) in English", "plan"), ("Chinese 游泳 (yóuyǒng) in English", "swim")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
