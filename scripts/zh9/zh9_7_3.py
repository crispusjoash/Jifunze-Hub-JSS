"""Mandarin Grade 9: Theme 7 My Body, Writing"""
from _h import *

ID, TITLE = "7-3", "Writing: Describing How You Feel"
KIQ = ["What strategies can you use to write clear descriptive texts?"]
OUT = [("a", "Describe pictures of common ailments in simple sentences"), ("b", "Write a short descriptive text about a visit to the doctor")]
GLOSS = [("Descriptive text", "Writing that paints a clear picture of how something looks or feels."), ("Prompt", "An opening sentence or question that helps you start writing."), ("Self-assessment", "Checking your own work against a list of points."), ("Peer assessment", "A classmate checks your work and gives advice."), ("了 le", "A word placed after a verb to show a change or a finished action."), ("好多了 hǎo duō le", "Much better.")]

T = [
 tp("Describing Pictures of Ailments",
    ("Look at pictures of ailments and write what you see: 他头疼。 (Tā tóuténg.) 她发烧了。 (Tā fāshāo le.) 我感冒了。 (Wǒ gǎnmào le.) 他肚子疼，很恶心。 (Tā dùzi téng, hěn ěxin.) The word 了 (le) shows a new state.", "Write what you see", "他头疼 tā tóuténg|她发烧了 tā fāshāo le|我感冒了 wǒ gǎnmào le|他肚子疼 tā dùzi téng"),
    ("Fill the blanks: 我脚___。 (疼) 老师去医院___。 (看病) Then complete a story from the opening sentence 昨天我不舒服。 (Zuótiān wǒ bù shūfu.) and continue with what hurt and what you did.", "Blanks and openings", "我脚疼 wǒ jiǎo téng|老师去医院看病|start: 昨天我不舒服|add what hurt and what you did"),
    ("Sentence", [("我感冒了。 wǒ gǎnmào le", "I have a cold."), ("他头疼。 tā tóuténg", "He has a headache."), ("她发烧了。 tā fāshāo le", "She has a fever."), ("我脚疼。 wǒ jiǎo téng", "My foot hurts.")]),
    ("Picture sentences", "Write a sentence for each picture.", "Look at the picture.|Name the ailment.|Write a short sentence.|Check the characters."),
    ("What strategies can you use to write clear descriptive texts?", "Start from a <b>picture</b> or prompt.|Use <b>short</b> clear sentences.|Check the <b>characters</b> and 了."),
    ("Write \"She has a fever\" in Chinese. (1 mark)", "她发烧了 (tā fāshāo le)."),
    (("了 (le) after a verb shows:", "a new state or finished action", "a question|a number|a name"), ("他头疼 (tā tóuténg) means:", "he has a headache", "he has a cold|he is tall|he is hungry"), ("A prompt helps you begin writing.", True))),
 tp("Writing About a Visit to the Doctor",
    ("Write a short text: 昨天我发烧了，妈妈带我去医院。医生说我感冒了。我吃了药，今天好多了。 (Zuótiān wǒ fāshāo le, māma dài wǒ qù yīyuàn. Yīshēng shuō wǒ gǎnmào le. Wǒ chī le yào, jīntiān hǎo duō le.)", "A model text", "yesterday I had a fever|Mum took me to hospital|the doctor said I had a cold|today I am much better"),
    ("Plan your text in order: what happened, where you went, what the doctor said and how you feel now. Use time words like 昨天 (zuótiān, yesterday) and 今天 (jīntiān, today). Swap texts with a partner and assess with a checklist.", "Plan and check", "what happened|where you went|what the doctor said|how you feel now"),
    ("Time word", [("昨天 zuótiān", "Yesterday"), ("今天 jīntiān", "Today"), ("好多了 hǎo duō le", "Much better"), ("带我去医院 dài wǒ qù yīyuàn", "Took me to the hospital")]),
    ("Doctor story", "Write about a visit to the doctor.", "Write what happened.|Say where you went.|Say what the doctor said.|Share and assess."),
    ("What strategies can you use to write clear descriptive texts?", "Put events in <b>order</b>.|Use <b>time words</b> like 昨天 and 今天.|Ask a peer to <b>check</b> your text."),
    ("What does 今天好多了 (jīntiān hǎo duō le) mean? (1 mark)", "Today I feel much better."),
    (("昨天 (zuótiān) means:", "yesterday", "tomorrow|today|always"), ("A good descriptive text is:", "clear and in order", "random|very short only|without verbs"), ("Peers can help you improve your writing.", True))),
]
GAME = [("Writing that paints a clear picture", "descriptive text"), ("An opening sentence that helps you start", "prompt"), ("Chinese 昨天 (zuótiān) in English", "yesterday"), ("A classmate checks and gives advice", "peer assessment")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
