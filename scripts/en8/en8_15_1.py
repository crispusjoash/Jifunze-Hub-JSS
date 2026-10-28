"""English Grade 8: Theme 15 Tourist Attraction Sites: Africa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "15-1", "Tourist Attraction Sites: Africa"
KIQ = ["How do we give an oral report?", "How can we read fluently?", "How are interrogative sentences formed?", "How do poems describe places?", "How do we write notices and posters?"]
OUT = [("a", "Give an oral report on an event"), ("b", "Read fluently with correct pace and expression"), ("c", "Form and use interrogative sentences"), ("d", "Interpret poems about places"), ("e", "Write notices and posters")]
GLOSS = [("Tourist attraction", "A place that people visit for interest or pleasure."), ("Oral report", "A spoken account of an event or research."), ("Fluency", "Reading smoothly with the right pace and expression."), ("Interrogative sentence", "A sentence that asks a question."), ("Question tag", "A short question added to a statement, such as isn't it?"),
         ("Notice", "A written announcement that gives information."), ("Poster", "A large display that attracts attention with pictures and few words."), ("Slogan", "A short, catchy phrase.")]

T = [
 dict(name="Oral Reports: Events",
  beats=[("An oral report is a spoken account of an event, such as a school trip to a tourist site. A good report answers who, what, where, when, why and how, and gives the facts in the order they happened. Prepare brief notes, not a script to read word for word.", "A spoken report", ["account of an event", "who, what, where, when, why, how", "facts in order", "brief notes"]),
         ("Introduce the event, give the main points in order, include a few interesting details, conclude and thank the audience. Speak clearly at a steady pace, look at the listeners, and use past tense for events that have happened. Invite questions and answer them politely.", "Giving the report", ["introduction, main points, conclusion", "clear voice, steady pace", "past tense", "invite questions"])],
  prac=[("match", "Match the question to what it tells", [("Who?", "The people involved"), ("Where?", "The place"), ("When?", "The time"), ("Why?", "The reason")]),
        ("act", "Give a report", "Give a two-minute oral report on a school trip.", ["Note who, what, where, when.", "Order the main points.", "Practise aloud.", "Report and answer questions."])],
  rev=("ul", "How do we give an oral report?", ["Answer <b>who, what, where, when, why and how</b>.", "Give facts in <b>order</b>, in the past tense.", "Speak <b>clearly</b>; use brief notes; invite questions."], True),
  ex=("Name three questions an oral report answers. (3 marks)", "Who, what and where."),
  quiz=[("m", "An oral report is:", "a spoken account of an event", ["a song", "a map", "a recipe"]), ("m", "We give the facts:", "in order", ["at random", "backwards", "never"]), ("t", "We should speak clearly.", True)]),
 dict(name="Reading Fluency",
  beats=[("Fluent reading has three parts: a steady pace, accuracy and expression. Before reading aloud, preview the text: read the title, scan the paragraphs and look at difficult words. This helps you read smoothly.", "Fluent reading", ["steady pace", "accuracy", "expression", "preview first"]),
         ("While reading, group words into phrases, pause at punctuation, let your voice rise at questions and show feeling. Do not stop at every hard word. Practise by re-reading texts about tourist sites several times, timing yourself and recording your voice to hear your progress.", "Improving", ["read in phrases", "pause at punctuation", "show feeling", "re-read, time and record"])],
  prac=[("sort", "Does it help fluency?", [("y", "Helps"), ("n", "Does not help")], [("Previewing the text", "y"), ("Reading word by word", "n"), ("Pausing at punctuation", "y"), ("Stopping at every hard word", "n"), ("Re-reading aloud", "y")]),
        ("act", "Read aloud", "Read a passage about a tourist site aloud three times.", ["Preview it.", "Read in phrases.", "Add expression.", "Compare your readings."])],
  rev=("ul", "How can we read fluently?", ["<b>Preview</b> the text.", "Read in <b>phrases</b> and pause at punctuation.", "Show <b>feeling</b>; re-read several times."], True),
  ex=("Name two parts of fluent reading. (2 marks)", "Accuracy and expression."),
  quiz=[("m", "Previewing means:", "looking at the text before reading", ["burning the text", "skipping the text", "copying the text"]), ("m", "We pause at:", "punctuation", ["pictures", "numbers", "page edges"]), ("t", "Re-reading improves fluency.", True)]),
 dict(name="Interrogative Sentences",
  beats=[("An interrogative sentence asks a question and ends with a question mark. Yes/no questions begin with an auxiliary verb: Is Maasai Mara in Kenya? Did you visit the park? Can we go there? Wh-questions begin with who, what, where, when, why, which, whose or how: Where is Lake Nakuru?", "Questions", ["ask a question; end with ?", "yes/no: Is, Did, Can", "wh-questions: who, where, why", "how"]),
         ("Form a question by putting the auxiliary before the subject: She is visiting the park becomes Is she visiting the park? If there is no auxiliary, add do, does or did: You like animals becomes Do you like animals? Question tags are added to statements: It is a beautiful place, isn't it? Use a rising tone for real questions.", "Forming questions", ["auxiliary before the subject", "add do, does or did", "question tags: isn't it?", "rising tone for real questions"])],
  prac=[("match", "Make the question", [("She is visiting the park.", "Is she visiting the park?"), ("You like animals.", "Do you like animals?"), ("They visited the museum.", "Did they visit the museum?"), ("He can swim.", "Can he swim?")]),
        ("sort", "Is it a yes/no question or a wh-question?", [("y", "Yes/no"), ("w", "Wh-question")], [("Is it far?", "y"), ("Where is the park?", "w"), ("Did you go?", "y"), ("Why did they come?", "w"), ("Can we swim here?", "y"), ("How do we get there?", "w")])],
  rev=("ul", "How are interrogative sentences formed?", ["Put the <b>auxiliary</b> before the subject, or add do/does/did.", "<b>Yes/no</b> questions and <b>wh-questions</b> (who, what, where, why, how).", "End with a <b>question mark</b>; add question tags."], True),
  ex=("Change to a question: You like animals. (1 mark)", "Do you like animals?"),
  quiz=[("m", "A wh-question begins with:", "where", ["is", "did", "can"]), ("m", "A question ends with:", "a question mark", ["a full stop", "a comma", "a colon"]), ("t", "We can add a question tag to a statement.", True)]),
 dict(name="Poems about Places",
  beats=[("Poets describe places such as mountains, lakes, game parks and beaches to show their beauty and importance. Read a poem about an African tourist site and identify the speaker, the place, the tone and the feelings. Look for imagery, comparisons and sound devices such as rhyme and repetition.", "Poems about places", ["speaker, place, tone", "imagery", "comparisons", "rhyme and repetition"]),
         ("Explain what each device adds. A simile such as the mountain stands like a king shows its greatness. Say what the poem teaches, such as the need to protect the site. Read the poem aloud with feeling, answer questions on it and write a short poem about a place you love.", "Understanding the poem", ["what each device adds", "the mountain stands like a king", "the message", "write your own poem"])],
  prac=[("match", "Match the poetry term to its meaning", [("Imagery", "Words that create pictures"), ("Tone", "The attitude of the poet"), ("Simile", "A comparison using like or as"), ("Stanza", "A group of lines")]),
        ("act", "Place poem", "Write a short poem about a place you love.", ["Choose a place.", "Use two picture words.", "Use one simile.", "Read it aloud."])],
  rev=("ul", "How do poems describe places?", ["They use <b>imagery</b> and comparisons.", "<b>Tone</b> shows the poet's feelings.", "The poem gives a <b>message</b>, such as protecting the place."], True),
  ex=("What is imagery? (1 mark)", "Words that create pictures in the mind."),
  quiz=[("m", "A simile uses:", "like or as", ["because", "if", "but"]), ("m", "A stanza is a:", "group of lines", ["single word", "title", "page"]), ("t", "Poets can describe places.", True)]),
 dict(name="Functional Writing: Notices and Posters",
  beats=[("A notice is a written announcement that gives information, for example about a trip to a tourist site. It has a heading, the event, the date, the time, the place, who should attend, any cost and who to contact, and the name of the writer with a date. Use short, clear sentences.", "A notice", ["heading", "event, date, time, place", "who should attend; cost", "contact and writer's name"]),
         ("A poster attracts attention with a bold heading, a picture, a slogan and few words in large letters. For a tourism poster, include the name of the site, a striking picture, a catchy slogan such as Come and see Africa's wonders, key facts and how to book. Use colour, but keep it neat.", "A poster", ["bold heading and picture", "catchy slogan", "few words in large letters", "key facts and contact"])],
  prac=[("sort", "Is it a feature of a notice or of a poster?", [("n", "Notice"), ("p", "Poster")], [("Date, time and place", "n"), ("A catchy slogan", "p"), ("Writer's name and date", "n"), ("A large picture", "p"), ("Contact person", "n"), ("Few words in large letters", "p")]),
        ("act", "Make a notice and poster", "Write a notice and design a poster for a school trip to a tourist site.", ["Write the notice.", "Add all the details.", "Design the poster.", "Add a slogan."])],
  rev=("ul", "How do we write notices and posters?", ["<b>Notice</b>: heading, event, date, time, place, contact, writer.", "<b>Poster</b>: bold heading, picture, <b>slogan</b>, few words.", "Be short, clear and neat."], True),
  ex=("Give two things to include in a notice. (2 marks)", "The date and the place."),
  quiz=[("m", "A slogan is:", "a short catchy phrase", ["a long story", "a map", "a table"]), ("m", "A notice includes:", "date, time and place", ["only a picture", "nothing", "a song"]), ("t", "A poster uses few words.", True)]),
]
GAME = [("A place people visit for pleasure", "tourist attraction"), ("A sentence that asks a question", "interrogative"), ("A short catchy phrase", "slogan"), ("A written announcement", "notice")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
