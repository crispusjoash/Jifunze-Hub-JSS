"""English Grade 7: Theme 7 Natural Resources: Forests"""
from _h import *

ID, TITLE = "7-1", "Natural Resources: Forests"
KIQ = ["What factors should one consider when listening for details?", "Why are visuals used in texts?", "How are pronouns used to replace nouns?", "How can you describe a character in a class reader?", "How does one write a good composition?"]
OUT = [("a", "Listen for details and respond to them"), ("b", "Read and interpret visuals such as pictures, charts and graphs"), ("c", "Use personal and possessive pronouns correctly"), ("d", "Describe characters in a class reader"), ("e", "Use the writing process to compose a text")]
GLOSS = [("Forest", "A large area covered with trees and other plants."), ("Conservation", "Protecting natural resources from loss or harm."), ("Visual", "A picture, chart, graph or diagram that gives information."), ("Pronoun", "A word that stands in for a noun."), ("Possessive", "A word that shows who owns something."), ("Draft", "An early version of a piece of writing.")]

T = [
 tp("Listening Comprehension: Listening for Details",
    ("Listening for details means picking out facts such as names, places, numbers and reasons. Before listening, read the questions so that you know what to listen for. Think about the topic, for example the importance of forests, and what you already know.", "Preparing to listen", "read the questions first|think about the topic|decide what to listen for|stay focused"),
    ("While listening, note key words and numbers. After listening, check your notes and answer questions in full sentences. Factors that help are a quiet place, attention, good notes and not interrupting the speaker. Compare answers with a partner.", "During and after listening", "note key words|avoid interrupting|answer in full sentences|compare with a partner"),
    ("Step", [("Before", "Read the questions"), ("During", "Note key words"), ("After", "Answer in sentences"), ("Always", "Stay focused")]),
    ("Listen and answer", "Listen to a talk about forests.", "Read the questions.|Listen and note.|Answer the questions.|Compare answers."),
    ("What factors should one consider when listening for details?", "Know the <b>questions</b> first.|Take brief <b>notes</b>.|Stay <b>focused</b>."),
    ("Why read questions before listening? (1 mark)", "To know what to listen for."),
    (("Before listening you should:", "read the questions", "leave|sleep|sing"), ("Details include:", "names and numbers", "only titles|colours only|nothing"), ("Notes help us remember details.", True))),
 tp("Intensive Reading: Visuals",
    ("Visuals are pictures, maps, charts, graphs, tables and diagrams that give information in a way that is easy to see. Look at the title, labels and key. A bar graph can show how many trees are planted each year. A map can show where forests are in Kenya.", "Kinds of visuals", "pictures and maps|charts and graphs|tables and diagrams|read title, labels, key"),
    ("To interpret a visual, read the title, study the labels, notice patterns, such as which bar is highest, and state what the visual shows. Link visuals to the text next to them. Create your own visual, such as a poster on caring for forests.", "Interpreting visuals", "read the title|study the labels|notice patterns|link to the text"),
    ("Visual", [("Bar graph", "Compares amounts using bars"), ("Map", "Shows where places are"), ("Table", "Information in rows and columns"), ("Diagram", "Labelled drawing")]),
    ("Read a visual", "Study a graph on tree planting.", "Read the title.|Read the labels.|State the highest and lowest.|Write one conclusion."),
    ("Why are visuals used in texts?", "They show information <b>clearly</b>.|Read the <b>title</b> and labels.|Link to the <b>text</b>."),
    ("Name one kind of visual. (1 mark)", "A bar graph."),
    (("A map shows:", "where places are", "how words sound|spelling rules|verbs only"), ("The key of a chart explains the:", "symbols", "author|price|margin"), ("Visuals give information.", True))),
 tp("Personal and Possessive Pronouns",
    ("Personal pronouns replace nouns: I, you, he, she, it, we, they (subject) and me, you, him, her, it, us, them (object). Example: The forest officers planted trees. They planted trees. We thanked them. Pronouns avoid repeating nouns.", "Personal pronouns", "subject: I, he, she, we, they|object: me, him, her, us, them|replace nouns|avoid repetition"),
    ("Possessive pronouns show ownership: mine, yours, his, hers, ours, theirs. Possessive adjectives come before nouns: my, your, his, her, our, their. Example: This seedling is mine. That is our nursery. Use the correct form in sentences about the forest.", "Possessive pronouns", "mine, yours, his, hers|ours, theirs|my, your, our before nouns|show who owns"),
    ("Pronoun", [("I", "Subject pronoun"), ("them", "Object pronoun"), ("ours", "Possessive pronoun"), ("their", "Possessive adjective")]),
    ("Replace the nouns", "Rewrite sentences using pronouns.", "Write three sentences.|Replace nouns with pronouns.|Add possessives.|Read aloud."),
    ("How are pronouns used to replace nouns?", "Pronouns replace <b>nouns</b>.|Subject and <b>object</b> forms.|Possessives show <b>ownership</b>."),
    ("Give one possessive pronoun. (1 mark)", "Ours."),
    (("Which is a possessive pronoun?", "theirs", "she|them|we"), ("Replace Wanjiru in Wanjiru planted a tree:", "She", "Her|Hers|Them"), ("Pronouns replace nouns.", True))),
 tp("Characters in Class Readers",
    ("Characters are the people or animals in a story. Main characters appear most and drive the plot; minor characters play smaller parts. To describe a character, say what they look like, what they do, what they say and how others see them.", "Describing characters", "appearance|actions|speech|how others see them"),
    ("Traits are qualities such as brave, kind, greedy or lazy. Support each trait with evidence from the book. For example: She is brave because she walks alone into the forest. Compare characters and discuss what lessons we learn from them, such as caring for nature.", "Character traits", "name the trait|give evidence|compare characters|state the lesson"),
    ("Term", [("Main character", "Appears most in the story"), ("Trait", "A quality of a character"), ("Evidence", "Proof from the text"), ("Minor character", "Plays a small part")]),
    ("Character profile", "Describe a character from your class reader.", "Name the character.|List three traits.|Give evidence.|Say what you learned."),
    ("How can you describe a character in a class reader?", "Look at <b>actions</b> and speech.|Name a <b>trait</b>.|Give <b>evidence</b>."),
    ("What is a character trait? (1 mark)", "A quality that describes a character."),
    (("A quality such as bravery is a:", "trait", "title|plot|setting"), ("A character who appears most is a:", "main character", "minor character|narrator only|reader"), ("We should support a trait with evidence.", True))),
 tp("Composition: The Writing Process",
    ("Good writing follows steps. Prewriting: choose a topic, brainstorm and plan. Drafting: write your ideas in paragraphs. Revising: improve ideas and organisation. Editing: correct spelling, grammar and punctuation. Publishing: write the final neat copy and share it.", "Steps of the process", "prewriting: plan|drafting: write|revising: improve|editing and publishing"),
    ("Choose a topic such as Why we must protect forests. Plan an introduction, body and conclusion. Write the first draft without worrying about errors, then revise with a peer. Check the final copy and present it neatly.", "Writing a composition", "choose a topic|plan three parts|write a draft|revise, edit, publish"),
    ("Stage", [("Prewriting", "Plan ideas"), ("Drafting", "Write the first version"), ("Editing", "Correct errors"), ("Publishing", "Share the final copy")]),
    ("Write a composition", "Write on protecting forests.", "Plan on a mind map.|Write a draft.|Revise with a peer.|Write the final copy."),
    ("How does one write a good composition?", "<b>Plan</b> before writing.|<b>Draft</b>, revise and edit.|<b>Publish</b> a neat copy."),
    ("Name one stage of the writing process. (1 mark)", "Drafting."),
    (("Correcting spelling happens when:", "editing", "planning|reading aloud|speaking"), ("The first stage is:", "prewriting", "publishing|editing|revising"), ("A draft can be improved.", True))),
]
GAME = [("A large area covered with trees", "forest"), ("A word that stands in for a noun", "pronoun"), ("A picture, chart or graph that gives information", "visual"), ("An early version of writing", "draft")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
