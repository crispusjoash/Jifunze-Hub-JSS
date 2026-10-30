"""Mandarin Grade 9: Theme 7 My Body, Reading"""
from _h import *

ID, TITLE = "7-2", "Reading: Health Texts"
KIQ = ["How does silent reading enhance understanding of texts?"]
OUT = [("a", "Recall and match words for common ailments and complete sentences about them"), ("b", "Read a passage on one's state of health and answer questions")]
GLOSS = [("Ailment", "A common illness or pain."), ("Silent reading", "Reading with your eyes only, without speaking."), ("Symptom checklist", "A list of signs to tick when you are unwell."), ("看病 kànbìng", "To see a doctor."), ("Fill the gap", "Choose the missing word to complete a sentence."), ("Comprehension", "Understanding what you read.")]

T = [
 tp("Matching Ailments and Completing Sentences",
    ("Read the flashcards aloud and match them with pictures: 头疼 (tóuténg, headache), 恶心 (ěxin, feeling sick), 发烧 (fāshāo, fever) and 感冒 (gǎnmào, a cold). Say the tone of each syllable clearly.", "Flashcards", "头疼 tóuténg: headache|恶心 ěxin: feeling sick|发烧 fāshāo: fever|感冒 gǎnmào: a cold"),
    ("Fill the gaps with the right word: 我脚___。 (Wǒ jiǎo ___.) → 疼 (téng). 老师去医院___。 (Lǎoshī qù yīyuàn ___.) → 看病 (kànbìng, see a doctor). Read the completed sentences to a partner and share the meaning.", "Fill in the gaps", "我脚疼 wǒ jiǎo téng|老师去医院看病|choose the missing word|share the meaning"),
    ("Ailment", [("头疼 tóuténg", "Headache"), ("感冒 gǎnmào", "A cold"), ("看病 kànbìng", "See a doctor"), ("脚疼 jiǎo téng", "A sore foot")]),
    ("Gap fill", "Complete the sentences.", "Read the sentence.|Find the missing word.|Write it.|Read it aloud."),
    ("How does silent reading enhance understanding of texts?", "Read <b>silently</b> first to get the idea.|Then <b>fill the gaps</b> with the right word.|Read it <b>aloud</b> to check."),
    ("What does 看病 (kànbìng) mean? (1 mark)", "To see a doctor."),
    (("我脚疼 (wǒ jiǎo téng) means:", "my foot hurts", "my head hurts|I have a fever|I am hungry"), ("A flashcard shows:", "a word with a picture", "a map|a recipe|a song"), ("Silent reading helps you think about the meaning.", True))),
 tp("Reading About One's State of Health",
    ("Read: 我感觉不舒服，想去看病。你身体怎么样? 我想吃药。 (Wǒ gǎnjué bù shūfu, xiǎng qù kànbìng. Nǐ shēntǐ zěnmeyàng? Wǒ xiǎng chī yào.) The words 感觉 (gǎnjué, feel), 身体 (shēntǐ, body) and 药 (yào, medicine) are key.", "A short passage", "感觉 gǎnjué: feel|身体 shēntǐ: body|药 yào: medicine|怎么样? zěnmeyàng: how is it"),
    ("In groups read a text about a doctor's visit and give each paragraph its right question. Then act it out with a symptoms checklist: 发烧 yes, 头疼 no, 肚子疼 yes, 恶心 yes and 呕吐 (ǒutù, vomiting) yes. Tick only what you feel.", "Checklist roleplay", "read the text silently|match questions to paragraphs|use the checklist|tick what you feel"),
    ("Word", [("身体 shēntǐ", "Body"), ("药 yào", "Medicine"), ("呕吐 ǒutù", "Vomiting"), ("肚子疼 dùzi téng", "Stomach ache")]),
    ("Symptoms checklist", "Tick the symptoms you read about.", "Read the text.|Find each symptom.|Tick the checklist.|Tell a partner."),
    ("How does silent reading enhance understanding of texts?", "Read for the <b>main idea</b> first.|Match <b>questions</b> to answers.|Use a <b>checklist</b> to record what you find."),
    ("What does 你身体怎么样? (nǐ shēntǐ zěnmeyàng) ask? (1 mark)", "How is your health?"),
    (("药 (yào) means:", "medicine", "water|food|school"), ("呕吐 (ǒutù) means:", "vomiting", "coughing|running|sleeping"), ("A symptoms checklist records what you feel.", True))),
]
GAME = [("A common illness or pain", "ailment"), ("Reading with eyes only", "silent reading"), ("Chinese 药 (yào) in English", "medicine"), ("Chinese 身体 (shēntǐ) in English", "body")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
