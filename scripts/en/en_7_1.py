"""English Grade 9: Theme 7 Natural Resources: Marine Life"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "7-1", "Natural Resources: Marine Life"
KIQ = ["Why should we listen for details?", "How do we interpret a text?", "How do relative and interrogative pronouns work?", "How can reading a play help us protect marine life?", "What are the stages of the writing process?"]
OUT = [("a", "Pick out details from a listening text on marine life"), ("b", "Interpret a text by distinguishing fact from opinion and drawing conclusions"), ("c", "Use relative and interrogative pronouns correctly"), ("d", "Read a play and relate it to protecting resources"), ("e", "Follow the stages of the writing process")]
GLOSS = [("Marine life", "Animals and plants that live in the sea."), ("Fact", "A statement that can be proved true."), ("Opinion", "A personal belief that cannot be proved."), ("Relative pronoun", "A pronoun such as who, whom, whose, which and that that joins a clause to a noun."), ("Interrogative pronoun", "A pronoun used to ask a question, such as who, what and which."),
         ("Drafting", "Writing the first version of a text."), ("Editing", "Correcting mistakes in spelling, grammar and punctuation."), ("Publishing", "Sharing the final copy of your writing.")]

T = [
 dict(name="Listening Comprehension: Listening for Details",
  beats=[("Listen to a talk on marine life, such as coral reefs and fishing. Pick out details: names of animals, places, numbers, reasons and examples. Note them using key words, not full sentences, then use them to answer questions.", "Listening for details", ["names, places, numbers", "reasons and examples", "note key words", "answer from your notes"]),
         ("Also listen for the speaker's purpose and attitude. Is the speaker informing, persuading or warning? Tone of voice and word choice show feelings. Compare your notes with a partner and fill in any gaps. Marine life needs protecting, so listen for what the speaker asks us to do.", "Purpose and attitude", ["informing, persuading, warning?", "tone of voice", "compare notes", "what are we asked to do?"])],
  prac=[("sort", "Is it a detail you would note?", [("y", "Note it"), ("n", "Not needed")], [("Coral reefs cover 1 percent of the sea floor", "y"), ("The speaker coughed", "n"), ("Overfishing reduces fish numbers", "y"), ("The room was cold", "n")]),
        ("act", "Listen and note", "Listen to a talk on marine life and note details.", ["Listen for names and numbers.", "Note reasons.", "Write the speaker's purpose.", "Compare with a partner."])],
  rev=("ul", "Why should we listen for details?", ["Details give <b>evidence</b> for the main idea.", "Note <b>key words</b>: names, places, numbers, reasons.", "Listen for the speaker's <b>purpose</b>."], True),
  ex=("Give two kinds of details to note when listening. (2 marks)", "Names and numbers."),
  quiz=[("m", "Marine life lives in:", "the sea", ["the desert", "the sky", "caves only"]), ("m", "When taking notes we use:", "key words", ["full essays", "pictures only", "nothing"]), ("t", "Tone of voice shows the speaker's feelings.", True)]),
 dict(name="Intensive Reading: Interpretation",
  beats=[("A fact can be proved: The Indian Ocean borders Kenya. An opinion is a belief that cannot be proved: Fish is the best food. Distinguish between them by asking Can this be checked? Words such as best, worst and should often signal opinions.", "Fact and opinion", ["fact: can be proved", "opinion: a belief", "ask: can it be checked?", "best, worst, should = opinion"]),
         ("To interpret a text, also draw conclusions from the evidence, work out the writer's attitude and understand figurative language. After watching a video clip on marine life, discuss what is fact, what is opinion and what the writer wants us to think.", "Interpreting", ["draw conclusions", "writer's attitude", "figurative language", "discuss after a clip"])],
  prac=[("sort", "Is it a fact or an opinion?", [("f", "Fact"), ("o", "Opinion")], [("The sea covers most of the earth", "f"), ("Whales are the most beautiful animals", "o"), ("Coral is a living animal", "f"), ("Fishing is the best job", "o")]),
        ("act", "Fact or opinion", "Find three facts and three opinions in a passage on the sea.", ["Read the passage.", "List facts.", "List opinions.", "Explain how you decided."])],
  rev=("tb", "How do we interpret a text?", ["Type", "Meaning"], [["Fact", "Can be proved"], ["Opinion", "A belief; cannot be proved"], ["Conclusion", "An idea drawn from evidence"]], True),
  ex=("Define opinion. (1 mark)", "A belief that cannot be proved."),
  quiz=[("m", "A fact can be:", "proved", ["wished", "sung", "forgotten"]), ("m", "Best is a word that often shows:", "opinion", ["fact", "number", "place"]), ("t", "A conclusion is drawn from evidence.", True)]),
 dict(name="Relative and Interrogative Pronouns",
  beats=[("Relative pronouns join a clause to a noun: who (for people), whom, whose (possession), which (for things) and that (people or things). Examples: The fisherman who caught the fish smiled. The net which was torn was repaired. The girl whose boat sank was rescued.", "Relative pronouns", ["who: people", "which: things", "whose: possession", "that: people or things"]),
         ("Interrogative pronouns ask questions: who, whom, whose, what, which. Examples: Who owns the boat? What do whales eat? Which fish is the biggest? Whose net is this? Use the right pronoun to join ideas or to ask a clear question.", "Interrogative pronouns", ["who owns the boat?", "what do whales eat?", "which fish is biggest?", "whose net is this?"])],
  prac=[("match", "Complete with a relative pronoun", [("The man ___ fishes", "who"), ("The boat ___ is old", "which"), ("The girl ___ net is torn", "whose"), ("The fish ___ we caught", "that")]),
        ("sort", "Is the pronoun relative or interrogative?", [("r", "Relative"), ("i", "Interrogative")], [("Who owns this boat?", "i"), ("The boy who swims is my cousin.", "r"), ("Which fish is biggest?", "i"), ("The net that broke was old.", "r")])],
  rev=("tb", "How do relative and interrogative pronouns work?", ["Type", "Examples"], [["Relative", "who, whom, whose, which, that"], ["Interrogative", "who, whom, whose, what, which"]], True),
  ex=("Complete: The woman ___ sells fish is kind. (1 mark)", "Who."),
  quiz=[("m", "Whose shows:", "possession", ["place", "time", "number"]), ("m", "A relative pronoun for things is:", "which", ["who", "whom", "he"]), ("t", "What do whales eat? uses an interrogative pronoun.", True)]),
 dict(name="Intensive Reading: Play and Marine Resources",
  beats=[("Watch muted clips or read excerpts of a play about marine life, perhaps about a fishing community. Notice how the actors use gestures, expressions and movement to show feelings. Then read the lines and guess what the characters are saying and thinking.", "Reading and watching", ["watch muted clips", "notice gestures and expressions", "read the lines", "guess thoughts and feelings"]),
         ("Discuss the message: how can people protect the sea and its animals? Ideas include not overfishing, not dumping waste, and obeying fishing laws. Role-play a village meeting where fishers, leaders and children share ideas to protect marine resources.", "The message", ["don't overfish", "don't dump waste", "obey fishing laws", "role-play a village meeting"])],
  prac=[("sort", "Does the action protect or harm marine life?", [("p", "Protects"), ("h", "Harms")], [("Using legal fishing nets", "p"), ("Dumping plastic in the sea", "h"), ("Overfishing", "h"), ("Cleaning beaches", "p"), ("Obeying fishing laws", "p")]),
        ("act", "Village meeting", "Role-play a village meeting about protecting the sea.", ["Choose roles: fisher, leader, child.", "Each gives one idea.", "Agree on three actions.", "Report to the class."])],
  rev=("ul", "How can reading a play help us protect marine life?", ["We see the <b>problems</b> acted out.", "We discuss the <b>message</b> and solutions.", "Role-play builds <b>empathy</b> and ideas."], True),
  ex=("Give one way of protecting marine life. (1 mark)", "Avoid dumping waste in the sea."),
  quiz=[("m", "A way of protecting the sea is:", "not dumping waste", ["overfishing", "pollution", "dynamite fishing"]), ("m", "Gestures show:", "feelings", ["prices", "dates", "pages"]), ("t", "Role-play can help us share ideas.", True)]),
 dict(name="The Writing Process",
  beats=[("The writing process has stages. Pre-writing: choose a topic, brainstorm and plan. Drafting: write the first version. Revising: improve ideas, organisation and word choice. Editing: correct spelling, grammar and punctuation. Publishing: share the final copy.", "Stages", ["pre-writing: plan", "drafting", "revising", "editing and publishing"]),
         ("Write a composition on marine life: plan with a mind map, write a draft with an introduction, body and conclusion, ask a partner for feedback, revise, edit and make a neat final copy. Following the stages gives a clear and correct composition.", "Applying the stages", ["plan with a mind map", "draft: intro, body, conclusion", "get feedback and revise", "edit and publish"])],
  prac=[("order", "Put the writing stages in order", ["Pre-writing", "Drafting", "Revising", "Editing", "Publishing"]),
        ("act", "Write a composition", "Write a short composition on protecting marine life using the stages.", ["Plan with a mind map.", "Write a draft.", "Revise with a partner.", "Edit and publish."])],
  rev=("ol", "What are the stages of the writing process?", ["<b>Pre-writing</b>: plan.", "<b>Drafting</b>: write.", "<b>Revising</b>: improve.", "<b>Editing</b>: correct.", "<b>Publishing</b>: share."], True),
  ex=("Name two stages of writing. (2 marks)", "Drafting and editing."),
  quiz=[("m", "Editing is correcting:", "spelling and grammar", ["the plan", "the title only", "the colour"]), ("m", "Pre-writing includes:", "planning", ["publishing", "editing", "printing"]), ("t", "Feedback helps us to revise.", True)]),
]
GAME = [("Animals and plants that live in the sea", "marine life"), ("A statement that can be proved", "fact"), ("Pronouns like who and which that join clauses", "relative pronoun"), ("Writing the first version", "drafting")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
