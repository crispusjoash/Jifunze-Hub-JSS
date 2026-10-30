"""Mandarin Grade 9: Theme 4 Time, Speaking"""
from _h import *

ID, TITLE = "4-1", "Speaking: Time and Tones"
KIQ = ["Why is correct pronunciation important in communication?"]
OUT = [("a", "Pronounce the parts of the day and clock times with the correct tones"), ("b", "Talk about daily activities and plan a weekend in a logical order")]
GLOSS = [("Schedule", "A plan that shows what you will do and when."), ("Clock face", "The round dial of a clock with numbers 1 to 12."), ("点 diǎn", "O'clock, a point in time."), ("Charades", "A game where you act out a word without speaking."), ("Third-tone change", "Two third tones in a row: the first is said as a second tone."), ("Time management", "Using your time wisely to do what matters.")]

T = [
 tp("Parts of the Day and Telling the Time",
    ("The day has parts: 早上 (zǎoshang, early morning), 上午 (shàngwǔ, late morning), 下午 (xiàwǔ, afternoon) and 晚上 (wǎnshang, evening). Say each with its tone. Take turns reading a clock face to a partner.", "Parts of the day", "早上 zǎoshang|上午 shàngwǔ|下午 xiàwǔ|晚上 wǎnshang"),
    ("Ask 现在几点? (xiànzài jǐ diǎn, what time is it now?) and answer 现在八点 (xiànzài bā diǎn, it is eight o'clock). Half past is 半 (bàn): 八点半 (bā diǎn bàn). For two o'clock use 两 (liǎng): 两点 (liǎng diǎn).", "Tell the time", "几点? jǐ diǎn: what time|八点 bā diǎn: 8 o'clock|八点半 bā diǎn bàn: 8:30|两点 liǎng diǎn: 2 o'clock"),
    ("Time", [("早上 zǎoshang", "Early morning"), ("下午 xiàwǔ", "Afternoon"), ("八点半 bā diǎn bàn", "Half past eight"), ("两点 liǎng diǎn", "Two o'clock")]),
    ("Clock game", "Tell the time from a clock face.", "Look at the clock.|Ask 现在几点?|Answer with 点.|Swap roles."),
    ("Why is correct pronunciation important in communication?", "The <b>wrong tone</b> can change the word.|Say <b>点</b> after the hour number.|Use <b>半</b> for half past."),
    ("How do you say 8:30 in Mandarin? (1 mark)", "八点半 (bā diǎn bàn)."),
    (("晚上 (wǎnshang) means:", "evening", "morning|noon|afternoon"), ("To ask the time you say:", "现在几点?", "你叫什么?|你好吗?|去哪儿?"), ("For two o'clock Mandarin uses 两 (liǎng).", True))),
 tp("Daily Activities and Weekend Plans",
    ("Home activities: 起床 (qǐchuáng, get up), 做饭 (zuòfàn, cook), 打扫 (dǎsǎo, clean), 洗衣服 (xǐ yīfu, wash clothes), 做作业 (zuò zuòyè, do homework), 洗澡 (xǐzǎo, bathe) and 睡觉 (shuìjiào, sleep). Play charades to act them.", "Daily verbs", "起床 qǐchuáng: get up|做饭 zuòfàn: cook|做作业 zuò zuòyè: homework|睡觉 shuìjiào: sleep"),
    ("Plan a weekend schedule: 我星期六八点起床，十点做作业，下午去玩儿。 (Wǒ xīngqīliù bā diǎn qǐchuáng, shí diǎn zuò zuòyè, xiàwǔ qù wánr.) Say the time first, then the activity. In 洗澡 (xǐzǎo) the first third tone is said as a second tone.", "A weekend plan", "星期六 xīngqīliù: Saturday|时间 + 活动: time then activity|下午 xiàwǔ: afternoon|玩儿 wánr: play"),
    ("Activity", [("起床 qǐchuáng", "Get up"), ("洗衣服 xǐ yīfu", "Wash clothes"), ("做作业 zuò zuòyè", "Do homework"), ("睡觉 shuìjiào", "Go to sleep")]),
    ("Weekend plan", "Make a schedule and present it.", "List three activities.|Add a time to each.|Say it in order.|Get feedback."),
    ("Why is correct pronunciation important in communication?", "Clear speech makes your <b>plan</b> understood.|Put the <b>time</b> before the activity.|A <b>schedule</b> helps manage time."),
    ("How do you say \"get up\" in Mandarin? (1 mark)", "起床 (qǐchuáng)."),
    (("做饭 (zuòfàn) means:", "cook", "sleep|clean|bathe"), ("In a plan, the usual order is:", "time then activity", "activity then time|only the activity|only the place"), ("A weekend schedule helps you use time well.", True))),
]
GAME = [("A plan showing what you do and when", "schedule"), ("Chinese 睡觉 (shuìjiào) in English", "sleep"), ("Chinese 晚上 (wǎnshang) in English", "evening"), ("Acting out a word without speaking", "charades")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
