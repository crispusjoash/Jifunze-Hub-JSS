"""English Grade 7: Theme 2 Science and Health Education"""
from _h import *

ID, TITLE = "2-1", "Science and Health Education"
KIQ = ["What makes a good storyteller?", "How are poems different from other literary forms?", "How can you use nouns correctly?", "Why should we read a class reader?", "Why is it important to punctuate sentences?"]
OUT = [("a", "Use oral narrative techniques when performing a story"), ("b", "Recite simple poems and tell them apart from other genres"), ("c", "Identify and use count, non-count, singular and plural nouns"), ("d", "Describe the setting and characters in a class reader"), ("e", "Use the full stop, question mark and exclamation mark")]
GLOSS = [("Oral narrative", "A story told aloud rather than written."), ("Poem", "A piece of writing arranged in lines, often with rhythm."), ("Count noun", "A noun you can count, such as bottle."), ("Non-count noun", "A noun you cannot count one by one, such as water."), ("Setting", "The time and place of a story."), ("Punctuation", "Marks that show how a text is read and understood.")]

T = [
 tp("Oral Presentations: Oral Narratives",
    ("A good storyteller uses special techniques. Change your voice to show different characters, speak loudly or softly as the story needs, and pause before exciting moments. Use gestures and facial expressions, and keep eye contact with your audience.", "Storytelling techniques", "vary your voice|pause for effect|use gestures|keep eye contact"),
    ("Many stories begin with an opening formula such as Once upon a time, and end with a closing formula. Add songs, repetition and questions to the audience. Watch a performance, then give kind feedback on what was done well. Try a story on health, such as why we wash our hands.", "Performing and feedback", "start and end with formulas|add songs and repetition|ask the audience questions|give kind feedback"),
    ("Technique", [("Pausing", "Builds suspense"), ("Gestures", "Show actions with the body"), ("Eye contact", "Keeps the audience involved"), ("Changing voice", "Shows different characters")]),
    ("Story time", "Perform a short health story.", "Choose a story.|Plan your voice and gestures.|Perform for the class.|Give and take feedback."),
    ("What makes a good storyteller?", "Use <b>voice</b> and gestures.|Pause and keep <b>eye contact</b>.|Use opening and <b>closing</b> formulas."),
    ("Name one technique used in oral storytelling. (1 mark)", "Pausing before an exciting part."),
    (("A storyteller keeps the audience involved by using:", "eye contact", "silence only|a whisper always|a closed book"), ("A pause in a story can create:", "suspense", "noise|waste|hunger"), ("Gestures can help tell a story.", True))),
 tp("Intensive Reading: Simple Poems",
    ("A poem is arranged in lines and often groups of lines called stanzas. Poems use rhythm, rhyme and sound to create feeling. Stories, plays and poems are different genres. Listen to a poem, then say what it is about and how it makes you feel.", "What is a poem?", "lines and stanzas|rhythm and rhyme|different from stories and plays|express feelings"),
    ("Recite poems for enjoyment, either alone or in a group. Look at the title, read aloud with expression and clear voice, and pick out words that rhyme. Poems on health, for example about HIV and AIDS awareness or healthy eating, can also teach us.", "Reciting poems", "read with expression|find rhyming words|recite in a group|learn from the message"),
    ("Term", [("Stanza", "A group of lines in a poem"), ("Rhyme", "Words ending in the same sound"), ("Poem", "Writing arranged in lines"), ("Recite", "Say a poem aloud, often from memory")]),
    ("Poem hunt", "Find a short poem about health.", "Read the poem.|Pick out rhyming words.|Say what it is about.|Recite it."),
    ("How are poems different from other literary forms?", "Poems use <b>lines</b> and stanzas.|They use <b>rhythm</b> and rhyme.|Recite with <b>expression</b>."),
    ("What is a stanza? (1 mark)", "A group of lines in a poem."),
    (("Words that end in the same sound:", "rhyme", "plot|setting|stage"), ("A group of lines in a poem:", "stanza", "chapter|act|page"), ("A poem can teach about health.", True))),
 tp("Word Classes: Nouns",
    ("Count nouns can be counted: one book, two books. Non-count nouns cannot be counted individually and have no plural, such as water, rice, advice and information. Use much and a little with non-count nouns, and many and a few with count nouns.", "Count and non-count nouns", "count: book, bottle|non-count: water, rice|much with non-count|many with count"),
    ("A singular noun names one, a plural noun names more than one. Most plurals add s (nurse, nurses); nouns ending in s, x, ch or sh add es (box, boxes); some change (child, children; tooth, teeth). Science words like thermometer and germs work the same way.", "Singular and plural", "add s: nurse, nurses|add es: box, boxes|irregular: child, children|use the right verb"),
    ("Singular", [("child", "children"), ("tooth", "teeth"), ("box", "boxes"), ("nurse", "nurses")]),
    ("Sort the nouns", "Sort nouns on a wall chart.", "List ten nouns.|Mark count or non-count.|Write plurals of count nouns.|Use three in sentences."),
    ("How can you use nouns correctly?", "Count nouns have <b>plurals</b>.|Non-count nouns cannot be <b>counted</b>.|Use <b>much</b> or many correctly."),
    ("Give the plural of tooth. (1 mark)", "Teeth."),
    (("Which is a non-count noun?", "water", "bottle|nurse|book"), ("The plural of box is:", "boxes", "boxs|boxen|box"), ("Rice is a non-count noun.", True))),
 tp("Intensive Reading: Class Reader",
    ("Before reading a class reader, preview it. Look at the cover, the title, the author's name and the blurb. Ask what the book may be about. As you read, note the setting, which is the time and place of the story, and the characters in it.", "Previewing a book", "look at the cover and title|read the blurb|predict what happens|note the author"),
    ("Describe the setting in your own words, such as a village hospital in the present day. Keep a reading journal, and share a summary with your group. Reading books helps us learn new words and facts for life.", "Setting and journal", "time and place|describe in your words|keep a journal|share a summary"),
    ("Part of a book", [("Blurb", "Short summary on the back"), ("Setting", "Time and place"), ("Author", "The writer"), ("Title", "The name of the book")]),
    ("Preview it", "Preview your class reader.", "Read the cover.|Read the blurb.|Predict the story.|Record the setting."),
    ("Why should we read a class reader?", "<b>Preview</b> before reading.|Note the <b>setting</b> and characters.|Reading builds <b>knowledge</b> and vocabulary."),
    ("What is the setting of a story? (1 mark)", "The time and place where it happens."),
    (("The blurb of a book is:", "a short summary", "the author's age|the price|a picture only"), ("The writer of a book is the:", "author", "reader|buyer|printer"), ("The setting includes time and place.", True))),
 tp("Mechanics of Writing: Punctuation Marks",
    ("A full stop ends a statement: Wash your hands. A question mark ends a question: Have you washed your hands? An exclamation mark ends a strong feeling or command: Wash your hands now! Every sentence starts with a capital letter.", "End marks", "full stop for statements|question mark for questions|exclamation mark for strong feelings|start with a capital letter"),
    ("Read a short text without punctuation and see how hard it is. Then add the correct marks. Use exclamation marks sparingly, since too many reduce their effect. Write a few sentences on a health issue and punctuate them correctly.", "Using punctuation", "add the right end mark|check capital letters|avoid too many exclamations|read aloud to test"),
    ("Sentence", [("Eat healthy food", "Full stop"), ("Where is the clinic", "Question mark"), ("Help me", "Exclamation mark"), ("A capital letter", "Begins every sentence")]),
    ("Punctuate it", "Punctuate a short passage.", "Read the passage.|Add end marks.|Add capital letters.|Read it aloud."),
    ("Why is it important to punctuate sentences?", "Marks show <b>meaning</b>.|Full stop, question mark, <b>exclamation</b> mark.|Begin with a <b>capital</b> letter."),
    ("Which mark ends a question? (1 mark)", "A question mark."),
    (("Which mark follows a question?", "?", ".|!|,"), ("A command with strong feeling ends with:", "!", ".|?|,"), ("A statement ends with a full stop.", True))),
]
GAME = [("A story told aloud", "oral narrative"), ("A group of lines in a poem", "stanza"), ("A noun you can count", "count noun"), ("Time and place of a story", "setting")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
