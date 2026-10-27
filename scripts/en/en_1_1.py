"""English Grade 9: Theme 1 Citizenship"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Citizenship"
KIQ = ["Why should we use polite language?", "Why is it important to read different types of materials?", "How can one avoid gender bias in communication?", "What are the structure and setting of a play?", "Why is legible and neat handwriting important?"]
OUT = [("a", "Use euphemism to show politeness and take part in a debate"), ("b", "Select, read and keep a log of grade-appropriate texts"), ("c", "Use gender-neutral words and phrases in communication"), ("d", "Describe the structure and setting of a play"), ("e", "Write legibly and neatly, indenting paragraphs")]
GLOSS = [("Euphemism", "A polite or gentle word used instead of a harsh or embarrassing one, such as passed away for died."), ("Debate", "A formal discussion in which two sides give opposing arguments."), ("Reading log", "A record of what you read, with the title, author, dates and your thoughts."), ("Gender-neutral language", "Words that do not favour men or women, such as chairperson instead of chairman."), ("Act", "A major division of a play."),
         ("Scene", "A smaller division of an act, set in one place and time."), ("Setting", "The time and place in which the events of a story or play happen."), ("Legible", "Clear enough to be read easily.")]

T = [
 dict(name="Polite Language: Euphemism",
  beats=[("A euphemism is a polite or gentle word or phrase used in place of one that is harsh, rude or embarrassing. For example, we say passed away instead of died, and visually impaired instead of blind. Euphemisms show respect and care for other people's feelings.", "What is a euphemism?", ["a gentle word for a harsh one", "passed away for died", "visually impaired for blind", "shows respect and care"]),
         ("In a debate, speakers follow rules: speak when it is your turn, address the chairperson, give reasons, listen to the other side and use polite language. Practise using euphemisms in a conversation or a debate on a theme such as citizenship.", "Debating politely", ["wait for your turn", "address the chairperson", "give reasons and examples", "use polite language"])],
  prac=[("match", "Match each word to its euphemism", [("Died", "Passed away"), ("Old", "Elderly"), ("Poor", "Less fortunate"), ("Toilet", "Restroom")]),
        ("act", "Class debate", "Hold a short debate on a citizenship theme.", ["Make rules for the debate.", "Choose two sides and a chairperson.", "Use euphemisms and polite language.", "Discuss how it went."])],
  rev=("ul", "Why should we use polite language?", ["A <b>euphemism</b> is a gentle word used for a harsh one.", "Polite language shows <b>respect</b> and care.", "In a debate: take turns, give reasons, listen to the other side."], True),
  ex=("Give a euphemism for died. (1 mark)", "Passed away."),
  quiz=[("m", "A euphemism is:", "a gentle word used instead of a harsh one", ["a rude word", "a long word", "a new word"]), ("m", "Elderly is a euphemism for:", "old", ["young", "tall", "new"]), ("t", "Debaters should wait for their turn to speak.", True)]),
 dict(name="Independent Reading: Grade-Appropriate Text",
  beats=[("Reading widely builds vocabulary, knowledge and imagination. Choose texts from different subjects, both fiction (stories) and non-fiction (facts), from books, magazines or online. Skim a text to get the gist, which is the main idea, and scan it for specific details.", "Choosing and reading", ["fiction and non-fiction", "books, magazines, online", "skim for the gist", "scan for details"]),
         ("Keep a reading log. Write the title and author, the dates you read, the time you spend reading, the key themes, the main characters, the plot and your questions. Recommend good books to your classmates, form a book club and keep a vocabulary journal.", "The reading log", ["title and author", "dates and time spent", "themes, characters, plot", "questions; recommend books"])],
  prac=[("sort", "Is it fiction or non-fiction?", [("f", "Fiction"), ("n", "Non-fiction")], [("A short story", "f"), ("A newspaper report", "n"), ("A science textbook", "n"), ("A novel", "f"), ("A biography", "n")]),
        ("match", "Match the reading skill to its meaning", [("Skimming", "Reading quickly for the main idea"), ("Scanning", "Looking for specific details"), ("Gist", "The main idea of a text"), ("Reading log", "A record of what you read")])],
  rev=("ul", "Why is it important to read different types of materials?", ["It builds <b>vocabulary</b>, knowledge and imagination.", "<b>Skim</b> for the gist; <b>scan</b> for details.", "A <b>reading log</b> records title, author, dates, themes and questions."], True),
  ex=("State two items to include in a reading log. (2 marks)", "The title and author, and the dates you read."),
  quiz=[("m", "Scanning is reading to find:", "specific details", ["the title only", "the author only", "nothing"]), ("m", "A biography is:", "non-fiction", ["fiction", "a poem only", "a play"]), ("t", "A reading log records what you read.", True)]),
 dict(name="Gender-Neutral Language",
  beats=[("Gender-biased language favours one gender or treats it as the default. Words like chairman, policeman, fireman and mankind assume men. Gender-neutral words include chairperson, police officer, firefighter and humankind. Neutral language is fair to everyone.", "Gender bias", ["chairman → chairperson", "policeman → police officer", "fireman → firefighter", "mankind → humankind"]),
         ("To avoid bias, use plural forms (They should bring their books), the words they and their for one person of unknown gender, or the neutral job title. Replace biased words in poems and stories, and use gender-sensitive terms when speaking and writing.", "Using neutral language", ["use the plural", "use they/their", "use neutral job titles", "replace biased words"])],
  prac=[("match", "Match each biased word to a neutral word", [("Chairman", "Chairperson"), ("Policeman", "Police officer"), ("Fireman", "Firefighter"), ("Mankind", "Humankind")]),
        ("act", "Rewrite the text", "Rewrite a short text using gender-neutral language.", ["Pick out the biased words.", "Replace them with neutral words.", "Read your new text aloud.", "Share with a partner."])],
  rev=("tb", "How can one avoid gender bias in communication?", ["Biased", "Neutral"], [["Chairman", "Chairperson"], ["Policeman", "Police officer"], ["Fireman", "Firefighter"], ["Mankind", "Humankind"]], True),
  ex=("Give a gender-neutral word for fireman. (1 mark)", "Firefighter."),
  quiz=[("m", "A gender-neutral word for chairman is:", "chairperson", ["chairwoman", "chairboy", "chairlord"]), ("m", "Humankind replaces:", "mankind", ["womankind", "childkind", "nobody"]), ("t", "Gender-neutral language is fair to everyone.", True)]),
 dict(name="Intensive Reading: Play, Structure and Setting",
  beats=[("A play is a story written to be performed on stage. It is divided into acts, and each act into scenes. A scene happens in one place and time. The stage directions, usually in brackets or italics, tell actors how to move and speak.", "Structure of a play", ["acts and scenes", "a scene: one place and time", "stage directions in brackets", "dialogue between characters"]),
         ("The setting is the time and place of the action. Describe where the events happen, when they happen and what the surroundings are like. The setting creates the mood and helps us to understand the characters. Summarise each act in your own words.", "Setting", ["time of the events", "place of the events", "mood of the setting", "summarise each act"])],
  prac=[("order", "Put the parts of a play in order from largest to smallest", ["Play", "Act", "Scene", "Line of dialogue"]),
        ("match", "Match the term to its meaning", [("Act", "A major division of a play"), ("Scene", "A part of an act in one place and time"), ("Stage direction", "Instruction for actors"), ("Setting", "Time and place of the action")])],
  rev=("ul", "What are the structure and setting of a play?", ["A play is divided into <b>acts</b>, and acts into <b>scenes</b>.", "<b>Stage directions</b> guide the actors.", "<b>Setting</b> is the time and place of the action."], True),
  ex=("What is a scene? (1 mark)", "A part of an act set in one place and time."),
  quiz=[("m", "An act is divided into:", "scenes", ["chapters", "verses", "stanzas"]), ("m", "Stage directions tell actors:", "how to move and speak", ["the price", "the title", "the author"]), ("t", "The setting is the time and place of a play.", True)]),
 dict(name="Legibility and Neatness",
  beats=[("Legible writing is clear and easy to read. To write legibly, form letters correctly, keep letters of equal size, leave even spaces between letters and words, write on the line and use clear joins. Use black or blue ink and write neatly.", "Legible writing", ["form letters correctly", "equal size and spacing", "write on the line", "clear and tidy"]),
         ("Indent each new paragraph by leaving a space before the first line. Do not break a word across lines unless you divide it between syllables with a hyphen. Neat work, with no scribbles, makes your ideas easy to read. Assess your partner's writing and give kind feedback.", "Neat paragraphs", ["indent each paragraph", "break words only at syllables", "no scribbles", "assess a partner's work"])],
  prac=[("sort", "Is it a sign of legible and neat writing?", [("y", "Legible and neat"), ("n", "Not legible")], [("Letters of equal size", "y"), ("Scribbles over words", "n"), ("Indented paragraphs", "y"), ("Words squeezed together", "n"), ("Even spacing", "y")]),
        ("act", "Handwriting practice", "Copy a short paragraph neatly.", ["Write on the lines.", "Indent the paragraph.", "Keep even spacing.", "Swap with a partner to assess."])],
  rev=("ul", "Why is legible and neat handwriting important?", ["It makes writing <b>easy to read</b>.", "<b>Indent</b> each new paragraph.", "Break words only between <b>syllables</b>."], True),
  ex=("Give two features of legible handwriting. (2 marks)", "Letters of equal size and even spacing."),
  quiz=[("m", "Legible means:", "easy to read", ["very long", "very small", "very loud"]), ("m", "A new paragraph begins with:", "an indent", ["a colon", "a bracket", "a number"]), ("t", "Neat writing helps readers understand your ideas.", True)]),
]
GAME = [("A gentle word for a harsh one", "euphemism"), ("A record of what you read", "reading log"), ("The time and place of a play", "setting"), ("Easy to read", "legible")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
