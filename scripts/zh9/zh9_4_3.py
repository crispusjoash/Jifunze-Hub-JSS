"""Mandarin Grade 9: Theme 4 Time, Writing"""
from _h import *

ID, TITLE = "4-3", "Writing: Spelling and Punctuation"
KIQ = ["Why are punctuation marks important?"]
OUT = [("a", "Spell the words for times of the day and daily routines correctly"), ("b", "Use Chinese punctuation marks correctly in sentences about plans")]
GLOSS = [("Dictation", "Writing down words that someone reads aloud."), ("Punctuation", "Marks such as full stops and commas that organise a text."), ("句号 jùhào", "The Chinese full stop 。"), ("问号 wènhào", "The question mark ？"), ("逗号 dòuhào", "The comma ，"), ("Word search", "A puzzle where you find hidden words in a grid of characters.")]

T = [
 tp("Writing Times and Routine Verbs",
    ("Write the parts of the day: 凌晨 (língchén, before dawn), 早上 (zǎoshang), 上午 (shàngwǔ), 中午 (zhōngwǔ, noon), 下午 (xiàwǔ), 晚上 (wǎnshang) and 半夜 (bànyè, midnight). Check each character for missing strokes.", "Times of day", "凌晨 língchén: before dawn|中午 zhōngwǔ: noon|半夜 bànyè: midnight|check the strokes"),
    ("Listen to a dictation and write the verbs: 起床 (qǐchuáng), 刷牙 (shuāyá, brush teeth), 吃早饭 (chī zǎofàn), 上学 (shàngxué, go to school), 上课 (shàngkè, start class), 下课 (xiàkè, end class), 锻炼身体 (duànliàn shēntǐ, exercise) and 睡觉 (shuìjiào).", "Dictation", "刷牙 shuāyá: brush teeth|上学 shàngxué: go to school|下课 xiàkè: end class|锻炼身体 duànliàn shēntǐ"),
    ("Word", [("中午 zhōngwǔ", "Noon"), ("刷牙 shuāyá", "Brush teeth"), ("上学 shàngxué", "Go to school"), ("半夜 bànyè", "Midnight")]),
    ("Dictation", "Write words from a dictation.", "Listen to the word.|Write it down.|Add the pinyin.|Check the spelling."),
    ("Why are punctuation marks important?", "<b>Correct strokes</b> give the right word.|Pinyin helps check the <b>spelling</b>.|A <b>dictation</b> trains careful listening."),
    ("Write the Chinese for noon, with pinyin. (1 mark)", "中午 (zhōngwǔ)."),
    (("刷牙 (shuāyá) means:", "brush teeth", "wash clothes|cook|sleep"), ("下课 (xiàkè) means:", "class ends", "class starts|go home|get up"), ("A word search can help you remember spellings.", True))),
 tp("Chinese Punctuation in Questions About Time",
    ("Chinese punctuation is written in full-width: 。 (jùhào, full stop), ， (dòuhào, comma), ？ (wènhào, question mark) and ！ (tànhào, exclamation mark). Example: 你今天早上八点做什么？ (Nǐ jīntiān zǎoshang bā diǎn zuò shénme?)", "The marks", "。 full stop|， comma|？ question mark|！ exclamation mark"),
    ("Punctuate your plan: 你明天晚上做什么？我明天晚上做作业。 (Nǐ míngtiān wǎnshang zuò shénme? Wǒ míngtiān wǎnshang zuò zuòyè.) 昨天下午两点你去哪儿了？ (Zuótiān xiàwǔ liǎng diǎn nǐ qù nǎr le?) Check that every sentence ends with the right mark.", "Punctuate sentences", "question ends with ？|statement ends with 。|comma ， between ideas|read your plan aloud"),
    ("Mark", [("。", "Full stop"), ("，", "Comma"), ("？", "Question mark"), ("！", "Exclamation mark")]),
    ("Fix the marks", "Correct the punctuation in a passage.", "Read the passage.|Mark the wrong ones.|Write the right marks.|Share your weekly routine."),
    ("Why are punctuation marks important?", "They show where a <b>sentence</b> ends.|<b>？</b> marks a question.|They make writing <b>clear</b>."),
    ("Which mark ends the question 你几点起床 (nǐ jǐ diǎn qǐchuáng)? (1 mark)", "The question mark ？"),
    (("The Chinese full stop is:", "。", "？|，|！"), ("昨天 (zuótiān) means:", "yesterday", "tomorrow|today|every day"), ("A comma in Chinese is written as ，", True))),
]
GAME = [("Writing down words that someone reads aloud", "dictation"), ("A mark like a full stop or comma", "punctuation"), ("Chinese 昨天 (zuótiān) in English", "yesterday"), ("Chinese 中午 (zhōngwǔ) in English", "noon")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
