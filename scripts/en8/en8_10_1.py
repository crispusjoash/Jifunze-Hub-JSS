"""English Grade 8: Theme 10 Art"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "10-1", "Art"
KIQ = ["How do we give a good oral presentation?", "Why do we make notes?", "How do determiners and quantifiers work?", "How do we relate events in a story to real life?", "How do we write packing and shopping lists?"]
OUT = [("a", "Give an oral presentation with confidence"), ("b", "Make notes from a text"), ("c", "Use determiners and quantifiers correctly"), ("d", "Relate events in a class reader to real life"), ("e", "Write packing and shopping lists")]
GLOSS = [("Presentation", "A talk given to an audience."), ("Note making", "Writing the key points of a text in short form."), ("Determiner", "A word before a noun that shows which one or how much, such as the, this, some."), ("Quantifier", "A determiner that shows quantity, such as many, few, some."), ("Abbreviation", "A short form of a word, such as etc."),
         ("Artwork", "An object made as art, such as a painting."), ("Shopping list", "A list of items to buy."), ("Audience", "The people who listen or watch.")]

T = [
 dict(name="Oral Presentations",
  beats=[("An oral presentation is a talk to an audience, for example on an artwork or an artist. Prepare by choosing a topic, collecting information, planning an introduction, body and conclusion, and making brief notes or visuals. Practise aloud, and time yourself.", "Preparing", ["topic and information", "introduction, body, conclusion", "brief notes and visuals", "practise and time yourself"]),
         ("When presenting, stand straight, look at the audience, speak clearly and not too fast, use gestures and show the visual. Greet the audience, introduce the topic, give your main points, conclude and thank them. Invite questions and answer politely.", "Presenting", ["stand straight; eye contact", "clear voice; not too fast", "greet, introduce, main points, conclude", "invite questions"])],
  prac=[("order", "Put the parts of a presentation in order", ["Greet the audience", "Introduce the topic", "Give the main points", "Conclude", "Thank the audience and invite questions"]),
        ("act", "Present", "Give a two-minute presentation on a work of art you like.", ["Plan three points.", "Prepare a visual.", "Practise aloud.", "Present and answer questions."])],
  rev=("ul", "How do we give a good oral presentation?", ["<b>Plan</b> an introduction, body and conclusion.", "Speak <b>clearly</b>, look at the audience and use gestures.", "Use a <b>visual</b>; thank the audience; invite questions."], True),
  ex=("Name two parts of a presentation. (2 marks)", "Introduction and conclusion."),
  quiz=[("m", "A presentation ends with a:", "conclusion", ["greeting", "title", "question mark"]), ("m", "While presenting we should:", "look at the audience", ["face the wall", "whisper", "run"]), ("t", "We should practise before presenting.", True)]),
 dict(name="Study Skills: Note Making",
  beats=[("Note making is writing the key points of a text in short form. Read the text, find the main idea of each paragraph and write only key words and phrases. Use a heading for each part, numbers or bullets for points, and abbreviations such as e.g. and etc.", "Making notes", ["find the main idea", "key words and phrases only", "headings, numbers, bullets", "abbreviations"]),
         ("Good notes are brief, organised and in your own words. Leave out examples and repetition. Use indentation for sub-points. Make notes from a passage about art, for instance types of art, then use the notes to write a summary or to revise.", "Good notes", ["brief and organised", "own words", "leave out repetition", "use for summaries and revision"])],
  prac=[("sort", "Should it go into notes?", [("y", "Include"), ("n", "Leave out")], [("The main idea of each paragraph", "y"), ("A long example", "n"), ("Key dates and names", "y"), ("Repeated information", "n")]),
        ("act", "Make notes", "Make notes from a passage about art.", ["Read the passage.", "Underline key words.", "Write notes under headings.", "Use them to write a summary."])],
  rev=("ul", "Why do we make notes?", ["To record <b>key points</b> in short form.", "To help us <b>revise</b> and summarise.", "Use headings, bullets and <b>abbreviations</b>."], True),
  ex=("Give two features of good notes. (2 marks)", "They are brief and organised."),
  quiz=[("m", "Notes should be:", "brief", ["very long", "copied word for word", "unreadable"]), ("m", "e.g. means:", "for example", ["every day", "end game", "each one"]), ("t", "Notes help us to revise.", True)]),
 dict(name="Determiners and Quantifiers",
  beats=[("A determiner comes before a noun to show which one or how many. Articles: a, an, the. Demonstratives: this, that, these, those. Possessives: my, your, his, her, our, their. Numbers: one, two, first, second. Example: These paintings are my favourite.", "Determiners", ["articles: a, an, the", "this, that, these, those", "my, your, his, her, our, their", "numbers"]),
         ("Quantifiers show how much or how many. With countable nouns: many, few, a few, several, some. With uncountable nouns: much, little, a little, some. With both: a lot of, plenty of, enough, any. Example: There are many colours but little paint.", "Quantifiers", ["countable: many, few, several", "uncountable: much, little", "both: some, a lot of, enough", "many colours, little paint"])],
  prac=[("sort", "Is the noun countable or uncountable?", [("c", "Countable"), ("u", "Uncountable")], [("painting", "c"), ("paint", "u"), ("brush", "c"), ("water", "u"), ("colour", "c"), ("clay", "u")]),
        ("match", "Choose the quantifier", [("___ paintings (many)", "many"), ("___ paint (not much)", "little"), ("___ brushes (a small number)", "a few"), ("___ clay (a lot of)", "much")])],
  rev=("tb", "How do determiners and quantifiers work?", ["Type", "Examples"], [["Articles", "a, an, the"], ["Demonstratives", "this, that, these, those"], ["Possessives", "my, your, his, her"], ["Quantifiers (countable)", "many, few, several"], ["Quantifiers (uncountable)", "much, little"]], True),
  ex=("Choose: There is (many / much) paint. (1 mark)", "Much."),
  quiz=[("m", "A determiner:", "comes before a noun", ["comes after a verb", "ends a sentence", "is a verb"]), ("m", "Which is used with uncountable nouns?", "little", ["few", "many", "several"]), ("t", "These and those are demonstratives.", True)]),
 dict(name="Class Reader: Relating Events to Real Life",
  beats=[("Stories often reflect real life. To relate events to real life, ask: Has anything like this happened to me or to someone I know? Which character reminds me of a person I know? What would I do in this situation? A story about an artist may remind you of someone who works hard to follow a dream.", "Making connections", ["has this happened to me?", "which character reminds me of someone?", "what would I do?", "lessons for my life"]),
         ("Explain the connection clearly with examples from the story and from life. For instance: In the story the artist keeps trying after failing, which is like our class when we practise a song until we get it right. State the lesson, such as perseverance, and say how you can apply it.", "Explaining the connection", ["examples from the story", "examples from life", "state the lesson", "how to apply it"])],
  prac=[("match", "Match the story event to a real-life situation", [("A character keeps trying after failing", "Practising until you succeed"), ("A character shares his paints", "Helping a classmate"), ("A character is honest", "Returning lost money"), ("A character works as a team", "Doing a class project")]),
        ("act", "Connection chart", "Make a chart linking three events in your class reader to real life.", ["List three events.", "Link each to real life.", "State a lesson.", "Share."])],
  rev=("ul", "How do we relate events in a story to real life?", ["Ask if it has <b>happened</b> to you or someone you know.", "Compare <b>characters</b> with people you know.", "State the <b>lesson</b> and how to apply it."], True),
  ex=("Give one lesson that a story can teach. (1 mark)", "Perseverance."),
  quiz=[("m", "Relating a story to real life means:", "linking events to our own experience", ["ignoring the story", "copying the story", "forgetting it"]), ("m", "A lesson is:", "something we learn", ["a page", "a price", "a title"]), ("t", "Stories can reflect real life.", True)]),
 dict(name="Packing and Shopping Lists",
  beats=[("A list is a short, organised record of items. A shopping list names what to buy; a packing list names what to take on a trip, for example a school art trip. Write each item on a new line, use short words and phrases and give quantities: 3 paint brushes, 2 packets of crayons.", "Making a list", ["one item per line", "short words and phrases", "quantities", "group similar items"]),
         ("Group items under headings, such as Art materials, Clothes and Food. Put the most important items first, tick items off as you buy or pack them, and check the list before leaving. Use correct spelling, numbers and units: 2 kg of rice, 1 litre of water.", "Organising a list", ["headings for groups", "important items first", "tick items off", "numbers and units"])],
  prac=[("sort", "Is the item for a shopping list or a packing list for an art trip?", [("s", "Shopping list"), ("p", "Packing list")], [("2 packets of crayons to buy", "s"), ("Sketch book to take", "p"), ("1 kg of sugar to buy", "s"), ("Water bottle to take", "p")]),
        ("act", "Write a list", "Write a packing list for a one-day art trip.", ["Group items under headings.", "Add quantities.", "Put important items first.", "Check spelling."])],
  rev=("ul", "How do we write packing and shopping lists?", ["One item per line, with <b>quantities</b>.", "Group items under <b>headings</b>.", "Important items first; <b>tick off</b> items and check spelling."], True),
  ex=("Give two features of a good list. (2 marks)", "Quantities and headings."),
  quiz=[("m", "A packing list names:", "what to take", ["what to sell", "what to forget", "what to throw away"]), ("m", "Each item goes on:", "a new line", ["the same line", "the back page", "a map"]), ("t", "Quantities make a list clearer.", True)]),
]
GAME = [("A talk given to an audience", "presentation"), ("Writing key points in short form", "note making"), ("A word before a noun showing which one", "determiner"), ("A list of items to buy", "shopping list")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
