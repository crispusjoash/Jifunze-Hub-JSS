"""English Grade 9: Theme 11 Income Generating Activities"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "11-1", "Income Generating Activities"
KIQ = ["How do we succeed in a job interview?", "Why do we read fiction?", "How do nouns work in a sentence?", "What lessons do plays teach?", "Why is correct spelling important?"]
OUT = [("a", "Use appropriate conversation skills in a job interview"), ("b", "Distinguish fiction from non-fiction and read fiction extensively"), ("c", "Identify and use different types of nouns"), ("d", "Draw lessons from a grade-appropriate play"), ("e", "Apply spelling rules to words")]
GLOSS = [("Income generating activity", "Work or a small business that earns money."), ("Interview", "A meeting in which someone is asked questions to find out if they are suitable for a job."), ("Fiction", "Writing based on imagination, such as novels and short stories."), ("Non-fiction", "Writing based on facts, such as biographies and news."), ("Common noun", "The name of a general person, place or thing, such as farmer."),
         ("Proper noun", "The name of a particular person, place or thing, starting with a capital letter."), ("Abstract noun", "The name of an idea or feeling, such as honesty."), ("Collective noun", "The name of a group, such as a flock.")]

T = [
 dict(name="Conversation Skills: Job Interviews",
  beats=[("In a job interview, an employer asks questions to find out if you are suitable. Prepare by learning about the job, practising answers, dressing neatly and arriving early. Greet politely, shake hands if appropriate and sit when invited.", "Preparing", ["learn about the job", "practise answers", "dress neatly, arrive early", "greet politely"]),
         ("During the interview, listen to each question, answer clearly and honestly, give examples of your skills, look at the panel and avoid slang. Ask a question at the end. Say thank you. Use phrases such as I am confident that... and My strength is.... Practise with a partner.", "During the interview", ["listen and answer clearly", "give examples of your skills", "avoid slang", "say thank you"])],
  prac=[("sort", "Is it good interview behaviour?", [("g", "Good"), ("b", "Poor")], [("Arriving early", "g"), ("Using slang", "b"), ("Answering honestly", "g"), ("Interrupting the panel", "b"), ("Saying thank you", "g")]),
        ("act", "Mock interview", "Role-play a job interview for a small business.", ["Choose interviewer and candidate.", "Ask three questions.", "Answer with examples.", "Give feedback."])],
  rev=("ul", "How do we succeed in a job interview?", ["<b>Prepare</b>: learn about the job; dress neatly; arrive early.", "<b>Listen</b> and answer clearly and honestly.", "Give <b>examples</b> of your skills; say thank you."], True),
  ex=("Give two ways of preparing for an interview. (2 marks)", "Practise answers and arrive early."),
  quiz=[("m", "Interviewers want to find out if you are:", "suitable for the job", ["tall", "rich", "old"]), ("m", "In an interview we should avoid:", "slang", ["honesty", "politeness", "listening"]), ("t", "We should thank the panel at the end.", True)]),
 dict(name="Extensive Reading: Fiction",
  beats=[("Fiction is based on imagination, like novels and short stories. Non-fiction is based on facts, like biographies, news and manuals. Some fiction is based on real life but the characters and events are made up. Read stories about people who start small businesses.", "Fiction and non-fiction", ["fiction: imagination", "novels, short stories", "non-fiction: facts", "biographies, news, manuals"]),
         ("When reading fiction, notice characters, setting, plot and theme. Ask how the story relates to your life, such as how a character saves money or works hard. Keep a reading log, recommend a story and discuss its lessons about income-generating activities.", "Reading fiction", ["characters, setting, plot, theme", "relate to your life", "keep a reading log", "discuss the lessons"])],
  prac=[("sort", "Fiction or non-fiction?", [("f", "Fiction"), ("n", "Non-fiction")], [("A novel about a trader", "f"), ("A newspaper report", "n"), ("A short story", "f"), ("A biography", "n"), ("A recipe book", "n")]),
        ("act", "Story review", "Review a story about a small business.", ["Name the story.", "Describe the main character.", "Say what the character learnt.", "Recommend it."])],
  rev=("tb", "Why do we read fiction?", ["Type", "Examples"], [["Fiction", "novels, short stories, plays"], ["Non-fiction", "biographies, news, manuals"]], True),
  ex=("Give an example of non-fiction. (1 mark)", "A biography."),
  quiz=[("m", "A short story is:", "fiction", ["non-fiction", "a recipe", "a bill"]), ("m", "Non-fiction is based on:", "facts", ["imagination only", "dreams", "jokes"]), ("t", "We can learn lessons from fiction.", True)]),
 dict(name="Word Classes: Nouns",
  beats=[("A noun names a person, place, thing or idea. Common nouns name general things: farmer, market, shop. Proper nouns name particular ones and start with capitals: Wanjiku, Nairobi. Abstract nouns name ideas and feelings: honesty, hard work, profit. Collective nouns name groups: a herd of cattle.", "Types of nouns", ["common: farmer, market", "proper: Wanjiku, Nairobi", "abstract: honesty, profit", "collective: a herd"]),
         ("Nouns can also be countable (shops, coins) or uncountable (money, income), concrete (a table) or abstract (success). They can be singular or plural, and can be the subject or object of a verb. Pick out the nouns in a passage about a market and classify them.", "More about nouns", ["countable and uncountable", "concrete and abstract", "singular and plural", "subject or object"])],
  prac=[("sort", "Which type of noun?", [("c", "Common"), ("p", "Proper"), ("a", "Abstract")], [("market", "c"), ("Mombasa", "p"), ("honesty", "a"), ("farmer", "c"), ("Kenya", "p"), ("profit", "a")]),
        ("match", "Match the noun to its type", [("herd", "Collective noun"), ("Nairobi", "Proper noun"), ("honesty", "Abstract noun"), ("shop", "Common noun")])],
  rev=("tb", "How do nouns work in a sentence?", ["Type", "Examples"], [["Common", "farmer, market, shop"], ["Proper", "Wanjiku, Nairobi"], ["Abstract", "honesty, profit"], ["Collective", "a herd, a flock"]], True),
  ex=("Give one proper noun. (1 mark)", "Nairobi."),
  quiz=[("m", "A proper noun starts with a:", "capital letter", ["number", "small letter", "colon"]), ("m", "Honesty is an:", "abstract noun", ["common noun", "proper noun", "verb"]), ("t", "A herd is a collective noun.", True)]),
 dict(name="Play: Lessons",
  beats=[("Plays teach lessons through characters and events. In a play about a young entrepreneur, we may learn about hard work, honesty, saving, courage and the cost of laziness. Read a grade-appropriate play and look for what the characters do and what happens as a result.", "Lessons in plays", ["hard work and honesty", "saving and courage", "cost of laziness", "actions and consequences"]),
         ("Find information online or offline about the playwright and the time of the play. State the theme and the lessons, with evidence from the text. Discuss how the lessons apply to your life and your community, and how you could use them in an income-generating activity.", "Applying lessons", ["research the playwright", "state theme and lessons", "give evidence from the text", "apply to your life"])],
  prac=[("match", "Match the event to the lesson", [("A trader saves every week", "Saving brings success"), ("A cheat loses customers", "Honesty matters"), ("A lazy worker is fired", "Hard work is needed"), ("A girl faces her fear", "Courage helps")]),
        ("act", "Lessons chart", "Make a chart of the lessons in a play.", ["List the events.", "Write the lesson for each.", "Give evidence.", "Share with the class."])],
  rev=("ul", "What lessons do plays teach?", ["Lessons about <b>hard work</b>, honesty, saving and courage.", "Characters' <b>actions</b> show consequences.", "We <b>apply</b> the lessons to our lives."], True),
  ex=("State one lesson a play can teach. (1 mark)", "Honesty brings trust."),
  quiz=[("m", "A theme is the:", "central message", ["title", "price", "cover"]), ("m", "A lesson is shown by:", "what happens as a result of actions", ["the page number", "the font", "the colour"]), ("t", "We can apply lessons from plays to our lives.", True)]),
 dict(name="Mechanics of Writing: Spelling",
  beats=[("Spelling rules help us to write correctly. I before E except after C: believe, receive. Drop the final silent e before adding -ing: make → making. Change y to i before adding -es or -ed: carry → carried. Double the final consonant after a short vowel: run → running.", "Spelling rules", ["i before e except after c", "drop silent e + ing", "y to i + es/ed", "double the final consonant"]),
         ("Plurals: add -s to most nouns (shops); add -es to words ending in s, x, z, ch, sh (boxes); change y to ies (businesses; cities). Some are irregular: child → children, man → men. Check spelling in a dictionary and keep a list of words you find difficult.", "Plurals and practice", ["add -s: shops", "add -es: boxes", "y to ies: cities", "irregular: children, men"])],
  prac=[("match", "Apply the rule", [("make + ing", "making"), ("carry + ed", "carried"), ("run + ing", "running"), ("box (plural)", "boxes")]),
        ("sort", "Is the spelling correct?", [("y", "Correct"), ("n", "Wrong")], [("receive", "y"), ("recieve", "n"), ("carried", "y"), ("carryed", "n"), ("making", "y")])],
  rev=("ul", "Why is correct spelling important?", ["It makes writing <b>clear</b> and professional.", "Rules: <b>i before e</b> except after c; drop silent <b>e</b>; change <b>y to i</b>.", "Use a dictionary to check."], True),
  ex=("Write the plural of box. (1 mark)", "Boxes."),
  quiz=[("m", "The plural of city is:", "cities", ["citys", "cityes", "city's"]), ("m", "Make + ing is:", "making", ["makeing", "makking", "maken"]), ("t", "We should check spelling in a dictionary.", True)]),
]
GAME = [("Work or business that earns money", "income generating activity"), ("Writing based on imagination", "fiction"), ("Name of an idea or feeling", "abstract noun"), ("A meeting with a job panel", "interview")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
