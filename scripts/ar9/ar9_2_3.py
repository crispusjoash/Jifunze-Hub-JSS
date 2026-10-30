"""Arabic Grade 9: 2.3 Guided Reading, Reading Comprehension (animals)"""
from _h import *

ID, TITLE = "2-3", "Reading Comprehension: Animals"
KIQ = ["How do you extract specific information from a text?"]
OUT = [("a", "Read a short text on animals fluently"), ("b", "Respond to questions from a text using question words"), ("c", "Appreciate reading Arabic texts")]
GLOSS = [("فهم (fahm)", "Understanding."), ("سؤال (su'al)", "A question."), ("هل (hal)", "A word that begins a yes/no question."), ("ما / ماذا (ma / madha)", "What."), ("أين (ayna)", "Where."), ("Comprehension", "Understanding what you read.")]

T = [
 tp("Reading a Text About Animals",
    ("Read this short text aloud: عِنْدِي قِطَّةٌ صَغِيرَةٌ. اسْمُهَا لُولُو. لَوْنُهَا أَبْيَضُ. هِيَ تَشْرَبُ الْحَلِيبَ وَتَلْعَبُ فِي الْحَدِيقَةِ. أُحِبُّ قِطَّتِي. Read slowly, follow the vowels and pause at each full stop.", "A short text", "عندي قطة صغيرة: I have a small cat|اسمها لولو: her name is Lulu|لونها أبيض: her colour is white|أحب قطتي: I love my cat"),
    ("Read a second text: فِي الْمَزْرَعَةِ بَقَرَةٌ وَخَرُوفٌ وَدَجَاجَةٌ. الْبَقَرَةُ تُعْطِينَا الْحَلِيبَ. الدَّجَاجَةُ تُعْطِينَا الْبَيْضَ. الْمُزَارِعُ يُحِبُّ حَيَوَانَاتِهِ. Find all the animals and say the product of each.", "On the farm", "بقرة: cow, gives milk|دجاجة: hen, gives eggs|خروف: sheep|مزارع: farmer"),
    ("Animal", [("قطة", "Cat"), ("بقرة", "Cow"), ("دجاجة", "Hen"), ("خروف", "Sheep")]),
    ("Read and find", "Read a text and find the animals.", "Read the text aloud.|Underline each animal.|Say what each gives or does.|Retell it in English."),
    ("How do you read a text about animals well?", "Follow the <b>vowel marks</b>.|Pause at <b>full stops</b>.|Find the <b>animals</b> and details."),
    ("What does the hen give us? (1 mark)", "Eggs (البيض)."),
    (("In the text, the cat's colour is:", "white", "black|red|green"), ("The cow gives us:", "milk", "eggs|wool|honey"), ("اسمها لولو tells the cat's name.", True))),
 tp("Answering Questions from a Text",
    ("Question words open comprehension questions. ما ma, what; من man, who; أين ayna, where; متى mata, when; لماذا limadha, why; كيف kayfa, how; هل hal, a yes/no question. Read the question first, then find the answer in the text.", "Question words", "ما: what|من: who|أين: where|لماذا: why"),
    ("Answer in full sentences. Question: ما اسم القطة؟ Answer: اسمها لولو. Question: أين تلعب القطة؟ Answer: تلعب في الحديقة. Question: هل لونها أسود؟ Answer: لا، لونها أبيض. Match the answer to the question and find the line that proves it.", "Question and answer", "ما اسم القطة؟: what is the cat's name|أين تلعب؟: where does it play|هل لونها أسود؟: is it black|answer with a full sentence"),
    ("Question", [("ما اسم القطة؟", "What is the cat's name?"), ("أين تلعب القطة؟", "Where does the cat play?"), ("هل لونها أسود؟", "Is its colour black?"), ("لماذا أحبها؟", "Why do I love it?")]),
    ("Q and A", "Answer questions about a text.", "Read the question word.|Find the line in the text.|Write a full sentence.|Check with a partner."),
    ("How do you extract specific information from a text?", "Read the <b>question word</b> first.|Scan for the <b>key word</b>.|Answer in a <b>full sentence</b>."),
    ("Which question word asks where? (1 mark)", "أين (ayna)."),
    (("لماذا asks:", "why", "who|when|how"), ("هل begins a:", "yes or no question", "command|greeting|poem"), ("An answer should come from the text.", True))),
 tp("Enjoying Arabic Texts",
    ("Read a text for pleasure. Choose a short story or a text about an animal you like. Read it aloud and then silently. Notice new words, guess their meaning from the sentence and look them up later. Each text you understand brings confidence.", "Read for pleasure", "pick a text you like|read aloud then silently|note new words|guess from the sentence"),
    ("Retell the story to a partner in your own words and say what you liked. You can also read to a younger child. Reading Arabic opens the doors to the Quran, to stories and to friends across the Arab world.", "Retell and share", "retell in your words|say what you liked|read to a younger child|keep a word list"),
    ("Step", [("Pick", "A text you like"), ("Read", "Aloud then silently"), ("Note", "New words"), ("Retell", "To a partner")]),
    ("Book talk", "Tell a partner about a text you read.", "Name the text.|Say who it is about.|Say what happened.|Say why you liked it."),
    ("Why should we appreciate reading Arabic texts?", "We <b>understand</b> more each time.|It opens <b>culture</b> and stories.|Confidence <b>grows</b>."),
    ("Give one tip for enjoying a text. (1 mark)", "Choose a text you like (or retell it, or read aloud)."),
    (("A good way to learn a new word is to:", "guess from the sentence", "ignore it|erase it|skip the page"), ("Retelling means:", "telling it again in your own words", "copying it|tearing it|hiding it"), ("Reading can be done for pleasure.", True))),
]
GAME = [("What, in Arabic", "ma"), ("Why, in Arabic", "limadha"), ("Understanding what you read", "comprehension"), ("A yes or no question starts with", "hal")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
