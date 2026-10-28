"""English Grade 8: Theme 4 Consumer Roles and Responsibilities"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Consumer Roles and Responsibilities"
KIQ = ["Why is selective listening useful?", "Which strategies help us to understand a text?", "How do tenses show time?", "How do we describe a character?", "How is a paragraph built using examples?"]
OUT = [("a", "Listen selectively for needed information"), ("b", "Use reading strategies to understand a text"), ("c", "Use verbs and tenses correctly"), ("d", "Identify and describe characters in a class reader"), ("e", "Write paragraphs that use examples")]
GLOSS = [("Consumer", "A person who buys or uses goods and services."), ("Selective listening", "Listening for particular information."), ("Strategy", "A planned method for doing something well."), ("Tense", "The form of a verb that shows when an action happens."), ("Character", "A person or animal in a story."),
         ("Trait", "A quality of a character, such as honesty."), ("Example", "A specific case that illustrates a point."), ("Predict", "To guess what will happen next from clues.")]

T = [
 dict(name="Selective Listening",
  beats=[("Selective listening means listening for particular information and ignoring the rest. Before you listen, decide what you need, such as a price, a time or a rule. In a shop announcement, for example, listen for the offer, the price and the date it ends.", "Listen for what you need", ["decide what you need", "listen for price, time, rule", "ignore extra information", "note key words"]),
         ("Read the questions first, predict the kind of answer (a number, a name or a place), listen for key words and signal words, and write short notes. After listening, check your notes and answer. Consumers use this skill to follow adverts and instructions on labels.", "Tips", ["read the questions first", "predict the kind of answer", "listen for key words", "check your notes"])],
  prac=[("sort", "Which information would you listen for?", [("p", "Price"), ("d", "Date"), ("r", "Rule")], [("The offer ends on Friday", "d"), ("It costs 300 shillings", "p"), ("No refunds without a receipt", "r"), ("Sale starts on 1 June", "d")]),
        ("act", "Listen for details", "Listen to an advert and note the details.", ["Read the questions first.", "Listen for the price and date.", "Write the answers.", "Check with a partner."])],
  rev=("ul", "Why is selective listening useful?", ["It helps us get the <b>information we need</b>.", "Read the questions first and <b>predict</b> the answer.", "Listen for <b>key words</b> and take notes."], True),
  ex=("What is selective listening? (2 marks)", "Listening for particular information and ignoring the rest."),
  quiz=[("m", "In selective listening you listen for:", "specific information", ["everything equally", "nothing", "only music"]), ("m", "A good first step is to:", "read the questions", ["sleep", "leave", "shout"]), ("t", "Notes help in selective listening.", True)]),
 dict(name="Intensive Reading: Reading Strategies",
  beats=[("Reading strategies help us to understand texts. Predict what a text is about from the title and pictures. Skim for the main idea. Scan for details. Visualise by making pictures in your mind. Ask questions as you read. Summarise in your own words.", "Strategies", ["predict from the title", "skim and scan", "visualise and question", "summarise"]),
         ("Use strategies in turn: before reading, predict; while reading, question and visualise; after reading, summarise and check your predictions. If you do not understand a word, read the sentence around it and guess the meaning. A text about consumer rights can be read this way.", "Using them", ["before: predict", "while: question and visualise", "after: summarise", "use context for hard words"])],
  prac=[("match", "Match the strategy to what you do", [("Predicting", "Guess what comes next"), ("Skimming", "Read for the main idea"), ("Visualising", "Picture the text in your mind"), ("Summarising", "Retell the main points briefly")]),
        ("act", "Try the strategies", "Use three strategies on a short text about consumers.", ["Predict from the title.", "Skim and scan.", "Write a summary.", "Compare with a partner."])],
  rev=("ul", "Which strategies help us to understand a text?", ["<b>Predict</b>, skim and scan.", "<b>Visualise</b> and ask questions.", "<b>Summarise</b> and use context for new words."], True),
  ex=("Name two reading strategies. (2 marks)", "Predicting and summarising."),
  quiz=[("m", "To visualise is to:", "make mental pictures", ["skip lines", "close the book", "shout"]), ("m", "A summary is:", "a brief retelling", ["a long copy", "a title", "a picture"]), ("t", "Predicting uses clues.", True)]),
 dict(name="Verbs and Tenses",
  beats=[("A verb shows an action or a state. The tense shows when it happens. The simple present is for habits and facts: Consumers read labels. The simple past is for finished actions: She bought a radio yesterday. The simple future is for later: We will shop tomorrow.", "Simple tenses", ["present: habits and facts", "past: finished actions", "future: will + verb", "verb shows action or state"]),
         ("Continuous tenses show actions in progress: She is shopping now; she was shopping when I called. Perfect tenses link times: She has bought a phone; she had bought it before the sale. Regular past forms end in -ed (walked); irregular ones change (bought, went, saw).", "Continuous and perfect", ["is/was + -ing: in progress", "has/had + past participle: perfect", "regular: -ed", "irregular: bought, went, saw"])],
  prac=[("sort", "Which tense is it?", [("p", "Present"), ("a", "Past"), ("f", "Future")], [("She buys bread.", "p"), ("She bought bread.", "a"), ("She will buy bread.", "f"), ("They shop on Fridays.", "p"), ("They shopped yesterday.", "a"), ("They will shop tomorrow.", "f")]),
        ("match", "Give the past tense", [("buy", "bought"), ("go", "went"), ("see", "saw"), ("walk", "walked")])],
  rev=("tb", "How do tenses show time?", ["Tense", "Example"], [["Simple present", "Consumers read labels."], ["Simple past", "She bought a radio."], ["Simple future", "We will shop tomorrow."], ["Present continuous", "She is shopping now."], ["Present perfect", "She has bought a phone."]], True),
  ex=("Write the past tense of go. (1 mark)", "Went."),
  quiz=[("m", "The past tense of buy is:", "bought", ["buyed", "buys", "buying"]), ("m", "The future uses:", "will", ["did", "had", "was"]), ("t", "A verb can show a state.", True)]),
 dict(name="Class Reader: Characters",
  beats=[("Characters are the people or animals in a story. The main character, the protagonist, drives the story. Other characters support or oppose the main one. To identify a character, note the name and role, and what they say, do and think.", "Who are the characters?", ["main character (protagonist)", "supporting and opposing characters", "name and role", "what they say, do and think"]),
         ("Describe a character by their traits: qualities such as honest, brave, selfish or kind. Give evidence from the story for each trait, for example: She returned the extra change, which shows she is honest. Say how the character changes and what you learn from them.", "Describing a character", ["traits: honest, brave, selfish, kind", "evidence from the story", "how the character changes", "what we learn"])],
  prac=[("match", "Match the trait to the evidence", [("Honest", "Returned the extra change"), ("Brave", "Spoke up against cheating"), ("Selfish", "Kept everything for himself"), ("Kind", "Helped a customer carry bags")]),
        ("act", "Character profile", "Make a profile of a character in your class reader.", ["Write the name and role.", "List three traits.", "Give evidence.", "Say how they change."])],
  rev=("ul", "How do we describe a character?", ["Note the <b>name</b>, role and actions.", "State <b>traits</b>: honest, brave, kind.", "Give <b>evidence</b> from the story."], True),
  ex=("What is a trait? (1 mark)", "A quality of a character."),
  quiz=[("m", "The main character is the:", "protagonist", ["setting", "title", "author"]), ("m", "Evidence for honesty is:", "returning extra change", ["lying", "cheating", "stealing"]), ("t", "Characters can change in a story.", True)]),
 dict(name="Paragraphing Using Examples",
  beats=[("A paragraph has one main idea. It begins with a topic sentence, followed by supporting sentences with reasons and examples, and a closing sentence. An example makes an idea clear. Signal words for examples are for example, for instance and such as.", "Parts of a paragraph", ["topic sentence", "supporting sentences", "examples: for example, such as", "closing sentence"]),
         ("Example paragraph: A good consumer checks goods before buying. For example, she looks at the expiry date. She also compares prices in different shops. In addition, she asks for a receipt. In this way she protects her rights. Start a new paragraph for each new idea and indent it.", "An example", ["topic sentence first", "for example gives a case", "in addition adds a point", "indent each paragraph"])],
  prac=[("order", "Put the paragraph in order", ["A good consumer checks goods before buying.", "For example, she looks at the expiry date.", "She also compares prices in different shops.", "In this way she protects her rights."]),
        ("act", "Write a paragraph", "Write a paragraph on being a responsible consumer, with two examples.", ["Write a topic sentence.", "Give two examples.", "Use signal words.", "Write a closing sentence."])],
  rev=("ul", "How is a paragraph built using examples?", ["Begin with a <b>topic sentence</b>.", "Add <b>examples</b> with for example or such as.", "End with a <b>closing</b> sentence; <b>indent</b> the paragraph."], True),
  ex=("Give two signal words for examples. (2 marks)", "For example and for instance."),
  quiz=[("m", "A paragraph has:", "one main idea", ["no idea", "ten ideas", "only dates"]), ("m", "A signal word for an example is:", "for instance", ["because", "but", "or"]), ("t", "We indent each new paragraph.", True)]),
]
GAME = [("A person who buys or uses goods", "consumer"), ("Listening for particular information", "selective listening"), ("The form of a verb showing time", "tense"), ("A quality of a character", "trait")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
