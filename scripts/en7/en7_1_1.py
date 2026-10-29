"""English Grade 7: Theme 1 Personal Responsibility"""
from _h import *

ID, TITLE = "1-1", "Personal Responsibility"
KIQ = ["Why is it important for people to introduce themselves?", "How can you benefit from a reading session?", "Why is it important to use nouns correctly?", "Why do we tell trickster stories?", "Why should we write legibly and neatly?"]
OUT = [("a", "Use polite expressions to introduce yourself and others"), ("b", "Choose and read materials independently for information and enjoyment"), ("c", "Identify and use different types of nouns"), ("d", "Identify the main events and characters in trickster narratives"), ("e", "Write legibly and neatly")]
GLOSS = [("Personal responsibility", "Doing what you should do and answering for your own actions."), ("Introduction", "Telling others who you are, or presenting one person to another."), ("Abstract noun", "A noun naming an idea or feeling you cannot touch, such as honesty."), ("Trickster", "A clever character who plays tricks to get what they want."), ("Legible", "Clear enough to be read easily."), ("Portfolio", "A folder in which you keep your work.")]

T = [
 tp("Polite Language: Introductions",
    ("Introducing yourself politely makes a good first impression. Give your name, class and school, and a short fact about yourself. Use polite words such as pleased to meet you, may I introduce, and thank you. Example: Good morning. My name is Wanjiru and I am in Grade 7.", "Introducing yourself", "give your name and class|smile and look at the person|use pleased to meet you|speak clearly and slowly"),
    ("To introduce another person, say who you are presenting and to whom. Start with the person you respect more, such as an elder or a teacher. Example: Madam, may I introduce my friend Otieno. Otieno, this is our class teacher. Role-play different introductions with a partner.", "Introducing others", "name the person clearly|introduce younger to older|use may I introduce|act it out in pairs"),
    ("Polite expression", [("May I introduce ...", "Presenting another person"), ("Pleased to meet you.", "Responding to an introduction"), ("My name is ...", "Introducing yourself"), ("Thank you.", "Showing gratitude")]),
    ("Role-play", "Practise self-introduction with a classmate.", "Greet your partner.|Give your name and class.|Say one thing you like.|Reply politely."),
    ("Why is it important for people to introduce themselves?", "It helps people <b>know</b> one another.|Use <b>polite</b> words and speak clearly.|Introduce the <b>older</b> person first."),
    ("Give one polite expression used when meeting someone. (1 mark)", "Pleased to meet you."),
    (("A polite way to meet someone is to say:", "Pleased to meet you.", "Who are you?|Move away.|What do you want?"), ("When introducing a teacher and a pupil, you name the:", "teacher first", "pupil first|nobody|neighbour"), ("Polite language shows respect.", True))),
 tp("Extensive Reading: Independent Reading",
    ("Independent reading means choosing and reading texts on your own. Choose materials related to personal responsibility, such as stories, magazines and online articles, that match your level and interest. Think-pair-share with a friend on how to choose a good text.", "Choosing materials", "pick a topic you like|check that it is not too hard|use print and non-print texts|share your choice"),
    ("Set a reading goal before you start, such as finishing ten pages. Read quietly without disturbing others. Keep a journal or portfolio of what you read and what you learned, then let a classmate review it. Regular reading is useful for lifelong learning.", "Good reading habits", "set a goal|read quietly|keep a journal|share and review"),
    ("Reading habit", [("Set a goal", "Decide what to read in the session"), ("Read quietly", "Respect others"), ("Keep a journal", "Record what you learned"), ("Peer review", "Classmate checks your notes")]),
    ("Reading plan", "Plan a reading session.", "Choose a text.|Set a goal.|Read for fifteen minutes.|Write three things you learned."),
    ("How can you benefit from a reading session?", "<b>Choose</b> suitable material.|Set a <b>goal</b> and read quietly.|Keep a <b>journal</b> of what you learn."),
    ("State one good reading habit. (1 mark)", "Reading quietly without disturbing others."),
    (("A journal is used to:", "record what you read", "hide books|lose pages|stop reading"), ("Before reading, you should set a:", "goal", "fight|bell|price"), ("Reading widely helps us learn all our lives.", True))),
 tp("Word Classes: Nouns",
    ("A noun names a person, place, thing or idea. Common nouns name general things (girl, school). Proper nouns name particular ones and begin with capital letters (Amina, Kisumu). Collective nouns name groups (a herd of cattle, a team of players).", "Kinds of nouns", "common: girl, school|proper: Amina, Kisumu|collective: a herd|capital letters for proper nouns"),
    ("Concrete nouns can be seen or touched (book, river). Abstract nouns name ideas, feelings or qualities that cannot be touched (honesty, kindness, courage). Responsible people show honesty and courage. Sort nouns from a poem or text into groups.", "Concrete and abstract", "concrete: book, river|abstract: honesty, courage|use nouns in sentences|sort nouns in groups"),
    ("Noun", [("Honesty", "Abstract noun"), ("Nairobi", "Proper noun"), ("A team", "Collective noun"), ("Table", "Concrete noun")]),
    ("Noun hunt", "Find nouns in a passage.", "Read a short text.|Underline the nouns.|Label each one.|Compare with a partner."),
    ("Why is it important to use nouns correctly?", "Nouns name <b>people, places, things</b> and ideas.|Proper nouns take <b>capital</b> letters.|Abstract nouns name <b>ideas</b> and feelings."),
    ("Give one abstract noun. (1 mark)", "Honesty."),
    (("Which is an abstract noun?", "courage", "table|river|Kisumu"), ("A group of cattle is called a:", "herd", "stone|chair|song"), ("Proper nouns begin with capital letters.", True))),
 tp("Intensive Reading: Trickster Narratives",
    ("A trickster narrative is a story about a clever character, often an animal such as the hare, who uses wit to get what they want. Before reading, look at the title and pictures and predict what the story is about. Then read and recount the main events in order.", "Trickster stories", "a clever character|often an animal such as the hare|predict from the title|recount the events"),
    ("Study the characters. The trickster may be cunning, greedy or boastful, while others may be trusting or slow. Discuss how the trickster's actions affect others and what lesson the story teaches. Stories like these teach us to be responsible and honest.", "Characters and lessons", "name the trickster|describe each character|say how others are affected|state the lesson"),
    ("Term", [("Trickster", "A clever character who plays tricks"), ("Event", "Something that happens in the story"), ("Character", "A person or animal in the story"), ("Lesson", "What the story teaches")]),
    ("Story retell", "Retell a trickster story.", "Name the trickster.|List the main events.|Say how it ended.|State the lesson."),
    ("Why do we tell trickster stories?", "They entertain and <b>teach</b> lessons.|The trickster uses <b>wit</b>.|Discuss characters and <b>events</b>."),
    ("What is a trickster? (1 mark)", "A clever character who plays tricks to get what they want."),
    (("A common trickster in African stories is the:", "hare", "stone|table|river"), ("A story's lesson is called its:", "moral", "title|cover|price"), ("Trickster stories can teach values.", True))),
 tp("Handwriting: Legibility and Neatness",
    ("Legible handwriting is clear and easy to read. Shape letters correctly, keep them an even size, leave equal spaces between words and write on the line. A neat piece of work with a margin and clean corrections shows care and responsibility.", "Legible writing", "shape letters correctly|even size and spacing|write on the line|leave a margin"),
    ("Practise writing a short text neatly and then swap it with a partner to check. Sit upright, hold the pen lightly and avoid scribbling. If you make a mistake, cross out with one neat line. Neat work is efficient because everyone can read it.", "Neat writing", "sit upright|hold the pen lightly|cross out with one line|swap to check"),
    ("Feature", [("Even size", "Letters look the same height"), ("Spacing", "Equal gaps between words"), ("Margin", "Empty space at the edge"), ("One line", "Neat way to cross out")]),
    ("Copy neatly", "Copy a paragraph in your best handwriting.", "Write on the lines.|Keep letters even.|Leave a margin.|Swap with a partner."),
    ("Why should we write legibly and neatly?", "Others can <b>read</b> your work.|Even <b>size</b> and spacing.|Cross out with <b>one</b> line."),
    ("Give one feature of legible handwriting. (1 mark)", "Letters of an even size."),
    (("Legible handwriting is:", "easy to read", "very small|very fast|slanted wildly"), ("A mistake should be:", "crossed out with one line", "scribbled over|torn out|ignored"), ("Neat work shows care.", True))),
]
GAME = [("Doing what you should and owning your actions", "personal responsibility"), ("A clever story character who plays tricks", "trickster"), ("A noun for a feeling such as honesty", "abstract noun"), ("Easy to read", "legible")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
