"""Mandarin Grade 9: Theme 8 Weather and Environment, Writing"""
from _h import *

ID, TITLE = "8-3", "Writing: Weather Passages"
KIQ = ["How do you infer the meaning of words in texts?"]
OUT = [("a", "Use context clues to complete sentences and explain weather words"), ("b", "Write a short passage about your favourite weather with correct sentence structure")]
GLOSS = [("Context clue", "A hint in the nearby words that shows a word's meaning."), ("渔业 yúyè", "Fishing industry."), ("旅游 lǚyóu", "Tourism or travel."), ("喜欢 xǐhuan", "To like."), ("常常 chángcháng", "Often."), ("Virtual tour", "A trip made online to see places far away.")]

T = [
 tp("Context Clues and Weather Meanings",
    ("Use context clues to fill the blanks: 下雨的时候，农民种水稻。 (Xià yǔ de shíhou, nóngmín zhòng shuǐdào.) Industries that depend on weather: 农业 (nóngyè, farming), 渔业 (yúyè, fishing industry), 运动 (yùndòng, sport) and 旅游 (lǚyóu, tourism).", "Weather industries", "农业 nóngyè: farming|渔业 yúyè: fishing industry|运动 yùndòng: sport|旅游 lǚyóu: tourism"),
    ("Give the meaning of underlined words in sentences: 晴天 (qíngtiān, sunny), 阴天 (yīntiān, cloudy), 下雨 (xià yǔ, rain), 下雪 (xià xuě, snow) and 刮风 (guā fēng, wind). Work out each from the words around it.", "Meaning from context", "晴天 qíngtiān|阴天 yīntiān|下雪 xià xuě|刮风 guā fēng"),
    ("Word", [("农业 nóngyè", "Farming"), ("渔业 yúyè", "Fishing industry"), ("旅游 lǚyóu", "Tourism"), ("运动 yùndòng", "Sport")]),
    ("Fill with clues", "Use clues to fill the blanks.", "Read the sentence.|Look at nearby words.|Choose the best word.|Check the meaning."),
    ("How do you infer the meaning of words in texts?", "Read the <b>whole sentence</b>.|Look for <b>clues</b> in nearby words.|Check your guess in a <b>dictionary</b>."),
    ("Write the Chinese for tourism, with pinyin. (1 mark)", "旅游 (lǚyóu)."),
    (("渔业 (yúyè) is linked to:", "fishing", "skiing|farming|teaching"), ("下雪 (xià xuě) means:", "it snows", "it rains|it is windy|it is sunny"), ("Context clues help you guess new words.", True))),
 tp("Writing About Your Favourite Weather",
    ("A model: 我喜欢晴天。晴天我常常和朋友去公园玩，还去游泳。我觉得晴天很开心！ (Wǒ xǐhuan qíngtiān. Qíngtiān wǒ chángcháng hé péngyou qù gōngyuán wán, hái qù yóuyǒng. Wǒ juéde qíngtiān hěn kāixīn!) Use 喜欢 (xǐhuan, like) and 常常 (chángcháng, often).", "A model passage", "我喜欢… wǒ xǐhuan|… 我常常 … wǒ chángcháng|和朋友 hé péngyou|我觉得… wǒ juéde"),
    ("Use the usual word order: who, when, where, what: 我 (I) + 晴天 (sunny day) + 在公园 (in the park) + 玩 (play). Use pictures to write short descriptions, take a virtual tour of other regions and note how weather changes life.", "Sentence structure", "who + when + where + what|use a picture|take a virtual tour|note how weather affects life"),
    ("Pattern", [("我喜欢雨天 wǒ xǐhuan yǔtiān", "I like rainy days"), ("我常常去公园 wǒ chángcháng qù gōngyuán", "I often go to the park"), ("我觉得很开心 wǒ juéde hěn kāixīn", "I feel very happy"), ("和朋友玩 hé péngyou wán", "Play with friends")]),
    ("Favourite weather", "Write a short passage.", "Name the weather.|Say what you do.|Say where and with whom.|Say how you feel."),
    ("How do you infer the meaning of words in texts?", "Use the <b>who, when, where, what</b> order.|Add <b>喜欢</b> and <b>常常</b>.|Explore how <b>weather</b> changes life."),
    ("Write \"I like sunny days\" in Chinese. (1 mark)", "我喜欢晴天 (wǒ xǐhuan qíngtiān)."),
    (("常常 (chángcháng) means:", "often", "never|rarely|yesterday"), ("开心 (kāixīn) means:", "happy", "sad|tired|hungry"), ("Weather can affect farming and travel.", True))),
]
GAME = [("A hint in nearby words that shows meaning", "context clue"), ("Chinese 旅游 (lǚyóu) in English", "tourism"), ("Chinese 开心 (kāixīn) in English", "happy"), ("A trip made online to far places", "virtual tour")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
