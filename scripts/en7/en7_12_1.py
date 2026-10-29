"""English Grade 7: Theme 12 Traditional Fashion"""
from _h import *

ID, TITLE = "12-1", "Traditional Fashion"
KIQ = ["How can we express our views and opinions politely?", "How do we understand a passage better?", "Why are phrasal verbs important in communication?", "How is a dialogue written?"]
OUT = [("a", "Express views and opinions in different contexts"), ("b", "Read a passage for main ideas, meaning and a summary"), ("c", "Identify and use phrasal verbs with put, come and give"), ("d", "Write a dialogue using the writing process")]
GLOSS = [("Traditional fashion", "Clothes and decoration from a community's customs."), ("Opinion", "What you think or believe about something."), ("Inference", "A conclusion reached from clues."), ("Phrasal verb", "A verb combined with a small word to give a new meaning, such as put on."), ("Dialogue", "A conversation between two or more people."), ("Speech marks", "Marks around the exact words someone says.")]

T = [
 tp("Listening and Speaking: Views and Opinions",
    ("An opinion is what you think about something, while a fact can be proved. Use expressions such as In my opinion, I think, I believe, As far as I am concerned and From my point of view. Listen to a discussion on traditional fashion and pick out the opinions.", "Expressing opinions", "In my opinion ...|I think ...|I believe ...|from my point of view"),
    ("Agree or disagree politely: I agree with you because ..., I see your point, but ..., I respectfully disagree. Give reasons for your view and listen to others without interrupting. Role-play a debate on whether traditional dress should be worn at school events.", "Agreeing and disagreeing", "give reasons|agree politely|disagree respectfully|do not interrupt"),
    ("Expression", [("In my opinion ...", "Gives your view"), ("I agree because ...", "Supports someone"), ("I see your point, but ...", "Polite disagreement"), ("Fact", "Can be proved")]),
    ("Mini debate", "Debate traditional dress in class.", "Pick a side.|State your opinion.|Give two reasons.|Respond politely."),
    ("How can we express our views and opinions politely?", "Use <b>In my opinion</b> and I think.|Give <b>reasons</b>.|<b>Respect</b> other views."),
    ("Give one expression for stating an opinion. (1 mark)", "In my opinion."),
    (("A polite disagreement is:", "I see your point, but ...", "You are silly.|Be quiet.|That is stupid."), ("An opinion differs from a fact because it:", "cannot be proved", "is always true|is a number|is a place"), ("We should give reasons for our views.", True))),
 tp("Intensive Reading: Comprehension",
    ("Read the passage on traditional fashion carefully. Find the main ideas, which are the key points that the writer wants to make. Look at the first sentences of paragraphs, since they often give the main idea. Underline the details that support each one.", "Main ideas", "key points|first sentences|supporting details|underline"),
    ("Use context to work out unfamiliar words. Infer what the writer does not say, using clues in the text. Describe characters or events in the text. Then write a summary in a few sentences, using your own words and leaving out minor details.", "Meaning and summary", "context clues|infer from clues|describe characters or events|summarise in your words"),
    ("Skill", [("Main idea", "Key point of a paragraph"), ("Inference", "Conclusion from clues"), ("Summary", "Short version in your words"), ("Context", "Words around an unknown word")]),
    ("Passage work", "Study a passage on traditional clothes.", "Read twice.|List the main ideas.|Work out two words from context.|Write a three-sentence summary."),
    ("How do we understand a passage better?", "Find the <b>main ideas</b>.|Use <b>context</b> and inference.|Write a <b>summary</b>."),
    ("What is a summary? (1 mark)", "A short version of a text in your own words."),
    (("An inference is a conclusion from:", "clues", "pictures only|numbers|titles"), ("A summary should be:", "short", "longer than the text|blank|a copy"), ("Context helps meaning.", True))),
 tp("Phrasal Verbs",
    ("A phrasal verb is a verb with a small word such as on, up, out or off that together give a new meaning. With put: put on (wear), put off (delay), put out (extinguish), put up with (tolerate). Example: She put on a beautiful beaded necklace.", "Phrasal verbs with put", "put on: wear|put off: delay|put out: extinguish|put up with: tolerate"),
    ("With come: come across (find by chance), come back (return), come out (appear). With give: give up (stop trying), give away (give free), give back (return), give in (surrender). Use them in sentences about traditional fashion: The elder gave away the old beads. Do not simply guess the meaning from the single verb.", "Come and give", "come across: find|come back: return|give up: stop trying|give away: give free"),
    ("Phrasal verb", [("put on", "wear"), ("come across", "find by chance"), ("give up", "stop trying"), ("give back", "return")]),
    ("Use phrasal verbs", "Write sentences with phrasal verbs.", "Choose four verbs.|Write a sentence for each.|Replace each with a simple word.|Check the meaning."),
    ("Why are phrasal verbs important in communication?", "A verb plus a <b>small word</b>.|Meaning is <b>new</b>.|Used in everyday <b>speech</b>."),
    ("What does give up mean? (1 mark)", "To stop trying."),
    (("Put on means:", "wear", "break|delay|find"), ("To return something is to:", "give back", "put on|come across|give up"), ("A phrasal verb has a special meaning.", True))),
 tp("The Writing Process: Dialogues",
    ("A dialogue is a conversation between two or more people. In a script the speaker's name comes first, followed by a colon and the words spoken. In stories, speech marks show the exact words: Mother said, Wear the kanga. Start a new line for each new speaker.", "Format of a dialogue", "speaker's name and colon|speech marks in stories|new line per speaker|exact words"),
    ("Use the writing process: plan who is speaking and why, draft the lines, revise to make them natural, edit for punctuation and publish. Write a dialogue between a grandmother and a child about traditional clothes. Act out your dialogue to see whether it sounds natural.", "Writing a dialogue", "plan speakers and topic|draft and revise|edit punctuation|act it out"),
    ("Item", [("Speech marks", "Show exact words spoken"), ("Script", "Names then colon then words"), ("New line", "For each new speaker"), ("Act out", "Test if it sounds natural")]),
    ("Write a dialogue", "Write a short dialogue on traditional fashion.", "Choose two speakers.|Draft six lines.|Punctuate correctly.|Act it out."),
    ("How is a dialogue written?", "Name the <b>speaker</b> first.|Use <b>speech marks</b> in stories.|Follow the writing <b>process</b>."),
    ("What do speech marks show? (1 mark)", "The exact words someone says."),
    (("Speech marks are put around:", "spoken words", "titles only|numbers|dates"), ("A new speaker begins:", "on a new line", "at the end|nowhere|in a bracket"), ("A dialogue is a conversation.", True))),
]
GAME = [("Clothes from a community's customs", "traditional fashion"), ("What you think about something", "opinion"), ("A verb plus a small word with new meaning", "phrasal verb"), ("A conversation between people", "dialogue")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
