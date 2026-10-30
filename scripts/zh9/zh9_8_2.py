"""Mandarin Grade 9: Theme 8 Weather and Environment, Reading"""
from _h import *

ID, TITLE = "8-2", "Reading: Weather Texts Aloud"
KIQ = ["How can we articulate sentences clearly when reading?"]
OUT = [("a", "Work out the meaning of words for weather, seasons and activities"), ("b", "Read sentences aloud clearly, paying attention to punctuation")]
GLOSS = [("Inference", "Working out a meaning from clues in the text."), ("Word wall", "A wall display of new vocabulary."), ("雨季 yǔjì", "Rainy season."), ("旱季 hànjì", "Dry season."), ("Reading marathon", "A game in which learners take turns reading short passages."), ("Punctuation", "Marks that show where to pause or stop.")]

T = [
 tp("Words for Seasons and Activities",
    ("Weather and seasons: 下雨天 (xiàyǔtiān, rainy day), 晴天 (qíngtiān, sunny day), 雨季 (yǔjì, rainy season) and 旱季 (hànjì, dry season). Read each word with its tone and explain its meaning.", "Seasons", "雨季 yǔjì: rainy season|旱季 hànjì: dry season|下雨天 xiàyǔtiān|晴天 qíngtiān"),
    ("Activities: 游泳 (yóuyǒng), 钓鱼 (diàoyú), 买东西 (mǎi dōngxi, shop), 爬山 (páshān), 散步 (sànbù), 骑自行车 (qí zìxíngchē), 播种 (bōzhǒng, sow seeds), 收获 (shōuhuò, harvest) and 做饭 (zuòfàn). Make a word wall and say when each fits.", "Activities", "播种 bōzhǒng: sow seeds|收获 shōuhuò: harvest|买东西 mǎi dōngxi: shop|做饭 zuòfàn: cook"),
    ("Word", [("雨季 yǔjì", "Rainy season"), ("旱季 hànjì", "Dry season"), ("播种 bōzhǒng", "Sow seeds"), ("收获 shōuhuò", "Harvest")]),
    ("Word wall", "Build a word wall of weather words.", "Collect new words.|Write each with pinyin.|Add its meaning.|Put it on the wall."),
    ("How can we articulate sentences clearly when reading?", "Use <b>clues</b> to find meaning.|Say each word with its <b>tone</b>.|Group words on a <b>word wall</b>."),
    ("When do farmers 播种 (bōzhǒng)? (1 mark)", "In the rainy season (雨季, yǔjì)."),
    (("旱季 (hànjì) means:", "dry season", "rainy season|summer holiday|morning"), ("收获 (shōuhuò) means:", "harvest", "sow seeds|water plants|sell milk"), ("Farmers usually sow seeds when the rains come.", True))),
 tp("Reading Aloud with Punctuation",
    ("Read these lines with expression: 下雨天，我们在家做饭。晴天，我们去爬山！你喜欢什么天气？ (Xiàyǔ tiān, wǒmen zài jiā zuòfàn. Qíngtiān, wǒmen qù páshān! Nǐ xǐhuan shénme tiānqì?) Pause at ， and stop at 。 For ？ let the voice rise, for ！ read with energy.", "Mark the pauses", "pause at ，|stop at 。|voice rises at ？|energy at ！"),
    ("Rearrange jumbled sentences and read them aloud in turns. Then play a reading marathon: each learner reads a short passage and the group gives feedback on clear sounds, steady pace and correct pauses. Peers learn by hearing each other.", "Practise and give feedback", "put the words in order|read in turns|play the reading marathon|give peer feedback"),
    ("Mark", [("，", "Short pause"), ("。", "Full stop, voice falls"), ("？", "Question, voice rises"), ("！", "Exclamation, strong voice")]),
    ("Reading marathon", "Read passages aloud and give feedback.", "Choose a passage.|Read it aloud.|Listen to feedback.|Read it again better."),
    ("How can we articulate sentences clearly when reading?", "Pause at <b>commas</b> and stop at full stops.|Let your voice <b>rise</b> for questions.|Take <b>feedback</b> from peers."),
    ("How should your voice change at ？? (1 mark)", "It rises, because it is a question."),
    (("Which mark shows a question in Chinese?", "？", "。|，|！"), ("You pause briefly at:", "，", "。|？|！"), ("Punctuation guides how you read aloud.", True))),
]
GAME = [("Working out meaning from clues", "inference"), ("A wall display of new vocabulary", "word wall"), ("Chinese 收获 (shōuhuò) in English", "harvest"), ("Marks that show where to pause", "punctuation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
