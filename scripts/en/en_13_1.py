"""English Grade 9: Theme 13 Sea Travel"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "13-1", "Sea Travel"
KIQ = ["How can we listen to a speech critically?", "How does visualising help us to read?", "What is the role of different sentence types?", "How does humour work in a play?", "How do idioms make writing creative?"]
OUT = [("a", "Listen to speeches and identify the issue and the speaker's attitude"), ("b", "Visualise the setting, characters and events while reading"), ("c", "Identify and use different types of sentences"), ("d", "Recognise humour and style in a play"), ("e", "Use idioms creatively in writing")]
GLOSS = [("Voyage", "A long journey by sea."), ("Speech", "A formal talk given to an audience."), ("Visualise", "To form a picture in your mind."), ("Simple sentence", "A sentence with one subject and one verb idea."), ("Compound sentence", "Two simple sentences joined by and, but or or."),
         ("Complex sentence", "A sentence with a main clause and a subordinate clause."), ("Idiom", "A phrase whose meaning is different from its words, such as break the ice."), ("Humour", "Fun and wit that makes people laugh.")]

T = [
 dict(name="Extensive Listening: Speeches",
  beats=[("A speech is a formal talk to an audience. When you listen to a speech, for example by a captain on a ship, identify the issue being discussed, the speaker's position and the arguments used. Take notes using headings: issue, position, reasons.", "Listening to a speech", ["identify the issue", "the speaker's position", "the arguments and reasons", "take notes in headings"]),
         ("Listen critically. Is the speaker logical? Are the facts accurate? Does the speaker appeal to feelings? Notice tone, repetition and rhetorical questions. Afterwards, summarise the speech and say whether you agree. Search online for recorded speeches and discuss them.", "Listening critically", ["is it logical?", "are the facts accurate?", "tone and repetition", "summarise and give your view"])],
  prac=[("match", "Match the note heading to what you write", [("Issue", "The topic being discussed"), ("Position", "What the speaker believes"), ("Reasons", "Why the speaker thinks so"), ("My view", "Whether I agree and why")]),
        ("act", "Speech notes", "Listen to a recorded speech and take notes.", ["Note the issue.", "Note the arguments.", "Evaluate the speaker.", "Share your view."])],
  rev=("ul", "How can we listen to a speech critically?", ["Identify the <b>issue</b> and the speaker's <b>position</b>.", "Note the <b>arguments</b> and evidence.", "Judge whether it is <b>logical</b> and accurate."], True),
  ex=("What is a speech? (1 mark)", "A formal talk given to an audience."),
  quiz=[("m", "Listening critically means:", "judging what you hear", ["ignoring it", "sleeping", "copying"]), ("m", "A rhetorical question:", "makes the audience think", ["needs a written answer", "is a mistake", "is rude"]), ("t", "We can take notes while listening.", True)]),
 dict(name="Intensive Reading: Visualising",
  beats=[("To visualise is to form pictures in your mind from the words you read. Descriptions of a ship, a storm or a harbour become clear when you see them in your mind. Look for words that appeal to the senses: sight, sound, smell, touch and taste.", "Make pictures", ["form pictures in your mind", "ship, storm, harbour", "sensory words", "sight, sound, smell, touch"]),
         ("After reading, draw or describe what you pictured. Compare with a partner. Use your picture to answer questions about the setting, characters and events. Visualising helps you to understand and remember what you read, especially in stories of sea travel and adventure.", "Using your pictures", ["draw what you pictured", "compare with a partner", "answer questions", "remember what you read"])],
  prac=[("sort", "Which sense does the phrase appeal to?", [("s", "Sight"), ("h", "Hearing"), ("m", "Smell")], [("the white sails against the blue sky", "s"), ("the waves crashing on the hull", "h"), ("the salty smell of the sea", "m"), ("the glittering silver fish", "s")]),
        ("act", "Draw what you read", "Read a description of a harbour and draw it.", ["Read carefully.", "Draw what you picture.", "Label key details.", "Compare drawings."])],
  rev=("ul", "How does visualising help us to read?", ["We form <b>pictures</b> from words.", "It helps us understand the <b>setting</b> and events.", "Look for <b>sensory</b> words."], True),
  ex=("What does visualise mean? (1 mark)", "To form a picture in your mind."),
  quiz=[("m", "Visualising uses:", "mental pictures", ["only numbers", "silence", "sleep"]), ("m", "Sensory words appeal to:", "the senses", ["only the ears", "only the feet", "nothing"]), ("t", "Visualising helps us to remember.", True)]),
 dict(name="Sentences: Types and Roles",
  beats=[("Sentences differ in structure. A simple sentence has one main idea: The ship sailed. A compound sentence joins two simple sentences with and, but or or: The ship sailed, and the passengers cheered. A complex sentence has a main clause and a subordinate clause: When the ship sailed, the passengers cheered.", "By structure", ["simple: one idea", "compound: and, but, or", "complex: main + subordinate", "when the ship sailed..."]),
         ("Sentences also differ in purpose. A statement tells; a question asks; a command orders; an exclamation shows strong feeling. Example: The sea is calm. Is the sea calm? Watch the sea. How calm the sea is! Writers mix types for variety.", "By purpose", ["statement: tells", "question: asks", "command: orders", "exclamation: strong feeling"])],
  prac=[("sort", "Simple, compound or complex?", [("s", "Simple"), ("c", "Compound"), ("x", "Complex")], [("The ship sailed.", "s"), ("The ship sailed, and we waved.", "c"), ("When the ship sailed, we waved.", "x"), ("The sea is calm.", "s"), ("The sky was dark, but we sailed.", "c"), ("Because it rained, we stayed in.", "x")]),
        ("match", "Match the sentence type", [("The sea is calm.", "Statement"), ("Is the sea calm?", "Question"), ("Watch the sea.", "Command"), ("How calm the sea is!", "Exclamation")])],
  rev=("tb", "What is the role of different sentence types?", ["Type", "Example"], [["Simple", "The ship sailed."], ["Compound", "The ship sailed, and we waved."], ["Complex", "When the ship sailed, we waved."]], True),
  ex=("Give a compound sentence. (2 marks)", "The ship sailed, and we waved."),
  quiz=[("m", "A compound sentence joins sentences with:", "and, but, or", ["when", "because", "although"]), ("m", "A question ends with:", "a question mark", ["a full stop", "a comma", "nothing"]), ("t", "A complex sentence has a subordinate clause.", True)]),
 dict(name="Play: Style and Humour",
  beats=[("Humour makes an audience laugh. Playwrights create humour through funny dialogue, puns, exaggeration, mistaken identity, irony and silly actions. Humour can entertain, but it can also criticise: laughter can show up the foolish behaviour of characters.", "How humour works", ["funny dialogue and puns", "exaggeration", "mistaken identity", "irony and silly actions"]),
         ("Look at excerpts of a play, listen to or watch a monologue and a comic scene. Notice the style: how long are the speeches, are the characters formal or casual, is language simple? Say what is funny and why. Perform a short comic scene with suitable voice, timing and gestures.", "Reading for humour"	, ["monologue and comic scene", "length of speeches", "what is funny and why", "perform with timing"])],
  prac=[("match", "Match the technique to its meaning", [("Pun", "A play on words"), ("Exaggeration", "Making something bigger than it is"), ("Irony", "Saying the opposite of what is meant"), ("Mistaken identity", "Confusing one person for another")]),
        ("act", "Comic scene", "Perform a short comic scene.", ["Choose a funny situation.", "Use dialogue and gestures.", "Practise timing.", "Perform for the class."])],
  rev=("ul", "How does humour work in a play?", ["Through <b>puns</b>, exaggeration, irony and silly actions.", "It <b>entertains</b> and can criticise.", "<b>Timing</b> and gestures matter."], True),
  ex=("Name two humour techniques. (2 marks)", "Puns and exaggeration."),
  quiz=[("m", "A pun is a:", "play on words", ["long speech", "stage", "title"]), ("m", "Humour makes an audience:", "laugh", ["cry", "sleep", "leave"]), ("t", "Timing is important in comedy.", True)]),
 dict(name="Creative Writing: Idioms",
  beats=[("An idiom is a phrase whose meaning is different from the meanings of its separate words. It makes writing lively and creative. Examples: break the ice (start a friendly talk), in the same boat (in the same situation), rock the boat (cause trouble), all at sea (confused).", "Idioms"	, ["break the ice", "in the same boat", "rock the boat", "all at sea"]),
         ("Idioms must not be read literally. Search print or digital sources for idioms about the sea and travel, explain what each means and use it in a sentence or short story: At first everyone felt all at sea, but the captain broke the ice. Do not overuse idioms; one or two per paragraph are enough.", "Using idioms", ["do not read literally", "explain the meaning", "use in a sentence or story", "one or two per paragraph"])],
  prac=[("match", "Match the idiom to its meaning", [("Break the ice", "Start a friendly conversation"), ("In the same boat", "In the same situation"), ("Rock the boat", "Cause trouble"), ("All at sea", "Confused")]),
        ("act", "Write with idioms", "Write a short story using three idioms.", ["Choose three idioms.", "Plan a story.", "Use the idioms correctly.", "Read it aloud."])],
  rev=("tb", "How do idioms make writing creative?", ["Idiom", "Meaning"], [["break the ice", "start a friendly conversation"], ["in the same boat", "in the same situation"], ["rock the boat", "cause trouble"], ["all at sea", "confused"]], True),
  ex=("What does all at sea mean? (1 mark)", "Confused."),
  quiz=[("m", "Break the ice means:", "start a friendly talk", ["melt snow", "break glass", "swim"]), ("m", "An idiom's meaning is:", "different from its words", ["the same as its words", "unknown", "a number"]), ("t", "We should not read idioms literally.", True)]),
]
GAME = [("A long journey by sea", "voyage"), ("To form a picture in your mind", "visualise"), ("Phrase whose meaning differs from its words", "idiom"), ("Fun that makes people laugh", "humour")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
