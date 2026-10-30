"""Mandarin Grade 9: Theme 5 Fun and Enjoyment, Reading"""
from _h import *

ID, TITLE = "5-2", "Reading: Reading Strategies"
KIQ = ["How can we infer the meaning of words from the context?"]
OUT = [("a", "Name reading strategies and use them to find fun activities in a text"), ("b", "Apply predicting and summarising to read sentences about plans")]
GLOSS = [("Predicting", "Guessing what a text will say from its title, pictures or first lines."), ("Summarising", "Giving the main points in a few words."), ("Context", "The words around a word that help show its meaning."), ("Reflective journal", "A notebook where you write about how you read and what you learned."), ("会 huì", "Can or know how to; also will."), ("Skimming", "Reading quickly to get the main idea.")]

T = [
 tp("Strategies for Reading Texts",
    ("Good readers use strategies: predict from the title and pictures, skim for the main idea, guess new words from the context, and summarise at the end. Work in a team to brainstorm more strategies and write them in a list.", "Reading strategies", "predict from the title|skim for the main idea|guess from the context|summarise at the end"),
    ("Practise on short paragraphs about fun. Find the activities: 看电影 (kàn diànyǐng, watch a film), 吃饭 (chīfàn, eat), 散步 (sànbù), 爬山 (páshān, climb a hill), 游泳 (yóuyǒng), 骑自行车 (qí zìxíngchē), 旅行 (lǚxíng, travel) and 看动物 (kàn dòngwù).", "Find the fun", "看电影 kàn diànyǐng|爬山 páshān|旅行 lǚxíng|看动物 kàn dòngwù"),
    ("Strategy", [("Predicting", "Guess from title and pictures"), ("Skimming", "Read fast for the main idea"), ("Context clues", "Use nearby words for meaning"), ("Summarising", "Give the main points briefly")]),
    ("Brainstorm", "List reading strategies as a team.", "Think of strategies.|Write them in a list.|Try each on a text.|Share which helped."),
    ("How can we infer the meaning of words from the context?", "<b>Predict</b> before you read.|Guess new words from <b>nearby</b> words.|<b>Summarise</b> when you finish."),
    ("What does 爬山 (páshān) mean? (1 mark)", "To climb a hill or mountain."),
    (("Guessing what a text will say is called:", "predicting", "spelling|copying|erasing"), ("看电影 (kàn diànyǐng) means:", "watch a film", "eat food|climb a hill|swim"), ("Context clues help you guess a word's meaning.", True))),
 tp("Reading Sentences About Plans and Dates",
    ("Read: 我打算周末去爬山。我会游泳。我要去看电影。请你来我家玩。 (Wǒ dǎsuàn zhōumò qù páshān. Wǒ huì yóuyǒng. Wǒ yào qù kàn diànyǐng. Qǐng nǐ lái wǒ jiā wán.) Each word 打算, 会, 要 and 请 shows what the speaker means.", "Intention words", "打算 dǎsuàn: plan to|会 huì: can, know how to|要 yào: want to|请 qǐng: please, invite"),
    ("Apply the strategies: predict the topic from the first line, then summarise: this person plans to climb a hill, can swim, wants to see a film and invites you home. Keep a journal about the strategy you used, the difficulty and what you learned. Plans need good time management.", "Predict and summarise", "predict from the first line|find the key idea|summarise in one sentence|record it in your journal"),
    ("Word", [("周末 zhōumò", "Weekend"), ("会 huì", "Can"), ("要 yào", "Want to"), ("请 qǐng", "Please, invite")]),
    ("Reading journal", "Write about your reading strategies.", "Choose a strategy.|Use it on a text.|Write what helped.|Write what was hard."),
    ("How can we infer the meaning of words from the context?", "Look for <b>打算</b>, <b>要</b>, <b>会</b> and <b>请</b>.|Summarise the <b>plan</b>.|Reflect in a <b>journal</b>."),
    ("What does 周末 (zhōumò) mean? (1 mark)", "Weekend."),
    (("请你来我家玩 (qǐng nǐ lái wǒ jiā wán) is an:", "invitation", "apology|farewell|question about age"), ("会游泳 (huì yóuyǒng) means:", "can swim", "will not swim|swam yesterday|dislikes swimming"), ("A reflective journal helps you improve your reading.", True))),
]
GAME = [("Guessing what a text says from its title", "predicting"), ("Giving the main points in a few words", "summarising"), ("Chinese 周末 (zhōumò) in English", "weekend"), ("The words around a word that show its meaning", "context")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
