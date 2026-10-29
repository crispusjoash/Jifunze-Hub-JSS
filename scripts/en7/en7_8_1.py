"""English Grade 7: Theme 8 Travel"""
from _h import *

ID, TITLE = "8-1", "Travel"
KIQ = ["Why do we listen to explanations?", "How can you read a text to understand it better?", "Why are prepositions important in sentences?", "How can poems be enjoyed and understood?", "Why is it important to assess your own writing?"]
OUT = [("a", "Listen to and retell explanatory narratives"), ("b", "Read a text intensively to find meaning and respond to questions"), ("c", "Identify and use simple prepositions of place, time and direction"), ("d", "Identify the subject matter and ideas in a poem"), ("e", "Assess your own composition")]
GLOSS = [("Travel", "Going from one place to another."), ("Explanatory narrative", "A story that explains why or how something came to be."), ("Preposition", "A word that shows how a noun relates to another word, such as in or on."), ("Subject matter", "What a poem is about."), ("Self-assessment", "Checking and judging your own work."), ("Itinerary", "A plan of a journey.")]

T = [
 tp("Listening Comprehension: Explanatory Narratives",
    ("An explanatory narrative is a story that explains why something is as it is, for example why the zebra has stripes or how a river began. Listen to such a story and find the question it answers. Notice the characters and the events in order.", "What is an explanatory narrative?", "explains why or how|answers a question|has characters and events|told orally"),
    ("To retell the story, state the problem, tell the main events in order and say how it ended. Use time words like first, then and finally. Add what you learned. Travel stories often explain why a road or a journey began.", "Retelling the story", "state the problem|events in order|use time words|add the lesson"),
    ("Part", [("Problem", "What the story explains"), ("Events", "What happened, in order"), ("Ending", "How it was solved"), ("Lesson", "What we learn")]),
    ("Retell it", "Listen to and retell an explanatory story.", "Listen carefully.|Note the question answered.|List the events.|Retell to a partner."),
    ("Why do we listen to explanations?", "They explain <b>why</b> or how.|Follow the <b>events</b> in order.|Retell with time <b>words</b>."),
    ("What does an explanatory narrative do? (1 mark)", "Explains why or how something came to be."),
    (("An explanatory narrative answers:", "why or how", "who is taller|what is the price|where is the map"), ("A good retelling keeps events:", "in order", "random|hidden|reversed"), ("Time words show sequence.", True))),
 tp("Intensive Reading: Understanding a Text",
    ("To understand a text, preview it first: read the title and look at any pictures. Predict what it is about, read it carefully, and then ask yourself questions. Texts about travel may describe places, routes, transport and safety on a journey.", "Reading carefully", "preview the title and pictures|predict the content|read carefully|ask questions"),
    ("Underline key facts, find the meaning of difficult words from context and answer questions in full. Literal questions have answers directly in the text; inferential questions need you to think. Summarise the text in your own words.", "Responding to questions", "underline key facts|use context for words|literal and inferential questions|summarise"),
    ("Question type", [("Literal", "Answer is stated in the text"), ("Inferential", "You work it out from clues"), ("Summary", "Main points in your words"), ("Context clue", "Hint to word meaning")]),
    ("Question the text", "Read a passage about a journey.", "Preview it.|Read and underline.|Answer three questions.|Write a summary."),
    ("How can you read a text to understand it better?", "<b>Preview</b> and predict.|Answer <b>literal</b> and inferential questions.|Write a <b>summary</b>."),
    ("What is an inferential question? (1 mark)", "A question whose answer you work out from clues."),
    (("A literal answer is:", "stated in the text", "never in the text|a guess|a picture"), ("Before reading you should:", "preview the text", "close the book|tear it|ignore it"), ("A summary uses your own words.", True))),
 tp("Simple Prepositions",
    ("A preposition shows how a noun or pronoun is related to another word. Prepositions of place show where: in, on, under, near, between, behind. Example: The bus stopped near the station. The bag is on the seat.", "Place prepositions", "in, on, under|near, between, behind|show position|come before nouns"),
    ("Prepositions of time show when: at six o'clock, on Monday, in June, during the trip, after lunch. Prepositions of direction show movement: to, from, into, across, along, towards. Example: We travelled from Nairobi to Mombasa along the highway.", "Time and direction", "at, on, in for time|during, after, before|to, from, into, across|along, towards"),
    ("Preposition", [("on Monday", "Time"), ("under the seat", "Place"), ("to Mombasa", "Direction"), ("in June", "Month")]),
    ("Preposition map", "Describe a route using prepositions.", "Draw a simple map.|Write directions.|Underline prepositions.|Swap and follow."),
    ("Why are prepositions important in sentences?", "They show <b>place</b>, time and direction.|They link <b>words</b>.|Use <b>at, on, in</b> correctly."),
    ("Give one preposition of place. (1 mark)", "Under."),
    (("Which is a preposition of direction?", "across", "yellow|quickly|happy"), ("We say, I will arrive ___ Monday:", "on", "at|in|by the"), ("Prepositions come before nouns.", True))),
 tp("Intensive Reading: Poetry",
    ("The subject matter of a poem is what it is about. Read the poem several times and think about the title. Poems may be about travel: a journey by train, a long walk or a bus ride. Decide what the poem is mainly about.", "Subject matter", "what the poem is about|read several times|use the title|decide the topic"),
    ("Look for ideas in the poem: what the poet feels, what pictures they use and what message they give. Study words that show feeling and note rhyme and rhythm. Read aloud with expression and say how the poem makes you feel.", "Ideas and feelings", "poet's feelings|pictures in words|message|read aloud with expression"),
    ("Term", [("Subject matter", "What the poem is about"), ("Message", "What the poet wants to say"), ("Rhythm", "Beat pattern"), ("Feeling", "Emotion in the poem")]),
    ("Poem study", "Study a poem about a journey.", "Read the poem twice.|State the subject.|Pick out two images.|Say how it makes you feel."),
    ("How can poems be enjoyed and understood?", "Read aloud <b>several times</b>.|Find the <b>subject</b> matter.|Notice <b>feelings</b> and message."),
    ("What is the subject matter of a poem? (1 mark)", "What it is about."),
    (("The poet's message is what the poet wants to:", "say", "buy|erase|hide"), ("We study a poem by:", "reading it several times", "skipping it|tearing it|ignoring the title"), ("A poem can be about travel.", True))),
 tp("Composition Writing: Self-Assessment",
    ("After writing, assess your own work. Use a checklist: Did I plan? Is there an introduction, body and conclusion? Are my paragraphs clear? Did I use correct spelling, grammar and punctuation? Is my handwriting neat? Write a short composition about a memorable journey.", "Checking your composition", "use a checklist|introduction, body, conclusion|spelling and grammar|neat handwriting"),
    ("Mark what is good and what needs to improve, then correct your errors. Ask a peer or teacher for comments. Self-assessment helps you set a goal for your next piece, such as using more varied words.", "Improving your work", "mark strengths and weaknesses|correct errors|ask for comments|set a goal"),
    ("Item", [("Introduction", "Opens the composition"), ("Conclusion", "Ends the composition"), ("Checklist", "List used to check work"), ("Goal", "What to improve next time")]),
    ("Check your work", "Assess a composition using a checklist.", "Write a short composition.|Use the checklist.|Correct errors.|Set one goal."),
    ("Why is it important to assess your own writing?", "Use a <b>checklist</b>.|Find and <b>correct</b> errors.|Set a <b>goal</b> to improve."),
    ("Name one thing to check in a composition. (1 mark)", "Spelling."),
    (("A checklist is used to:", "check your work", "hide errors|stop writing|erase pages"), ("A composition has an introduction, a body and a:", "conclusion", "price|margin|bell"), ("Self-assessment helps us improve.", True))),
]
GAME = [("Going from one place to another", "travel"), ("A word showing place, time or direction", "preposition"), ("A plan of a journey", "itinerary"), ("What a poem is about", "subject matter")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
