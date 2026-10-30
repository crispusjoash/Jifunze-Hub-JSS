"""Mandarin Grade 9: Theme 7 My Body, Speaking"""
from _h import *

ID, TITLE = "7-1", "Speaking: At the Doctor"
KIQ = ["What role does vocabulary play in enhancing oral communication?"]
OUT = [("a", "Name body parts and common symptoms with the right vocabulary"), ("b", "Take part in a dialogue at the doctor's and compare visits in Kenya and China")]
GLOSS = [("Symptom", "A sign that shows you are ill, such as a fever."), ("身体 shēntǐ", "Body."), ("不舒服 bù shūfu", "Not feeling well."), ("Dialogue", "A conversation between two or more people."), ("Vocabulary", "The words you know and can use."), ("Intercultural awareness", "Understanding how customs are alike and different in other countries.")]

T = [
 tp("Body Parts and Symptoms",
    ("Body parts: 头 (tóu, head), 肚子 (dùzi, stomach), 背 (bèi, back), 牙 (yá, tooth), 脚 (jiǎo, foot) and 关节 (guānjié, joint). Add 疼 (téng, hurts) or 痛 (tòng, pain): 头疼 (tóuténg, headache) and 牙痛 (yátòng, toothache).", "Body and pain", "头 tóu: head|肚子 dùzi: stomach|牙 yá: tooth|疼 téng / 痛 tòng: pain"),
    ("Other symptoms: 发烧 (fāshāo, fever), 咳嗽 (késou, cough), 胃痛 (wèitòng, stomach ache), 背痛 (bèitòng, back pain), 恶心 (ěxīn, feeling sick) and 感冒 (gǎnmào, cold). Highlight the words you hear in a recording about a visit to the doctor.", "Symptoms", "发烧 fāshāo: fever|咳嗽 késou: cough|恶心 ěxīn: feel sick|感冒 gǎnmào: a cold"),
    ("Symptom", [("头疼 tóuténg", "Headache"), ("发烧 fāshāo", "Fever"), ("咳嗽 késou", "Cough"), ("牙痛 yátòng", "Toothache")]),
    ("Symptom charades", "Mime a symptom for others to name.", "Pick a symptom card.|Mime it silently.|Others say the Chinese word.|Swap roles."),
    ("What role does vocabulary play in enhancing oral communication?", "The right word shows <b>what hurts</b>.|Add <b>疼</b> or <b>痛</b> to a body part.|Listen for <b>key words</b>."),
    ("Say \"I have a fever\" in Mandarin. (1 mark)", "我发烧 (wǒ fāshāo)."),
    (("咳嗽 (késou) means:", "cough", "fever|headache|cold"), ("牙痛 (yátòng) is:", "toothache", "stomach ache|back pain|a cold"), ("疼 (téng) and 痛 (tòng) both mean pain.", True))),
 tp("A Visit to the Doctor",
    ("A dialogue. 医生: 你哪儿不舒服? (Yīshēng: Nǐ nǎr bù shūfu?) 病人: 我头疼，还发烧。 (Bìngrén: Wǒ tóuténg, hái fāshāo.) 医生: 你感冒了，要多喝水，多休息，吃药。 (Nǐ gǎnmào le, yào duō hē shuǐ, duō xiūxi, chī yào.)", "Doctor and patient", "你哪儿不舒服? nǐ nǎr bù shūfu|我头疼 wǒ tóuténg|还发烧 hái fāshāo|你感冒了 nǐ gǎnmào le|多喝水 duō hē shuǐ"),
    ("Role-play the dialogue in pairs, then change the symptoms. Create a short story about a visit to the doctor. Watch a clip of a doctor's visit in Kenya and in China, and share what is similar and what is different.", "Role-play and compare", "swap doctor and patient|change the symptoms|tell a short story|compare Kenya and China"),
    ("Phrase", [("你哪儿不舒服? nǐ nǎr bù shūfu", "Where do you feel unwell?"), ("我想吃药 wǒ xiǎng chī yào", "I want to take medicine"), ("多休息 duō xiūxi", "Rest more"), ("多喝水 duō hē shuǐ", "Drink more water")]),
    ("Doctor role-play", "Act a doctor's visit.", "Greet the doctor.|Say what hurts.|Listen to the advice.|Say thank you."),
    ("What role does vocabulary play in enhancing oral communication?", "Say <b>where</b> and <b>how</b> you hurt.|Listen to the doctor's <b>advice</b>.|Compare how <b>cultures</b> are alike and different."),
    ("What does 多喝水 (duō hē shuǐ) mean? (1 mark)", "Drink more water."),
    (("The doctor asks 你哪儿不舒服? to find out:", "what is wrong", "your age|your school|your name"), ("多休息 (duō xiūxi) advises you to:", "rest more", "run more|eat sweets|study late"), ("Visiting the doctor is similar in many countries.", True))),
]
GAME = [("A sign that shows you are ill", "symptom"), ("Chinese 发烧 (fāshāo) in English", "fever"), ("Chinese 咳嗽 (késou) in English", "cough"), ("A conversation between two people", "dialogue")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
