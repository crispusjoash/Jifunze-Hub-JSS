"""Mandarin Grade 9: Theme 2 Family, Speaking"""
from _h import *

ID, TITLE = "2-1", "Speaking: Talking About the Family"
KIQ = ["What strategies can you use to capture key information while speaking interactively?"]
OUT = [("a", "Use the words for nuclear and extended family members in conversations"), ("b", "Ask follow-up questions about the family and value attentive listening")]
GLOSS = [("Nuclear family", "Parents and their children living together."), ("Extended family", "Grandparents, uncles, aunts and cousins as well."), ("Probing", "Asking extra questions to get more details."), ("家 jiā", "Family or home."), ("工作 gōngzuò", "To work, or a job."), ("Active listening", "Listening carefully and showing that you understand.")]

T = [
 tp("Members of the Family",
    ("In the nuclear family say 爸爸 (bàba, father), 妈妈 (māma, mother), 哥哥 (gēge, older brother), 姐姐 (jiějie, older sister), 弟弟 (dìdi, younger brother) and 妹妹 (mèimei, younger sister). Mandarin names older and younger siblings differently.", "Nuclear family", "爸爸 bàba, 妈妈 māma|哥哥 gēge: older brother|姐姐 jiějie: older sister|弟弟 dìdi, 妹妹 mèimei"),
    ("The extended family has its own words: 爷爷 (yéye, father's father), 奶奶 (nǎinai, father's mother), 叔叔 (shūshu, father's younger brother), 姑姑 (gūgu, father's sister) and 堂妹 (tángmèi, younger female cousin on the father's side). Sing the family song together.", "Extended family", "爷爷 yéye, 奶奶 nǎinai|叔叔 shūshu: uncle|姑姑 gūgu: aunt|堂妹 tángmèi: cousin"),
    ("Family word", [("爷爷 yéye", "Father's father"), ("姑姑 gūgu", "Father's sister"), ("叔叔 shūshu", "Father's younger brother"), ("妹妹 mèimei", "Younger sister")]),
    ("Family tree", "Describe a family tree aloud.", "Look at the tree.|Point to a person.|Say the Chinese word.|Say a full sentence."),
    ("What strategies can you use to capture key information while speaking interactively?", "Learn the <b>words</b> for each relative.|Say <b>whole sentences</b> about them.|Listen for <b>names</b> and numbers."),
    ("What does 姐姐 (jiějie) mean? (1 mark)", "Older sister."),
    (("爷爷 (yéye) is your:", "father's father", "mother's sister|younger brother|teacher"), ("Which word means younger sister?", "妹妹 (mèimei)", "哥哥 (gēge)|姐姐 (jiějie)|爸爸 (bàba)"), ("Mandarin has different words for older and younger siblings.", True))),
 tp("Asking and Answering About Family Work",
    ("Introduce your family: 我家有三口人 (wǒ jiā yǒu sān kǒu rén, there are three people in my family). 我爸爸妈妈都是老师 (wǒ bàba māma dōu shì lǎoshī, my parents are both teachers). 爸爸今年四十岁 (bàba jīnnián sìshí suì, Dad is forty).", "Introduce the family", "我家有三口人 wǒ jiā yǒu sān kǒu rén|都是老师 dōu shì lǎoshī|四十岁 sìshí suì|三十五岁 sānshíwǔ suì"),
    ("Ask and answer in turns. A: 你爸爸妈妈做什么工作? (nǐ bàba māma zuò shénme gōngzuò, what do your parents do?) B: 我爸爸是医生，妈妈是工程师。你的爸爸妈妈呢? (nǐ de bàba māma ne, and yours?) Use 呢 (ne) to ask back and probe.", "Ask and answer", "做什么工作? zuò shénme gōngzuò|医生 yīshēng: doctor|工程师 gōngchéngshī: engineer|你的…呢? nǐ de … ne"),
    ("Sentence", [("我家有三口人。", "There are three people in my family."), ("我爸爸是医生。", "My father is a doctor."), ("你的爸爸妈妈呢?", "And your parents?"), ("他们在大学工作。", "They work at a university.")]),
    ("Simon says", "Play Simon says to practise listening.", "One learner gives a family order.|Others act only if the leader says Simon says first.|Swap the leader.|Give feedback on listening."),
    ("What strategies can you use to capture key information while speaking interactively?", "Ask <b>follow-up</b> questions.|Use <b>呢</b> to ask back.|<b>Take notes</b> of names, ages and jobs."),
    ("How do you ask \"What do your parents do?\" (1 mark)", "你爸爸妈妈做什么工作? (nǐ bàba māma zuò shénme gōngzuò)"),
    (("医生 (yīshēng) means:", "doctor", "teacher|farmer|police officer"), ("呢 (ne) in 你呢? is used to:", "ask the same question back", "say goodbye|count people|say thank you"), ("口 (kǒu) is the word used to count people in a family.", True))),
]
GAME = [("Parents and their children living together", "nuclear family"), ("Asking extra questions to learn more", "probing"), ("Chinese 医生 (yīshēng) in English", "doctor"), ("Chinese 妈妈 (māma) in English", "mother")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
