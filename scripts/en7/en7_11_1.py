"""English Grade 7: Theme 11 Professions"""
from _h import *

ID, TITLE = "11-1", "Professions"
KIQ = ["Why do we conduct interviews?", "Why should we read non-fiction?", "How are adjectives formed?", "What makes dilemma narratives interesting?", "Why is correct spelling important?"]
OUT = [("a", "Conduct an interview using suitable questions"), ("b", "Read non-fiction materials for information"), ("c", "Form adjectives from nouns and verbs"), ("d", "Describe the characters and the closing formula in dilemma narratives"), ("e", "Spell antonyms, synonyms and numbers in words correctly")]
GLOSS = [("Profession", "A skilled job that needs special training."), ("Interview", "A planned conversation in which one person asks questions."), ("Non-fiction", "Writing about real people, events and facts."), ("Suffix", "Letters added to the end of a word to make a new word."), ("Dilemma", "A situation where a hard choice has to be made."), ("Closing formula", "Words that end a story, such as that is the end.")]

T = [
 tp("Interviews",
    ("An interview is a planned conversation in which an interviewer asks questions and an interviewee answers them. You might interview a doctor, a teacher or a driver to learn about a profession. Choose the person, prepare questions and make an appointment.", "Planning an interview", "choose the person|prepare questions|make an appointment|prepare to note answers"),
    ("Open questions begin with what, why and how and invite longer answers: Why did you choose this career? Greet politely, listen carefully, take brief notes, and thank the person at the end. Afterwards, share what you learned with the class.", "Conducting an interview", "ask open questions|greet politely|listen and note|say thank you"),
    ("Role", [("Interviewer", "Asks the questions"), ("Interviewee", "Answers the questions"), ("Open question", "Invites a longer answer"), ("Appointment", "Agreed time to meet")]),
    ("Role-play", "Interview a classmate about a profession.", "Prepare five questions.|Greet your partner.|Ask and note.|Thank them."),
    ("Why do we conduct interviews?", "To get <b>information</b> from people.|Prepare <b>open</b> questions.|Listen, note and say <b>thank you</b>."),
    ("Who asks the questions in an interview? (1 mark)", "The interviewer."),
    (("An open question begins with:", "why", "yes|is|stop"), ("At the end of an interview you:", "thank the person", "run away|argue|sleep"), ("Preparing questions helps.", True))),
 tp("Extensive Reading: Non-Fiction Materials",
    ("Non-fiction is writing about real facts, such as biographies, newspaper articles, magazines, reports and encyclopaedias. Look for these about different professions. Check the title, headings and author to decide whether a text is useful.", "Kinds of non-fiction", "biographies and articles|magazines and reports|real facts|check title and headings"),
    ("Read for information: skim, scan and note the main points. Use the contents page and index to find parts quickly. Decide whether the source can be trusted, then share what you learned about a career in a short talk.", "Reading for information", "skim and scan|contents and index|check reliability|share what you learn"),
    ("Source", [("Biography", "Life story of a real person"), ("Newspaper", "Daily news report"), ("Encyclopaedia", "Reference book of facts"), ("Index", "Alphabetical list of topics")]),
    ("Read about careers", "Read a non-fiction text about a career.", "Choose a text.|Note main points.|Record three facts.|Share them."),
    ("Why should we read non-fiction?", "It gives <b>facts</b>.|Use headings, contents and <b>index</b>.|Check that the source is <b>reliable</b>."),
    ("What is a biography? (1 mark)", "The life story of a real person."),
    (("Non-fiction is about:", "real facts", "made-up tales|riddles only|dreams only"), ("An index helps you:", "find topics", "write a poem|sing|draw"), ("Newspapers are non-fiction.", True))),
 tp("Formation of Adjectives",
    ("An adjective describes a noun. Many adjectives are formed from nouns by adding suffixes: care, careful; hope, hopeless; danger, dangerous; health, healthy; child, childish. Use them to describe professions: a careful doctor, a dangerous job.", "Adjectives from nouns", "care, careful|hope, hopeless|danger, dangerous|health, healthy"),
    ("Adjectives can also be formed from verbs: enjoy, enjoyable; create, creative; talk, talkative; depend, dependable. Check the spelling when you add a suffix: drop the silent e, change y to i. Play word games to practise forming adjectives.", "Adjectives from verbs", "enjoy, enjoyable|create, creative|depend, dependable|check the spelling"),
    ("Word", [("care", "careful"), ("danger", "dangerous"), ("enjoy", "enjoyable"), ("health", "healthy")]),
    ("Word builder", "Form adjectives from nouns and verbs.", "List eight words.|Add suffixes.|Write the adjectives.|Use two in sentences."),
    ("How are adjectives formed?", "Add <b>suffixes</b> to nouns.|Add suffixes to <b>verbs</b>.|Check <b>spelling</b>."),
    ("Form an adjective from danger. (1 mark)", "Dangerous."),
    (("The adjective from care is:", "careful", "carely|caren|carness"), ("An adjective from health is:", "healthy", "healthly|healthen|healther"), ("A suffix comes at the end of a word.", True))),
 tp("Intensive Reading: Dilemma Narratives",
    ("A dilemma narrative is a story that ends with a hard choice, and the listener is asked what the character should do. Read one and describe the characters: who they are, what they want and the trouble they face. It may involve a person's duty in their profession.", "Dilemma narratives", "end with a hard choice|listeners decide|describe the characters|duty and values"),
    ("These stories end with a closing formula, a fixed phrase that tells the audience it is their turn, such as What would you have done? Discuss different answers and give reasons. Dilemma stories make us think about right and wrong.", "Closing formula and discussion", "closing formula|ask the audience|give reasons|think about right and wrong"),
    ("Term", [("Dilemma", "A hard choice"), ("Closing formula", "Fixed words that end a story"), ("Character", "Person in a story"), ("Reason", "Why you chose an answer")]),
    ("Dilemma debate", "Discuss a dilemma story.", "Read the story.|State the dilemma.|Give your choice.|Support it with reasons."),
    ("What makes dilemma narratives interesting?", "They end with a hard <b>choice</b>.|A closing <b>formula</b> asks the audience.|They make us <b>think</b>."),
    ("What is a dilemma? (1 mark)", "A situation where a hard choice must be made."),
    (("A dilemma story ends with:", "a choice for the audience", "a song only|a price|a map"), ("A closing formula is a:", "fixed phrase", "title|name|date"), ("We should give reasons for our choice.", True))),
 tp("Spelling: Antonyms, Synonyms and Numbers in Words",
    ("Spell antonyms and synonyms correctly when writing about professions: skilled and unskilled, employ and hire, begin and start, difficult and easy. Check each in a dictionary. Dictation helps you remember how they are spelt.", "Spelling antonyms and synonyms", "skilled, unskilled|employ, hire|begin, start|use a dictionary"),
    ("Numbers are written in words in formal writing: five, twelve, twenty, fifty-four, one hundred. Watch tricky spellings: forty (not fourty), eighth, ninth, twelfth. Practise writing numbers in words on cheques, receipts and in sentences.", "Numbers in words", "forty, not fourty|eighth, ninth, twelfth|use hyphens for 21 to 99|practise with receipts"),
    ("Number", [("40", "forty"), ("12", "twelve"), ("54", "fifty-four"), ("9th", "ninth")]),
    ("Spell it", "Practise spelling with a dictation.", "Listen to words.|Write them.|Check with a dictionary.|Correct mistakes."),
    ("Why is correct spelling important?", "Wrong spelling can <b>confuse</b> readers.|Spell <b>antonyms</b> and synonyms correctly.|Write <b>numbers</b> in words."),
    ("Spell 40 in words. (1 mark)", "Forty."),
    (("The correct spelling is:", "forty", "fourty|fortey|fotry"), ("An antonym of easy:", "difficult", "simple|plain|light"), ("Hyphens are used in twenty-one to ninety-nine.", True))),
]
GAME = [("A skilled job needing training", "profession"), ("A planned conversation of questions", "interview"), ("Writing about real facts", "non-fiction"), ("A hard choice", "dilemma")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
