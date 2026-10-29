"""English Grade 7: Theme 15 Tourist Attraction Sites: Kenya"""
from _h import *

ID, TITLE = "15-1", "Tourist Attraction Sites: Kenya"
KIQ = ["How can you give an oral report on events?", "How can you read fluently?", "When do we use affirmative and negative sentences?", "How can you find the ideas in a poem?", "What message should a notice or poster carry?"]
OUT = [("a", "Give an oral report on events within the classroom"), ("b", "Apply strategies for reading fluently"), ("c", "Tell affirmative and negative sentences apart and construct them"), ("d", "Identify the subject matter and ideas in a poem"), ("e", "Design notices and posters")]
GLOSS = [("Tourist attraction", "A place that visitors travel to see, such as a park or a beach."), ("Oral report", "A spoken account of what happened or what was found."), ("Fluency", "Reading smoothly, accurately and with expression."), ("Affirmative", "A sentence that states that something is true."), ("Negative", "A sentence that says something is not so."), ("Notice", "A short written announcement.")]

T = [
 tp("Oral Report: Events within the Classroom",
    ("An oral report is a spoken account of an event. It has an introduction that states what happened, where and when, a body that gives details in order, and a conclusion. For example, report on a class trip to a tourist site such as Fort Jesus or Hell's Gate.", "Organising the report", "introduction: what, where, when|body: details in order|conclusion|use notes"),
    ("Answer who, what, where, when, why and how. Use time words, speak clearly and look at the audience. Add one or two interesting facts, but stay with the event. After speaking, answer questions. Give each other kind feedback.", "Delivering the report", "who, what, where, when|time words|clear voice|take questions"),
    ("Part", [("Introduction", "States the event"), ("Body", "Details in order"), ("Conclusion", "Sums up"), ("Feedback", "Comments on the report")]),
    ("Give a report", "Report on a class event.", "Plan on a card.|Report in order.|Answer questions.|Give feedback."),
    ("How can you give an oral report on events?", "Use an <b>introduction</b>, body and conclusion.|Answer who, what, where, <b>when</b>.|Speak <b>clearly</b>."),
    ("Name one thing an introduction states. (1 mark)", "What happened."),
    (("A report body gives:", "details in order", "only the title|only the end|nothing"), ("The question words include:", "who and where", "only yes|only no|none"), ("We should speak clearly.", True))),
 tp("Reading Fluency",
    ("Fluent readers read smoothly, accurately and with expression. Strategies include previewing and predicting, skimming and scanning, and ignoring unknown words at first and returning to them after reading. Practise with a text about a tourist site.", "Fluency strategies", "preview and predict|skim and scan|do not stop for every word|return to hard words"),
    ("Read in chunks of words, not word by word. Follow punctuation, using a slight pause for commas and a longer one for full stops. Reread the text several times and time yourself. Ask a partner to listen and tell you how to improve.", "Practising", "read in phrases|follow punctuation|reread|get feedback"),
    ("Strategy", [("Preview", "Look at title and pictures"), ("Chunking", "Reading in phrases"), ("Rereading", "Reading again to improve"), ("Timing", "Checking your speed")]),
    ("Read smoothly", "Practise reading a short text fluently.", "Preview it.|Read in phrases.|Read it again.|Ask for feedback."),
    ("How can you read fluently?", "<b>Preview</b> and predict.|Read in <b>phrases</b>.|<b>Reread</b> and time yourself."),
    ("What is chunking? (1 mark)", "Reading in groups of words."),
    (("A fluent reader reads:", "smoothly and accurately", "very slowly|word by word|silently only"), ("A comma needs a:", "slight pause", "shout|long song|jump"), ("Rereading improves fluency.", True))),
 tp("Affirmative and Negative Sentences",
    ("An affirmative sentence states that something is true: Tourists visit Maasai Mara. A negative sentence says that something is not true, using not, no, never, nobody or nothing: Tourists do not visit during closure. Compare the two forms.", "Two kinds of sentences", "affirmative: it is so|negative: it is not so|use not, no, never|compare the forms"),
    ("To make a negative, add do not, does not or did not before the base verb: She does not like crowds. Use is not, are not, was not, were not with be: The beach is not crowded. Short forms are don't, doesn't, isn't, aren't. Role-play a dialogue between a guide and a tourist using both kinds.", "Making negatives", "do not, does not, did not|is not, are not|short forms like don't|use in dialogue"),
    ("Affirmative", [("She likes the beach.", "She does not like the beach."), ("It is open.", "It is not open."), ("They visited.", "They did not visit."), ("We can go.", "We cannot go.")]),
    ("Make negatives", "Change affirmative sentences to negatives.", "Write five affirmative sentences.|Make them negative.|Check the verbs.|Read aloud."),
    ("When do we use affirmative and negative sentences?", "Affirmative says it is <b>true</b>.|Negative uses <b>not</b>.|Use <b>do not</b> before base verbs."),
    ("Make negative: It is open. (1 mark)", "It is not open."),
    (("The negative of She likes tea is:", "She does not like tea.", "She not likes tea.|She no like tea.|She does not likes tea."), ("A negative word is:", "never", "always|often|soon"), ("Doesn't is short for does not.", True))),
 tp("Poetry: Subject Matter and Ideas",
    ("The subject matter of a poem is what it is about. Look at the title and read the poem aloud more than once. A poem about a tourist site may describe the scenery and the feelings of the visitor. Identify the subject matter in a sentence.", "Subject matter", "what the poem is about|read the title|read aloud|say it in a sentence"),
    ("To find ideas, study the title, who is speaking in the poem, the events, and the choice of words. Notice feelings, images and messages, such as the need to protect natural beauty. Recite the poem with expression and say what it makes you think.", "Finding ideas", "study the title|who speaks|events and words|message"),
    ("Term", [("Subject matter", "What the poem is about"), ("Persona", "The speaker in the poem"), ("Image", "Words that make a picture"), ("Message", "Idea the poet wants to share")]),
    ("Poem study", "Study a poem about nature or places.", "Read the poem.|State the subject.|Pick out an image.|Write the message."),
    ("How can you find the ideas in a poem?", "Read the <b>title</b> and read aloud.|Find the <b>subject matter</b>.|Spot the <b>message</b>."),
    ("Who is the persona in a poem? (1 mark)", "The speaker."),
    (("The subject matter is:", "what the poem is about", "the poet's age|the number of pages|the price"), ("The speaker in a poem is called the:", "persona", "plot|index|chapter"), ("A poem can carry a message.", True))),
 tp("Functional Writing: Notices and Posters",
    ("A notice is a short written announcement. It has a heading, the name of the organisation, a clear message, the date, time and place, and the name and position of the person who issues it. Use short sentences and put the most important facts first.", "Writing a notice", "heading|what, when, where|issuer's name and position|short sentences"),
    ("A poster is a large, attractive display that advertises or informs. Use a bold slogan, short text, eye-catching pictures, colour and large letters so it can be read from far away. Design a poster to attract visitors to a tourist site or to promote care for it. Display it for your class.", "Designing a poster", "bold slogan|short text|pictures and colour|large letters"),
    ("Item", [("Notice", "Short written announcement"), ("Poster", "Large attractive display"), ("Slogan", "Short catchy phrase"), ("Heading", "Tells what the notice is about")]),
    ("Design a poster", "Design a poster for a tourist site.", "Write a slogan.|Add a picture.|Add key details.|Display it."),
    ("What message should a notice or poster carry?", "A clear <b>heading</b> and message.|Include date, time, <b>place</b>.|A poster has a <b>slogan</b> and pictures."),
    ("What is a slogan? (1 mark)", "A short catchy phrase."),
    (("A notice should include:", "date, time and place", "only a picture|a long story|a poem"), ("A poster is meant to be:", "eye-catching", "hidden|very small|silent"), ("Notices are short.", True))),
]
GAME = [("A place visitors travel to see", "tourist attraction"), ("A spoken account of an event", "oral report"), ("A sentence that says something is not so", "negative"), ("A short written announcement", "notice")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
