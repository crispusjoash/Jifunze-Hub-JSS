"""Mandarin Grade 9: Theme 9 Getting Around, Speaking"""
from _h import *

ID, TITLE = "9-1", "Speaking: Asking for Directions"
KIQ = ["How do you pick out vital information during oral communication?"]
OUT = [("a", "Use vocabulary for places, distance, direction and cardinal points in sentences"), ("b", "Ask for and give directions politely and safely, and retell the main information")]
GLOSS = [("Direction", "The way you must go to reach a place."), ("Cardinal points", "North, south, east and west."), ("拐 guǎi / 转 zhuǎn", "To turn."), ("Concept map", "A diagram that links a main idea to related words."), ("Active listening", "Listening carefully to catch the key facts."), ("Personal safety", "Keeping yourself safe, especially around strangers.")]

T = [
 tp("Place, Distance and Direction Words",
    ("Location words: 地方 (dìfang, place), 附近 (fùjìn, nearby), 近 (jìn, near), 很近 (hěn jìn, very near), 远 (yuǎn, far) and 很远 (hěn yuǎn, very far). 在 (zài) shows where something is: 学校在附近 (xuéxiào zài fùjìn).", "Near and far", "地方 dìfang: place|附近 fùjìn: nearby|近 jìn / 远 yuǎn: near / far|在 zài: is at"),
    ("Direction words: 前 (qián, front), 后 (hòu, back), 左 (zuǒ, left), 右 (yòu, right) and 拐 (guǎi, turn). The cardinal points are 东 (dōng, east), 南 (nán, south), 西 (xī, west) and 北 (běi, north), as in 东北 (dōngběi, northeast) and 西南 (xīnán, southwest).", "Direction words", "前 qián, 后 hòu|左 zuǒ, 右 yòu|东 dōng, 南 nán|西 xī, 北 běi"),
    ("Word", [("附近 fùjìn", "Nearby"), ("左 zuǒ", "Left"), ("右 yòu", "Right"), ("东北 dōngběi", "Northeast")]),
    ("Concept map", "Draw a concept map of direction words.", "Write 方向 in the centre.|Add near and far words.|Add left, right, front, back.|Add the four cardinal points."),
    ("How do you pick out vital information during oral communication?", "Know the <b>direction words</b>.|Link <b>places</b> to directions.|Use <b>cardinal points</b> on a map."),
    ("What does 东 (dōng) mean? (1 mark)", "East."),
    (("远 (yuǎn) means:", "far", "near|left|right"), ("西 (xī) is:", "west", "east|north|south"), ("东北 (dōngběi) is between east and north.", True))),
 tp("Asking For and Giving Directions Safely",
    ("To ask: 请问，去医院怎么走? (Qǐngwèn, qù yīyuàn zěnme zǒu?) or 医院离这儿有多远? (Yīyuàn lí zhèr yǒu duō yuǎn?) To answer: 一直走 (yìzhí zǒu, go straight), 往前走 (wǎng qián zǒu), 向右转 (xiàng yòu zhuǎn, turn right) and 向左拐 (xiàng zuǒ guǎi, turn left).", "Ask and answer", "请问，去…怎么走? qǐngwèn|离这儿有多远? lí zhèr yǒu duō yuǎn|一直走 yìzhí zǒu|向右转, 向左拐"),
    ("Listen carefully, then retell the main points with drawings. Safety matters: ask a police officer, a shopkeeper or a teacher, stay in busy places, and never follow a stranger. Say thanks at the end: 谢谢 (xièxie).", "Listen and stay safe", "listen for turns and places|retell with a drawing|ask a trusted adult|never follow a stranger"),
    ("Phrase", [("怎么走? zěnme zǒu", "How do I get there?"), ("一直走 yìzhí zǒu", "Go straight"), ("向右转 xiàng yòu zhuǎn", "Turn right"), ("离这儿有多远? lí zhèr yǒu duō yuǎn", "How far from here?")]),
    ("Direction game", "Ask and give directions in pairs.", "Ask 请问，去…怎么走?|Give clear steps.|Draw what you hear.|Check with the map."),
    ("How do you pick out vital information during oral communication?", "Listen for <b>turns</b> and <b>places</b>.|Retell with a <b>drawing</b>.|Ask <b>trusted</b> people only."),
    ("How do you say \"Turn left\" in Mandarin? (1 mark)", "向左拐 (xiàng zuǒ guǎi) or 向左转 (xiàng zuǒ zhuǎn)."),
    (("怎么走 (zěnme zǒu) asks:", "how to get there", "how old you are|what time it is|what you eat"), ("一直走 (yìzhí zǒu) means:", "go straight", "turn right|stop here|go back"), ("It is safer to ask a police officer or shopkeeper for directions.", True))),
]
GAME = [("The way you must go to reach a place", "direction"), ("North, south, east and west", "cardinal points"), ("Chinese 附近 (fùjìn) in English", "nearby"), ("Chinese 右 (yòu) in English", "right")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
