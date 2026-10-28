"""English Grade 8: Theme 11 Choosing a Career"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "11-1", "Choosing a Career"
KIQ = ["How do we succeed in an interview?", "Why do we read non-fiction?", "How are adverbs used to describe actions and qualities?", "What lessons do stories teach?", "How do synonyms, antonyms and numbers help our spelling?"]
OUT = [("a", "Take part in an interview"), ("b", "Read non-fiction materials for information"), ("c", "Use adverbs correctly"), ("d", "Identify lessons in a class reader"), ("e", "Spell antonyms, synonyms and numbers correctly")]
GLOSS = [("Career", "The job or profession a person chooses to follow."), ("Interview", "A meeting in which someone asks questions to find out about you."), ("Non-fiction", "Writing based on facts, such as biographies and news."), ("Adverb of degree", "An adverb that tells how much, such as very or quite."), ("Synonym", "A word with the same or similar meaning."),
         ("Antonym", "A word with the opposite meaning."), ("Interviewer", "The person who asks questions in an interview."), ("Lesson", "A moral or truth learnt from a story.")]

T = [
 dict(name="Interviews",
  beats=[("An interview is a conversation in which an interviewer asks questions and an interviewee answers. You may interview a person about a career, or be interviewed for a school role. Prepare by learning about the job or person, planning clear questions and practising answers.", "What an interview is", ["interviewer asks, interviewee answers", "prepare questions", "learn about the job", "practise answers"]),
         ("As an interviewer, greet politely, ask open questions that start with what, why and how, listen and note answers, and thank the person. As an interviewee, dress neatly, arrive on time, speak clearly and honestly, give examples and ask a question at the end. Role-play an interview about a career you like.", "Interviewing and being interviewed", ["greet and use open questions", "listen and note answers", "interviewee: neat, honest, clear", "thank the person"])],
  prac=[("sort", "Is it an open question?", [("o", "Open question"), ("c", "Closed question")], [("Why did you choose this career?", "o"), ("Do you like your job?", "c"), ("What skills does it need?", "o"), ("Are you a teacher?", "c"), ("How did you train?", "o")]),
        ("act", "Role-play", "Role-play an interview about a career.", ["Choose a career.", "Write five questions.", "Conduct the interview.", "Swap roles."])],
  rev=("ul", "How do we succeed in an interview?", ["<b>Prepare</b> questions and learn about the job.", "Ask <b>open questions</b> and listen.", "Be <b>polite</b>, honest and clear; give examples."], True),
  ex=("Give two tips for answering questions in an interview. (2 marks)", "Speak clearly and give examples."),
  quiz=[("m", "An open question starts with:", "why or how", ["is or are", "do or did", "yes or no"]), ("m", "The person who answers is the:", "interviewee", ["interviewer", "teacher", "audience"]), ("t", "We should arrive on time for an interview.", True)]),
 dict(name="Extensive Reading: Non-fiction",
  beats=[("Non-fiction is writing based on facts. It includes biographies, autobiographies, newspaper reports, magazine articles, encyclopaedias and websites. Read non-fiction about careers to learn what workers do, the skills and training they need and the opportunities available.", "Non-fiction texts", ["biographies, news, articles", "encyclopaedias and websites", "facts about careers", "skills and training"]),
         ("Read actively: preview the headings and pictures, skim for the main idea, scan for facts, make notes and ask questions. Check that the source is reliable and up to date. Distinguish facts, which can be proved, from opinions, which are beliefs. Report what you learnt to the class.", "Reading non-fiction", ["preview headings and pictures", "skim and scan", "reliable and up-to-date source", "fact vs opinion"])],
  prac=[("sort", "Is it fiction or non-fiction?", [("f", "Fiction"), ("n", "Non-fiction")], [("A novel", "f"), ("A newspaper report", "n"), ("A biography", "n"), ("A short story", "f"), ("A science textbook", "n")]),
        ("act", "Career fact file", "Read about a career and make a fact file.", ["Choose a career.", "Find five facts.", "Note the skills needed.", "Report to the class."])],
  rev=("ul", "Why do we read non-fiction?", ["To get <b>facts</b> and information.", "Examples: biographies, reports, articles, websites.", "Check the source and separate <b>fact</b> from opinion."], True),
  ex=("Give two examples of non-fiction. (2 marks)", "A biography and a newspaper report."),
  quiz=[("m", "A biography is:", "the story of a person's life", ["a poem", "a song", "a recipe"]), ("m", "A fact can be:", "proved", ["wished", "sung", "guessed"]), ("t", "We should check that a source is reliable.", True)]),
 dict(name="Adverbs",
  beats=[("Adverbs tell more about verbs, adjectives and other adverbs. Adverbs of manner: carefully, well. Of time: soon, yesterday. Of place: here, outside. Of frequency: always, rarely. Adverbs of degree tell how much: very, quite, too, almost, completely. Example: She is very skilled. He works extremely hard.", "Kinds of adverbs", ["manner, time, place, frequency", "degree: very, quite, too", "very skilled", "extremely hard"]),
         ("Adverbs can be compared: hard, harder, hardest; carefully, more carefully, most carefully. Position: after the verb (She works carefully), before an adjective (very tall) or at the start for time (Yesterday we visited a clinic). Describe how a person in a career works using adverbs.", "Comparing and placing", ["harder, hardest", "more carefully, most carefully", "after the verb", "before an adjective"])],
  prac=[("sort", "Which kind of adverb?", [("d", "Degree"), ("m", "Manner")], [("very", "d"), ("carefully", "m"), ("quite", "d"), ("slowly", "m"), ("too", "d"), ("well", "m")]),
        ("match", "Give the comparative", [("hard", "harder"), ("carefully", "more carefully"), ("well", "better"), ("fast", "faster")])],
  rev=("ul", "How are adverbs used to describe actions and qualities?", ["<b>Manner</b>, time, place and frequency.", "<b>Degree</b>: very, quite, too, almost.", "Adverbs can be <b>compared</b>: harder, more carefully."], True),
  ex=("Give two adverbs of degree. (2 marks)", "Very and quite."),
  quiz=[("m", "An adverb of degree is:", "very", ["yesterday", "here", "always"]), ("m", "The comparative of well is:", "better", ["gooder", "wellest", "best"]), ("t", "Adverbs can describe adjectives.", True)]),
 dict(name="Class Reader: Lessons Learnt",
  beats=[("Many stories teach lessons, also called morals or themes. A lesson is what the characters and readers learn. Examples: honesty pays, hard work brings success, greed leads to trouble. Find it by asking: What happened to the main character as a result of his or her choices?", "Lessons in stories", ["lessons, morals, themes", "honesty pays", "hard work brings success", "ask what happened as a result of choices"]),
         ("State the lesson in a sentence and support it with evidence: In the story the boy lies and loses his friends, which teaches that lying destroys trust. Say how you can apply the lesson in your own choices, for example when choosing a career with honesty and hard work.", "Stating and applying the lesson", ["state it in a sentence", "evidence from the story", "how it applies to you", "careers need honesty and hard work"])],
  prac=[("match", "Match the event to the lesson", [("A boy lies and loses friends", "Lying destroys trust"), ("A girl practises daily and wins", "Hard work brings success"), ("A trader cheats and loses customers", "Honesty pays"), ("A friend shares and is helped back", "Kindness is returned")]),
        ("act", "Find the lesson", "State the lesson of a story you read and give evidence.", ["Choose a story.", "State the lesson.", "Give two events as evidence.", "Say how to apply it."])],
  rev=("ul", "What lessons do stories teach?", ["The <b>lesson</b> is what the story teaches.", "Look at what happened because of the <b>choices</b>.", "State it, give <b>evidence</b> and apply it to life."], True),
  ex=("State one lesson from a story you have read. (1 mark)", "Honesty pays."),
  quiz=[("m", "Another word for a lesson is:", "moral", ["title", "page", "author"]), ("m", "Evidence comes from:", "the story", ["a guess", "the cover", "the price"]), ("t", "A story can teach honesty.", True)]),
 dict(name="Spelling: Antonyms, Synonyms and Numbers",
  beats=[("Synonyms are words with similar meanings: big and large, begin and start, job and career. Antonyms are words with opposite meanings: hot and cold, success and failure, employ and dismiss. Use synonyms to avoid repetition and antonyms to show contrast. Spell them carefully.", "Synonyms and antonyms", ["synonyms: big, large", "antonyms: success, failure", "avoid repetition with synonyms", "contrast with antonyms"]),
         ("Spell number words correctly: one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen, fourteen, fifteen, twenty, forty (no u), fifty, hundred, thousand. Ordinals: first, second, third, fifth, eighth, ninth, twelfth. Compound numbers use a hyphen: twenty-one, sixty-five.", "Number words", ["forty has no u", "ordinals: fifth, eighth, ninth", "twelfth", "hyphen: twenty-one"])],
  prac=[("match", "Match the word to its antonym", [("success", "failure"), ("employ", "dismiss"), ("hot", "cold"), ("begin", "end")]),
        ("sort", "Is the spelling correct?", [("y", "Correct"), ("n", "Wrong")], [("forty", "y"), ("fourty", "n"), ("twelfth", "y"), ("twelveth", "n"), ("eighth", "y"), ("eigth", "n")])],
  rev=("tb", "How do synonyms, antonyms and numbers help our spelling?", ["Kind", "Examples"], [["Synonyms", "big/large; begin/start; job/career"], ["Antonyms", "success/failure; hot/cold"], ["Numbers", "forty (no u); fifth; eighth; twenty-one"]], True),
  ex=("Give an antonym of success. (1 mark)", "Failure."),
  quiz=[("m", "A synonym of begin is:", "start", ["end", "stop", "finish"]), ("m", "The correct spelling is:", "forty", ["fourty", "fortey", "fowrty"]), ("t", "Antonyms have opposite meanings.", True)]),
]
GAME = [("The job a person chooses to follow", "career"), ("A word with the opposite meaning", "antonym"), ("A word with similar meaning", "synonym"), ("Writing based on facts", "non-fiction")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
