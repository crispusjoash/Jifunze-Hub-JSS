"""Mandarin Grade 9: Theme 9 Getting Around, Reading"""
from _h import *

ID, TITLE = "9-2", "Reading: Directions at Pace"
KIQ = ["How does reading fluently improve communication skills?"]
OUT = [("a", "Read vocabulary of location and direction at a steady pace"), ("b", "Read short texts on directions fluently, answer questions and role-play")]
GLOSS = [("Pace", "How fast or slow you read."), ("Fluency", "Reading smoothly with correct tones and pauses."), ("Follow the leader", "A game where learners follow spoken or written instructions."), ("先 xiān … 然后 ránhòu", "First … then …"), ("Locality", "The area around where you live."), ("Role-play", "Acting out a situation with a partner.")]

T = [
 tp("Reading Direction Words at a Steady Pace",
    ("Read the list at a steady pace: 地方 (dìfang), 附近 (fùjìn), 近 (jìn), 远 (yuǎn), 方向 (fāngxiàng, direction), 前 (qián), 后 (hòu), 左 (zuǒ), 右 (yòu) and 拐 (guǎi). Do not rush: say each tone clearly and keep one rhythm.", "Steady pace", "one rhythm, not rushed|each tone clear|read in pairs|swap and listen"),
    ("Describe where places are using the cardinal points: 学校在医院的东方 (xuéxiào zài yīyuàn de dōngfāng, the school is east of the hospital). Others are 南方 (nánfāng, south), 西方 (xīfāng, west), 北方 (běifāng, north) and 东北方 (dōngběifāng, northeast).", "Where is it?", "东方 dōngfāng: east|南方 nánfāng: south|西方 xīfāng: west|北方 běifāng: north"),
    ("Cardinal point", [("东方 dōngfāng", "East"), ("南方 nánfāng", "South"), ("西方 xīfāng", "West"), ("北方 běifāng", "North")]),
    ("Pace practice", "Read direction words at a steady pace.", "Read the list once.|Read again at pace.|Swap with a partner.|Give feedback."),
    ("How does reading fluently improve communication skills?", "A steady <b>pace</b> keeps meaning clear.|Each <b>tone</b> must be heard.|Practise with a <b>partner</b>."),
    ("What does 北方 (běifāng) mean? (1 mark)", "North."),
    (("学校在医院的东方 means the school is:", "east of the hospital", "west of the hospital|north of the hospital|inside the hospital"), ("方向 (fāngxiàng) means:", "direction", "weather|food|family"), ("Reading too fast can hide the tones.", True))),
 tp("Reading a Route and Following the Leader",
    ("Read a route: 从学校到医院，先一直走，然后向右转，医院就在左边。 (Cóng xuéxiào dào yīyuàn, xiān yìzhí zǒu, ránhòu xiàng yòu zhuǎn, yīyuàn jiù zài zuǒbian.) 从…到… (cóng … dào …) means from … to …, and 左边 (zuǒbian) means on the left.", "A route", "从…到… cóng … dào|先 xiān … 然后 ránhòu|向右转 xiàng yòu zhuǎn|医院在左边 zài zuǒbian"),
    ("Play follow the leader: one learner reads the instructions and others walk to the place. Practise questions 在哪儿? (zài nǎr) and 在哪里? (zài nǎlǐ), both mean where. Talk about how direction words help in your daily life.", "Follow the leader", "read the steps clearly|others follow|在哪儿? / 在哪里? where|share daily uses"),
    ("Phrase", [("从…到… cóng … dào …", "From … to …"), ("先…然后… xiān … ránhòu", "First … then …"), ("在哪儿? zài nǎr", "Where is it?"), ("左边 zuǒbian", "Left side")]),
    ("Follow the leader", "Read instructions and follow them.", "One reads a route.|Others walk it.|Check the end point.|Swap the leader."),
    ("How does reading fluently improve communication skills?", "Read each <b>step</b> in order.|Use <b>先…然后…</b> to link steps.|Be <b>patient</b> and take turns."),
    ("What does 从学校到医院 (cóng xuéxiào dào yīyuàn) mean? (1 mark)", "From the school to the hospital."),
    (("在哪里? (zài nǎlǐ) asks:", "where is it", "who is it|how much|when"), ("右边 (yòubian) means:", "right side", "left side|front|back"), ("Taking turns shows peace and respect.", True))),
]
GAME = [("How fast or slow you read", "pace"), ("Reading smoothly with correct tones", "fluency"), ("Chinese 左边 (zuǒbian) in English", "left"), ("The area around where you live", "locality")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
