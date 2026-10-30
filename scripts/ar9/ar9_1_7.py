"""Arabic Grade 9: 1.7 Listening for Information, My Body"""
from _h import *

ID, TITLE = "1-7", "Health and My Body: Listening"
KIQ = ["What should you consider when listening to information about health?"]
OUT = [("a", "Identify body parts and states of health from a recording"), ("b", "Describe how you feel using particles and health words"), ("c", "Develop interest in listening to health information")]
GLOSS = [("جسم (jism)", "The body."), ("مريض (marid)", "Sick, ill."), ("طبيب (tabib)", "Doctor."), ("دواء (dawa')", "Medicine."), ("أشعر (ash'uru)", "I feel."), ("Symptom", "A sign that you are unwell, such as pain or fever.")]

T = [
 tp("Parts of the Body",
    ("Body parts in Arabic: رأس ra's, head; عين ayn, eye; أذن udhn, ear; أنف anf, nose; فم fam, mouth; يد yad, hand; رجل rijl, leg or foot; بطن batn, stomach; ظهر zahr, back. Listen to a recording and tick each part you hear.", "Parts", "رأس: head|عين وأذن: eye and ear|أنف وفم: nose and mouth|يد ورجل: hand and leg"),
    ("Many parts come in pairs. The plural of eye is عيون uyun, and the dual, two eyes, is عينان aynan. Two hands is يدان yadan. Name the parts of a diagram of the body on the board, then touch each part as the Arabic word is said by a partner.", "Pairs and dual", "عينان: two eyes|أذنان: two ears|يدان: two hands|touch the part you hear"),
    ("Part", [("رأس", "Head"), ("عين", "Eye"), ("يد", "Hand"), ("بطن", "Stomach")]),
    ("Point and say", "Play a body-parts game in pairs.", "Say a part in Arabic.|Your partner points to it.|Swap roles.|Add the dual if there are two."),
    ("What should you consider when listening to health information?", "Listen for the <b>body part</b> named.|Note the <b>state</b> of health.|Ask if you <b>miss</b> a word."),
    ("Write the Arabic word for eye. (1 mark)", "عين (ayn)."),
    (("Which word means hand?", "يد", "رأس|أنف|بطن"), ("عينان means:", "two eyes", "one eye|a nose|a mouth"), ("رأس means head.", True))),
 tp("Feeling Well or Unwell",
    ("States of health: بخير bi-khayr, well; مريض marid, sick; متعب muta'ib, tired; جائع ja'i', hungry; عطشان atshan, thirsty. Say أنا مريض اليوم, I am sick today, or أنا متعب, I am tired. A woman says مريضة marida and متعبة muta'iba.", "How I feel", "بخير: well|مريض: sick|متعب: tired|عطشان: thirsty"),
    ("To say where it hurts use أشعر بألم في ash'uru bi-alam fi, I feel pain in. أشعر بألم في رأسي, I feel pain in my head. عندي صداع, I have a headache. Note how في is a particle and the word after it ends with a kasra.", "Where it hurts", "أشعر بألم في رأسي: pain in my head|عندي صداع: I have a headache|أشعر بألم في بطني: pain in my stomach|في links pain to the body part"),
    ("State", [("مريض", "Sick"), ("متعب", "Tired"), ("جائع", "Hungry"), ("بخير", "Well")]),
    ("Describe it", "Say how you feel in two sentences.", "Choose how you feel.|Say أنا ...|Say where it hurts.|Listen to a partner's reply."),
    ("How do we say we are unwell in Arabic?", "Use a state word such as <b>مريض</b>.|Say <b>أشعر بألم في</b> plus the body part.|The feminine adds a <b>ta marbuta</b>."),
    ("Say in Arabic: I have a headache. (1 mark)", "عندي صداع ('indi suda')."),
    (("The word for tired is:", "متعب", "بخير|جائع|عين"), ("أشعر بألم في بطني means:", "I feel pain in my stomach", "I feel happy|I see a bird|I am at school"), ("A girl says مريضة for sick.", True))),
 tp("At the Doctor",
    ("When you are sick, you visit the طبيب tabib, doctor, at the مستشفى mustashfa, hospital, or عيادة 'iyada, clinic. The doctor asks ما بك؟ ma bika, what is wrong? You answer أنا مريض and say where it hurts. The doctor gives a دواء dawa', medicine.", "Visiting the doctor", "طبيب: doctor|مستشفى: hospital|دواء: medicine|ما بك؟: what is wrong"),
    ("Do what the doctor says: rest, drink water, take the medicine on time. Say شكرا يا دكتور, thank you doctor, and أتمنى لك الصحة, I wish you health. Listen to a doctor's advice and say it back.", "Doctor's advice", "rest at home|drink plenty of water|take medicine on time|thank the doctor"),
    ("Word", [("طبيب", "Doctor"), ("مستشفى", "Hospital"), ("دواء", "Medicine"), ("صحة", "Health")]),
    ("Role-play", "Act a visit to the doctor.", "Greet the doctor.|Say you are sick.|Show where it hurts.|Thank the doctor."),
    ("Why is listening to health advice important?", "It helps you <b>recover</b>.|Medicine must be taken <b>correctly</b>.|It teaches how to stay <b>healthy</b>."),
    ("Write the Arabic word for medicine. (1 mark)", "دواء (dawa')."),
    (("A طبيب is a:", "doctor", "teacher|farmer|driver"), ("ما بك؟ means:", "what is wrong with you", "where is the school|what is your name|how old are you"), ("We should follow the doctor's advice.", True))),
]
GAME = [("Head, in Arabic", "ra's"), ("Sick, in Arabic", "marid"), ("Doctor, in Arabic", "tabib"), ("Medicine, in Arabic", "dawa'")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
