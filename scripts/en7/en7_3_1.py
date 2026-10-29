"""English Grade 7: Theme 3 Hygiene"""
from _h import *

ID, TITLE = "3-1", "Hygiene"
KIQ = ["How can you identify the main idea when listening?", "How do you find information and meaning in a text?", "Why is it important to use verbs in the right tense?", "Why do people write and read poems?", "Why do we write narrative paragraphs?"]
OUT = [("a", "Identify the main idea and specific details when listening"), ("b", "Read to find information and work out meaning"), ("c", "Identify and use regular and irregular verbs in the simple present and past tense"), ("d", "Identify the theme, rhyme and imagery in a poem"), ("e", "Write a narrative paragraph")]
GLOSS = [("Hygiene", "Habits that keep you and your surroundings clean and healthy."), ("Main idea", "The most important point of a text or talk."), ("Tense", "The form of a verb that shows when something happens."), ("Regular verb", "A verb whose past tense ends in ed."), ("Irregular verb", "A verb whose past tense changes in another way."), ("Narrative", "A text that tells a story or an account of events.")]

T = [
 tp("Listening for the Main Idea",
    ("The main idea is the most important point in a talk. Listen to a recording on hygiene, such as washing hands, and decide what it is mostly about. Speakers often signal it with phrases like this talk is about, I will talk about or the main point is.", "Finding the main idea", "listen to the whole talk|ask what it is mostly about|notice signal phrases|state it in one sentence"),
    ("Listen again for specific details such as who, what, when and how. Take notes by writing key words, not full sentences. After listening, compare your notes with a partner. Good listening helps you learn and follow instructions.", "Specific details", "listen for who, what, when|write key words|compare notes|follow instructions"),
    ("Signal phrase", [("This talk is about ...", "Shows the main idea"), ("First, then, finally", "Shows order"), ("For example", "Introduces a detail"), ("In conclusion", "Introduces the ending")]),
    ("Listen and note", "Listen to a short talk on hygiene.", "Listen once for the main idea.|Listen again for details.|Write key words.|Share with a partner."),
    ("How can you identify the main idea when listening?", "Ask what the talk is <b>mostly</b> about.|Notice <b>signal</b> phrases.|Write <b>key words</b> as notes."),
    ("What is the main idea of a talk? (1 mark)", "The most important point it makes."),
    (("A signal phrase for the main idea is:", "this talk is about", "I lost my pen|good night|one two three"), ("When taking notes you should write:", "key words", "everything|nothing|only names"), ("Listening carefully helps us learn.", True))),
 tp("Reading: Information and Meaning",
    ("To find information in a text, first read the title and any headings, then skim to get the general idea and scan for the facts you need, such as dates, names and numbers. Texts about hygiene often include steps, tables or labels.", "Finding information", "read the headings|skim for the general idea|scan for facts|use labels and tables"),
    ("When you meet a new word, look at the words around it for clues. Use a dictionary to check. Pictures and labels also give meaning. Summarise what you read in a few sentences in your own words.", "Working out meaning", "use context clues|check the dictionary|use pictures|summarise in your words"),
    ("Skill", [("Skimming", "Read quickly for the general idea"), ("Scanning", "Look for a specific fact"), ("Context clues", "Hints from nearby words"), ("Summary", "Short account in your words")]),
    ("Fact finder", "Find facts in a text on handwashing.", "Skim the text.|Scan for steps.|List the steps.|Check unknown words."),
    ("How do you find information and meaning in a text?", "<b>Skim</b> then <b>scan</b>.|Use <b>context</b> clues and a dictionary.|<b>Summarise</b> in your own words."),
    ("What is scanning? (1 mark)", "Looking through a text for a specific fact."),
    (("Reading to find a specific fact is:", "scanning", "singing|shouting|guessing"), ("Nearby words that help with meaning are:", "context clues", "rhymes|blanks|margins"), ("A summary should be in your own words.", True))),
 tp("Verbs and Tense",
    ("A verb names an action or state. The simple present tense tells of habits and facts: I wash my hands every day. The simple past tense tells of finished actions: I washed my hands yesterday. Regular verbs add ed to make the past tense (wash, washed).", "Present and past", "present: habits and facts|past: finished actions|regular verbs add ed|use time words"),
    ("Irregular verbs change in other ways: go, went; eat, ate; see, saw; drink, drank. Learn them by practice. Match the tense to the time word, such as yesterday or every day. Write sentences about hygiene, such as We boiled the water before drinking.", "Irregular verbs", "go, went|eat, ate|drink, drank|match tense to time word"),
    ("Present", [("wash", "washed"), ("go", "went"), ("eat", "ate"), ("see", "saw")]),
    ("Past tense story", "Write sentences about what you did yesterday.", "List five actions.|Change them to past tense.|Write sentences.|Check the verbs."),
    ("Why is it important to use verbs in the right tense?", "Tense shows <b>when</b> something happens.|Regular verbs add <b>ed</b>.|Irregular verbs <b>change</b> form."),
    ("Give the past tense of go. (1 mark)", "Went."),
    (("The past tense of eat is:", "ate", "eated|eats|eating"), ("A regular verb adds:", "ed", "ing|s|er"), ("Yesterday goes with the past tense.", True))),
 tp("Intensive Reading: Poetry",
    ("A poem has a theme, which is its main message. The theme of a poem about hygiene may be that cleanliness protects health. Read the poem aloud, look at its title and say what it is about. Note the feelings it creates.", "Theme", "main message|read aloud|look at the title|note the feelings"),
    ("Poets use rhyme, the repetition of end sounds, and imagery, which means words that create pictures in the mind. Pick out rhyming words and describe the picture you see. Recite your favourite stanza and tell why you like it.", "Rhyme and imagery", "rhyme: end sounds|imagery: word pictures|pick out examples|recite a stanza"),
    ("Term", [("Theme", "Main message of the poem"), ("Rhyme", "Same ending sound"), ("Imagery", "Words that create pictures"), ("Stanza", "Group of lines")]),
    ("Poem study", "Study a poem on cleanliness.", "Read it aloud.|State the theme.|Pick out rhymes.|Describe one image."),
    ("Why do people write and read poems?", "To share <b>feelings</b> and messages.|A poem has a <b>theme</b>.|It uses <b>rhyme</b> and imagery."),
    ("What is imagery? (1 mark)", "Words that create pictures in the mind."),
    (("The main message of a poem is its:", "theme", "cover|price|author"), ("Words ending in the same sound:", "rhyme", "clause|noun|verb"), ("A poem can have a message about health.", True))),
 tp("Writing Narrative Paragraphs",
    ("A narrative paragraph tells what happened in order. It has a topic sentence, which gives the main idea, supporting sentences that tell events in order, and a closing sentence. Use time words such as first, then, after that and finally.", "Parts of a narrative paragraph", "topic sentence|events in order|time words|closing sentence"),
    ("Plan by listing events in order. Write in the past tense and keep to one idea. Example topic sentence: Last week our class cleaned the school compound. Check punctuation, spelling and tense, then share your paragraph with a partner.", "Writing and checking", "list events in order|use past tense|keep to one idea|check and share"),
    ("Part", [("Topic sentence", "States the main idea"), ("Supporting sentences", "Tell the events"), ("Time words", "Show order"), ("Closing sentence", "Ends the paragraph")]),
    ("Write a paragraph", "Write about a school clean-up day.", "Write a topic sentence.|List events in order.|Add time words.|End with a closing sentence."),
    ("Why do we write narrative paragraphs?", "To tell <b>events</b> in order.|Start with a <b>topic</b> sentence.|Use <b>time</b> words and past tense."),
    ("Name one time word. (1 mark)", "First."),
    (("A topic sentence gives the:", "main idea", "last word|title only|author"), ("A time word is:", "finally", "table|green|quickly"), ("A narrative tells events in order.", True))),
]
GAME = [("Habits that keep you clean and healthy", "hygiene"), ("The most important point of a talk", "main idea"), ("A verb form that shows time", "tense"), ("A text that tells a story", "narrative")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
