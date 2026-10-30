"""Arabic Grade 9: 2.7 Reading Fluency, My Body (reader's theatre)"""
from _h import *

ID, TITLE = "2-7", "Reading Fluency: My Body"
KIQ = ["Why is reading important for learning about health?"]
OUT = [("a", "Identify characters in a dialogue about health"), ("b", "Apply an appropriate speed and expression"), ("c", "Develop interest in reading through a reader's theatre")]
GLOSS = [("حوار (hiwar)", "A dialogue, a talk between two or more people."), ("شخصية (shakhsiyya)", "A character."), ("Reader's theatre", "Reading a script aloud with expression, without acting out or learning lines."), ("Mind map", "A diagram with a topic in the centre and ideas branching from it."), ("Expression", "Using your voice to show feeling."), ("Script", "The written words of a dialogue.")]

T = [
 tp("Characters in a Health Dialogue",
    ("Read this dialogue at the clinic. الطبيب: ما بك يا أحمد؟ أحمد: أشعر بألم في بطني. الطبيب: هل أكلت كثيرا؟ أحمد: نعم. الطبيب: اشرب الماء وارتح. The characters are الطبيب, the doctor, and أحمد, the patient. Note who speaks in each line.", "At the clinic", "الطبيب: the doctor|أحمد: the patient|ما بك؟: what is wrong|اشرب الماء: drink water"),
    ("Make a mind map with the central idea الصحة, health. Branches: الجسم, the body; الطعام, food; النوم, sleep; الرياضة, exercise; النظافة, cleanliness. Use the dialogue to add ideas to each branch.", "Mind map", "الصحة in the centre|branch: food and sleep|branch: exercise|branch: cleanliness"),
    ("Branch", [("طعام", "Food"), ("نوم", "Sleep"), ("رياضة", "Exercise"), ("نظافة", "Cleanliness")]),
    ("Mind map", "Draw a mind map of health.", "Write الصحة in the centre.|Add four branches.|Add a word to each.|Share with a partner."),
    ("Why is reading important for learning about health?", "We learn <b>how</b> to stay well.|Dialogues show <b>real</b> speech.|Mind maps show <b>links</b> between ideas."),
    ("Who are the two characters in the dialogue? (1 mark)", "The doctor (الطبيب) and Ahmad (أحمد)."),
    (("In the clinic dialogue, the patient is:", "أحمد", "الطبيب|أمه|المعلم"), ("A dialogue is:", "a talk between people", "a poem|a map|a list of prices"), ("A mind map has a central idea.", True))),
 tp("Speed and Expression",
    ("Read the dialogue with feeling. The doctor's voice is calm and kind. Ahmad's voice is weak because he is sick. A question has a rising voice: ما بك؟ An instruction has a firm voice: اشرب الماء.", "Voice and character", "calm voice for the doctor|weak voice for Ahmad|rising voice for questions|firm voice for instructions"),
    ("Control your speed. Read the vowels clearly, stop at the question mark ؟ and the comma ، and slow down for important words such as ألم, pain. Practise a line three times: slowly, quickly, and with the best pace.", "Pace and pause", "؟ is the Arabic question mark|، is the Arabic comma|slow for key words|record and listen"),
    ("Mark", [("؟", "Question mark"), ("،", "Comma"), ("؛", "Semicolon"), ("!", "Exclamation mark")]),
    ("Practise", "Read a dialogue line three ways.", "Read slowly.|Read quickly.|Read with expression.|Choose the best."),
    ("How do speed and expression improve reading?", "Voice shows the <b>character</b>.|Pauses follow the <b>marks</b>.|A good pace is <b>clear</b>."),
    ("Which mark is the Arabic question mark? (1 mark)", "؟"),
    (("A rising voice is used for a:", "question", "command|full stop|title"), ("The Arabic comma is written:", "،", ",|؟|!"), ("Reading with expression shows feeling.", True))),
 tp("Reader's Theatre",
    ("In a reader's theatre, learners read a script aloud in character without learning it by heart. Choose a dialogue about health with three parts: a narrator, a doctor and a patient.", "How it works", "form groups of three|choose the parts|read in character|face the audience"),
    ("Prepare for the performance. Practise your lines, agree on the speed and take turns without interrupting. After each group, the audience says one thing that was good and one thing to improve.", "Perform and review", "practise your lines|take turns|audience gives feedback|celebrate the effort"),
    ("Role", [("راوي", "Narrator"), ("طبيب", "Doctor"), ("مريض", "Patient"), ("جمهور", "Audience")]),
    ("Theatre", "Perform a reader's theatre.", "Choose parts.|Practise together.|Read to the class.|Give and take feedback."),
    ("Why do we enjoy a reader's theatre?", "We read with <b>expression</b>.|We work as a <b>team</b>.|We learn without <b>fear</b>."),
    ("What does a narrator do? (1 mark)", "Reads the parts that tell the story or give the setting."),
    (("طبيب is the Arabic for:", "doctor", "patient|narrator|audience"), ("In a reader's theatre, learners:", "read the script aloud", "must act without a script|stay silent|sleep"), ("Audience feedback should be kind.", True))),
]
GAME = [("Health, in Arabic", "sihha"), ("A talk between two people", "dialogue"), ("A diagram with ideas branching from a centre", "mind map"), ("Narrator, in Arabic", "rawi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
