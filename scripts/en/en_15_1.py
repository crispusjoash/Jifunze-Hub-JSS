"""English Grade 9: Theme 15 Tourist Attraction Sites: World"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "15-1", "Tourist Attraction Sites: World"
KIQ = ["Who is a good news reporter?", "How can we read more fluently?", "When do we use the imperative?", "How do poems describe places?", "Why do we write emails?"]
OUT = [("a", "Present an oral report in the form of news"), ("b", "Read a text fluently with correct pace and expression"), ("c", "Use imperative sentences to give commands and instructions"), ("d", "Interpret a poem about a place"), ("e", "Write an email with the correct format")]
GLOSS = [("News report", "An account of recent events given on radio, television or in print."), ("Reporter", "A person who gathers and presents news."), ("Fluency", "Reading smoothly with the right pace and expression."), ("Imperative", "A sentence that gives a command, instruction or request."), ("Tourist attraction", "A place that people visit for interest or pleasure."),
         ("Subject line", "A short title that tells what an email is about."), ("Attachment", "A file sent along with an email."), ("Netiquette", "Polite and responsible behaviour online.")]

T = [
 dict(name="Oral Reports: News",
  beats=[("A news report tells people about recent events. A good reporter gives accurate facts, answers the questions who, what, where, when, why and how, and speaks clearly in a neutral tone. Watch a recorded news bulletin about a tourist attraction and note how the presenter speaks.", "A news report", ["recent events", "who, what, where, when, why, how", "accurate facts", "clear, neutral tone"]),
         ("Structure: begin with the most important fact (the headline and lead), add details, then end with a closing line. Speak at a moderate pace, pronounce words correctly, look at the camera or audience and use polite language. Role-play a news reader presenting a report on a famous tourist site.", "Presenting", ["headline and lead first", "details next", "moderate pace", "role-play a news reader"])],
  prac=[("match", "Match each question to what it asks", [("Who?", "The people involved"), ("Where?", "The place"), ("When?", "The time"), ("Why?", "The reason")]),
        ("act", "News report", "Present a one-minute news report on a tourist site.", ["Answer who, what, where, when, why.", "Begin with the key fact.", "Speak clearly.", "Get feedback."])],
  rev=("ul", "Who is a good news reporter?", ["Gives <b>accurate</b> facts: who, what, where, when, why, how.", "Starts with the <b>most important</b> fact.", "Speaks <b>clearly</b> at a moderate pace in a neutral tone."], True),
  ex=("Name three questions a news report answers. (3 marks)", "Who, what and where."),
  quiz=[("m", "A news report gives:", "recent events", ["old stories only", "riddles", "songs"]), ("m", "A reporter's tone should be:", "neutral", ["angry", "joking", "sleepy"]), ("t", "The key fact comes first in a news report.", True)]),
 dict(name="Reading Fluency",
  beats=[("Reading fluency is reading smoothly with the right pace, accuracy and expression. Before you read aloud, preview the text: read the title and look at pictures, then read the first and last sentences. This helps you know what to expect.", "Preview"	, ["read the title", "look at pictures", "first and last sentences", "know what to expect"]),
         ("While reading, group words into meaningful phrases, pause at punctuation, use your voice to show feeling and do not stop at every unfamiliar word. Practise by reading a text about a tourist attraction aloud several times. Watch videos of fluent readers and copy their pace and expression.", "While reading", ["read in phrases", "pause at punctuation", "show feeling", "re-read several times"])],
  prac=[("sort", "Does it help fluency?", [("y", "Helps"), ("n", "Does not help")], [("Previewing the text", "y"), ("Reading word by word", "n"), ("Pausing at punctuation", "y"), ("Stopping at every hard word", "n"), ("Re-reading aloud", "y")]),
        ("act", "Read aloud", "Read a text about a tourist site aloud.", ["Preview the text.", "Read in phrases.", "Pause at punctuation.", "Read again with expression."])],
  rev=("ul", "How can we read more fluently?", ["<b>Preview</b> the text.", "Read in <b>phrases</b> and pause at punctuation.", "Show <b>feeling</b>; re-read often."], True),
  ex=("Give two ways of improving fluency. (2 marks)", "Previewing and re-reading aloud."),
  quiz=[("m", "Previewing means:", "looking at the text before reading", ["burning the text", "skipping the text", "copying the text"]), ("m", "We pause at:", "punctuation", ["pictures", "numbers", "page edges"]), ("t", "Re-reading aloud improves fluency.", True)]),
 dict(name="Sentences: The Imperative",
  beats=[("An imperative sentence gives a command, an instruction, a request or advice. It usually has no subject (you is understood) and begins with a verb in its base form: Visit the museum. Take a photo. Please keep to the path. Do not litter. Let us go.", "Imperative"	, ["command or instruction", "begins with a base verb", "you is understood", "do not + verb to forbid"]),
         ("Use imperatives in signs, directions, recipes and guides: Turn left at the gate. Buy tickets here. Do not feed the animals. Add please to be polite. Write instructions for tourists visiting a national park, using clear imperatives in order.", "In use", ["signs and directions", "turn left at the gate", "do not feed the animals", "add please to be polite"])],
  prac=[("sort", "Is the sentence imperative?", [("y", "Imperative"), ("n", "Not imperative")], [("Close the gate.", "y"), ("The gate is closed.", "n"), ("Do not litter.", "y"), ("Is the gate open?", "n"), ("Please wait here.", "y")]),
        ("act", "Tourist guide", "Write six imperative instructions for visitors to a park.", ["Start each with a verb.", "Include a Do not sentence.", "Add please where polite.", "Read them out."])],
  rev=("ul", "When do we use the imperative?", ["To give <b>commands</b>, instructions, requests and advice.", "It begins with a <b>base verb</b>.", "Forbid with <b>Do not</b>."], True),
  ex=("Write an imperative sentence. (1 mark)", "Close the gate."),
  quiz=[("m", "An imperative begins with:", "a verb", ["a noun", "an adjective", "a number"]), ("m", "Which is imperative?", "Take a photo.", ["I took a photo.", "Did you take a photo?", "A photo was taken."]), ("t", "Do not litter is an imperative.", True)]),
 dict(name="Intensive Reading: Poems about Places",
  beats=[("Poets describe places such as mountains, lakes and cities to show their beauty and importance. Read a poem about a tourist attraction and identify the persona, the subject, the tone and the feelings. Look for imagery, comparisons and sound devices.", "Poems about places", ["persona and subject", "tone and feelings", "imagery", "comparisons and sounds"]),
         ("Explain why the poet uses certain words, how the poem is arranged in stanzas and what message it gives, such as the need to protect the site. Read the poem aloud with feeling, answer questions about it and write a short poem about a place you love.", "Interpreting"	, ["why those words?", "stanzas and arrangement", "the message", "write your own poem"])],
  prac=[("match", "Match the poetry term to its meaning", [("Imagery", "Words that create pictures"), ("Tone", "The attitude of the poet"), ("Simile", "A comparison using like or as"), ("Stanza", "A group of lines")]),
        ("act", "Place poem", "Write a short poem about a place you love.", ["Choose a place.", "Use two images.", "Use one simile.", "Read it aloud."])],
  rev=("ul", "How do poems describe places?", ["They use <b>imagery</b> and comparisons.", "The <b>persona</b> shows feelings and tone.", "The poem gives a <b>message</b>, such as protecting the place."], True),
  ex=("What is imagery? (1 mark)", "Words that create pictures in the mind."),
  quiz=[("m", "A simile uses:", "like or as", ["because", "if", "but"]), ("m", "A stanza is a:", "group of lines", ["single word", "title", "page"]), ("t", "Poets can describe places.", True)]),
 dict(name="Emails",
  beats=[("An email is a message sent electronically. Parts: the To field (recipient), the Cc field (copy), the subject line (the topic in a few words), the greeting, the message body, the closing and your name. Attach files if needed and say so in the message.", "Parts of an email", ["To and Cc", "subject line", "greeting and body", "closing and name"]),
         ("Write clearly and politely. Use a formal tone for official emails (Dear Sir or Madam; Yours faithfully) and a friendly tone for friends. Keep it short, check spelling, avoid capital letters for whole words (it looks like shouting) and follow netiquette. Write an email inviting a friend to visit a tourist site.", "Writing well", ["formal or friendly tone", "short and clear", "check spelling", "follow netiquette"])],
  prac=[("order", "Put the parts of an email in order", ["To", "Subject line", "Greeting", "Body", "Closing and name"]),
        ("act", "Write an email", "Write an email to invite a friend to a tourist site.", ["Fill in To and Subject.", "Write a greeting.", "Write the message.", "Close politely."])],
  rev=("ul", "Why do we write emails?", ["To send <b>messages</b> quickly.", "Parts: To, Cc, <b>subject</b>, greeting, body, closing.", "Be clear and polite; follow <b>netiquette</b>."], True),
  ex=("What is a subject line? (1 mark)", "A short title that tells what the email is about."),
  quiz=[("m", "The subject line tells:", "what the email is about", ["who the sender is", "the date", "the length"]), ("m", "Writing in all capitals looks like:", "shouting", ["whispering", "singing", "reading"]), ("t", "Emails can have attachments.", True)]),
]
GAME = [("A report of recent events", "news"), ("A sentence that gives a command", "imperative"), ("A place people visit for interest", "tourist attraction"), ("A message sent electronically", "email")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
