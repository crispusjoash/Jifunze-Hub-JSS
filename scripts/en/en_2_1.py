"""English Grade 9: Theme 2 Science Fiction"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Science Fiction"
KIQ = ["Why are short oral forms important?", "Why do we read poems?", "How do quantifiers help us describe nouns?", "How does the plot of a play develop?", "Why do we use quotation marks and brackets?"]
OUT = [("a", "Perform riddles, tongue twisters and proverbs"), ("b", "Identify repetition and rhyme in simple poems"), ("c", "Use quantifiers with count and non-count nouns"), ("d", "Describe the plot of a play"), ("e", "Use double quotation marks and brackets in writing")]
GLOSS = [("Riddle", "A puzzling question or statement that must be solved."), ("Tongue twister", "A phrase that is hard to say quickly, such as She sells sea shells."), ("Proverb", "A short saying that gives wisdom."), ("Rhyme", "Words with the same ending sound, such as bat and cat."), ("Repetition", "Saying a word or line again for effect."),
         ("Quantifier", "A word that shows how much or how many, such as some, many and a few."), ("Plot", "The sequence of events in a story or play."), ("Bracket", "Punctuation marks ( ) used to add extra information.")]

T = [
 dict(name="Oral Literature: Short Forms",
  beats=[("Riddles, tongue twisters and proverbs are short oral forms. A riddle is a puzzle to be solved: What has hands but cannot clap? A clock. A tongue twister is hard to say quickly: Peter Piper picked a peck of pickled peppers. A proverb is a wise saying: A stitch in time saves nine.", "Three short forms", ["riddle: a puzzle to solve", "tongue twister: hard to say fast", "proverb: a wise saying", "all passed on by speech"]),
         ("These forms train the mind and the tongue. Riddles sharpen thinking, tongue twisters improve pronunciation and fluency, and proverbs teach values. Perform them in groups: recite clearly, vary your voice and ask the audience to guess the riddle.", "Why they matter", ["riddles sharpen thinking", "tongue twisters build fluency", "proverbs teach values", "perform with a clear voice"])],
  prac=[("match", "Match each short form to its function", [("Riddle", "Tests thinking"), ("Tongue twister", "Improves pronunciation"), ("Proverb", "Gives wisdom"), ("Fluency", "Speaking smoothly")]),
        ("act", "Perform short forms", "Perform a riddle, tongue twister and proverb in groups.", ["Collect examples.", "Practise saying them clearly.", "Perform for the class.", "Say what each teaches."])],
  rev=("tb", "Why are short oral forms important?", ["Form", "Use"], [["Riddle", "Sharpens thinking"], ["Tongue twister", "Improves fluency and pronunciation"], ["Proverb", "Teaches values and wisdom"]], True),
  ex=("Give one example of a proverb. (1 mark)", "A stitch in time saves nine."),
  quiz=[("m", "A tongue twister helps with:", "pronunciation", ["arithmetic", "drawing", "swimming"]), ("m", "A proverb is:", "a wise saying", ["a puzzle", "a song", "a play"]), ("t", "A riddle is a puzzle to be solved.", True)]),
 dict(name="Intensive Reading: Simple Poems",
  beats=[("A poem uses language in a special way. Two basic aspects of style are repetition and rhyme. Repetition is saying a word, phrase or line again for effect. Rhyme is the matching of ending sounds in words, such as sky and high.", "Repetition and rhyme", ["repetition: said again", "rhyme: matching end sounds", "sky – high; day – play", "make a poem musical"]),
         ("Repetition stresses an idea, creates rhythm and helps us remember. Rhyme gives a poem music and pattern. Read poems aloud in groups, recite them, find rhyming words and underline repeated lines, then say how these features add to the meaning.", "Their functions", ["repetition stresses ideas", "rhyme gives music", "easier to remember", "read and recite aloud"])],
  prac=[("sort", "Is it an example of rhyme or repetition?", [("r", "Rhyme"), ("p", "Repetition")], [("cat and hat", "r"), ("Run, run, run away", "p"), ("day and play", "r"), ("Never, never give up", "p"), ("light and night", "r")]),
        ("act", "Find the features", "Read a short poem and find its rhyme and repetition.", ["Read the poem aloud.", "Underline rhyming words.", "Circle repeated words.", "Say why the poet used them."])],
  rev=("ul", "Why do we read poems?", ["To enjoy language and <b>music</b>.", "<b>Rhyme</b> matches end sounds; <b>repetition</b> stresses ideas.", "To understand feelings and messages."], True),
  ex=("What is rhyme? (1 mark)", "Matching end sounds in words."),
  quiz=[("m", "Words that rhyme:", "end with the same sound", ["start with the same letter", "have the same meaning", "are long"]), ("m", "Repetition is:", "saying something again", ["silence", "a title", "an ending"]), ("t", "Poems can be read aloud.", True)]),
 dict(name="Nouns in Use and Quantifiers",
  beats=[("Nouns can be count (we can count them: book, chair) or non-count (we cannot count them: water, sugar, advice). A quantifier tells how much or how many. With count nouns we use many, few, a few and several. With non-count nouns we use much, little, a little.", "Count and non-count", ["count: books, chairs", "non-count: water, sugar", "many, few, several + count", "much, little + non-count"]),
         ("Some, any, a lot of, plenty of and enough can be used with both kinds. Examples: There are many robots in the story (count). There is little time left (non-count). We have some water and a few spacecraft. Use the correct quantifier to be accurate.", "Quantifiers for both", ["some, any", "a lot of, plenty of", "enough", "choose the correct quantifier"])],
  prac=[("sort", "Is the noun count or non-count?", [("c", "Count"), ("n", "Non-count")], [("Robot", "c"), ("Water", "n"), ("Planet", "c"), ("Information", "n"), ("Star", "c"), ("Sugar", "n")]),
        ("match", "Choose the quantifier", [("___ robots (count)", "many"), ("___ water (non-count)", "much"), ("___ friends (a small number)", "a few"), ("___ time (a small amount)", "a little")])],
  rev=("tb", "How do quantifiers help us describe nouns?", ["Noun type", "Quantifiers"], [["Count", "many, few, a few, several"], ["Non-count", "much, little, a little"], ["Both", "some, any, a lot of, plenty of, enough"]], True),
  ex=("Choose the right word: There is (many / much) water. (1 mark)", "Much."),
  quiz=[("m", "Water is a:", "non-count noun", ["count noun", "verb", "adjective"]), ("m", "Which fits: ___ books?", "many", ["much", "little", "a little"]), ("t", "Little is used with non-count nouns.", True)]),
 dict(name="Intensive Reading: Plot of a Play",
  beats=[("The plot is the sequence of events in a play. It usually has an exposition (introduction of characters and setting), rising action (a problem grows), a climax (the most exciting moment), falling action and a resolution (the ending).", "Parts of the plot", ["exposition", "rising action", "climax", "falling action and resolution"]),
         ("To follow the plot, read the play in groups and role-play scenes. List events in the order they happen, say which event is the climax and relate the events to real life. Writing a summary of each act helps you to remember the story.", "Following the plot", ["list events in order", "find the climax", "relate to real life", "summarise each act"])],
  prac=[("order", "Put the parts of the plot in order", ["Exposition", "Rising action", "Climax", "Falling action", "Resolution"]),
        ("act", "Plot summary", "Summarise the plot of a play you have read.", ["List the main events.", "Name the climax.", "Say how it ends.", "Relate it to real life."])],
  rev=("ol", "How does the plot of a play develop?", ["<b>Exposition</b>: characters and setting.", "<b>Rising action</b>: the problem grows.", "<b>Climax</b>: the most exciting moment.", "<b>Falling action</b> and <b>resolution</b>."], True),
  ex=("What is the climax of a play? (1 mark)", "The most exciting moment."),
  quiz=[("m", "The plot is the:", "sequence of events", ["list of actors", "title", "stage"]), ("m", "The most exciting moment is the:", "climax", ["exposition", "resolution", "prologue"]), ("t", "A summary helps us remember the plot.", True)]),
 dict(name="Mechanics of Writing: Punctuation",
  beats=[("Double quotation marks (\" \") enclose the exact words someone says or the title of a short work. Example: The captain said, \"We will land on Mars tomorrow.\" The comma comes before the opening quotation mark, and the end punctuation goes inside the closing mark.", "Quotation marks", ["enclose exact words spoken", "comma before the quotation", "end mark inside the closing mark", "also for titles of short works"]),
         ("Brackets ( ) enclose extra information that is not essential to the sentence. Example: The spaceship (named Pioneer) left at dawn. Take out the words in brackets and the sentence still makes sense. Use quotation marks and brackets correctly in your own writing.", "Brackets", ["enclose extra information", "words in brackets can be removed", "The spaceship (Pioneer) left", "use correctly in your writing"])],
  prac=[("sort", "Which mark would you use?", [("q", "Quotation marks"), ("b", "Brackets")], [("The exact words of a speaker", "q"), ("Extra information in a sentence", "b"), ("The title of a short poem", "q"), ("A note that can be removed", "b")]),
        ("act", "Punctuate", "Write three sentences with quotation marks and brackets.", ["Write a sentence with direct speech.", "Add brackets for extra information.", "Check the punctuation.", "Swap and assess."])],
  rev=("tb", "Why do we use quotation marks and brackets?", ["Mark", "Use"], [["Quotation marks \" \"", "Exact spoken words; titles of short works"], ["Brackets ( )", "Extra information that can be removed"]], True),
  ex=("Add quotation marks: She said, We are late. (1 mark)", "She said, \"We are late.\""),
  quiz=[("m", "Brackets enclose:", "extra information", ["exact speech", "titles of books", "questions"]), ("m", "Quotation marks enclose:", "exact words spoken", ["extra notes", "numbers only", "nothing"]), ("t", "The words in brackets can be removed without breaking the sentence.", True)]),
]
GAME = [("A puzzle to be solved", "riddle"), ("Matching end sounds", "rhyme"), ("The sequence of events in a play", "plot"), ("Words that show how many", "quantifier")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
