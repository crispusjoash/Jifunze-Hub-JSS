"""English Grade 9: Theme 12 Personal Grooming"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "12-1", "Personal Grooming"
KIQ = ["How do we express feelings appropriately?", "Which strategies help us to understand a text?", "How do phrasal verbs change meaning?", "How are characters developed in a play?", "How do we plan and write using the writing process?"]
OUT = [("a", "Express feelings and respond appropriately when listening"), ("b", "Use comprehension strategies to understand a text"), ("c", "Use phrasal verbs correctly"), ("d", "Describe how characters are developed in a play"), ("e", "Apply the stages of the writing process")]
GLOSS = [("Grooming", "Taking care of your appearance and cleanliness."), ("Hygiene", "Practices that keep the body clean and healthy."), ("Comprehension strategy", "A method used to understand a text, such as predicting and summarising."), ("Phrasal verb", "A verb plus a particle that has a special meaning, such as give up."), ("Characterisation", "The way a writer shows what a character is like."),
         ("Direct characterisation", "Telling the reader what a character is like."), ("Indirect characterisation", "Showing a character through actions, speech and thoughts."), ("Empathy", "Understanding how another person feels.")]

T = [
 dict(name="Listening to Respond: Expressing Feelings",
  beats=[("We express feelings with words and expressions such as I feel happy, I am worried, I am proud of... and I am disappointed. In personal grooming, you may feel confident when neat or embarrassed when untidy. Use I-statements to express your feelings without blaming.", "Feelings", ["I feel happy / worried", "I am proud of...", "I am disappointed", "use I-statements"]),
         ("When others express feelings, listen carefully, look at the speaker and respond with empathy: I understand how you feel. That must be hard. Give appropriate responses to news, such as congratulations or sympathy. Recite and record a short poem on grooming, showing the feelings in your voice.", "Responding", ["listen with care", "I understand how you feel", "congratulate or sympathise", "feeling in your voice"])],
  prac=[("match", "Match the situation to the response", [("A friend wins a prize", "Congratulations!"), ("A friend is sad", "I am sorry to hear that"), ("A friend is nervous", "You will do well"), ("A friend helps you", "Thank you so much")]),
        ("act", "Express feelings", "Role-play expressing and responding to feelings.", ["Choose a situation.", "Express your feelings.", "Respond with empathy.", "Swap roles."])],
  rev=("ul", "How do we express feelings appropriately?", ["Use words like <b>I feel...</b>, I am proud of...", "Use <b>I-statements</b> and avoid blaming.", "Respond with <b>empathy</b>."], True),
  ex=("Give a response to good news. (1 mark)", "Congratulations!"),
  quiz=[("m", "Empathy is:", "understanding how others feel", ["ignoring feelings", "shouting", "laughing"]), ("m", "A response to sad news is:", "I am sorry to hear that", ["Well done!", "Hurry up!", "Who cares?"]), ("t", "I-statements express feelings without blaming.", True)]),
 dict(name="Intensive Reading: Comprehension Strategies",
  beats=[("Strategies help us to understand a text. Predict what the text will be about from the title. Skim for the main idea and scan for details. Visualise by making pictures in your mind. Question the text. Infer meanings from clues. Summarise in your own words.", "Strategies"	, ["predict", "skim and scan", "visualise and question", "infer and summarise"]),
         ("Read a passage on personal grooming, such as the importance of hygiene. Use the strategies in turn: predict from the title, read, underline key words, answer questions and write a summary. Ask: What is the writer's purpose? What is the main idea? Choose the strategy that suits the task.", "Using the strategies", ["predict from the title", "underline key words", "answer questions", "write a summary"])],
  prac=[("match", "Match the strategy to what you do", [("Predict", "Guess what comes next"), ("Skim", "Read quickly for the main idea"), ("Visualise", "Picture the text in your mind"), ("Summarise", "Retell the main points briefly")]),
        ("act", "Use strategies", "Use three strategies on a passage about grooming.", ["Predict from the title.", "Skim and scan.", "Write a summary.", "Compare with a partner."])],
  rev=("ul", "Which strategies help us to understand a text?", ["<b>Predict</b>, skim, scan.", "<b>Visualise</b> and question.", "<b>Infer</b> and summarise."], True),
  ex=("Name two comprehension strategies. (2 marks)", "Predicting and summarising."),
  quiz=[("m", "To visualise is to:", "make mental pictures", ["skip lines", "close the book", "shout"]), ("m", "A summary is:", "a brief retelling of the main points", ["a long copy", "a title", "a picture"]), ("t", "Skimming is reading quickly for the main idea.", True)]),
 dict(name="Phrasal Verbs",
  beats=[("A phrasal verb is a verb combined with a particle (a preposition or an adverb) that has a special meaning. Look after means take care of; give up means stop; put on means wear; take off means remove; wake up means stop sleeping; clean up means make tidy.", "Phrasal verbs", ["look after = take care of", "give up = stop", "put on = wear", "take off = remove"]),
         ("The meaning of a phrasal verb is often different from the meaning of the verb alone. Example: She put on her uniform. Please take off your shoes. He gave up smoking. Some can be separated: Put your shirt on. Use phrasal verbs in sentences about grooming: wash up, comb out, dress up.", "In sentences", ["meaning differs from the verb alone", "put on her uniform", "he gave up smoking", "wash up, dress up"])],
  prac=[("match", "Match the phrasal verb to its meaning", [("Put on", "Wear"), ("Take off", "Remove"), ("Give up", "Stop"), ("Look after", "Take care of")]),
        ("sort", "Is the phrasal verb used correctly?", [("y", "Correct"), ("n", "Wrong")], [("She put on her shoes.", "y"), ("She put in her shoes to wear.", "n"), ("He gave up sweets.", "y"), ("He gave in sweets to stop.", "n")])],
  rev=("tb", "How do phrasal verbs change meaning?", ["Phrasal verb", "Meaning"], [["put on", "wear"], ["take off", "remove"], ["give up", "stop"], ["look after", "take care of"]], True),
  ex=("What does give up mean? (1 mark)", "Stop."),
  quiz=[("m", "Put on means:", "wear", ["remove", "sleep", "run"]), ("m", "Look after means:", "take care of", ["look at", "look for", "ignore"]), ("t", "A phrasal verb has a particle.", True)]),
 dict(name="Play: Characterisation",
  beats=[("Characterisation is how a writer shows what a character is like. In direct characterisation the writer tells us: She was neat and polite. In indirect characterisation we find out from what the character says and does, how others treat them and from their thoughts.", "Characterisation", ["direct: the writer tells", "indirect: shown by actions", "what they say and do", "how others treat them"]),
         ("Search for clues in a play: the dialogue, the stage directions, the costume and the reactions of other characters. Describe how a character changes. Make a character profile with name, role, traits and evidence. Role-play the character to show traits through voice and movement.", "Finding clues"	, ["dialogue and stage directions", "costume and reactions", "how a character changes", "character profile"])],
  prac=[("sort", "Direct or indirect characterisation?", [("d", "Direct"), ("i", "Indirect")], [("He was a generous man.", "d"), ("He gave half his lunch to a stranger.", "i"), ("She was proud and neat.", "d"), ("She straightened her collar before every speech.", "i")]),
        ("act", "Character profile", "Make a profile of a character in a play.", ["Write the name and role.", "List three traits.", "Give evidence for each.", "Role-play one trait."])],
  rev=("ul", "How are characters developed in a play?", ["<b>Direct</b>: the writer tells us.", "<b>Indirect</b>: shown through speech and actions.", "Clues: dialogue, stage directions, <b>reactions</b> of others."], True),
  ex=("Differentiate direct and indirect characterisation. (2 marks)", "Direct tells us; indirect shows through actions."),
  quiz=[("m", "Indirect characterisation shows a character through:", "their actions", ["the title", "the cover", "the page"]), ("m", "A trait is a:", "quality of a character", ["page", "chapter", "scene"]), ("t", "Other characters' reactions give clues.", True)]),
 dict(name="The Writing Process",
  beats=[("Follow the writing process to write a good text on personal grooming. Plan: choose a topic and gather ideas. Draft: write a first version. Revise: improve ideas, order and words. Edit: correct errors. Publish: share the final copy.", "Process steps", ["plan", "draft", "revise", "edit and publish"]),
         ("To plan, use a mind map or an outline. To revise, read aloud and ask: Is it clear? Is anything missing? To edit, check spelling, punctuation and grammar with a checklist. Publish by reading to the class or posting on a notice board. Write a text on the importance of grooming.", "In practice", ["mind map or outline", "read aloud to revise", "check spelling and grammar", "read to the class"])],
  prac=[("order", "Put the stages in order", ["Plan", "Draft", "Revise", "Edit", "Publish"]),
        ("act", "Write on grooming", "Write a text on the importance of personal grooming.", ["Make a mind map.", "Write a draft.", "Revise and edit.", "Publish on a notice board."])],
  rev=("ol", "How do we plan and write using the writing process?", ["<b>Plan</b>: mind map or outline.", "<b>Draft</b>.", "<b>Revise</b>.", "<b>Edit</b>.", "<b>Publish</b>."], True),
  ex=("Name the stage where errors are corrected. (1 mark)", "Editing."),
  quiz=[("m", "A mind map is used to:", "plan", ["publish", "edit", "print"]), ("m", "The last stage is:", "publishing", ["planning", "drafting", "revising"]), ("t", "We read aloud to help us revise.", True)]),
]
GAME = [("Taking care of your appearance", "grooming"), ("A verb plus a particle like give up", "phrasal verb"), ("How a writer shows what a character is like", "characterisation"), ("Understanding how others feel", "empathy")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
