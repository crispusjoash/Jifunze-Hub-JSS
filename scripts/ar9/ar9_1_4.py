"""Arabic Grade 9: 1.4 Oral Expression, Time (daily routine)"""
from _h import *

ID, TITLE = "1-4", "Oral Expression: My Daily Routine"
KIQ = ["Why is it important to keep a routine?", "How do non-verbal cues support oral communication?"]
OUT = [("a", "Outline daily activities at home in their order"), ("b", "Apply non-verbal cues when presenting a daily routine"), ("c", "Appreciate confidence and clarity in oral expression")]
GLOSS = [("روتين / برنامج يومي", "A daily routine or timetable."), ("Sequence", "The order in which things happen."), ("أولا (awwalan)", "First."), ("ثم (thumma)", "Then."), ("أخيرا (akhiran)", "Finally."), ("Diary", "A book in which you record what you do each day.")]

T = [
 tp("Daily Activities in Order",
    ("Use present-tense verbs for the first person. أستيقظ astayqizu, I wake up; أغسل وجهي aghsilu wajhi, I wash my face; أصلي usalli, I pray; آكل الفطور akulu al-futur, I eat breakfast; أذهب إلى المدرسة adhhabu ila al-madrasa, I go to school.", "My morning", "أستيقظ: I wake up|أغسل وجهي: I wash my face|آكل الفطور: I eat breakfast|أذهب إلى المدرسة: I go to school"),
    ("Link the activities in order with sequence words. أولا awwalan, first; ثم thumma, then; بعد ذلك ba'da dhalika, after that; أخيرا akhiran, finally. Example: أولا أستيقظ، ثم أغسل وجهي، أخيرا أذهب إلى المدرسة. Record your own routine in a diary.", "Sequence words", "أولا: first|ثم: then|بعد ذلك: after that|أخيرا: finally"),
    ("Sequence word", [("أولا", "First"), ("ثم", "Then"), ("بعد ذلك", "After that"), ("أخيرا", "Finally")]),
    ("Order it", "Put the activities in a sensible order.", "أستيقظ (I wake up)|آكل الفطور (I eat breakfast)|أذهب إلى المدرسة (I go to school)|أرجع إلى البيت (I return home)"),
    ("Why is it important to keep a routine?", "Each task has its <b>time</b>.|Sequence words show the <b>order</b>.|A routine saves <b>time</b>."),
    ("Write the Arabic for: I eat breakfast. (1 mark)", "آكل الفطور (akulu al-futur)."),
    (("The word for first is:", "أولا", "أخيرا|ثم|بعد ذلك"), ("أخيرا is used to show the:", "last step", "first step|middle only|question"), ("أذهب إلى المدرسة means I go to school.", True))),
 tp("Non-verbal Cues When Presenting",
    ("When you present your routine, your body helps your words. Stand upright, face the class and look at different listeners. Use your hand to count the steps: one finger for أولا, two for ثم. Smile when you greet with السلام عليكم and begin.", "Presenting well", "stand upright|look at the listeners|use hand gestures|smile and greet"),
    ("Match gestures to meaning. Point to the clock when you give the time, and use an open hand to show a place such as school. Do not fold your arms or hide your face.", "Gestures with meaning", "point to the clock|open hand to show a place|do not fold your arms|give kind feedback"),
    ("Cue", [("Upright posture", "Looks confident"), ("Eye contact", "Connects with the audience"), ("Hand counting", "Shows the steps in order"), ("Smile", "Makes listeners comfortable")]),
    ("Presentation", "Present your routine in four sentences.", "Greet the class.|Use أولا، ثم، أخيرا.|Use your hands to count.|Receive feedback."),
    ("How do non-verbal cues support oral communication?", "Cues <b>strengthen</b> your words.|Eye contact keeps <b>attention</b>.|Gestures show the <b>order</b>."),
    ("Name one non-verbal cue for a presentation. (1 mark)", "Eye contact (or a gesture, posture or smile)."),
    (("Folding your arms and hiding your face makes you look:", "unsure", "confident|friendly|ready"), ("Counting steps on your fingers helps to show the:", "order", "weather|colour|price"), ("Body language can support a presentation.", True))),
 tp("Confidence and Clarity",
    ("A clear talk is slow enough to follow. Pronounce each word fully, pause between sentences and speak loudly enough for the back of the room. Practise at home before you present.", "Speaking clearly", "pronounce each word|pause between sentences|speak loudly enough|practise first"),
    ("Peer assessment helps all learners. Use a simple checklist: Did the speaker greet? Did they use sequence words? Was the voice clear? Did the cues match the words?", "Peer assessment", "did they greet|did they use sequence words|was the voice clear|give one good point"),
    ("Checklist item", [("Greeting", "Began with السلام عليكم"), ("Sequence", "Used أولا، ثم، أخيرا"), ("Voice", "Clear and loud enough"), ("Cues", "Matched the words")]),
    ("Peer check", "Assess a classmate's presentation.", "Use the checklist.|Tell one good point.|Tell one point to improve.|Say شكرا."),
    ("Why should we speak with confidence and clarity?", "Listeners <b>understand</b> you.|Practice builds <b>confidence</b>.|It helps lifelong <b>learning</b>."),
    ("Give one feature of a clear talk. (1 mark)", "Pronouncing each word fully (or pausing, or a loud enough voice)."),
    (("Peer feedback should be:", "kind and useful", "rude|secret|very long"), ("To speak clearly you should:", "pause between sentences", "rush all words|whisper|look at the floor"), ("Practising before a talk builds confidence.", True))),
]
GAME = [("First, in Arabic", "awwalan"), ("Finally, in Arabic", "akhiran"), ("The order in which things happen", "sequence"), ("A book for recording each day", "diary")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
