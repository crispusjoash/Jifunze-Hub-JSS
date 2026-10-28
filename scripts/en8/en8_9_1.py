"""English Grade 8: Theme 9 Heroes and Heroines: Africa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "9-1", "Heroes and Heroines: Africa"
KIQ = ["How do sounds and stress affect speech?", "Why do we read fiction extensively?", "How do conjunctions join ideas?", "How do similes and metaphors make writing vivid?", "How do we write a narrative composition?"]
OUT = [("a", "Pronounce sounds and use word stress correctly"), ("b", "Read fiction extensively and describe characters"), ("c", "Use conjunctions to join words and sentences"), ("d", "Identify similes and metaphors"), ("e", "Write a narrative composition about a hero")]
GLOSS = [("Hero", "A person admired for courage or good deeds."), ("Stress", "The extra force given to a syllable in a word."), ("Syllable", "A unit of sound in a word, such as ba in banana."), ("Conjunction", "A word that joins words, phrases or sentences."), ("Fiction", "Imaginative writing such as novels and short stories."),
         ("Simile", "A comparison using like or as."), ("Metaphor", "A comparison saying one thing is another."), ("Biography", "The story of a person's life written by another person.")]

T = [
 dict(name="Pronunciation: Sounds and Stress",
  beats=[("Every English word of more than one syllable has a stressed syllable, said with more force. Stress changes the sound and sometimes the meaning. Examples: PREsent (a gift) and preSENT (to give); HEro; ADvice; reMEMber. Listen to where the voice is strongest.", "Word stress", ["stressed syllable: more force", "PREsent (noun) / preSENT (verb)", "HEro, ADvice, reMEMber", "listen for the strongest syllable"]),
         ("Sounds also matter: /ʃ/ in ship and /tʃ/ in chip; /b/ and /v/ in berry and very. Practise words about heroes: courage, brave, victory, freedom. Say them with the right stress and sounds, then use them in sentences. Mark the stress in a dictionary, where the stressed syllable is shown.", "Sounds and practice", ["ship and chip", "berry and very", "courage, brave, victory, freedom", "check stress in a dictionary"])],
  prac=[("sort", "Where is the stress?", [("f", "First syllable"), ("s", "Second syllable")], [("HEro", "f"), ("reMEMber", "s"), ("ADvice", "f"), ("deCIDE", "s"), ("COUrage", "f"), ("beGIN", "s")]),
        ("act", "Say it right", "Practise stress on ten words about heroes.", ["Say each word slowly.", "Mark the stress.", "Check in a dictionary.", "Use each in a sentence."])],
  rev=("ul", "How do sounds and stress affect speech?", ["Each word has a <b>stressed syllable</b>.", "Stress can change <b>meaning</b>: PREsent and preSENT.", "Practise <b>sounds</b> such as ship and chip."], True),
  ex=("What is word stress? (1 mark)", "Extra force on one syllable of a word."),
  quiz=[("m", "A syllable is:", "a unit of sound", ["a letter", "a sentence", "a page"]), ("m", "In reMEMber the stress is on:", "the second syllable", ["the first syllable", "the last letter", "no syllable"]), ("t", "Stress can change meaning.", True)]),
 dict(name="Extensive Reading: Fiction and Characters",
  beats=[("Extensive reading means reading many texts for enjoyment and general understanding. Fiction is imaginative writing such as novels and short stories. Choose stories about African heroes and heroines, read them regularly and keep a reading log of titles, authors and your thoughts.", "Reading fiction", ["many texts for enjoyment", "novels and short stories", "African heroes and heroines", "keep a reading log"]),
         ("Study the characters. A hero shows courage, honesty or sacrifice for others. Describe each main character: who they are, what they do, their traits and how they change. Give evidence from the story. Think of heroes such as Wangari Maathai, who planted trees and fought for the environment.", "Studying heroes", ["who they are and what they do", "traits: courage, honesty, sacrifice", "how they change", "evidence from the story"])],
  prac=[("match", "Match the term to its meaning", [("Fiction", "Imaginative writing"), ("Hero", "Admired for courage"), ("Trait", "A quality of a character"), ("Reading log", "A record of what you read")]),
        ("act", "Hero profile", "Make a profile of a hero from a story you read.", ["Name the hero and the story.", "List three traits.", "Give evidence for each.", "Say what you learn."])],
  rev=("ul", "Why do we read fiction extensively?", ["For <b>enjoyment</b> and to build vocabulary.", "To study <b>characters</b>, traits and heroes.", "Keep a <b>reading log</b>."], True),
  ex=("Give two traits of a hero. (2 marks)", "Courage and honesty."),
  quiz=[("m", "Fiction is:", "imaginative writing", ["a list of facts", "a map", "a price list"]), ("m", "A hero shows:", "courage", ["cowardice", "greed", "laziness"]), ("t", "A reading log records what you read.", True)]),
 dict(name="Conjunctions",
  beats=[("A conjunction joins words, phrases or sentences. Coordinating conjunctions join equal parts: and (addition), but (contrast), or (choice), so (result), yet, nor, for. Example: She was brave, but she was afraid. We can walk or ride.", "Coordinating conjunctions", ["and: addition", "but, yet: contrast", "or: choice", "so: result"]),
         ("Subordinating conjunctions join a main clause to a less important clause: because (reason), although (contrast), when, while, if (condition), since, until, after, before. Example: Because she was brave, she saved the village. A comma follows the clause when it comes first.", "Subordinating conjunctions", ["because: reason", "although: contrast", "when, while, until, after", "if: condition; comma after first clause"])],
  prac=[("match", "Choose the conjunction", [("She was tired ___ she kept running.", "but"), ("Stay inside ___ it rains.", "if"), ("He won ___ he trained hard.", "because"), ("Take tea ___ coffee.", "or")]),
        ("sort", "Is the conjunction coordinating or subordinating?", [("c", "Coordinating"), ("s", "Subordinating")], [("and", "c"), ("because", "s"), ("but", "c"), ("although", "s"), ("so", "c"), ("while", "s")])],
  rev=("tb", "How do conjunctions join ideas?", ["Kind", "Examples"], [["Coordinating", "and, but, or, so, yet"], ["Subordinating", "because, although, when, if, until"]], True),
  ex=("Join with a conjunction: She was afraid. She went on. (1 mark)", "She was afraid, but she went on."),
  quiz=[("m", "A conjunction of contrast is:", "but", ["and", "or", "so"]), ("m", "Because gives a:", "reason", ["contrast", "choice", "time"]), ("t", "Conjunctions join sentences.", True)]),
 dict(name="Intensive Reading: Similes and Metaphors",
  beats=[("A simile compares two different things using like or as. Example: The hero was as brave as a lion. A metaphor says one thing is another without like or as. Example: The hero was a lion in battle. Both make writing vivid by creating a picture.", "Similes and metaphors", ["simile: like or as", "as brave as a lion", "metaphor: is another thing", "make writing vivid"]),
         ("To find them, look for comparisons between unlike things. Then name the device, quote it and explain what it shows, for example that the hero is courageous. Avoid clichés such as as busy as a bee, and invent fresh comparisons of your own about a hero.", "Using them", ["find the comparison", "name the device and quote it", "explain what it shows", "invent fresh comparisons"])],
  prac=[("sort", "Is it a simile or a metaphor?", [("s", "Simile"), ("m", "Metaphor")], [("as strong as an elephant", "s"), ("She is a shining star.", "m"), ("He ran like the wind.", "s"), ("Courage is a flame.", "m"), ("Her voice was like honey.", "s"), ("The leader was a rock.", "m")]),
        ("act", "Write comparisons", "Write a simile and a metaphor about a hero.", ["Choose a hero.", "Write a simile.", "Write a metaphor.", "Explain what each shows."])],
  rev=("tb", "How do similes and metaphors make writing vivid?", ["Device", "Example"], [["Simile", "as brave as a lion"], ["Metaphor", "the hero was a lion"]], True),
  ex=("Give a simile. (1 mark)", "As brave as a lion."),
  quiz=[("m", "A metaphor:", "says one thing is another", ["uses like", "uses as", "is a rhyme"]), ("m", "Which is a simile?", "as quick as lightning", ["a river of tears", "she is a star", "time is a thief"]), ("t", "Similes and metaphors create pictures.", True)]),
 dict(name="Narrative Composition",
  beats=[("A narrative composition tells a story. Plan with a story map: characters, setting, the problem, the main events, the climax and the ending. A story about an African hero might show a young person who stands up for justice, with the problem growing to a brave act.", "Planning", ["characters and setting", "the problem", "events and climax", "the ending"]),
         ("Write in the past tense with a strong beginning that grabs attention, events in order with time words, dialogue and describing words, similes and metaphors, and an ending with a lesson. Revise, edit and give a title. Aim for clear paragraphs and correct punctuation.", "Writing", ["strong beginning", "events in order; time words", "dialogue, similes, metaphors", "ending with a lesson"])],
  prac=[("order", "Put the narrative in order", ["Introduce the hero and setting", "A problem begins", "The hero acts bravely", "The climax", "The ending and the lesson"]),
        ("act", "Write a story", "Write a narrative about a hero.", ["Plan with a story map.", "Write the story.", "Add dialogue and a simile.", "Edit and give a title."])],
  rev=("ul", "How do we write a narrative composition?", ["Plan <b>characters</b>, setting, problem, climax and ending.", "Write in the <b>past tense</b> with time words and dialogue.", "End with a <b>lesson</b>; revise and edit."], True),
  ex=("Name two parts of a narrative. (2 marks)", "The problem and the ending."),
  quiz=[("m", "A narrative is written mainly in:", "the past tense", ["the future tense", "capitals", "questions"]), ("m", "A story map shows:", "the plan of the story", ["the price", "the author's age", "the cover"]), ("t", "A narrative should have an ending.", True)]),
]
GAME = [("A person admired for courage", "hero"), ("Extra force on a syllable", "stress"), ("A word that joins sentences", "conjunction"), ("Saying one thing is another", "metaphor")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
