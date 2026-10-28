"""English Grade 8: Theme 1 Human Rights"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Human Rights"
KIQ = ["Why should one be polite when speaking over the telephone?", "Why should one read widely?", "How are compound nouns formed?", "How does a story follow a sequence?", "Why is legible handwriting important?"]
OUT = [("a", "Identify polite words and conduct a telephone conversation politely"), ("b", "Read a range of print and non-print texts independently"), ("c", "Form and use compound nouns"), ("d", "Sequence events in a class reader"), ("e", "Write legibly and neatly")]
GLOSS = [("Human rights", "Basic freedoms and protections that belong to every person."), ("Etiquette", "Polite and respectful behaviour."), ("Independent reading", "Reading texts you choose yourself, at your own pace."), ("Compound noun", "A noun made of two or more words, such as classroom."), ("Sequence", "The order in which events happen."), ("Legible", "Clear enough to be read easily."), ("Skimming", "Reading quickly to get the main idea."), ("Scanning", "Looking through a text for specific details.")]

T = [
 dict(name="Polite Language: Telephone Etiquette",
  beats=[("Politeness on the telephone shows respect. Greet the caller, say who you are, speak clearly and slowly, and use words such as please, thank you, may I and could you. Example: Good morning. This is Amina speaking. How may I help you?", "Polite phrases", ["greet and say who you are", "speak clearly and slowly", "please, thank you, may I", "end politely: thank you for calling"]),
         ("When taking a message, listen carefully, write the caller's name, number and message, and repeat it back to be sure. When leaving a message, give your name, your number, the reason for the call and the time. Never shout, interrupt or hang up rudely. Role-play a call about human rights.", "Taking and leaving messages", ["write name, number, message", "repeat the message back", "give your name, number, reason", "never shout or interrupt"])],
  prac=[("order", "Put a polite telephone call in order", ["Greet the caller", "Say who you are", "Ask how you can help", "Listen and respond politely", "Thank the caller and say goodbye"]),
        ("match", "Match the expression to its use", [("May I speak to ...?", "Asking for someone"), ("Could you hold, please?", "Asking the caller to wait"), ("Can I take a message?", "Offering to write a message"), ("Thank you for calling.", "Ending the call")])],
  rev=("ul", "Why should one be polite when speaking over the telephone?", ["Politeness shows <b>respect</b> and builds good relations.", "Greet, give your name, speak <b>clearly</b>, use please and thank you.", "Take and leave <b>messages</b> with name, number and reason."], True),
  ex=("Give two polite expressions used on the telephone. (2 marks)", "Please and thank you."),
  quiz=[("m", "A polite way to answer a call is:", "Good morning, how may I help you?", ["Who is that?", "What do you want?", "Hello, hurry up."]), ("m", "When taking a message you should:", "repeat it back", ["hang up", "shout", "forget it"]), ("t", "We should speak clearly and slowly on the telephone.", True)]),
 dict(name="Independent Reading",
  beats=[("Reading widely builds vocabulary, knowledge and imagination. Choose print texts such as books and newspapers and non-print texts such as online articles and audio books. Pick materials about interesting topics, for example human rights, at the right level for you.", "Why read widely", ["builds vocabulary and knowledge", "print and non-print texts", "choose interesting topics", "right level for you"]),
         ("Skim a text to get the gist, which is the main idea, and scan it for specific details. Read at your own pace, write the main ideas, look up new words in a dictionary and infer the meaning of a word from the words around it. Discuss what you read with friends.", "How to read independently", ["skim for the gist", "scan for details", "dictionary and context clues", "discuss what you read"])],
  prac=[("match", "Match the reading skill to its meaning", [("Skimming", "Reading quickly for the main idea"), ("Scanning", "Looking for specific details"), ("Inferring", "Working out meaning from clues"), ("Gist", "The main idea")]),
        ("act", "Reading plan", "Make a plan to read three different texts this term.", ["List three texts.", "Say why you chose each.", "Set a reading time.", "Share what you learn."])],
  rev=("ul", "Why should one read widely?", ["It builds <b>vocabulary</b>, knowledge and imagination.", "<b>Skim</b> for the main idea and <b>scan</b> for details.", "Use a dictionary and <b>context</b> to learn new words."], True),
  ex=("What is the difference between skimming and scanning? (2 marks)", "Skimming is for the main idea; scanning is for specific details."),
  quiz=[("m", "Scanning is reading to find:", "specific details", ["the title only", "nothing", "the author's age"]), ("m", "A non-print text is:", "an online article", ["a printed book", "a newspaper", "a magazine"]), ("t", "We can infer meaning from context.", True)]),
 dict(name="Word Classes: Compound Nouns",
  beats=[("A compound noun is made of two or more words that together name one thing. It may be written as one word (classroom, toothbrush), as two words (human rights, post office) or with a hyphen (mother-in-law, passer-by).", "What is a compound noun?", ["two or more words, one thing", "one word: classroom", "two words: post office", "hyphen: mother-in-law"]),
         ("Compound nouns can be formed from noun plus noun (bookshop), adjective plus noun (blackboard), verb plus noun (swimming pool) or noun plus verb (haircut). To form the plural, change the main noun: bookshops, mothers-in-law. Use compound nouns about rights: freedom of speech, law court, school bag.", "Forming and using them", ["noun + noun: bookshop", "adjective + noun: blackboard", "verb + noun: swimming pool", "plural: bookshops, mothers-in-law"])],
  prac=[("sort", "How is the compound noun written?", [("o", "One word"), ("t", "Two words"), ("h", "With a hyphen")], [("classroom", "o"), ("post office", "t"), ("mother-in-law", "h"), ("toothbrush", "o"), ("law court", "t"), ("passer-by", "h")]),
        ("match", "Join the words to make a compound noun", [("book", "shop"), ("black", "board"), ("foot", "ball"), ("sun", "light")])],
  rev=("tb", "How are compound nouns formed?", ["Pattern", "Example"], [["noun + noun", "bookshop"], ["adjective + noun", "blackboard"], ["verb + noun", "swimming pool"], ["noun + verb", "haircut"]], True),
  ex=("Give two compound nouns. (2 marks)", "Classroom and toothbrush."),
  quiz=[("m", "Which is a compound noun?", "classroom", ["quickly", "happy", "run"]), ("m", "The plural of mother-in-law is:", "mothers-in-law", ["mother-in-laws", "mothers-in-laws", "mother in laws"]), ("t", "Some compound nouns have a hyphen.", True)]),
 dict(name="Class Reader: Sequencing",
  beats=[("The sequence of a story is the order in which events happen. The plot usually moves from the beginning (introduction of characters and setting), through the middle (a problem grows to a climax), to the end (the problem is solved). Time words show order: first, then, next, later, finally.", "The order of events", ["beginning: characters and setting", "middle: problem and climax", "end: resolution", "time words: first, then, finally"]),
         ("To sequence a story, list the main events in order, give each a number and say what happens in each part of the plot. You can summarise the story in a few sentences or make a story chart. Check that the order makes sense, since a different order changes the meaning.", "Sequencing a story", ["list main events in order", "number them", "summarise in a few sentences", "check the order makes sense"])],
  prac=[("order", "Put the parts of a plot in order", ["Introduction of characters and setting", "A problem begins", "The problem grows to a climax", "The problem is solved", "The story ends"]),
        ("act", "Story chart", "Make a story chart of an episode from your class reader.", ["List five events.", "Number them.", "Label beginning, middle and end.", "Present to your partner."])],
  rev=("ol", "How does a story follow a sequence?", ["<b>Beginning</b>: characters and setting.", "<b>Middle</b>: the problem grows to a climax.", "<b>End</b>: the problem is solved.", "Time words show the <b>order</b>."], True),
  ex=("Name two time words that show sequence. (2 marks)", "First and finally."),
  quiz=[("m", "The most exciting part of a story is the:", "climax", ["title", "setting", "introduction"]), ("m", "A time word is:", "finally", ["blue", "table", "quickly"]), ("t", "A story has a beginning, a middle and an end.", True)]),
 dict(name="Handwriting: Legibility",
  beats=[("Legible handwriting is clear and easy to read. Form letters correctly, keep them the same size, space letters and words evenly, write on the line and slope all letters the same way. Use a good pen and a comfortable sitting posture.", "Legible writing", ["form letters correctly", "same size and even spacing", "write on the line", "good pen and posture"]),
         ("Neatness also means indenting each paragraph, leaving margins, avoiding scribbles and crossing out neatly with one line. Write a short text on human rights as neatly as you can and ask a partner to say whether it is easy to read.", "Neat work", ["indent each paragraph", "leave margins", "no scribbles", "ask a partner to check"])],
  prac=[("sort", "Is it a sign of legible handwriting?", [("y", "Legible"), ("n", "Not legible")], [("Letters of equal size", "y"), ("Words squeezed together", "n"), ("Even spacing", "y"), ("Scribbles over words", "n"), ("Writing on the line", "y")]),
        ("act", "Copy neatly", "Copy a short paragraph neatly.", ["Write on the lines.", "Indent the paragraph.", "Keep even spacing.", "Swap with a partner."])],
  rev=("ul", "Why is legible handwriting important?", ["It makes writing <b>easy to read</b> and understand.", "Same size letters, even <b>spacing</b>, write on the line.", "<b>Indent</b> paragraphs and avoid scribbles."], True),
  ex=("Give two features of legible handwriting. (2 marks)", "Letters of equal size and even spacing."),
  quiz=[("m", "Legible means:", "easy to read", ["very long", "very small", "very fast"]), ("m", "A paragraph begins with:", "an indent", ["a colon", "a bracket", "a number"]), ("t", "Neat work is easy to read.", True)]),
]
GAME = [("Basic freedoms of every person", "human rights"), ("Polite and respectful behaviour", "etiquette"), ("A noun of two or more words", "compound noun"), ("Easy to read", "legible")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
