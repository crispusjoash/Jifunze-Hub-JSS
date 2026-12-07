"""English Grade 8: Theme 3 Pollution"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Pollution"
KIQ = ["Why is it important to listen for the main idea?", "How do we read a text intensively?", "How do primary auxiliary verbs work?", "How do poets use words to share ideas?", "How is a narrative paragraph written?"]
OUT = [("a", "Identify the main idea and details in a listening text"), ("b", "Read a given text intensively and answer questions"), ("c", "Use primary auxiliary verbs correctly"), ("d", "Interpret a poem about the environment"), ("e", "Write a narrative paragraph")]
GLOSS = [("Pollution", "Harmful substances in the air, water or soil."), ("Main idea", "The most important point of a text."), ("Intensive reading", "Reading a short text slowly and carefully to understand it fully."), ("Auxiliary verb", "A helping verb that works with a main verb."), ("Primary auxiliaries", "The verbs be, have and do when used as helping verbs."),
         ("Narrative", "A text that tells a story."), ("Topic sentence", "The sentence that states the main idea of a paragraph."), ("Tone", "The attitude of a writer or speaker.")]

T = [
 dict(name="Listening Comprehension",
  beats=[("When you listen to a talk or a news item on pollution, listen for the main idea, the central point, and for details such as causes, effects, places, numbers and names. Take brief notes, using key words, and listen for signal words like because, so and for example.", "Listening for meaning", ["main idea: the central point", "details: causes, effects, places", "brief notes with key words", "signal words"]),
         ("After listening, answer questions using what you heard, retell the main points in order and say what the speaker wants you to do. Pollution talks often end with a call to action, such as: Do not litter. Checking your notes helps you to answer correctly.", "After listening", ["answer from your notes", "retell the main points", "find the speaker's message", "call to action"])],
  prac=[("sort", "Is it the main idea or a detail?", [("m", "Main idea"), ("d", "Detail")], [("Pollution harms our health", "m"), ("The river is 20 km long", "d"), ("We must keep our environment clean", "m"), ("The factory opened in 1998", "d")]),
        ("act", "Listen and note", "Listen to a short talk on pollution and note the main idea.", ["Listen carefully.", "Note three details.", "Write the main idea.", "Compare with a partner."])],
  rev=("ul", "Why is it important to listen for the main idea?", ["It tells us the <b>central point</b> of a talk.", "<b>Details</b> support the main idea.", "<b>Notes</b> help us to answer questions."], True),
  ex=("What is a main idea? (1 mark)", "The most important point of a text."),
  quiz=[("m", "A signal word for a reason is:", "because", ["blue", "table", "run"]), ("m", "We take notes using:", "key words", ["whole pages", "pictures only", "nothing"]), ("t", "Details support the main idea.", True)]),
 dict(name="Intensive Reading: Given Texts",
  beats=[("Intensive reading means reading a short text slowly and carefully to understand it fully. Read the title first, then the text twice. On the second reading, underline key words and note new words. Use the context to work out what they mean.", "Reading carefully", ["read the title first", "read twice", "underline key words", "use context for new words"]),
         ("Then read the questions and find the answers in the text. Answer in complete sentences, using your own words, and check each answer against the text. A text on pollution may ask about causes, effects and solutions, so look for those parts.", "Answering questions", ["read the questions", "find answers in the text", "complete sentences, own words", "causes, effects, solutions"])],
  prac=[("order", "Put the steps of intensive reading in order", ["Read the title", "Read the text twice", "Underline key words", "Read the questions", "Answer and check against the text"]),
        ("act", "Read and answer", "Read a text on pollution and answer three questions.", ["Read twice.", "Underline key words.", "Answer in full sentences.", "Check your answers."])],
  rev=("ol", "How do we read a text intensively?", ["Read the <b>title</b>.", "Read the text <b>twice</b>.", "Underline <b>key words</b>.", "Answer the questions in <b>complete sentences</b>."], True),
  ex=("Give two steps of intensive reading. (2 marks)", "Reading twice and underlining key words."),
  quiz=[("m", "Intensive reading is reading:", "slowly and carefully", ["very fast", "only the title", "without thinking"]), ("m", "We answer questions in:", "complete sentences", ["one word", "pictures", "symbols"]), ("t", "We can use context to understand new words.", True)]),
 dict(name="Primary Auxiliaries",
  beats=[("Auxiliary verbs are helping verbs. The primary auxiliaries are be (am, is, are, was, were, been, being), have (have, has, had) and do (do, does, did). They help the main verb to show tense, form questions and make negatives.", "The primary auxiliaries", ["be: am, is, are, was, were", "have: have, has, had", "do: do, does, did", "help the main verb"]),
         ("Be makes continuous tenses: The factory is polluting the river. Have makes perfect tenses: They have cleaned the beach. Do makes questions and negatives: Do you recycle? We do not litter. They can also be main verbs: She has a bottle.", "Using them", ["be: is polluting", "have: have cleaned", "do: Do you recycle? We do not litter", "they can also be main verbs"])],
  prac=[("sort", "Which auxiliary is it?", [("b", "be"), ("h", "have"), ("d", "do")], [("is", "b"), ("has", "h"), ("does", "d"), ("were", "b"), ("had", "h"), ("did", "d")]),
        ("match", "Complete with the right auxiliary", [("They ___ cleaning the river.", "are"), ("She ___ finished her work.", "has"), ("___ you recycle plastic?", "Do"), ("Yesterday, we ___ not waste water.", "did")])],
  rev=("tb", "How do primary auxiliary verbs work?", ["Auxiliary", "Use"], [["be", "Continuous tenses: is polluting"], ["have", "Perfect tenses: have cleaned"], ["do", "Questions and negatives: Do you recycle?"]], True),
  ex=("Name the three primary auxiliaries. (3 marks)", "Be, have and do."),
  quiz=[("m", "Which is an auxiliary?", "has", ["river", "clean", "quickly"]), ("m", "Do you recycle? uses the auxiliary:", "do", ["be", "have", "can"]), ("t", "Auxiliaries help the main verb.", True)]),
 dict(name="Intensive Reading: Poetry",
  beats=[("Poems about pollution use words to make us feel concerned. The poet may use imagery (pictures in words), repetition, rhyme and comparisons. Read the poem aloud, find the topic, identify the speaker and notice the tone, such as sad, angry or hopeful.", "Reading a poem", ["topic and speaker", "tone: sad, angry, hopeful", "imagery and repetition", "rhyme and comparisons"]),
         ("Pick out words that create pictures, such as choking smoke or dying river, and say what they make you think. Explain the message, for example that we must protect nature, and say how the poet's words make you feel. Write your own short poem on a type of pollution.", "Understanding the message", ["pick out picture words", "what they make you think", "explain the message", "write your own poem"])],
  prac=[("sort", "Is the phrase imagery or plain fact?", [("i", "Imagery"), ("f", "Plain fact")], [("choking smoke", "i"), ("The factory opened in May", "f"), ("dying river", "i"), ("There are ten bins", "f"), ("a blanket of smog", "i")]),
        ("act", "Write a poem", "Write a four-line poem about a type of pollution.", ["Choose the pollution.", "Use two picture words.", "Rhyme two lines.", "Read it aloud."])],
  rev=("ul", "How do poets use words to share ideas about pollution?", ["<b>Imagery</b> creates pictures.", "<b>Tone</b> shows the poet's feelings.", "The poem gives a <b>message</b> about protecting nature."], True),
  ex=("What is imagery? (1 mark)", "Words that create pictures in the mind."),
  quiz=[("m", "The tone of a poem is its:", "attitude or feeling", ["length", "title", "page"]), ("m", "Choking smoke is an example of:", "imagery", ["a fact", "a date", "a name"]), ("t", "A poem can carry a message.", True)]),
 dict(name="Narrative Paragraphs",
  beats=[("A narrative paragraph tells what happened, in order. It has a topic sentence stating the main event, supporting sentences with details in the order they happened, and a closing sentence. Use the past tense and time words such as first, then, after that and finally.", "Parts of a narrative paragraph", ["topic sentence", "details in order", "closing sentence", "past tense and time words"]),
         ("Example: Last Saturday our class cleaned the river bank. First we collected the plastic bags. Then we sorted them for recycling. After that we planted trees. Finally we felt proud of our work. Write a narrative paragraph about an event on pollution, using time words.", "An example", ["Last Saturday our class cleaned the river bank", "first, then, after that, finally", "past tense throughout", "write your own"])],
  prac=[("order", "Put the narrative paragraph in order", ["Last Saturday we cleaned the river bank.", "First we collected the plastic bags.", "Then we sorted them for recycling.", "Finally we felt proud of our work."]),
        ("act", "Write a paragraph", "Write a narrative paragraph about cleaning up your school.", ["Write a topic sentence.", "Give four events in order.", "Use time words.", "Write a closing sentence."])],
  rev=("ul", "How is a narrative paragraph written?", ["Start with a <b>topic sentence</b>.", "Tell events in <b>order</b>, in the past tense.", "Use <b>time words</b> and end with a closing sentence."], True),
  ex=("Give two time words used in narrative writing. (2 marks)", "First and finally."),
  quiz=[("m", "A narrative tells:", "what happened in order", ["only colours", "only numbers", "only rules"]), ("m", "A narrative is written mainly in:", "the past tense", ["the future tense", "capitals", "questions"]), ("t", "A topic sentence states the main idea.", True)]),
]
GAME = [("Harmful substances in air, water or soil", "pollution"), ("The central point of a text", "main idea"), ("A helping verb", "auxiliary"), ("A text that tells a story", "narrative")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
