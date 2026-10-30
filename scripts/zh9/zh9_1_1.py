"""Mandarin Grade 9: Theme 1 Greetings and Introduction, Speaking"""
from _h import *

ID, TITLE = "1-1", "Speaking: Articulation of Greetings"
KIQ = ["How is oral expression important in enhancing communication skills?"]
OUT = [("a", "Recite key words and phrases from audio texts on greetings and say them with correct tones"), ("b", "Say words and phrases correctly when asking and telling where people come from")]
GLOSS = [("Pinyin", "The system that writes the sounds of Mandarin with Latin letters."), ("Tone", "The pitch pattern of a syllable. A different tone gives a different word."), ("Formal greeting", "A polite greeting used with elders, teachers and people you have just met."), ("Nationality", "The country a person belongs to."), ("Tongue twister", "A phrase that is hard to say fast, used to train clear speech."), ("Articulation", "Saying each sound and word clearly.")]

T = [
 tp("Formal Greetings and the Four Tones",
    ("Mandarin has four tones: mā (high and level), má (rising), mǎ (dipping) and mà (falling). The tone changes the meaning. Say the polite greeting 您好 (nín hǎo, hello) to a teacher. Say 早上好 (zǎoshang hǎo, good morning) before noon.", "Tones and greetings", "four tones: ā á ǎ à|您好 nín hǎo: hello|早上好 zǎoshang hǎo|下午好 xiàwǔ hǎo"),
    ("Listen to a recording and repeat after it. Say 您贵姓? (nín guì xìng, what is your surname?) and answer 我姓王 (wǒ xìng Wáng, my surname is Wang). Record yourself, listen back and mark the sounds you want to improve.", "Listen and repeat", "play the recording|repeat each phrase|record yourself|fix the weak sounds"),
    ("Greeting", [("您好 nín hǎo", "Hello (polite)"), ("早上好 zǎoshang hǎo", "Good morning"), ("下午好 xiàwǔ hǎo", "Good afternoon"), ("您贵姓? nín guì xìng", "What is your surname? (polite)")]),
    ("Tongue twister", "Practise a greeting with a partner.", "Say 您好 nín hǎo slowly.|Say it again faster.|Swap with your partner.|Give feedback on the tones."),
    ("How is oral expression important in enhancing communication skills?", "Clear sounds help others <b>understand</b> you.|The <b>tone</b> changes the meaning of a word.|Recording yourself shows where to <b>improve</b>."),
    ("Give the Chinese for good morning, with pinyin. (1 mark)", "早上好 (zǎoshang hǎo)."),
    (("Which phrase means hello in a polite way?", "您好 (nín hǎo)", "再见 (zàijiàn)|谢谢 (xièxie)|对不起 (duìbuqǐ)"), ("Mandarin has how many tones?", "four", "two|three|seven"), ("The tone can change the meaning of a word.", True))),
 tp("Saying Where You Are From",
    ("To ask someone's nationality say 你是哪国人? (nǐ shì nǎ guó rén, which country are you from?). Answer with 我是肯尼亚人 (wǒ shì Kěnníyà rén, I am Kenyan). Swap the country to say 中国人 (Zhōngguó rén, Chinese) or 美国人 (Měiguó rén, American).", "Which country?", "你是哪国人? nǐ shì nǎ guó rén|我是肯尼亚人 wǒ shì Kěnníyà rén|中国 Zhōngguó: China|美国 Měiguó: USA"),
    ("Take turns to introduce yourself and a friend. Say your name with 我叫… (wǒ jiào, my name is), your family with 我家有四口人 (wǒ jiā yǒu sì kǒu rén, my family has four people) and your home with 我家在… (wǒ jiā zài, my home is in).", "Introduce yourself", "我叫… wǒ jiào: my name is|你叫什么名字? nǐ jiào shénme míngzi|你家有几口人? nǐ jiā yǒu jǐ kǒu rén|你家在哪儿? nǐ jiā zài nǎr"),
    ("Question", [("你是哪国人? nǐ shì nǎ guó rén", "Which country are you from?"), ("你叫什么名字? nǐ jiào shénme míngzi", "What is your name?"), ("你家有几口人? nǐ jiā yǒu jǐ kǒu rén", "How many people are in your family?"), ("你家在哪儿? nǐ jiā zài nǎr", "Where is your home?")]),
    ("Pair interview", "Interview a classmate in Mandarin.", "Ask their name.|Ask their country.|Ask where their home is.|Report back to the class."),
    ("How is oral expression important in enhancing communication skills?", "Questions help you <b>find out</b> about people.|Use <b>哪国人</b> to ask about nationality.|Take <b>turns</b> to speak and listen."),
    ("How do you say \"I am Kenyan\" in Mandarin? (1 mark)", "我是肯尼亚人 (wǒ shì Kěnníyà rén)."),
    (("哪国人 (nǎ guó rén) asks about:", "nationality", "age|food|weather"), ("你叫什么名字? (nǐ jiào shénme míngzi) asks for your:", "name", "age|school|country"), ("中国 (Zhōngguó) means China.", True))),
]
GAME = [("Chinese 您好 (nín hǎo) in English", "hello"), ("The pitch pattern that changes a word's meaning", "tone"), ("The country a person belongs to", "nationality"), ("Mandarin letters system for sounds", "pinyin")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
