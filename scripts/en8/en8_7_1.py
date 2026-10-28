"""English Grade 8: Theme 7 Natural Resources: Wildlife"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "7-1", "Natural Resources: Wildlife"
KIQ = ["How do we listen for details and respond?", "How do visuals help us to understand a text?", "How are pronouns used?", "How do characters relate in a story?", "What are the stages of the writing process?"]
OUT = [("a", "Listen for details and respond appropriately"), ("b", "Interpret visuals such as pictures and charts"), ("c", "Use pronouns correctly"), ("d", "Describe relationships between characters"), ("e", "Write a narrative composition using the writing process")]
GLOSS = [("Wildlife", "Wild animals and plants living in their natural habitat."), ("Visual", "A picture, chart, graph or map that gives information."), ("Pronoun", "A word that stands in place of a noun."), ("Relationship", "The way two characters are connected."), ("Drafting", "Writing the first version."),
         ("Revising", "Improving the content and organisation."), ("Editing", "Correcting spelling, grammar and punctuation."), ("Conservation", "Protecting nature and wildlife.")]

T = [
 dict(name="Listening for Details and Responding",
  beats=[("When you listen to a talk or documentary on wildlife, listen for specific details: names of animals, places, numbers, reasons and examples. Note them as key words. Listen also for the speaker's purpose: to inform, to persuade or to warn.", "Listening for details", ["names, places, numbers", "reasons and examples", "note key words", "speaker's purpose"]),
         ("Respond appropriately: answer questions using details you heard, ask polite questions to clarify, agree or disagree with reasons, and thank the speaker. Show you are listening by looking at the speaker, nodding and not interrupting. Respond to a talk on protecting elephants.", "Responding", ["answer using details", "ask polite questions", "agree or disagree with reasons", "thank the speaker"])],
  prac=[("sort", "Is it a good response to a speaker?", [("g", "Good"), ("b", "Poor")], [("Asking a polite question", "g"), ("Interrupting loudly", "b"), ("Thanking the speaker", "g"), ("Looking away and chatting", "b"), ("Giving a reason for agreeing", "g")]),
        ("act", "Listen and respond", "Listen to a talk about wildlife and respond.", ["Note three details.", "Ask one question.", "Give your opinion with a reason.", "Thank the speaker."])],
  rev=("ul", "How do we listen for details and respond?", ["Listen for <b>names, places, numbers</b> and reasons.", "Identify the speaker's <b>purpose</b>.", "Respond with <b>polite questions</b> and reasons."], True),
  ex=("Give two kinds of details to note when listening. (2 marks)", "Names and numbers."),
  quiz=[("m", "A purpose of a talk can be to:", "inform", ["cook", "sleep", "dance"]), ("m", "A polite response is to:", "ask a question politely", ["interrupt", "shout", "leave"]), ("t", "We can note key words while listening.", True)]),
 dict(name="Intensive Reading: Visuals",
  beats=[("Visuals such as photographs, drawings, charts, graphs, maps and diagrams give information. A visual about wildlife may show animal numbers, a park map or a food chain. Read the title, the labels, the key and the scale first.", "Reading a visual", ["photographs, charts, graphs, maps", "title and labels", "key and scale", "what it shows"]),
         ("Then describe what the visual shows, compare items, and draw conclusions. For example, a bar chart of elephant numbers over five years can show a rise or a fall. Connect the visual to the text it goes with, and say what it adds. Present information from a visual in your own words.", "Using a visual", ["describe what it shows", "compare and draw conclusions", "connect it to the text", "explain in your own words"])],
  prac=[("match", "Match the visual to what it shows", [("Map", "Places and routes"), ("Bar chart", "Amounts compared"), ("Diagram", "Parts of something"), ("Photograph", "A real scene")]),
        ("act", "Read a chart", "Read a chart of animal numbers and write three sentences.", ["Read the title and labels.", "Describe the trend.", "Compare two items.", "Draw a conclusion."])],
  rev=("ul", "How do visuals help us to understand a text?", ["They show <b>information</b> quickly.", "Read the <b>title</b>, labels, key and scale.", "<b>Describe</b>, compare and draw conclusions."], True),
  ex=("Name two kinds of visuals. (2 marks)", "A map and a bar chart."),
  quiz=[("m", "A map shows:", "places", ["feelings", "prices only", "smells"]), ("m", "A key explains:", "the symbols", ["the author", "the date", "the page"]), ("t", "A chart can show a change over time.", True)]),
 dict(name="Pronouns",
  beats=[("A pronoun replaces a noun so that we do not repeat it. Personal pronouns: I, you, he, she, it, we, they (subject) and me, you, him, her, it, us, them (object). Example: The ranger saw the lion. He photographed it.", "Personal pronouns", ["subject: I, he, she, we, they", "object: me, him, her, us, them", "replace nouns", "avoid repetition"]),
         ("Possessive pronouns show ownership: mine, yours, his, hers, ours, theirs. Reflexive pronouns end in -self or -selves: myself, herself, ourselves. Demonstrative pronouns point: this, that, these, those. Interrogative pronouns ask: who, whom, whose, what, which.", "Other pronouns", ["possessive: mine, yours, ours", "reflexive: himself, ourselves", "demonstrative: this, those", "interrogative: who, what, which"])],
  prac=[("match", "Match the pronoun to its kind", [("mine", "Possessive"), ("herself", "Reflexive"), ("those", "Demonstrative"), ("who", "Interrogative")]),
        ("sort", "Is the pronoun a subject or an object?", [("s", "Subject"), ("o", "Object")], [("he", "s"), ("them", "o"), ("we", "s"), ("her", "o"), ("they", "s"), ("us", "o")])],
  rev=("tb", "How are pronouns used?", ["Kind", "Examples"], [["Personal", "I, you, he, she, it, we, they"], ["Possessive", "mine, yours, his, hers, ours, theirs"], ["Reflexive", "myself, herself, ourselves"], ["Demonstrative", "this, that, these, those"], ["Interrogative", "who, whom, whose, what, which"]], True),
  ex=("Replace the noun with a pronoun: The ranger saw the lion. (1 mark)", "He saw it."),
  quiz=[("m", "A reflexive pronoun is:", "himself", ["mine", "those", "who"]), ("m", "A subject pronoun is:", "they", ["them", "us", "her"]), ("t", "A pronoun replaces a noun.", True)]),
 dict(name="Class Reader: Relationship between Characters",
  beats=[("Characters in a story are linked by relationships such as friends, family, rivals or teacher and learner. A relationship shapes what characters say and do. To describe it, note how the characters speak to each other, what they do for each other and how they feel.", "Relationships", ["friends, family, rivals", "how they speak to each other", "what they do for each other", "how they feel"]),
         ("Relationships can change. Two rivals may become friends, or friends may fall out. Describe the relationship at the beginning, what causes the change and how it ends, with evidence from the story. A story about wildlife may show a bond between a ranger and an orphaned animal.", "Changing relationships", ["describe the start", "what causes the change", "how it ends", "give evidence"])],
  prac=[("match", "Match the relationship to a sign of it", [("Friends", "Share and help each other"), ("Rivals", "Compete and argue"), ("Parent and child", "Care and guide"), ("Teacher and learner", "Teach and respect")]),
        ("act", "Relationship chart", "Draw a chart showing the relationship between two characters.", ["Choose two characters.", "Describe how they relate.", "Note any change.", "Give evidence."])],
  rev=("ul", "How do characters relate in a story?", ["They may be <b>friends</b>, family or rivals.", "Look at how they <b>speak and act</b> towards each other.", "Relationships can <b>change</b>; give evidence."], True),
  ex=("Give two kinds of relationships in a story. (2 marks)", "Friends and rivals."),
  quiz=[("m", "Rivals are characters who:", "compete", ["always agree", "never meet", "are the same"]), ("m", "Evidence comes from:", "the story", ["guessing", "the cover", "another book only"]), ("t", "Relationships can change during a story.", True)]),
 dict(name="The Writing Process: Narrative Composition",
  beats=[("A good composition follows the writing process. Pre-writing: choose a topic, brainstorm and plan with a story map. Drafting: write the first version with an introduction, a plot and a conclusion. Revising: improve ideas, order and words. Editing: correct spelling, grammar and punctuation. Publishing: write the final copy neatly.", "Stages", ["pre-writing: plan", "drafting", "revising", "editing and publishing"]),
         ("A narrative composition tells a story with characters, a setting, a problem, a climax and a resolution. Use the past tense, time words, dialogue and descriptive words. A narrative about wildlife could be The Day I Saw a Lion. Ask a partner for feedback and revise before editing.", "Writing a narrative", ["characters and setting", "problem, climax, resolution", "past tense; time words; dialogue", "feedback, then revise"])],
  prac=[("order", "Put the writing stages in order", ["Pre-writing", "Drafting", "Revising", "Editing", "Publishing"]),
        ("act", "Write a story", "Write a short narrative called The Day I Saw a Lion.", ["Plan with a story map.", "Write a draft.", "Revise with a partner.", "Edit and make a neat copy."])],
  rev=("ol", "What are the stages of the writing process?", ["<b>Pre-writing</b>: plan.", "<b>Drafting</b>: write.", "<b>Revising</b>: improve.", "<b>Editing</b>: correct.", "<b>Publishing</b>: share."], True),
  ex=("Name two stages of the writing process. (2 marks)", "Drafting and editing."),
  quiz=[("m", "Editing means:", "correcting errors", ["planning", "drawing", "reading aloud"]), ("m", "A narrative needs a:", "plot", ["price list", "table only", "recipe"]), ("t", "We can ask a partner for feedback.", True)]),
]
GAME = [("Wild animals and plants", "wildlife"), ("A word that replaces a noun", "pronoun"), ("Protecting nature", "conservation"), ("Writing the first version", "drafting")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
