"""English Grade 9: Theme 6 Leisure Time"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Leisure Time"
KIQ = ["How do we negotiate politely?", "How can we improve our reading fluency?", "How do adverbs show degrees of comparison?", "What can we learn from reading a play?", "Why is correct spelling important?"]
OUT = [("a", "Use negotiation skills in conversation"), ("b", "Read fluently with speed, accuracy and expression"), ("c", "Use the comparison of adverbs correctly"), ("d", "Read and interpret an excerpt of a play"), ("e", "Spell words with double consonants and silent letters correctly")]
GLOSS = [("Negotiation", "Talking to reach an agreement that both sides accept."), ("Compromise", "An agreement in which each side gives up something."), ("Fluency", "Reading smoothly and accurately with expression."), ("Adverb", "A word that tells how, when, where or how often something is done."), ("Comparative", "The form that compares two things, such as faster."),
         ("Superlative", "The form that compares three or more things, such as fastest."), ("Silent letter", "A letter that is written but not pronounced, such as k in knee."), ("Double consonant", "Two of the same consonant together, such as tt in letter.")]

T = [
 dict(name="Conversational Skills: Negotiation",
  beats=[("Negotiation is talking to reach an agreement that suits both sides. For example, friends may negotiate which leisure activity to do on Saturday. Good negotiators listen, state their needs clearly, stay calm and look for a compromise, where each side gives up something.", "Negotiating", ["listen to the other side", "state your needs clearly", "stay calm and polite", "find a compromise"]),
         ("Useful phrases: I understand your point, but... How about if we...? Could we agree to...? What if we do both? Avoid shouting, interrupting or insisting. Practise a negotiation in pairs and notice the body language: eye contact, a calm voice and an open posture.", "Useful language", ["I understand, but...", "How about if we...?", "avoid shouting and interrupting", "calm voice, eye contact"])],
  prac=[("sort", "Is it good negotiating behaviour?", [("g", "Good"), ("b", "Not good")], [("Listening to the other person", "g"), ("Shouting", "b"), ("Suggesting a compromise", "g"), ("Insisting on your way", "b"), ("Staying calm", "g")]),
        ("act", "Negotiate", "Negotiate in pairs how to spend your leisure time.", ["State what you want.", "Listen to your partner.", "Suggest a compromise.", "Agree on one plan."])],
  rev=("ul", "How do we negotiate politely?", ["<b>Listen</b> and state your needs clearly.", "Stay <b>calm</b> and polite.", "Look for a <b>compromise</b>.", "Use phrases like How about if we...?"], True),
  ex=("What is a compromise? (2 marks)", "An agreement where each side gives something up."),
  quiz=[("m", "Negotiation aims to:", "reach agreement", ["win a fight", "stop talking", "leave"]), ("m", "A compromise means:", "each side gives something up", ["only one side wins", "no one agrees", "everyone shouts"]), ("t", "Good negotiators listen.", True)]),
 dict(name="Reading Fluency",
  beats=[("Fluent reading has three parts: speed (a steady pace), accuracy (reading words correctly) and expression (using voice to show meaning). Preview a text by reading the title, headings and first lines. Do not stop at every difficult word; read ahead and use the context.", "Fluent reading", ["speed: a steady pace", "accuracy: correct words", "expression: voice shows meaning", "preview before reading"]),
         ("To improve, read aloud daily, re-read the same text, use your finger or a marker, group words into phrases and pay attention to punctuation. Pause at commas and stop at full stops. Time yourself and record words per minute to see your progress.", "Improving", ["read aloud daily", "re-read texts", "read in phrases", "pause at punctuation"])],
  prac=[("order", "Put the steps for improving fluency in order", ["Preview the text", "Read it aloud", "Re-read for accuracy", "Add expression", "Time yourself"]),
        ("act", "Fluency practice", "Practise reading a short passage three times.", ["Read slowly and accurately.", "Read again with expression.", "Time the third reading.", "Compare your times."])],
  rev=("ul", "How can we improve our reading fluency?", ["Aim for <b>speed</b>, <b>accuracy</b> and <b>expression</b>.", "<b>Preview</b> and re-read texts.", "Pay attention to <b>punctuation</b>."], True),
  ex=("Name two parts of fluent reading. (2 marks)", "Accuracy and expression."),
  quiz=[("m", "Fluency includes:", "accuracy and expression", ["only speed", "silence", "guessing"]), ("m", "At a full stop we:", "stop", ["jump", "sing", "skip the page"]), ("t", "Re-reading helps fluency.", True)]),
 dict(name="Comparison of Adverbs",
  beats=[("Adverbs describe verbs and can be compared. The positive degree describes one action: She runs fast. The comparative compares two: She runs faster than he does. The superlative compares three or more: She runs the fastest in the team.", "Degrees of adverbs", ["positive: fast", "comparative: faster", "superlative: fastest", "than for two; the for many"]),
         ("Short adverbs add -er and -est: fast, faster, fastest; hard, harder, hardest. Longer adverbs use more and most: carefully, more carefully, most carefully. Irregular: well, better, best; badly, worse, worst. Use them to compare how people play in leisure activities.", "Forming them", ["short: -er, -est", "long: more, most", "well, better, best", "badly, worse, worst"])],
  prac=[("match", "Match the positive to the superlative", [("fast", "fastest"), ("well", "best"), ("carefully", "most carefully"), ("badly", "worst")]),
        ("sort", "Is the sentence correct?", [("y", "Correct"), ("n", "Wrong")], [("She sings better than me.", "y"), ("She sings more better than me.", "n"), ("He ran the fastest.", "y"), ("He ran the most fast.", "n")])],
  rev=("tb", "How do adverbs show degrees of comparison?", ["Positive", "Comparative", "Superlative"], [["fast", "faster", "fastest"], ["carefully", "more carefully", "most carefully"], ["well", "better", "best"]], True),
  ex=("Give the comparative of fast. (1 mark)", "Faster."),
  quiz=[("m", "The superlative of well is:", "best", ["better", "good", "wellest"]), ("m", "Comparative of carefully:", "more carefully", ["carefullier", "most carefully", "carefuller"]), ("t", "We use than when we compare two.", True)]),
 dict(name="Intensive Reading: Play",
  beats=[("Read an excerpt of a play and picture the action. Notice who is speaking, what they say, how they say it (stage directions) and what they feel. Outline the events and illustrate a scene with a drawing or a role-play to understand it better.", "Reading a play", ["who is speaking", "what and how they say it", "stage directions", "role-play the scene"]),
         ("Ask: What is the conflict? How do the characters react? What lesson is the playwright teaching? Relate the action to leisure and real life. Answer questions about the scene and discuss how you would stage it.", "Interpreting", ["find the conflict", "see how characters react", "find the lesson", "relate to real life"])],
  prac=[("match", "Match the question to what it asks about", [("Who is speaking?", "Character"), ("Where does it happen?", "Setting"), ("What is the problem?", "Conflict"), ("What is learnt?", "Theme")]),
        ("act", "Role-play", "Role-play a short scene from a play.", ["Choose roles.", "Read stage directions.", "Act the scene.", "Say what the scene teaches."])],
  rev=("ul", "What can we learn from reading a play?", ["Who speaks, what happens and the <b>conflict</b>.", "The <b>lesson</b> or theme.", "How the action relates to real life."], True),
  ex=("What is a conflict in a play? (1 mark)", "A problem or struggle between characters or ideas."),
  quiz=[("m", "Stage directions tell actors:", "how to act", ["the price", "the date", "the page"]), ("m", "A theme is a:", "lesson or message", ["page", "chair", "table"]), ("t", "Role-play helps us understand a scene.", True)]),
 dict(name="Mechanics of Writing: Spelling",
  beats=[("Some words have double consonants: letter, summer, happy, running, committee. Remember: after a short vowel in a stressed syllable, the consonant is often doubled when adding endings (run to running, stop to stopped). Make a list of tricky words and practise them.", "Double consonants", ["letter, summer, happy", "run → running", "stop → stopped", "make a list of tricky words"]),
         ("Silent letters are written but not heard: k in knife and knee, w in write and wrist, b in lamb and comb, g in gnat, h in hour, l in calm. Learn them by grouping words, saying them aloud, and writing them several times. Use a dictionary to check.", "Silent letters", ["k: knife, knee", "w: write, wrist", "b: lamb, comb", "h: hour; l: calm"])],
  prac=[("sort", "Does the word have a double consonant or a silent letter?", [("d", "Double consonant"), ("s", "Silent letter")], [("Letter", "d"), ("Knee", "s"), ("Summer", "d"), ("Write", "s"), ("Happy", "d"), ("Lamb", "s")]),
        ("act", "Spelling list", "Make a list of ten tricky words and test a partner.", ["Choose five double-consonant words.", "Choose five silent-letter words.", "Test your partner.", "Check in a dictionary."])],
  rev=("tb", "Why is correct spelling important?", ["Type", "Examples"], [["Double consonants", "letter, summer, happy, running"], ["Silent letters", "knee, write, lamb, hour"]], True),
  ex=("Write a word with a silent k. (1 mark)", "Knee."),
  quiz=[("m", "Which has a silent letter?", "knee", ["tent", "map", "sun"]), ("m", "Which has a double consonant?", "letter", ["pen", "dog", "tub"]), ("t", "A dictionary helps us check spelling.", True)]),
]
GAME = [("Talking to reach an agreement", "negotiation"), ("Reading smoothly with expression", "fluency"), ("The form that compares three or more", "superlative"), ("A letter that is written but not said", "silent letter")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
