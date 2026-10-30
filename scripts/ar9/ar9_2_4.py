"""Arabic Grade 9: 2.4 Guided Reading, Reading Particles (time and routine)"""
from _h import *

ID, TITLE = "2-4", "Reading Time and Routine"
KIQ = ["What should you pay attention to when reading Arabic?"]
OUT = [("a", "Read simple words and phrases on routine and schedules"), ("b", "Apply an appropriate speed for fluency"), ("c", "Develop interest in reading about time")]
GLOSS = [("وقت (waqt)", "Time."), ("ساعة (sa'a)", "An hour, or a clock or watch."), ("يوم (yawm)", "Day."), ("جدول (jadwal)", "A timetable or schedule."), ("حرف (harf)", "A particle, such as في or على."), ("Schedule", "A plan showing when things are done.")]

T = [
 tp("Days and Hours",
    ("The days of the week: السبت as-sabt, Saturday; الأحد al-ahad, Sunday; الاثنين al-ithnayn, Monday; الثلاثاء ath-thulatha', Tuesday; الأربعاء al-arbi'a', Wednesday; الخميس al-khamis, Thursday; الجمعة al-jum'a, Friday. Read them aloud in order.", "Seven days", "السبت: Saturday|الأحد: Sunday|الاثنين: Monday|الجمعة: Friday"),
    ("To tell the time use الساعة as-sa'a and the feminine ordinal. الساعة الواحدة, one o'clock; الثانية, two; الثالثة, three; السابعة, seven. Say الساعة السابعة صباحا, seven in the morning, and والنصف, and a half.", "Telling the time", "الواحدة: one o'clock|الثالثة: three o'clock|السابعة صباحا: seven in the morning|والنصف: and a half"),
    ("Day", [("السبت", "Saturday"), ("الاثنين", "Monday"), ("الخميس", "Thursday"), ("الجمعة", "Friday")]),
    ("Read the week", "Read a timetable of the week.", "Read the days in order.|Find a day you know.|Say what you do on it.|Read the hour."),
    ("What should you pay attention to when reading Arabic?", "Read from <b>right to left</b>.|Note the ending of each <b>word</b>.|Look at the <b>vowel marks</b>."),
    ("Write the Arabic word for Friday. (1 mark)", "الجمعة (al-jum'a)."),
    (("الخميس is:", "Thursday", "Monday|Friday|Sunday"), ("الساعة السابعة means:", "seven o'clock", "one o'clock|noon|midnight"), ("The Arab week often begins with Saturday or Sunday.", True))),
 tp("Particles in Routine Texts",
    ("Read this text: أَسْتَيْقِظُ فِي السَّاعَةِ السَّادِسَةِ. أَذْهَبُ إِلَى الْمَدْرَسَةِ مَعَ أَخِي. أَرْجِعُ مِنَ الْمَدْرَسَةِ بَعْدَ الظُّهْرِ. Notice the particles في, إلى, مع, من. After a preposition the noun ends with kasra.", "A routine text", "في الساعة السادسة: at six o'clock|إلى المدرسة: to school|مع أخي: with my brother|من المدرسة: from school"),
    ("Time words: صباحا sabahan, in the morning; ظهرا zuhran, at noon; مساء masa'an, in the evening; ليلا laylan, at night; بعد ba'da, after; قبل qabla, before. Read قبل الفطور, before breakfast, and بعد الدرس, after the lesson, aloud.", "Time words", "صباحا: in the morning|مساء: in the evening|قبل: before|بعد: after"),
    ("Particle", [("قبل", "Before"), ("بعد", "After"), ("من", "From"), ("إلى", "To")]),
    ("Match the text", "Find particles and time words in a routine text.", "Read the text aloud.|Circle the time words.|Underline the particles.|Say the routine in English."),
    ("How do particles help in reading about routines?", "They link <b>time</b> and place.|They tell <b>before</b> or after.|The next noun takes a <b>kasra</b>."),
    ("Write the Arabic word for after. (1 mark)", "بعد (ba'da)."),
    (("The particle إلى means:", "to", "from|with|in"), ("مساء means:", "in the evening", "in the morning|at noon|at dawn"), ("قبل means before.", True))),
 tp("Reading at the Right Speed",
    ("Apply the right speed to a schedule. Read times and numbers slowly because one wrong word can change a plan. Read short lines in a smooth, steady voice. Read the day, then the time, then the activity: الاثنين، الساعة الثامنة، حصة اللغة العربية.", "Reading schedules", "read times slowly|then the activity|use a steady voice|check each line"),
    ("Make your own timetable in Arabic for two days and read it to a partner. Use the days, hours and activities you know. Reading about time helps you to plan well, and time management is a life skill that serves you at school and at home.", "My timetable", "choose two days|write the hours|write the activities|read it to a partner"),
    ("Timetable line", [("الاثنين", "Day"), ("الساعة الثامنة", "Time"), ("اللغة العربية", "Subject"), ("حصة", "Lesson")]),
    ("Timetable", "Write and read an Arabic timetable.", "Write two days.|Add the hours.|Add the lessons.|Read it aloud."),
    ("Why should we read about time and schedules?", "Plans need the <b>correct</b> time.|Slow, careful reading avoids <b>mistakes</b>.|Time management is a life <b>skill</b>."),
    ("Say the Arabic for: lesson. (1 mark)", "حصة (hissa)."),
    (("To read a schedule well, read the times:", "slowly and carefully", "never|in the wrong order|only the first"), ("حصة means:", "lesson", "holiday|table|doctor"), ("Time management helps us at school.", True))),
]
GAME = [("Friday, in Arabic", "al-jum'a"), ("Before, in Arabic", "qabla"), ("A plan showing times", "schedule"), ("Hour or clock, in Arabic", "sa'a")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
