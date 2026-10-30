"""Arabic Grade 9: 3.4 Guided Writing, Diary keeping (time)"""
from _h import *

ID, TITLE = "3-4", "Diary Keeping: Time"
KIQ = ["How can you manage your time well?"]
OUT = [("a", "Sequence daily activities in writing"), ("b", "Organise school activities in a diary"), ("c", "Appreciate planning and keeping a diary")]
GLOSS = [("مذكرات (mudhakkirat)", "A diary, the notes of one's days."), ("تاريخ (tarikh)", "Date."), ("الماضي (al-madi)", "The past tense."), ("ذهبتُ (dhahabtu)", "I went."), ("Entry", "One day's writing in a diary."), ("Time management", "Using your time wisely to do what matters.")]

T = [
 tp("Writing the Day in Order",
    ("Begin each entry with the day and date: الاثنين، ١٠ مارس. Then write your activities in order. Use sequence words: أولا، ثم، بعد ذلك، أخيرا. Example: أولا استيقظت في الساعة السادسة. ثم ذهبت إلى المدرسة. أخيرا نمت مبكرا.", "A diary entry", "write the day and date|write activities in order|use sequence words|write true sentences"),
    ("Write about the day that has passed with the past tense. Add ـتُ to the verb for I: ذَهَبْتُ I went, أَكَلْتُ I ate, لَعِبْتُ I played, قَرَأْتُ I read, نِمْتُ I slept. Compare with the present: أَذْهَبُ I go.", "The past tense", "ذهبت: I went|أكلت: I ate|لعبت: I played|قرأت: I read"),
    ("Verb", [("ذهبت", "I went"), ("أكلت", "I ate"), ("لعبت", "I played"), ("قرأت", "I read")]),
    ("Write it", "Write today's diary entry.", "Write the day and date.|List four activities.|Use sequence words.|Use past tense verbs."),
    ("How can you manage your time well?", "Write what you <b>do</b> each day.|See where time is <b>used</b>.|Plan the next day <b>better</b>."),
    ("Write the Arabic for: I went. (1 mark)", "ذهبت (dhahabtu)."),
    (("The ending ـتُ on a past verb means:", "I", "you|he|they"), ("أكلت means:", "I ate", "I go|I read|I sleep"), ("A diary entry begins with the day and date.", True))),
 tp("School Activities in a Diary",
    ("Record what happened at school. Use words for subjects and places: حصة اللغة العربية the Arabic lesson, الرياضيات mathematics, العلوم science, الفسحة break time, المكتبة library. Example: في الفسحة لعبت مع أصدقائي. في الحصة الأخيرة قرأنا قصة.", "School entries", "الرياضيات: mathematics|العلوم: science|الفسحة: break time|المكتبة: library"),
    ("Organise your week in a table: اليوم day, النشاط activity, الوقت time. Fill it with school events and add a note of anything you need to bring, such as كتاب or قلم. A weekly page helps you to see what is coming and to avoid forgetting homework.", "Weekly page", "اليوم: day|النشاط: activity|الوقت: time|add what to bring"),
    ("Column", [("اليوم", "Day"), ("النشاط", "Activity"), ("الوقت", "Time"), ("واجب", "Homework")]),
    ("School diary", "Write three school entries.", "Pick three events.|Write the time of each.|Write one sentence each.|Add what to bring."),
    ("Why do we record school activities in a diary?", "We do not <b>forget</b> homework.|We see our <b>week</b> at a glance.|It helps us <b>plan</b>."),
    ("Write the Arabic word for homework. (1 mark)", "واجب (wajib)."),
    (("الفسحة means:", "break time", "lesson|library|homework"), ("A weekly table helps you:", "see what is coming", "avoid all lessons|forget things|waste time"), ("A diary can note what to bring.", True))),
 tp("Planning and Appreciating a Diary",
    ("A diary also helps you plan. At the end of the day write what you will do tomorrow: غدا سأراجع دروسي وسأساعد أمي. Use سـ or سوف for the future. Plan study time, rest and chores.", "Planning ahead", "write tomorrow's tasks|use سـ or سوف|include study and rest|share chores"),
    ("Look back after a week. Did you do what you planned? Which activities used a lot of time? Choose one habit to improve, such as sleeping early or beginning homework sooner.", "Review your week", "did you keep your plan|which tasks took long|choose one habit to improve|write every day"),
    ("Step", [("Plan", "Write tomorrow's tasks"), ("Do", "Follow the plan"), ("Review", "Look back after a week"), ("Improve", "Change one habit")]),
    ("Plan ahead", "Plan tomorrow in your diary.", "Write غدا سأ...|List three tasks.|Add a time to each.|Review at night."),
    ("Why should we appreciate planning and a diary?", "Planning <b>saves</b> time.|Reviewing shows what to <b>improve</b>.|A diary builds <b>discipline</b>."),
    ("Which letter or word shows the future in Arabic? (1 mark)", "سـ (sa-) or سوف (sawfa)."),
    (("غدا means:", "tomorrow", "yesterday|today|never"), ("Reviewing your week helps you to:", "improve a habit", "lose the diary|stop planning|sleep late"), ("Writing a diary can build discipline.", True))),
]
GAME = [("Diary, in Arabic", "mudhakkirat"), ("I went, in Arabic", "dhahabtu"), ("Break time, in Arabic", "al-fusha"), ("Using your time wisely", "time management")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
