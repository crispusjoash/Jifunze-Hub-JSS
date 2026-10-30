"""Mandarin Grade 9: Theme 1 Greetings and Introduction, Writing"""
from _h import *

ID, TITLE = "1-3", "Writing: Clear Handwriting"
KIQ = ["How can we enhance handwriting in Chinese?"]
OUT = [("a", "List greeting words and write simple introductions of yourself and a friend"), ("b", "Write characters in clear, legible handwriting and value it in communication")]
GLOSS = [("Legible", "Clear enough to read easily."), ("Character", "One Chinese written symbol, called 汉字 (hànzì)."), ("Square grid", "The 田字格 (tiánzìgé) paper that helps keep characters even."), ("来自 láizì", "Comes from."), ("Scrapbook", "A book where you stick pictures and write about a topic."), ("Stroke", "One line or dot written without lifting the pen.")]

T = [
 tp("Writing Greetings and Introductions",
    ("Write the greetings you hear: 您好 (nín hǎo), 早上好 (zǎoshang hǎo), 下午好 (xiàwǔ hǎo), 晚上好 (wǎnshang hǎo, good evening), 老师好 (lǎoshī hǎo, hello teacher) and 幸会 (xìnghuì, pleased to meet you).", "Greeting words", "您好 nín hǎo|晚上好 wǎnshang hǎo|老师好 lǎoshī hǎo|幸会 xìnghuì"),
    ("Use 来自 (láizì, comes from) to say where someone is from: 我来自肯尼亚的西部 (wǒ láizì Kěnníyà de xībù, I come from western Kenya). Then introduce a friend: 我朋友叫… 她今年…岁，她会说英语 (she is … years old and speaks English).", "来自 sentences", "我来自… wǒ láizì|我朋友叫… wǒ péngyou jiào|她今年…岁 tā jīnnián suì|她会说英语 tā huì shuō Yīngyǔ"),
    ("Writing", [("晚上好 wǎnshang hǎo", "Good evening"), ("幸会 xìnghuì", "Pleased to meet you"), ("来自 láizì", "Comes from"), ("朋友 péngyou", "Friend")]),
    ("Scrapbook page", "Write about your best friend.", "Write their name and age.|Say where they come from.|Add a picture.|Share and get feedback."),
    ("How can we enhance handwriting in Chinese?", "Write inside the <b>grid</b>.|Keep every character an <b>even size</b>.|Check the <b>strokes</b> are clear."),
    ("Write the Chinese for good evening, with pinyin. (1 mark)", "晚上好 (wǎnshang hǎo)."),
    (("来自 (láizì) means:", "comes from", "goes to|is eating|is small"), ("朋友 (péngyou) means:", "friend", "teacher|doctor|country"), ("Polite greetings improve communication.", True))),
 tp("Neat and Legible Characters",
    ("Chinese characters are written in a square grid, 田字格 (tiánzìgé). Keep every character the same size and centred in its box. Leave a small space between characters so each one can be read easily.", "The square grid", "one character per box|same size and centred|small gap between|clean, firm strokes"),
    ("Neat writing needs clear strokes. Do not join strokes or leave them unfinished: 日 (rì, sun) and 目 (mù, eye) look alike but have different strokes. Copy a short greeting, swap with a partner and check if every character is clear.", "Check your work", "日 rì and 目 mù are different|write each stroke fully|copy a short greeting|swap and check"),
    ("Habit", [("Same size", "All characters look equal"), ("Centred", "In the middle of the box"), ("Clear strokes", "Nothing joined or missing"), ("Peer check", "A classmate reads your work")]),
    ("Copy neatly", "Copy a greeting in your best handwriting.", "Draw a grid.|Write one character per box.|Keep them equal.|Swap with a partner."),
    ("How can we enhance handwriting in Chinese?", "Use the <b>田字格</b> grid.|Keep characters <b>equal</b> in size.|Ask a <b>partner</b> to read it."),
    ("What is the name of the Chinese writing grid? (1 mark)", "田字格 (tiánzìgé)."),
    (("A neat character is:", "easy to read", "very tiny|joined to others|unfinished"), ("日 (rì) and 目 (mù) show that:", "small stroke changes change the word", "all characters are the same|strokes do not matter|pinyin is not needed"), ("A grid helps keep characters the same size.", True))),
]
GAME = [("Clear enough to read easily", "legible"), ("One Chinese written symbol (English word)", "character"), ("One line written without lifting the pen", "stroke"), ("A book with pictures and notes about a friend", "scrapbook")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
