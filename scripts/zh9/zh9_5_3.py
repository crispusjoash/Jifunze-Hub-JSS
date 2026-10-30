"""Mandarin Grade 9: Theme 5 Fun and Enjoyment, Writing"""
from _h import *

ID, TITLE = "5-3", "Writing: Plans and Invitations"
KIQ = ["What techniques can one employ to ensure coherence of a text?"]
OUT = [("a", "Write sentences about fun activities and match each place with a suitable activity"), ("b", "Write a clear, organised invitation note to a friend")]
GLOSS = [("Coherence", "Ideas that fit together and follow in a sensible order."), ("Invitation", "A note that asks someone to come to an event."), ("Podcast", "An audio recording that people can listen to."), ("一起 yìqǐ", "Together."), ("Linking word", "A word such as first, then or finally that joins ideas."), ("Holiday plan", "What you intend to do during the school holidays.")]

T = [
 tp("Sentences About Fun Activities",
    ("Write sentences with plan words: 我打算和朋友玩 (wǒ dǎsuàn hé péngyou wán, I plan to play with friends), 去操场踢足球 (qù cāochǎng tī zúqiú, go to the field to play football), 玩游戏 (wán yóuxì, play games) and 一起回家 (yìqǐ huí jiā, go home together).", "Plan sentences", "和朋友玩 hé péngyou wán|踢足球 tī zúqiú|玩游戏 wán yóuxì|一起回家 yìqǐ huí jiā"),
    ("Match each place with a suitable activity: 我家 (wǒ jiā) → 请朋友吃饭 (qǐng péngyou chīfàn, invite friends to eat), 操场 (cāochǎng, field) → 踢足球 (tī zúqiú), 游泳池 (yóuyǒngchí, pool) → 游泳 (yóuyǒng). Write each pair in a full sentence.", "Place and activity", "我家: 请朋友吃饭|操场 cāochǎng: 踢足球|游泳池 yóuyǒngchí: 游泳|write in full sentences"),
    ("Place and activity", [("操场 cāochǎng", "Field, to play football"), ("游泳池 yóuyǒngchí", "Pool, to swim"), ("我家 wǒ jiā", "My home, to invite friends"), ("公园 gōngyuán", "Park, to walk")]),
    ("Match and write", "Write what you do at each place.", "Look at the picture.|Name the place.|Write the activity.|Make a full sentence."),
    ("What techniques can one employ to ensure coherence of a text?", "Keep to <b>one topic</b>.|Put sentences in a sensible <b>order</b>.|Use <b>linking words</b>."),
    ("Write \"play football\" in Chinese, with pinyin. (1 mark)", "踢足球 (tī zúqiú)."),
    (("游泳池 (yóuyǒngchí) means:", "swimming pool", "football field|zoo|market"), ("Which activity suits a 操场 (cāochǎng)?", "踢足球", "游泳|看电影|睡觉"), ("Good sentences about plans name a place and an activity.", True))),
 tp("Writing an Invitation Note",
    ("An invitation says who, when, where and what. Example: 小明：你好！这个星期六下午三点，请你来我家玩游戏。我们一起吃饭。你的朋友小华 (Xiǎo Míng: Nǐ hǎo! Zhège xīngqīliù xiàwǔ sān diǎn, qǐng nǐ lái wǒ jiā wán yóuxì. Wǒmen yìqǐ chīfàn. Nǐ de péngyou Xiǎo Huá).", "A model invitation", "greeting + friend's name|day and time|place and activity|sign off: 你的朋友"),
    ("To keep the text coherent, link ideas with 先 (xiān, first), 然后 (ránhòu, then) and 最后 (zuìhòu, finally). Write about your holiday plan, record it as a podcast and listen back to find what to improve before writing the final note.", "Link your ideas", "先 xiān: first|然后 ránhòu: then|最后 zuìhòu: finally|record and improve"),
    ("Part of the note", [("你好 nǐ hǎo", "Greeting"), ("下午三点 xiàwǔ sān diǎn", "The time"), ("请你来我家 qǐng nǐ lái wǒ jiā", "The invitation and place"), ("你的朋友 nǐ de péngyou", "Sign-off")]),
    ("Invite a friend", "Write a short invitation.", "Greet your friend.|Give the day and time.|Say the place and activity.|Sign your name."),
    ("What techniques can one employ to ensure coherence of a text?", "Say <b>who, when, where, what</b>.|Link ideas with <b>先, 然后, 最后</b>.|Listen back and <b>improve</b>."),
    ("Which word means \"then\" in 先…然后…? (1 mark)", "然后 (ránhòu)."),
    (("请你来我家玩 (qǐng nǐ lái wǒ jiā wán) is a:", "invitation", "weather report|shopping list|farewell"), ("最后 (zuìhòu) means:", "finally", "first|then|never"), ("An invitation note should say the time and place.", True))),
]
GAME = [("Ideas that fit together in a sensible order", "coherence"), ("A note asking someone to come to an event", "invitation"), ("Chinese 一起 (yìqǐ) in English", "together"), ("An audio recording people can listen to", "podcast")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
