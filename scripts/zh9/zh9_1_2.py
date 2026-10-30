"""Mandarin Grade 9: Theme 1 Greetings and Introduction, Reading"""
from _h import *

ID, TITLE = "1-2", "Reading: Information about People"
KIQ = ["How can we effectively summarise information from texts?"]
OUT = [("a", "Read country and language names aloud with the correct tones"), ("b", "Summarise the key information from a short text about a person")]
GLOSS = [("Summarise", "Say the main points of a text in a few words."), ("Paraphrase", "Say the same idea in your own words."), ("Key information", "The most important facts in a text."), ("Scavenger hunt", "A game in which you search a text for answers."), ("汉语 Hànyǔ", "The Chinese language."), ("Title", "A short name that tells what a text is about.")]

T = [
 tp("Countries and Their Languages",
    ("Read the country names aloud: 肯尼亚 (Kěnníyà, Kenya), 中国 (Zhōngguó, China), 英国 (Yīngguó, Britain), 法国 (Fǎguó, France) and 德国 (Déguó, Germany). Keep each tone clear as you read.", "Country names", "肯尼亚 Kěnníyà: Kenya|中国 Zhōngguó: China|英国 Yīngguó: Britain|法国 Fǎguó: France"),
    ("Match each country with a language it speaks: 英语 (Yīngyǔ, English), 斯瓦希里语 (Sīwǎxīlǐyǔ, Kiswahili), 德语 (Déyǔ, German) and 法语 (Fǎyǔ, French). Read each pair aloud, for example 德国说德语 (Déguó shuō Déyǔ).", "Matching languages", "英语 Yīngyǔ: English|斯瓦希里语 Sīwǎxīlǐyǔ|德语 Déyǔ: German|法语 Fǎyǔ: French"),
    ("Country", [("肯尼亚 Kěnníyà", "Kenya"), ("德国 Déguó", "Germany"), ("法国 Fǎguó", "France"), ("英国 Yīngguó", "Britain")]),
    ("Language match", "Pair countries with languages.", "Read a country name.|Choose its language.|Read the pair aloud.|Check with a partner."),
    ("How can we effectively summarise information from texts?", "Find the <b>key words</b> first.|Read the <b>names</b> with correct tones.|Put the idea in a <b>short</b> line."),
    ("What does 法语 (Fǎyǔ) mean? (1 mark)", "The French language."),
    (("德语 (Déyǔ) is the language of:", "Germany", "France|China|Kenya"), ("肯尼亚 (Kěnníyà) means:", "Kenya", "Uganda|China|Britain"), ("国 (guó) is part of the word for country.", True))),
 tp("Reading a Self-Introduction",
    ("Read this text aloud: 我叫王明，今年十五岁。我是中国人，住在北京。我会说汉语和英语。 (Wǒ jiào Wáng Míng, jīnnián shíwǔ suì. Wǒ shì Zhōngguó rén, zhù zài Běijīng. Wǒ huì shuō Hànyǔ hé Yīngyǔ.)", "A short text", "name: 王明 Wáng Míng|age: 十五岁 shíwǔ suì|home: 北京 Běijīng|languages: 汉语, 英语"),
    ("To paraphrase, say the facts in your own words: Wang Ming is fifteen, is Chinese, lives in Beijing and speaks Chinese and English. Then choose a title, for example 我的新朋友 (wǒ de xīn péngyou, my new friend), and search the text for facts.", "Summarise it", "find the key facts|say them in your own words|choose a fitting title|play the scavenger hunt"),
    ("Fact", [("今年十五岁 jīnnián shíwǔ suì", "This year fifteen years old"), ("住在北京 zhù zài Běijīng", "Lives in Beijing"), ("会说英语 huì shuō Yīngyǔ", "Can speak English"), ("我叫… wǒ jiào", "My name is …")]),
    ("Scavenger hunt", "Search a text for information.", "Read the text once.|Find the name and age.|Find the home and languages.|Tell your partner."),
    ("How can we effectively summarise information from texts?", "Read for the <b>main facts</b>.|Say them in your <b>own words</b>.|Pick a <b>title</b> that fits."),
    ("What is the age of Wang Ming in the text? (1 mark)", "Fifteen (十五岁, shíwǔ suì)."),
    (("在 (zài) in 住在北京 shows:", "where he lives", "when he sleeps|what he eats|how old he is"), ("To paraphrase means to:", "say it in your own words", "copy it exactly|stop reading|spell it"), ("The text says Wang Ming speaks Chinese and English.", True))),
]
GAME = [("Say the main points in a few words", "summarise"), ("Say the same idea in your own words", "paraphrase"), ("The Chinese language in English", "chinese"), ("A short name for a text", "title")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
