"""English Grade 7: Theme 9 Heroes and Heroines: Kenya"""
from _h import *

ID, TITLE = "9-1", "Heroes and Heroines: Kenya"
KIQ = ["How do the words you pronounce affect your message?", "Why is it important to read fiction?", "How do conjunctions join ideas?", "How do characters make a story interesting?", "What makes a story enjoyable?"]
OUT = [("a", "Pronounce consonant and vowel sounds clearly"), ("b", "Read grade-appropriate fiction for enjoyment and information"), ("c", "Use conjunctions to join words, phrases and sentences"), ("d", "Describe characters and setting in a class reader"), ("e", "Write a narrative composition")]
GLOSS = [("Hero", "A person admired for courage or good deeds."), ("Vowel", "A speech sound made without blocking the air, such as a, e, i, o, u."), ("Fiction", "Made-up stories."), ("Conjunction", "A word that joins words, phrases or sentences."), ("Plot", "The series of events in a story."), ("Narrative", "A story or account of events.")]

T = [
 tp("Pronunciation: Consonant and Vowel Sounds",
    ("Consonants are sounds that block or narrow the airflow, such as /t/, /s/, /k/ and /m/. Vowels are open sounds. Say the names of Kenyan heroes aloud, such as Wangari Maathai and Dedan Kimathi, and listen to the sounds in them.", "Consonants and vowels", "consonants block the air|vowels are open sounds|say hero names aloud|listen to sounds"),
    ("Long and short vowels change meaning: ship and sheep, full and fool, bit and beat. Practise tongue twisters such as She sells seashells, and record yourself to listen back. Clear pronunciation helps others understand your message.", "Clear pronunciation", "long and short vowels|try tongue twisters|record yourself|speak clearly"),
    ("Pair", [("ship / sheep", "i sound changes to ee"), ("full / fool", "u sound changes to oo"), ("bit / beat", "short i to long ee"), ("pan / pain", "a sound changes to ai")]),
    ("Say it right", "Practise vowel pairs.", "Say the pair slowly.|Listen to the difference.|Use each in a sentence.|Check with a partner."),
    ("How do the words you pronounce affect your message?", "Say <b>consonants</b> and vowels clearly.|Short and long <b>vowels</b> change meaning.|Practise with <b>tongue twisters</b>."),
    ("Name two pairs of words that differ in vowel length. (1 mark)", "Ship and sheep; bit and beat."),
    (("Which pair has a long vowel in the second word?", "ship, sheep", "pat, pat|top, top|cat, cat"), ("Clear pronunciation helps listeners:", "understand", "sleep|run|forget"), ("Vowels are open sounds.", True))),
 tp("Reading Fiction: Grade-appropriate Materials",
    ("Fiction is writing from the imagination, such as short stories, novels and plays. Choose fiction suited to your age and interests. Many stories feature heroes and heroines who show courage, honesty and love for their country.", "What is fiction?", "made-up stories|short stories, novels, plays|suit your age|heroes and heroines"),
    ("Read for enjoyment and information. Ask: Who are the main characters? Where and when does it happen? What is the problem? How is it solved? Keep a reading log and recommend a good book to a friend, explaining why you liked it.", "Reading and responding", "ask who, where, when|find the problem and solution|keep a reading log|recommend a book"),
    ("Term", [("Fiction", "Imagined stories"), ("Novel", "A long made-up story"), ("Hero", "Admired for courage"), ("Recommend", "Suggest to others")]),
    ("Book talk", "Talk about a story you have read.", "Name the book.|Describe the main character.|Say what happens.|Recommend it."),
    ("Why is it important to read fiction?", "It builds <b>imagination</b> and vocabulary.|Choose a book that <b>suits</b> you.|Share what you <b>learn</b>."),
    ("What is fiction? (1 mark)", "Writing from the imagination."),
    (("A long made-up story is a:", "novel", "map|menu|letter"), ("A hero is admired for:", "courage", "cruelty|laziness|noise"), ("Fiction comes from the imagination.", True))),
 tp("Conjunctions",
    ("A conjunction joins words, phrases or clauses. And adds, but shows contrast, or gives a choice, so shows a result and because gives a reason. Example: The hero was brave and kind. She was tired but she kept going.", "Common conjunctions", "and adds|but contrasts|or gives a choice|so shows result, because gives reason"),
    ("Other conjunctions are although, when, while, if and until. Use them to link ideas in longer sentences: Although the road was long, the runner did not stop. Use a comma after a clause beginning with although or if. Write sentences about a Kenyan hero.", "Joining ideas", "although, when, while, if|link two ideas|comma after introductory clause|use them about a hero"),
    ("Conjunction", [("and", "Adds information"), ("but", "Shows contrast"), ("because", "Gives a reason"), ("so", "Shows a result")]),
    ("Join sentences", "Join pairs of short sentences.", "Write six short sentences.|Join pairs using conjunctions.|Underline the conjunctions.|Read aloud."),
    ("How do conjunctions join ideas?", "They join <b>words</b> and sentences.|<b>But</b> contrasts; because gives a reason.|<b>So</b> shows a result."),
    ("Give one conjunction that shows a reason. (1 mark)", "Because."),
    (("Which word shows contrast?", "but", "and|so|or"), ("Fill in: He ran fast ___ he won.", "so", "but|because|or"), ("Conjunctions join ideas.", True))),
 tp("Intensive Reading: Class Reader",
    ("Characters make a story interesting by what they do, say and feel. Heroes and heroines in Kenyan stories may overcome hardship, defend people or work for change. Describe a main character using adjectives and give evidence from the book.", "Characters", "what they do, say, feel|heroes overcome hardship|describe with adjectives|give evidence"),
    ("The plot is the series of events: beginning, problem, climax and ending. The setting is where and when it happens. Retell the plot in order, discuss the setting and say how the character grows or changes by the end. Share what you admire in them.", "Plot and setting", "beginning, problem, climax, ending|setting: time and place|retell in order|how the character changes"),
    ("Term", [("Plot", "Series of events"), ("Climax", "The most exciting part"), ("Setting", "Time and place"), ("Character", "A person in the story")]),
    ("Plot chart", "Make a plot chart of a chapter.", "List events.|Mark the problem and climax.|Describe the setting.|Share with the class."),
    ("How do characters make a story interesting?", "By their <b>actions</b> and words.|The <b>plot</b> has a climax.|The <b>setting</b> gives time and place."),
    ("What is the climax of a story? (1 mark)", "The most exciting part."),
    (("The series of events is the:", "plot", "title|price|margin"), ("Where and when a story happens:", "setting", "climax|moral|index"), ("Characters can change in a story.", True))),
 tp("Creative Writing: Narrative Compositions",
    ("A narrative composition tells a story. It has an interesting opening, events in order, a problem and a solution, and a satisfying ending. Choose a topic such as The day I met a hero. Plan with a story map before writing.", "Parts of a narrative", "interesting opening|events in order|problem and solution|good ending"),
    ("Use the past tense, time words and sensory details that help the reader see and hear what happens. Include dialogue with correct speech marks. Revise your draft with a partner, then edit for spelling and punctuation and make a neat final copy.", "Writing it well", "use past tense|add sensory details|use speech marks|revise and edit"),
    ("Element", [("Opening", "Grabs attention"), ("Problem", "What goes wrong"), ("Dialogue", "Characters' words in speech marks"), ("Ending", "How the story closes")]),
    ("Write a story", "Write a story about a hero.", "Plan with a story map.|Write the draft.|Add dialogue.|Edit and rewrite."),
    ("What makes a story enjoyable?", "A good <b>opening</b> and ending.|Events in <b>order</b> with a problem.|Use <b>dialogue</b> and details."),
    ("Name one part of a narrative. (1 mark)", "The ending."),
    (("A narrative is a:", "story", "list|table|map"), ("Characters' words are put in:", "speech marks", "brackets|capital letters|numbers"), ("A story should have a beginning, middle and end.", True))),
]
GAME = [("A person admired for courage", "hero"), ("A word that joins sentences", "conjunction"), ("The events of a story", "plot"), ("Made-up stories", "fiction")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
