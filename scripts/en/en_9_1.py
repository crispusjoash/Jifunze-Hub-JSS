"""English Grade 9: Theme 9 Heroes and Heroines: World"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "9-1", "Heroes and Heroines: World"
KIQ = ["How do diphthongs differ from single vowels?", "Why do we read extensively?", "How do correlative conjunctions work?", "How does the style of a play reveal heroes?", "How do we write a narrative composition?"]
OUT = [("a", "Identify and pronounce diphthongs correctly"), ("b", "Read extensively and report on a text"), ("c", "Use correlative conjunctions correctly"), ("d", "Describe the style of a play"), ("e", "Write a narrative composition with all its elements")]
GLOSS = [("Hero", "A person admired for courage or good deeds."), ("Diphthong", "A vowel sound that glides from one sound to another, such as /aɪ/ in time."), ("Extensive reading", "Reading many texts for enjoyment and general understanding."), ("Correlative conjunctions", "Pairs of words that join equal parts, such as either...or and neither...nor."), ("Narrative", "A story told in order."),
         ("Plot", "The sequence of events."), ("Climax", "The most exciting part of a story."), ("Biography", "The story of a person's life written by someone else.")]

T = [
 dict(name="Diphthongs",
  beats=[("A diphthong is a vowel sound made of two sounds that glide together. There are eight in English: /eɪ/ as in day; /aɪ/ as in time; /ɔɪ/ as in boy; /aʊ/ as in house; /əʊ/ as in go; /ɪə/ as in ear; /eə/ as in air; /ʊə/ as in tour.", "The diphthongs", ["/eɪ/ day, name", "/aɪ/ time, my", "/ɔɪ/ boy, coin", "/aʊ/ house; /əʊ/ go"]),
         ("Say each diphthong slowly and notice the tongue glide from the first sound to the second. Practise word groups: day, say, play; time, light, fly; boy, toy; house, cow. Read sentences about heroes: The brave boy saved the day. Record yourself and compare.", "Practice", ["glide from one sound to another", "day, say, play", "time, light, fly", "record and compare"])],
  prac=[("sort", "Which diphthong does the word have?", [("a", "/aɪ/"), ("e", "/eɪ/"), ("o", "/ɔɪ/")], [("time", "a"), ("day", "e"), ("boy", "o"), ("light", "a"), ("play", "e"), ("coin", "o")]),
        ("act", "Say it right", "Practise reading words with diphthongs.", ["Say each word slowly.", "Notice the glide.", "Read the sentence about a hero.", "Record and compare."])],
  rev=("tb", "How do diphthongs differ from single vowels?", ["Diphthong", "Example"], [["/eɪ/", "day, name"], ["/aɪ/", "time, my"], ["/ɔɪ/", "boy, coin"], ["/aʊ/", "house, cow"]], True),
  ex=("Write a word with the diphthong /ɔɪ/. (1 mark)", "Boy."),
  quiz=[("m", "The word with /aɪ/ is:", "time", ["cat", "pen", "sun"]), ("m", "A diphthong has:", "two glided vowel sounds", ["one sound", "no sound", "three consonants"]), ("t", "English has eight diphthongs.", True)]),
 dict(name="Extensive Reading",
  beats=[("Extensive reading means reading many texts, such as biographies, novels and stories of heroes, for enjoyment and general understanding. You do not need to understand every word. Choose texts you like, read for the main story and read regularly.", "Reading widely", ["many texts for enjoyment", "biographies and novels", "main story, not every word", "read regularly"]),
         ("Report on what you read: the title and author, the main character, the setting, the plot and what makes the person a hero. Give your opinion and recommend it. How does the hero show courage, kindness or sacrifice? Reading about heroes inspires us to be our best.", "Reporting", ["title and author", "hero, setting, plot", "what makes a hero", "your opinion"])],
  prac=[("order", "Put the steps of a book report in order", ["Choose and read the text", "Note the main character", "Summarise the plot", "Say what makes a hero", "Give your opinion"]),
        ("act", "Book report", "Report on a story about a hero.", ["Name the book and author.", "Describe the hero.", "Summarise the plot.", "Recommend it to a friend."])],
  rev=("ul", "Why do we read extensively?", ["For <b>enjoyment</b> and general understanding.", "To build <b>vocabulary</b> and knowledge.", "Reading about heroes <b>inspires</b> us."], True),
  ex=("What is a biography? (1 mark)", "The story of a person's life written by someone else."),
  quiz=[("m", "Extensive reading is reading:", "many texts for enjoyment", ["one line", "only numbers", "never"]), ("m", "A biography tells about:", "a person's life", ["a recipe", "a machine", "a map"]), ("t", "We can recommend books to friends.", True)]),
 dict(name="Correlative Conjunctions",
  beats=[("Correlative conjunctions are pairs of words that work together to join equal parts of a sentence: either...or, neither...nor, both...and, not only...but also, whether...or. Examples: Either the hero or the villain wins. Neither fear nor pain stopped her.", "The pairs", ["either...or", "neither...nor", "both...and", "not only...but also"]),
         ("The parts joined should be equal in form. Say Both brave and kind, not Both brave and kindness. After neither use nor, not or. With not only...but also, the second part adds more. Example: He was not only brave but also generous.", "Rules", ["parts must match in form", "neither...nor, not or", "not only...but also adds more", "both...and joins two"])],
  prac=[("match", "Complete with the missing word", [("Either the hero ___ the villain", "or"), ("Neither fear ___ pain stopped her", "nor"), ("Both brave ___ kind", "and"), ("Not only brave but ___ generous", "also")]),
        ("sort", "Is the pair correct?", [("y", "Correct"), ("n", "Wrong")], [("either...or", "y"), ("neither...or", "n"), ("both...and", "y"), ("both...nor", "n")])],
  rev=("tb", "How do correlative conjunctions work?", ["Pair", "Example"], [["either...or", "Either he or she wins"], ["neither...nor", "Neither fear nor pain"], ["both...and", "Both brave and kind"], ["not only...but also", "Not only brave but also kind"]], True),
  ex=("Complete: Neither the hero ___ the guard knew. (1 mark)", "Nor."),
  quiz=[("m", "The partner of neither is:", "nor", ["or", "and", "but"]), ("m", "The partner of both is:", "and", ["nor", "or", "if"]), ("t", "Correlative conjunctions come in pairs.", True)]),
 dict(name="Play: Style",
  beats=[("The style of a play is how the playwright uses language and structure. Look at the dialogue (is it formal or simple?), the use of humour, imagery, symbolism, songs and the stage directions. Style helps to show a hero's character: brave, wise or humble.", "Elements of style", ["dialogue: formal or simple", "humour and imagery", "symbolism and songs", "stage directions"]),
         ("Read excerpts aloud and answer questions on style. Notice what the hero says and does, how others speak about them, and what the playwright wants us to feel. Say why the style suits the theme of heroism. Perform a short excerpt using suitable voice and gestures.", "Reading for style", ["what the hero says and does", "how others speak of them", "why the style suits the theme", "perform with voice and gestures"])],
  prac=[("match", "Match the term to its meaning", [("Dialogue", "Words spoken by characters"), ("Symbolism", "Using objects to stand for ideas"), ("Imagery", "Pictures made with words"), ("Humour", "Funny parts that entertain")]),
        ("act", "Style study", "Study the style of an excerpt of a play.", ["Read it aloud.", "List three features of style.", "Say how they show the hero.", "Perform it."])],
  rev=("ul", "How does the style of a play reveal heroes?", ["<b>Dialogue</b> shows how characters speak.", "<b>Imagery</b> and <b>symbolism</b> add meaning.", "Style helps show the hero's <b>character</b>."], True),
  ex=("What is dialogue? (1 mark)", "Words spoken by characters."),
  quiz=[("m", "Style is how the writer uses:", "language", ["paper", "ink", "pages"]), ("m", "Symbolism uses:", "objects for ideas", ["only numbers", "silence", "maps"]), ("t", "Stage directions are part of a play's style.", True)]),
 dict(name="Narrative Compositions",
  beats=[("A narrative composition tells a story. It has an introduction (characters, setting), a series of events (plot) leading to a climax, and a conclusion. Elements to include: characters, setting, plot, conflict, climax and resolution. Read samples about heroes and identify these elements.", "Elements", ["characters and setting", "plot and conflict", "climax", "resolution"]),
         ("Plan with a story map, then write in the past tense. Use dialogue, vivid description and time words. Begin with a hook, build tension to the climax and end with a lesson. A story such as The Day I Became a Hero would show courage under pressure.", "Writing it", ["plan with a story map", "past tense and dialogue", "hook, build tension, climax", "end with a lesson"])],
  prac=[("order", "Put the narrative in order", ["Introduction of characters and setting", "A problem begins", "Events build up", "Climax", "Resolution and lesson"]),
        ("act", "Write a story", "Write a narrative composition about a hero.", ["Plan with a story map.", "Write the introduction and events.", "Include a climax.", "End with a lesson."])],
  rev=("ul", "How do we write a narrative composition?", ["Include <b>characters</b>, <b>setting</b>, <b>plot</b> and <b>conflict</b>.", "Build to a <b>climax</b> and end with a <b>resolution</b>.", "Use past tense, dialogue and vivid description."], True),
  ex=("Name two elements of a narrative. (2 marks)", "Characters and setting."),
  quiz=[("m", "The most exciting part is the:", "climax", ["title", "setting", "stanza"]), ("m", "A narrative is written mainly in:", "the past tense", ["the future tense", "no tense", "capitals"]), ("t", "A narrative should have a conclusion.", True)]),
]
GAME = [("A person admired for courage", "hero"), ("A vowel sound made of two sounds", "diphthong"), ("A pair like either...or", "correlative conjunction"), ("The most exciting part of a story", "climax")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
