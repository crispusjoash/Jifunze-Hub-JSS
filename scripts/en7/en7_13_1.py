"""English Grade 7: Theme 13 Land Travel"""
from _h import *

ID, TITLE = "13-1", "Land Travel"
KIQ = ["How can we listen to long texts with understanding?", "What is the role of reading strategies?", "What is the role of simple sentences?", "Why do we sing praise songs?", "What makes a story interesting?"]
OUT = [("a", "Listen to extended texts and respond to them"), ("b", "Use comprehension strategies to understand a passage"), ("c", "Identify and construct simple sentences"), ("d", "Describe the purpose and features of praise songs"), ("e", "Write a narrative composition using idioms")]
GLOSS = [("Land travel", "Travelling by road, rail or on foot."), ("Extensive listening", "Listening to a long text to follow the whole story."), ("Visualise", "Form a picture in your mind."), ("Simple sentence", "A sentence with one subject and one verb idea."), ("Praise song", "A song that honours a person or an achievement."), ("Idiom", "A fixed expression with a meaning different from its words, such as a piece of cake.")]

T = [
 tp("Listening Comprehension: Extensive Listening",
    ("Extensive listening means listening to a long text, such as a story, for general understanding and enjoyment. Prepare by thinking of the topic, for example a journey by train from Nairobi to Kisumu. Sit comfortably and focus on the speaker.", "Listening to long texts", "think of the topic|sit comfortably|focus|listen for the overall story"),
    ("While listening, note the order of events, the people and the places. Do not worry about every word. After listening, retell the story in your own words, answer questions and share your thoughts. Listening to stories, radio programmes and audio books helps you improve your language.", "Following the story", "note events in order|do not stress over every word|retell in your words|answer questions"),
    ("Step", [("Before", "Think about the topic"), ("During", "Note events and people"), ("After", "Retell and answer"), ("Sources", "Stories, radio, audio books")]),
    ("Listen and retell", "Listen to a travel story.", "Listen to the whole story.|Note events.|Retell to a partner.|Answer questions."),
    ("How can we listen to long texts with understanding?", "<b>Prepare</b> by thinking of the topic.|Note events in <b>order</b>.|<b>Retell</b> afterwards."),
    ("What do you do after listening to a story? (1 mark)", "Retell it and answer questions."),
    (("Extensive listening is for:", "overall understanding", "memorising every word|sleeping|talking"), ("After listening you can:", "retell the story", "ignore it|tear it|erase it"), ("Radio programmes can help listening.", True))),
 tp("Intensive Reading: Comprehension Strategies",
    ("Strategies help you understand a passage. Preview the title and pictures, predict, and read to find key ideas. Summarise the key ideas in a few words. Create mental images by visualising scenes, such as a bus journey along a busy road.", "Key ideas and images", "preview and predict|find key ideas|summarise|visualise scenes"),
    ("Deduce the meaning of words from context. Answer factual questions, which have answers in the text, and inferential questions, where you must read between the lines. Check your answers with the passage. Ask questions as you read, such as what will happen next.", "Meaning and questions", "deduce from context|factual questions|inferential questions|check answers"),
    ("Strategy", [("Predict", "Guess what comes next"), ("Visualise", "Picture the scene"), ("Summarise", "Give main points"), ("Infer", "Read between the lines")]),
    ("Try the strategies", "Read a passage on land travel.", "Predict from the title.|Visualise a scene.|Summarise in two lines.|Answer two questions."),
    ("What is the role of reading strategies?", "Preview and <b>predict</b>.|<b>Visualise</b> and summarise.|Deduce from <b>context</b>."),
    ("What does it mean to visualise? (1 mark)", "To form a picture in your mind."),
    (("A factual question has an answer:", "in the text", "nowhere|in a song|in the cover price"), ("To summarise is to:", "give main points", "copy everything|add jokes|rewrite the whole text"), ("Predicting is a strategy.", True))),
 tp("Simple Sentences",
    ("A simple sentence has one subject and one verb idea. Example: The matatu left the stage. It expresses a complete thought. A simple sentence can be a statement, a question, a command or an exclamation. It can be short, or it can have extra words.", "What is a simple sentence?", "one subject and verb|complete thought|statement, question, command|short or extended"),
    ("A simple sentence can have more than one subject or verb but still one main idea: The driver and the conductor smiled and waved. Extend sentences with adjectives, adverbs and phrases: The old bus climbed the steep hill slowly. Write simple sentences about road safety.", "Extending simple sentences", "two subjects or verbs allowed|add adjectives|add adverbs|add phrases"),
    ("Sentence", [("The bus stopped.", "Simple sentence"), ("The bus stopped suddenly.", "Extended with an adverb"), ("Is the road clear?", "Question"), ("Stop!", "Command")]),
    ("Build sentences", "Write simple sentences about travel.", "Write five short sentences.|Extend each.|Underline subject and verb.|Read aloud."),
    ("What is the role of simple sentences?", "One <b>subject</b> and verb idea.|They state <b>complete</b> thoughts.|They can be <b>extended</b>."),
    ("Write one simple sentence about a bus. (1 mark)", "The bus stopped at the stage."),
    (("A simple sentence has:", "one main idea", "three clauses|no verb|no subject"), ("Which is a simple sentence?", "The bus left.", "Because the bus left|And then|If the bus"), ("A simple sentence can be extended.", True))),
 tp("Oral Literature: Praise Songs",
    ("A praise song honours a person, a group or an achievement. It is performed on occasions such as a wedding, a victory, a graduation or when an elder is honoured. A praise singer names the person's qualities, deeds and family. Listen to a praise song and identify who is praised.", "Purpose and occasion", "honours a person or deed|performed at ceremonies|names qualities|praise singer"),
    ("Praise songs use repetition, rhythm, exaggeration and descriptive names. The relationship between singer and person praised is respect and admiration. Perform a short praise song for a driver, pilot, runner or traveller who has done well, adding clapping and actions.", "Features and performance", "repetition and rhythm|exaggeration|descriptive names|clapping and actions"),
    ("Term", [("Praise song", "Song that honours someone"), ("Praise singer", "Person who sings the praises"), ("Repetition", "Repeating words"), ("Exaggeration", "Making something seem greater")]),
    ("Compose a praise song", "Compose and perform a praise song.", "Choose a person.|List three qualities.|Compose four lines.|Perform it."),
    ("Why do we sing praise songs?", "To <b>honour</b> people and deeds.|Use repetition and <b>exaggeration</b>.|Shows <b>respect</b>."),
    ("What is a praise song? (1 mark)", "A song that honours a person or achievement."),
    (("A praise song is sung to:", "honour someone", "insult people|sell goods|teach spelling"), ("A feature of praise songs is:", "repetition", "silence|numbers only|maps"), ("Praise songs show respect.", True))),
 tp("Creative Writing: Narrative Composition with Idioms",
    ("An idiom is a fixed expression whose meaning is not the same as the words it contains. Examples: a piece of cake (very easy), break the ice (start a conversation), hit the road (begin a journey), under the weather (slightly ill), spill the beans (reveal a secret).", "Idioms", "fixed expression|not literal|hit the road: begin a journey|break the ice: start talking"),
    ("Use idioms in a narrative to make it lively, but do not overuse them. Example: We hit the road at dawn and soon broke the ice with the other passengers. Plan your story with a beginning, middle and end, use the past tense, then revise and edit. Write about a memorable land journey.", "Writing with idioms", "plan three parts|use idioms sparingly|past tense|revise and edit"),
    ("Idiom", [("a piece of cake", "very easy"), ("hit the road", "begin a journey"), ("under the weather", "slightly ill"), ("spill the beans", "reveal a secret")]),
    ("Write a journey story", "Write a story using three idioms.", "Plan the story.|Write the draft with three idioms.|Check the tense.|Share it."),
    ("What makes a story interesting?", "A clear <b>beginning</b>, middle, end.|<b>Idioms</b> add life.|Revise and <b>edit</b>."),
    ("What does hit the road mean? (1 mark)", "Begin a journey."),
    (("Under the weather means:", "slightly ill", "raining hard|very tall|very rich"), ("An idiom's meaning is:", "not literal", "always literal|a number|a price"), ("Idioms should not be overused.", True))),
]
GAME = [("Travelling by road, rail or on foot", "land travel"), ("A sentence with one main idea", "simple sentence"), ("A song that honours someone", "praise song"), ("A fixed expression with a hidden meaning", "idiom")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
