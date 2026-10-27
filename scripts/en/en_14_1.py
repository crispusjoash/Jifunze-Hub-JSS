"""English Grade 9: Theme 14 Sports: World Cup (Football)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "14-1", "Sports: World Cup (Football)"
KIQ = ["How does intonation change meaning in question tags?", "How do we summarise an argumentative text?", "How do we report what someone said?", "How does a play relate to real life?", "How do we write a descriptive composition?"]
OUT = [("a", "Use intonation correctly in question tags"), ("b", "Summarise an argumentative text"), ("c", "Change direct speech to indirect speech and back"), ("d", "Relate the events of a play to real life"), ("e", "Write a descriptive composition of 280 to 320 words")]
GLOSS = [("World Cup", "The international football tournament held every four years."), ("Intonation", "The rise and fall of the voice when speaking."), ("Question tag", "A short question added to a statement, such as isn't it?"), ("Summary", "A short account of the main points of a text."), ("Direct speech", "The exact words of a speaker, in quotation marks."),
         ("Indirect speech", "A report of what someone said, without the exact words."), ("Reporting verb", "A verb such as said, asked or told."), ("Descriptive writing", "Writing that creates a picture of a person, place or event.")]

T = [
 dict(name="Intonation: Question Tags",
  beats=[("A question tag is a short question added to the end of a statement: It is a great match, isn't it? A positive statement takes a negative tag; a negative statement takes a positive tag. Examples: They won, didn't they? He can't play, can he?", "Question tags", ["positive statement + negative tag", "negative statement + positive tag", "They won, didn't they?", "He can't play, can he?"]),
         ("Intonation changes the meaning. With a rising voice, the speaker is really asking and is not sure: You are coming, aren't you? With a falling voice, the speaker is almost sure and wants agreement: It was a great goal, wasn't it? Listen to a football commentary and notice the tags.", "Rising and falling", ["rising: a real question", "falling: seeking agreement", "listen to commentary", "practise both"])],
  prac=[("match", "Complete with the tag", [("It is a great match, ___?", "isn't it"), ("They won, ___?", "didn't they"), ("He can't play, ___?", "can he"), ("You aren't tired, ___?", "are you")]),
        ("sort", "Does the voice rise or fall?", [("r", "Rising (real question)"), ("f", "Falling (seeking agreement)")], [("You are coming, aren't you? (not sure)", "r"), ("Wasn't that a great goal? (sure)", "f"), ("He plays tomorrow, doesn't he? (checking)", "r"), ("It's a fine game, isn't it? (sure)", "f")])],
  rev=("ul", "How does intonation change meaning in question tags?", ["Positive statement takes a <b>negative tag</b>; negative takes a <b>positive tag</b>.", "<b>Rising</b> voice: a real question.", "<b>Falling</b> voice: seeking agreement."], True),
  ex=("Add a question tag: She plays well. (1 mark)", "Doesn't she?"),
  quiz=[("m", "He can't play, ___ he?", "can", ["can't", "does", "isn't"]), ("m", "A rising tone shows:", "a real question", ["anger", "agreement", "silence"]), ("t", "A positive statement takes a negative tag.", True)]),
 dict(name="Summarising: Argumentative Texts",
  beats=[("An argumentative text takes a position and supports it with reasons and evidence, for example Should football be played in all schools? To summarise it, find the writer's position (the claim), the main reasons and the conclusion. Leave out examples and repeated points.", "Argumentative text", ["the writer's position", "the main reasons", "the conclusion", "leave out examples"]),
         ("Steps: read the text twice, underline the claim and key reasons, write them in your own words in complete sentences and keep to the length required. A summary should be about a third of the original, accurate and objective, with no personal opinion.", "Summarising"	, ["read twice and underline", "own words, full sentences", "about one third", "no personal opinion"])],
  prac=[("order", "Put the steps of summarising in order", ["Read the text twice", "Underline the claim and reasons", "Write them in your own words", "Check the length", "Read your summary"]),
        ("act", "Summarise", "Summarise an argumentative text about school sports.", ["Find the claim.", "List the reasons.", "Write the summary.", "Check the length."])],
  rev=("ul", "How do we summarise an argumentative text?", ["Find the <b>claim</b>, the <b>reasons</b> and the conclusion.", "Use your <b>own words</b>; leave out examples.", "Keep it about <b>one third</b> and objective."], True),
  ex=("What is a summary? (1 mark)", "A short account of the main points."),
  quiz=[("m", "A summary should have:", "main points only", ["every detail", "your opinion", "new ideas"]), ("m", "The claim is the writer's:", "position", ["address", "date", "title"]), ("t", "We summarise in our own words.", True)]),
 dict(name="Direct and Indirect Speech",
  beats=[("Direct speech gives the exact words in quotation marks: He said, \"I am playing in the final.\" Indirect speech reports what was said without quoting: He said that he was playing in the final. We drop the quotation marks and use that.", "Two kinds of speech", ["direct: exact words", "indirect: a report", "drop quotation marks", "use that"]),
         ("Changes in indirect speech: pronouns change (I → he), tenses move back (am → was; will → would; plays → played), and time words change (today → that day; tomorrow → the next day). Questions become statements: He asked, \"Are you ready?\" → He asked if I was ready.", "The changes", ["pronouns: I → he", "tense moves back: is → was", "today → that day", "questions: asked if"])],
  prac=[("match", "Change to indirect speech", [("\"I am ready,\" he said.", "He said that he was ready."), ("\"We will win,\" they said.", "They said that they would win."), ("\"I play today,\" she said.", "She said that she played that day."), ("\"Are you tired?\" he asked.", "He asked if I was tired.")]),
        ("sort", "Direct or indirect speech?", [("d", "Direct"), ("i", "Indirect")], [("He said, \"I am tired.\"", "d"), ("He said that he was tired.", "i"), ("She asked, \"Who won?\"", "d"), ("She asked who had won.", "i")])],
  rev=("tb", "How do we report what someone said?", ["Direct", "Indirect"], [["\"I am ready.\"", "He said that he was ready."], ["\"We will win.\"", "They said that they would win."], ["today", "that day"], ["tomorrow", "the next day"]], True),
  ex=("Change to indirect speech: She said, \"I like football.\" (2 marks)", "She said that she liked football."),
  quiz=[("m", "In indirect speech will becomes:", "would", ["will", "shall", "is"]), ("m", "Today becomes:", "that day", ["tomorrow", "yesterday", "now"]), ("t", "Indirect speech has no quotation marks.", True)]),
 dict(name="Intensive Reading: Play and Real Life",
  beats=[("A play often reflects real life. Characters face problems we know: unfairness, rivalry, teamwork, courage. Read a grade-appropriate play and match events to real situations, such as a match in which fair play and sportsmanship matter.", "Plays and real life", ["characters face real problems", "rivalry and teamwork", "fair play and sportsmanship", "match events to life"]),
         ("Identify the characters, setting, plot, theme and style. Then discuss: What would I do in this situation? How is the world of the play like or unlike ours? What lessons from the play apply to sports and to everyday life? Write a short reflection with examples from the text.", "Discussing"	, ["characters, setting, plot, theme", "what would I do?", "like or unlike our world", "reflection with evidence"])],
  prac=[("match", "Match the event in a play to the real-life lesson", [("A team shares the ball", "Teamwork wins"), ("A player cheats and is punished", "Fair play matters"), ("A player helps a rival", "Sportsmanship"), ("A coach trains hard", "Practice leads to success")]),
        ("act", "Reflection", "Write a short reflection relating a play to real life.", ["Choose a scene.", "Say what happens.", "Relate it to real life.", "Give a lesson."])],
  rev=("ul", "How does a play relate to real life?", ["Characters face <b>real problems</b>.", "Themes: <b>teamwork</b>, fair play, courage.", "We apply the <b>lessons</b> to our lives."], True),
  ex=("Give one real-life lesson from a sports play. (1 mark)", "Teamwork wins."),
  quiz=[("m", "Sportsmanship means:", "playing fairly and respecting others", ["cheating", "shouting", "quitting"]), ("m", "A theme is the:", "central message", ["stage", "cover", "price"]), ("t", "Plays can reflect real life.", True)]),
 dict(name="Descriptive Writing (280 to 320 words)",
  beats=[("Descriptive writing paints a picture of a person, place or event. A good description uses the five senses, vivid adjectives, strong verbs, similes and metaphors. For example, describe the atmosphere in a stadium during a World Cup match: roaring crowds, waving flags, the smell of food.", "Painting a picture", ["use the five senses", "vivid adjectives", "strong verbs", "similes and metaphors"]),
         ("Plan: introduction (place and time), body paragraphs (sights, sounds, smells, people, action) and conclusion (feelings). Aim for 280 to 320 words. Use the present or past tense consistently, and vary sentence length. Revise and edit, then count your words and correct errors.", "Planning 280 to 320 words", ["introduction: place and time", "body: senses and action", "conclusion: feelings", "count your words"])],
  prac=[("order", "Put the plan in order", ["Introduction: place and time", "Sights and sounds", "Smells and people", "The action", "Conclusion: feelings"]),
        ("act", "Describe a match", "Write 280 to 320 words describing a football match.", ["Plan with a mind map.", "Use all five senses.", "Include a simile.", "Edit and count words."])],
  rev=("ul", "How do we write a descriptive composition?", ["Use the <b>five senses</b> and vivid language.", "<b>Introduction</b>, body and <b>conclusion</b>.", "Aim for <b>280 to 320 words</b>; revise and edit."], True),
  ex=("Name two features of descriptive writing. (2 marks)", "Vivid adjectives and similes."),
  quiz=[("m", "Descriptive writing uses:", "the five senses", ["only numbers", "only dates", "only rules"]), ("m", "A simile compares with:", "like or as", ["because", "but", "or"]), ("t", "We should count our words and edit.", True)]),
]
GAME = [("The rise and fall of the voice", "intonation"), ("A short question after a statement", "question tag"), ("The exact words of a speaker", "direct speech"), ("A short account of main points", "summary")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
