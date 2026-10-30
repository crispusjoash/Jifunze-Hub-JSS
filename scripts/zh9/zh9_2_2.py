"""Mandarin Grade 9: Theme 2 Family, Reading"""
from _h import *

ID, TITLE = "2-2", "Reading: Family and Professions"
KIQ = ["How can reading fluently enhance our understanding of a text?"]
OUT = [("a", "Work out the meaning of words for professions and workplaces"), ("b", "Read simple texts about the family fluently and see how fluency helps understanding")]
GLOSS = [("Fluency", "Reading smoothly, at a steady pace and with correct tones."), ("Intonation", "The rise and fall of the voice when you read."), ("Reader's theatre", "Reading a script aloud with expression, without acting out the scenes."), ("职业 zhíyè", "Profession or occupation."), ("Workplace", "The place where a person works."), ("Word recognition", "Knowing a word at sight.")]

T = [
 tp("Professions and Workplaces",
    ("Learn the workplaces: 学校 (xuéxiào, school), 医院 (yīyuàn, hospital), 商场 (shāngchǎng, shopping mall), 派出所 (pàichūsuǒ, police station), 农场 (nóngchǎng, farm) and 饭店 (fàndiàn, restaurant). Read them aloud.", "Workplaces", "学校 xuéxiào: school|医院 yīyuàn: hospital|农场 nóngchǎng: farm|饭店 fàndiàn: restaurant"),
    ("Now match each profession with its workplace: 老师 (lǎoshī, teacher) at the school, 医生 (yīshēng, doctor) and 护士 (hùshi, nurse) at the hospital, 警察 (jǐngchá, police officer), 农民 (nóngmín, farmer) and 服务员 (fúwùyuán, waiter).", "Who works where", "老师 lǎoshī: 学校 school|医生 yīshēng: 医院 hospital|农民 nóngmín: 农场 farm|服务员 fúwùyuán: 饭店"),
    ("Profession", [("老师 lǎoshī", "Teacher"), ("护士 hùshi", "Nurse"), ("警察 jǐngchá", "Police officer"), ("农民 nóngmín", "Farmer")]),
    ("Match and read", "Match professions to workplaces and read aloud.", "Look at the pictures.|Match job and place.|Read both words aloud.|Check with a partner."),
    ("How can reading fluently enhance our understanding of a text?", "Know the <b>words</b> at sight.|Read each <b>tone</b> correctly.|Link a <b>job</b> to its <b>place</b>."),
    ("Where does a 医生 (yīshēng) work? (1 mark)", "In a hospital (医院, yīyuàn)."),
    (("农场 (nóngchǎng) is a:", "farm", "school|hospital|restaurant"), ("护士 (hùshi) means:", "nurse", "farmer|waiter|teacher"), ("A 警察 (jǐngchá) can work at a 派出所 (pàichūsuǒ).", True))),
 tp("Reading a Text About the Family Fluently",
    ("Read this short text: 我家有五口人：爷爷、奶奶、爸爸、妈妈和我。爸爸是医生，在医院工作。妈妈是老师。 (Wǒ jiā yǒu wǔ kǒu rén: yéye, nǎinai, bàba, māma hé wǒ. Bàba shì yīshēng, zài yīyuàn gōngzuò. Māma shì lǎoshī.)", "A family text", "five people in the family|Dad: doctor at the hospital|Mum: teacher|read with the right tones"),
    ("Read with expression: pause at the commas (，) and the full stops (。), and let your voice fall at the end of a statement. Form a reading group, take turns to read, and give each other kind feedback. Try a reader's theatre with one voice for each person.", "Read smoothly", "pause at ， and 。|voice falls at the end|take turns in a group|give kind feedback"),
    ("Skill", [("Pace", "Not too fast, not too slow"), ("Pause", "Rest at ， and 。"), ("Tones", "Every syllable has its tone"), ("Feedback", "Tell a partner what went well")]),
    ("Reader's theatre", "Perform a family text in a group.", "Give each person a part.|Practise reading aloud.|Read with expression.|Give peer feedback."),
    ("How can reading fluently enhance our understanding of a text?", "Smooth reading keeps the <b>meaning</b> clear.|Pauses show where an <b>idea</b> ends.|Peers give helpful <b>feedback</b>."),
    ("What does 在医院工作 (zài yīyuàn gōngzuò) mean? (1 mark)", "Works at the hospital."),
    (("In the text, who is a teacher?", "Mum (妈妈, māma)", "Dad (爸爸, bàba)|Grandpa (爷爷, yéye)|Grandma (奶奶, nǎinai)"), ("The mark 。 means:", "a full stop", "a question|a comma|a name"), ("Reading in a group helps you get feedback.", True))),
]
GAME = [("Reading smoothly at a steady pace", "fluency"), ("The rise and fall of the voice", "intonation"), ("Chinese 老师 (lǎoshī) in English", "teacher"), ("Chinese 医院 (yīyuàn) in English", "hospital")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
