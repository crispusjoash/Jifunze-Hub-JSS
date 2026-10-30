"""Mandarin Grade 9: Theme 8 Weather and Environment, Speaking"""
from _h import *

ID, TITLE = "8-1", "Speaking: Weather and Activities"
KIQ = ["How important is the logical articulation of ideas in communicating?"]
OUT = [("a", "Pick out keywords about weather and the activities people do in each kind of weather"), ("b", "Explain main ideas and plan activities for the weather in short role-plays")]
GLOSS = [("Weather", "What the sky and air are like, such as sun, rain or wind."), ("Climate", "The usual weather of a place over many years."), ("Word cloud", "A picture made of words, with important words shown bigger."), ("天气 tiānqì", "Weather."), ("Paraphrase", "Say the same idea in your own words."), ("Role-play", "Acting out a situation with a partner.")]

T = [
 tp("Weather Words and Related Activities",
    ("Weather: 晴天 (qíngtiān, sunny), 阴天 (yīntiān, cloudy), 下雨 (xià yǔ, rain), 下雪 (xià xuě, snow) and 刮风 (guā fēng, windy). Ask 今天天气怎么样? (Jīntiān tiānqì zěnmeyàng, how is the weather today?).", "Weather words", "晴天 qíngtiān: sunny|阴天 yīntiān: cloudy|下雨 xià yǔ: rain|刮风 guā fēng: windy"),
    ("Activities linked to weather: 钓鱼 (diàoyú, fishing), 游泳 (yóuyǒng, swimming), 农业 (nóngyè, farming), 水稻种植 (shuǐdào zhòngzhí, growing rice), 滑雪 (huáxuě, skiing), 阳光浴 (yángguāngyù, sunbathing) and 冰钓 (bīngdiào, ice fishing). Mark the ones you hear.", "Activities", "钓鱼 diàoyú: fishing|滑雪 huáxuě: skiing|阳光浴 yángguāngyù: sunbathing|冰钓 bīngdiào: ice fishing"),
    ("Word", [("晴天 qíngtiān", "Sunny day"), ("下雪 xià xuě", "Snow falls"), ("滑雪 huáxuě", "Skiing"), ("钓鱼 diàoyú", "Fishing")]),
    ("Word cloud", "Make a word cloud of weather words.", "Listen to the recording.|List the keywords.|Draw the cloud.|Make important words big."),
    ("How important is the logical articulation of ideas in communicating?", "Listen for <b>keywords</b>.|Link <b>weather</b> to an activity.|Show main ideas in a <b>word cloud</b>."),
    ("What does 下雨 (xià yǔ) mean? (1 mark)", "It is raining."),
    (("滑雪 (huáxuě) means:", "skiing", "fishing|swimming|farming"), ("Which weather word means sunny?", "晴天 (qíngtiān)", "阴天 (yīntiān)|下雪 (xià xuě)|刮风 (guā fēng)"), ("Weather affects the activities people do.", True))),
 tp("Planning for the Weather in a Role-Play",
    ("Use key points to paraphrase a text about weather, for example: In Kenya the rainy season brings farming and the sunny season brings holidays. Then answer questions from a short audio clip about activities in different weather.", "Paraphrase", "find the key points|say them in your own words|answer the audio questions|keep ideas in order"),
    ("Role-play a plan based on weather: 今天是晴天，我们去游泳吧。(Jīntiān shì qíngtiān, wǒmen qù yóuyǒng ba.) 今天下雨，我们在家看电影吧。(Jīntiān xià yǔ, wǒmen zài jiā kàn diànyǐng ba.) The word 吧 (ba) makes a friendly suggestion.", "Weather plans", "今天是晴天 jīntiān shì qíngtiān|我们去游泳吧 wǒmen qù yóuyǒng ba|今天下雨 jīntiān xià yǔ|在家看电影吧 zài jiā kàn diànyǐng ba"),
    ("Plan", [("晴天去游泳 qíngtiān qù yóuyǒng", "Swim on a sunny day"), ("下雨在家 xià yǔ zài jiā", "Stay home when it rains"), ("下雪滑雪 xià xuě huáxuě", "Ski when it snows"), ("吧 ba", "Friendly suggestion word")]),
    ("Weather role-play", "Plan an activity for the weather.", "Choose a weather type.|Suggest an activity.|Reply to your partner.|Swap the weather."),
    ("How important is the logical articulation of ideas in communicating?", "Say the <b>weather</b> first, then the plan.|Use <b>吧</b> for a friendly suggestion.|Research <b>climates</b> and share."),
    ("How do you say \"Let's go swimming\" in Mandarin? (1 mark)", "我们去游泳吧 (wǒmen qù yóuyǒng ba)."),
    (("吧 (ba) at the end of a sentence makes it a:", "suggestion", "question about price|negative|number"), ("今天下雨 (jīntiān xià yǔ) means:", "it rains today", "it is sunny today|it snows today|it is windy today"), ("Plans should match the weather.", True))),
]
GAME = [("What the sky and air are like", "weather"), ("Chinese 钓鱼 (diàoyú) in English", "fishing"), ("A picture made of important words", "word cloud"), ("Acting out a situation with a partner", "roleplay")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
