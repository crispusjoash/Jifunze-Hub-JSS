"""Arabic Grade 9: 1.5 Interactive Speaking, Fun and Enjoyment"""
from _h import *

ID, TITLE = "1-5", "Making Plans and Appointments"
KIQ = ["How does interacting with others help in learning a language?"]
OUT = [("a", "Name fun activities that can be enjoyed at certain times"), ("b", "Use target words to express an intention to act"), ("c", "Appreciate interacting and speaking for effective communication")]
GLOSS = [("موعد (maw'id)", "An appointment or an arranged time."), ("نية (niyya)", "An intention, what you plan to do."), ("غدا (ghadan)", "Tomorrow."), ("Available", "Free to do something at a certain time."), ("سوف (sawfa)", "A word placed before a verb to show the future."), ("Interact", "To talk and act together with other people.")]

T = [
 tp("Fun Activities",
    ("Fun activities fill our free time. لعب la'ib, playing; سباحة sibaha, swimming; قراءة qira'a, reading; رحلة rihla, a trip; كرة القدم kurat al-qadam, football.", "Things to enjoy", "سباحة: swimming|قراءة: reading|رحلة: a trip|كرة القدم: football"),
    ("Listen to a recording of children making plans and note each activity and its time. Talk with a partner about what you enjoy, for example أحب السباحة uhibbu as-sibaha, I like swimming.", "Talking about fun", "أحب السباحة: I like swimming|note the activity and time|ask a partner|keep fun safe"),
    ("Activity", [("سباحة", "Swimming"), ("قراءة", "Reading"), ("رحلة", "A trip"), ("كرة القدم", "Football")]),
    ("Interview", "Ask a partner about their favourite fun activity.", "Greet your partner.|Ask what they enjoy.|Say what you enjoy.|Note when each is done."),
    ("How does interacting with others help in learning a language?", "You <b>use</b> new words at once.|Partners <b>correct</b> and encourage you.|You hear real <b>pronunciation</b>."),
    ("Write the Arabic word for swimming. (1 mark)", "سباحة (sibaha)."),
    (("Which word means a trip?", "رحلة", "قراءة|سباحة|لعب"), ("أحب السباحة means:", "I like swimming", "I hate swimming|I am sick|I go home"), ("Fun activities should be safe and respectful.", True))),
 tp("Expressing Intention",
    ("To say what you plan to do, use a verb after أريد أن urid an, I want to, or أنوي anwi, I intend. You can also place سوف sawfa or the short prefix سـ sa- before a present verb to show the future. Example: سوف أسبح غدا, I will swim tomorrow.", "I will, I plan to", "أريد أن ألعب: I want to play|أنوي أن أقرأ: I intend to read|سوف أسبح غدا: I will swim tomorrow|سأذهب: I will go"),
    ("Use these in short sentences about next week. سأزور جدتي sa-azuru jaddati, I will visit my grandmother. سنلعب كرة القدم sa-nal'abu, we will play football.", "Practise intentions", "سأزور جدتي: I will visit my grandmother|سنلعب: we will play|say who, what and when|agree with your partner"),
    ("Intention", [("أريد أن ألعب", "I want to play"), ("أنوي أن أقرأ", "I intend to read"), ("سوف أسبح", "I will swim"), ("سأزور جدتي", "I will visit my grandmother")]),
    ("Plan it", "Say your plans for the weekend.", "Choose an activity.|Say سوف or أريد أن.|Add the day.|Listen to your partner's plan."),
    ("How do we express an intention in Arabic?", "Use <b>أريد أن</b> or أنوي.|Put <b>سوف</b> before a verb.|Add <b>when</b> you will do it."),
    ("Say in Arabic: I will swim tomorrow. (1 mark)", "سوف أسبح غدا (sawfa asbahu ghadan)."),
    (("The word that makes a verb future is:", "سوف", "في|من|مع"), ("غدا means:", "tomorrow", "yesterday|now|never"), ("أريد أن means I want to.", True))),
 tp("Appointments and Availability",
    ("To make an appointment, ask if the person is free. هل أنت متفرغ؟ hal anta mutafarrigh, are you free? هل أنت متفرغ يوم الأحد؟ are you free on Sunday?", "Asking and answering", "هل أنت متفرغ؟: are you free|نعم، أنا متفرغ: yes, I am free|آسف، لا أستطيع: sorry, I cannot|الأسبوع القادم: next week"),
    ("Fix a time politely. Could you book me for tomorrow at nine thirty? Say: هل يمكن أن تحجز لي غدا الساعة التاسعة والنصف؟ Confirm the day and time before ending: شكرا، أراك غدا, thank you, see you tomorrow.", "Fixing a time", "ask politely|say the day and time|confirm the appointment|thank and say goodbye"),
    ("Phrase", [("هل أنت متفرغ؟", "Are you free?"), ("نعم", "Yes"), ("لا أستطيع", "I cannot"), ("أراك غدا", "See you tomorrow")]),
    ("Role-play", "Make an appointment with a partner.", "Greet and ask if they are free.|Offer a day and a time.|Accept or say sorry.|Confirm and thank."),
    ("Why do we make plans and appointments?", "To <b>save</b> time.|To be <b>polite</b> to others.|Both people <b>agree</b> on the time."),
    ("Which Arabic question asks Are you free? (1 mark)", "هل أنت متفرغ؟ (hal anta mutafarrigh?)"),
    (("To refuse politely we say:", "آسف، لا أستطيع", "أراك غدا|نعم، أنا متفرغ|سوف أسبح"), ("The word for appointment is:", "موعد", "قلم|كتاب|بيت"), ("Confirming the time avoids mistakes.", True))),
]
GAME = [("Tomorrow, in Arabic", "ghadan"), ("An arranged time to meet", "appointment"), ("I will go: the word before a verb for the future", "sawfa"), ("To talk and act together", "interact")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
