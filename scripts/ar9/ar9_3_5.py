"""Arabic Grade 9: 3.5 Guided Writing, Simple composition (fun and enjoyment)"""
from _h import *

ID, TITLE = "3-5", "Simple Composition: Fun"
KIQ = ["What makes a creative story?"]
OUT = [("a", "Construct sentences about plans using acquired vocabulary"), ("b", "Create a short personal composition"), ("c", "Appreciate different ways of writing")]
GLOSS = [("إنشاء (insha')", "Composition, writing of one's own text."), ("هواية (hiwaya)", "A hobby."), ("خطة (khutta)", "A plan."), ("Jumbled words", "Words in the wrong order that you must rearrange into a sentence."), ("Draft", "The first version of a piece of writing."), ("Creative", "Using imagination to make something new.")]

T = [
 tp("Sentences About Plans",
    ("Build sentences with words you know. Plan sentences use سوف or سـ: سأذهب إلى الحديقة, I will go to the park. سنلعب كرة القدم يوم الجمعة, we will play football on Friday. Include who, what and when: أنا وأصدقائي سنلعب بعد الظهر.", "Plan sentences", "سأذهب إلى الحديقة: I will go to the park|سنلعب: we will play|add who, what and when|keep sentences short"),
    ("Rearrange jumbled words into sentences. The words يوم / سنذهب / الجمعة / رحلة / في become سنذهب في رحلة يوم الجمعة, we will go on a trip on Friday. In Arabic the verb often comes first or after the subject.", "Jumbled words", "find the verb|find the subject|add the time|read aloud to check"),
    ("Word", [("سنذهب", "We will go"), ("سنلعب", "We will play"), ("رحلة", "Trip"), ("يوم الجمعة", "On Friday")]),
    ("Rearrange", "Build a sentence from jumbled words.", "Find the verb.|Place the subject.|Add the time.|Read aloud to check."),
    ("What helps in building correct sentences about plans?", "Use <b>who, what, when</b>.|Use <b>سوف</b> or سـ for the future.|Check by reading <b>aloud</b>."),
    ("Write in Arabic: We will go on a trip. (1 mark)", "سنذهب في رحلة (sa-nadhhabu fi rihla)."),
    (("Which letter shows we will in سنذهب?", "سـ", "ذ|ن|ب"), ("رحلة means:", "trip", "game|lesson|friend"), ("Reading aloud helps to check a sentence.", True))),
 tp("A Short Personal Composition",
    ("A personal composition tells about you. Write three to five sentences about your hobby هواية. Example: هوايتي كرة القدم. ألعب مع أصدقائي كل جمعة. أحب هذه اللعبة لأنها ممتعة. Start with the main idea, add details and end with how you feel.", "My hobby", "هوايتي: my hobby is|say what you do|say when and with whom|say why you like it"),
    ("Plan with a small web: the hobby in the middle and branches for what, where, when, with whom, why. Write a first draft, then improve. Swap with a partner for comments. Rewrite neatly, with a title such as هوايتي المفضلة, my favourite hobby.", "Plan and improve", "make a small web|write a first draft|get a partner's comments|rewrite with a title"),
    ("Part", [("هوايتي", "My hobby"), ("مع أصدقائي", "With my friends"), ("لأنها ممتعة", "Because it is enjoyable"), ("المفضلة", "Favourite")]),
    ("Compose", "Write a five-sentence composition about your hobby.", "Plan with a web.|Write the draft.|Swap and improve.|Read it to the class."),
    ("What makes a good personal composition?", "A clear <b>main idea</b>.|Details with <b>who, when, why</b>.|A <b>title</b> and neat writing."),
    ("Write in Arabic: My hobby is football. (1 mark)", "هوايتي كرة القدم (hiwayati kurat al-qadam)."),
    (("هوايتي means:", "my hobby", "my house|my mother|my plan"), ("لأنها ممتعة means:", "because it is enjoyable", "but it is boring|and it is far|then it is over"), ("A draft is the first version.", True))),
 tp("Different Ways of Writing",
    ("People write in different ways. Some write a story, some a letter, some a poem, and some a dialogue. Read two compositions on the same subject and see how they differ. Value each writer's own voice.", "Forms of writing", "story|letter|dialogue|invitation"),
    ("Try a new form. Write an invitation to a friend for a school trip, or a short dialogue making plans: هل أنت متفرغ؟ نعم، سأكون جاهزا. Share your writing with the class and respect the ideas of others.", "Try a new form", "write an invitation|or write a dialogue|share with the class|respect others' ideas"),
    ("Form", [("دعوة", "Invitation"), ("رسالة", "Letter"), ("حوار", "Dialogue"), ("قصة", "Story")]),
    ("Invitation", "Write a short Arabic invitation.", "Greet your friend.|Name the event.|Give the day and time.|End with شكرا."),
    ("Why do we appreciate different ways of writing?", "Each form has a <b>purpose</b>.|Every writer has a <b>voice</b>.|We learn from <b>others</b>."),
    ("Say in Arabic: invitation. (1 mark)", "دعوة (da'wa)."),
    (("رسالة means:", "letter", "story|poem|map"), ("An invitation should give the:", "day and time", "weather only|colour only|price only"), ("It is good to respect others' writing.", True))),
]
GAME = [("Hobby, in Arabic", "hiwaya"), ("Invitation, in Arabic", "da'wa"), ("The first version of a writing", "draft"), ("We will go, in Arabic", "sanadhhabu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
