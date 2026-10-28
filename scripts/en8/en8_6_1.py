"""English Grade 8: Theme 6 Rehabilitation"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Rehabilitation"
KIQ = ["How do we disagree politely?", "How can we read a poem fluently?", "How do adverbs describe actions?", "How do we find the main idea of a story?", "Why is correct spelling important?"]
OUT = [("a", "Disagree politely in a conversation"), ("b", "Read a poem fluently with expression"), ("c", "Use adverbs of manner, time and place correctly"), ("d", "Identify the main idea in a class reader"), ("e", "Spell commonly misspelt words correctly")]
GLOSS = [("Rehabilitation", "Helping a person to recover and return to a normal life."), ("Disagree politely", "To say you hold a different view while staying respectful."), ("Fluency", "Reading smoothly, accurately and with expression."), ("Adverb", "A word that tells how, when, where or how often something is done."), ("Main idea", "The most important point of a text."),
         ("Misspelt", "Spelt wrongly."), ("Mnemonic", "A memory aid for remembering something, such as a spelling."), ("Rhythm", "The beat of a poem when read aloud.")]

T = [
 dict(name="Conversational Skills: Disagreeing Politely",
  beats=[("People often hold different views. We can disagree politely by listening first, acknowledging the other person's point, and then giving our own view with reasons. Useful phrases: I see your point, but... I understand what you mean; however... May I suggest another view? Respectfully, I think...", "Polite disagreement", ["listen first", "acknowledge the other point", "give your view with reasons", "I see your point, but..."]),
         ("Avoid shouting, interrupting, insulting or saying You are wrong. Keep a calm voice, look at the speaker and stay open to change your mind. Practise by discussing rehabilitation, for example whether young offenders should be sent to rehabilitation centres, taking turns and agreeing on points where you can.", "What to avoid and how to practise", ["no shouting or interrupting", "no insults", "calm voice; eye contact", "agree where you can"])],
  prac=[("sort", "Is it a polite way to disagree?", [("p", "Polite"), ("r", "Rude")], [("I see your point, but I think differently.", "p"), ("You are wrong!", "r"), ("May I suggest another view?", "p"), ("That is a stupid idea.", "r"), ("I understand; however, I believe...", "p")]),
        ("act", "Polite debate", "Hold a short discussion where each side disagrees politely.", ["Choose a topic.", "Take turns to speak.", "Use polite phrases.", "Say where you agree."])],
  rev=("ul", "How do we disagree politely?", ["<b>Listen</b> and acknowledge the other view.", "Give your view with <b>reasons</b>: I see your point, but...", "No shouting, interrupting or <b>insults</b>."], True),
  ex=("Give one polite phrase for disagreeing. (1 mark)", "I see your point, but I think differently."),
  quiz=[("m", "A polite way to disagree is:", "I see your point, but...", ["You are wrong!", "Be quiet!", "That is silly."]), ("m", "Before disagreeing we should:", "listen", ["interrupt", "shout", "leave"]), ("t", "We can agree on some points even when we disagree on others.", True)]),
 dict(name="Reading Fluency: Poem",
  beats=[("Fluent reading is smooth, accurate and expressive. When you read a poem aloud, pay attention to rhythm, rhyme, punctuation and feeling. Preview the poem first: read the title, look at the stanzas and read the lines silently once.", "Reading a poem fluently", ["smooth and accurate", "rhythm and rhyme", "pause at punctuation", "preview first"]),
         ("Read in phrases, not word by word. Pause at commas, stop at full stops and let your voice rise at questions. Show feeling with your voice: gentle for calm lines, strong for urgent ones. Re-read the poem several times and record yourself to improve.", "Improving", ["read in phrases", "pause at punctuation", "voice shows feeling", "re-read and record"])],
  prac=[("order", "Put the steps for reading a poem fluently in order", ["Read the title", "Read the poem silently", "Read aloud slowly", "Add expression", "Re-read and improve"]),
        ("act", "Read aloud", "Read a poem aloud three times.", ["Read slowly.", "Pause at punctuation.", "Add feeling.", "Get feedback."])],
  rev=("ul", "How can we read a poem fluently?", ["<b>Preview</b> the poem.", "Read in <b>phrases</b> and pause at punctuation.", "Show <b>feeling</b> and re-read several times."], True),
  ex=("Name two features of fluent reading. (2 marks)", "Accuracy and expression."),
  quiz=[("m", "Fluent reading is:", "smooth and expressive", ["slow and broken", "silent", "very fast only"]), ("m", "At a full stop we:", "stop", ["jump", "skip a page", "shout"]), ("t", "Re-reading improves fluency.", True)]),
 dict(name="Adverbs",
  beats=[("An adverb tells us more about a verb, an adjective or another adverb. Adverbs of manner say how: slowly, carefully, well. Adverbs of time say when: yesterday, soon, now. Adverbs of place say where: here, there, outside. Adverbs of frequency say how often: always, never, often.", "Kinds of adverbs", ["manner: slowly, carefully", "time: yesterday, soon, now", "place: here, there, outside", "frequency: always, never, often"]),
         ("Many adverbs of manner are formed by adding -ly to an adjective: quick, quickly; careful, carefully. Some are irregular: good, well; fast, fast. Place the adverb after the verb or at the start or end: The patient walked slowly. Yesterday he exercised. He exercises daily.", "Forming and placing them", ["adjective + ly: quickly", "irregular: good, well", "after the verb", "at the start or end"])],
  prac=[("sort", "Which kind of adverb?", [("m", "Manner"), ("t", "Time"), ("p", "Place")], [("slowly", "m"), ("yesterday", "t"), ("outside", "p"), ("carefully", "m"), ("soon", "t"), ("here", "p")]),
        ("match", "Change the adjective to an adverb", [("quick", "quickly"), ("careful", "carefully"), ("good", "well"), ("happy", "happily")])],
  rev=("tb", "How do adverbs describe actions?", ["Kind", "Examples"], [["Manner", "slowly, carefully, well"], ["Time", "yesterday, soon, now"], ["Place", "here, there, outside"], ["Frequency", "always, never, often"]], True),
  ex=("Give the adverb from careful. (1 mark)", "Carefully."),
  quiz=[("m", "An adverb of place is:", "outside", ["yesterday", "slowly", "often"]), ("m", "The adverb of good is:", "well", ["goodly", "gooder", "best"]), ("t", "Adverbs can describe verbs.", True)]),
 dict(name="Class Reader: Main Idea",
  beats=[("The main idea of a story or a part of it is the most important point the writer makes. Supporting details explain or prove it. To find the main idea, read the section, ask What is this mostly about? and look at the first and last sentences, which often state it.", "Finding the main idea", ["the most important point", "details support it", "ask: what is it mostly about?", "first and last sentences"]),
         ("Distinguish the main idea from details: Rehabilitation helps people to change is a main idea; The centre has twelve rooms is a detail. State the main idea in one sentence of your own, and list two details that support it. Summarise each chapter of your class reader this way.", "Main idea and details", ["main idea vs detail", "state it in one sentence", "list supporting details", "summarise each chapter"])],
  prac=[("sort", "Is it a main idea or a detail?", [("m", "Main idea"), ("d", "Detail")], [("Rehabilitation helps people to change", "m"), ("The centre has twelve rooms", "d"), ("Everyone deserves a second chance", "m"), ("It opened in 2010", "d")]),
        ("act", "Find the main idea", "Choose a chapter from your class reader and state its main idea.", ["Read the chapter.", "Ask what it is mostly about.", "Write the main idea.", "List two details."])],
  rev=("ul", "How do we find the main idea of a story?", ["It is the <b>most important point</b>.", "Check the <b>first and last</b> sentences.", "<b>Details</b> support the main idea."], True),
  ex=("What is a main idea? (1 mark)", "The most important point of a text."),
  quiz=[("m", "Details:", "support the main idea", ["replace it", "are the title", "are not needed"]), ("m", "The main idea is often in the:", "first or last sentence", ["picture only", "page number", "margin"]), ("t", "We can summarise a chapter with its main idea.", True)]),
 dict(name="Commonly Misspelt Words",
  beats=[("Many words are commonly misspelt: receive (i before e except after c), separate (there is a rat in separate), necessary (one collar, two sleeves), definitely, tomorrow, environment, government, library, February and recommend. Learn them by looking, saying, covering, writing and checking.", "Tricky words", ["receive; separate", "necessary; definitely", "tomorrow; environment", "government; library; February"]),
         ("Memory aids called mnemonics help: There is a rat in separate. A piece of pie. Also notice double letters (address, success, committee) and silent letters (knowledge, island, Wednesday). Keep a personal list of words you misspell, test yourself weekly and check spelling in a dictionary.", "Memory aids", ["mnemonic: a rat in separate", "double letters: address, success", "silent letters: knowledge, island", "keep and test a personal list"])],
  prac=[("sort", "Is the spelling correct?", [("y", "Correct"), ("n", "Wrong")], [("receive", "y"), ("recieve", "n"), ("separate", "y"), ("seperate", "n"), ("necessary", "y"), ("neccessary", "n")]),
        ("act", "Spelling list", "Make a list of ten words you often misspell and test a partner.", ["List ten words.", "Add a memory aid.", "Test your partner.", "Check in a dictionary."])],
  rev=("ul", "Why is correct spelling important?", ["It makes writing <b>clear</b> and professional.", "Learn tricky words: receive, separate, necessary, definitely.", "Use <b>mnemonics</b> and a personal word list."], True),
  ex=("Spell the word that has a rat in the middle. (1 mark)", "Separate."),
  quiz=[("m", "The correct spelling is:", "necessary", ["neccessary", "necesary", "nessessary"]), ("m", "A mnemonic is:", "a memory aid", ["a mistake", "a dictionary", "a poem"]), ("t", "Silent letters can make words hard to spell.", True)]),
]
GAME = [("Helping a person to recover", "rehabilitation"), ("Reading smoothly with expression", "fluency"), ("A word that tells how an action is done", "adverb"), ("A memory aid", "mnemonic")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
