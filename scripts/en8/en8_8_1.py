"""English Grade 8: Theme 8 Tourism: Domestic"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "8-1", "Tourism: Domestic"
KIQ = ["Why do communities tell myths?", "How do poems express feelings and ideas?", "How do prepositions link words?", "How do poets use language to create meaning?", "How can we assess our own composition?"]
OUT = [("a", "Narrate and respond to myths"), ("b", "Interpret a poem"), ("c", "Use simple prepositions correctly"), ("d", "Analyse poetic devices"), ("e", "Assess your own composition")]
GLOSS = [("Domestic tourism", "Travelling for leisure within your own country."), ("Myth", "A traditional story that explains the origin of things, such as why a mountain exists."), ("Oral narrative", "A story told by speaking rather than writing."), ("Preposition", "A word that shows the relation of a noun or pronoun to another word."), ("Simile", "A comparison using like or as."),
         ("Metaphor", "A comparison saying one thing is another."), ("Checklist", "A list of points used to check work."), ("Self-assessment", "Judging your own work against set points.")]

T = [
 dict(name="Oral Narratives: Myths",
  beats=[("A myth is a traditional story that explains the origin of something, such as a mountain, a lake or the first people. Many Kenyan communities have myths about places that tourists visit, for example Mount Kenya, home of the god Ngai in Kikuyu tradition, or Lake Victoria.", "What is a myth?", ["a traditional story of origins", "explains mountains, lakes, people", "Mount Kenya and Ngai", "part of oral literature"]),
         ("To narrate a myth, introduce the setting, tell the events in order, use your voice, gestures and facial expression, and end with the lesson or explanation. Listeners respond by asking questions and saying what the myth explains. Myths promote culture and attract domestic tourists to cultural sites.", "Narrating a myth", ["introduce the setting", "events in order", "voice and gestures", "end with the explanation"])],
  prac=[("order", "Put the narration of a myth in order", ["Introduce the setting and characters", "Tell the main events in order", "Use voice and gestures", "End with what the myth explains"]),
        ("act", "Tell a myth", "Tell a myth about a place in your region.", ["Choose a place.", "Plan the events.", "Narrate with expression.", "Say what it explains."])],
  rev=("ul", "Why do communities tell myths?", ["A myth <b>explains the origin</b> of things.", "It passes on <b>culture</b> and values.", "Narrate with <b>setting</b>, ordered events and expression."], True),
  ex=("What is a myth? (1 mark)", "A traditional story that explains the origin of something."),
  quiz=[("m", "A myth explains:", "the origin of things", ["the weather forecast", "bus times", "prices"]), ("m", "An oral narrative is:", "told by speaking", ["only printed", "only drawn", "only sung"]), ("t", "Myths pass on culture.", True)]),
 dict(name="Intensive Reading: Poem",
  beats=[("A poem expresses feelings and ideas in a few well-chosen words. To read a poem intensively, read it aloud several times, find the topic and the speaker, notice the tone and mood, and look at the structure: lines, stanzas and rhyme.", "Reading a poem", ["topic and speaker", "tone and mood", "lines, stanzas, rhyme", "read aloud several times"]),
         ("Then pick out words that create pictures, work out what the poem is saying line by line and state its message in your own words. A poem about a trip to the coast may express joy in nature. Say how the poet's words make you feel, and give a line as evidence.", "Understanding it", ["picture words", "meaning line by line", "state the message", "give a line as evidence"])],
  prac=[("match", "Match the term to its meaning", [("Stanza", "A group of lines"), ("Speaker", "The voice in the poem"), ("Tone", "The attitude of the poet"), ("Mood", "The feeling a poem creates")]),
        ("act", "Study a poem", "Read a poem and write its message.", ["Read aloud twice.", "Find the speaker.", "Find two picture words.", "Write the message."])],
  rev=("ul", "How do poems express feelings and ideas?", ["Through <b>tone</b>, mood and imagery.", "Through <b>structure</b>: lines, stanzas and rhyme.", "The reader finds the <b>message</b> using evidence."], True),
  ex=("What is a stanza? (1 mark)", "A group of lines in a poem."),
  quiz=[("m", "The speaker of a poem is:", "the voice in the poem", ["the printer", "the reader", "the title"]), ("m", "Mood is:", "the feeling created", ["the author's age", "the rhyme", "the page"]), ("t", "A poem can express feelings.", True)]),
 dict(name="Simple Prepositions",
  beats=[("A preposition shows the relation between a noun or pronoun and another word. Prepositions of place: in, on, at, under, beside, between, behind, near. Prepositions of time: at, on, in, before, after, during, since. Prepositions of direction: to, from, into, across, through, towards.", "Kinds of prepositions", ["place: in, on, under, near", "time: at, on, in, before, after", "direction: to, from, across", "link nouns to other words"]),
         ("Use them correctly. At with a time (at 9 o'clock), on with a day (on Monday), in with months, years and parts of the day (in May, in the morning). We travel to the coast, stay in a hotel, walk along the beach and sit under a tree. The wrong preposition changes the meaning.", "Using them correctly", ["at 9 o'clock; on Monday; in May", "travel to the coast", "stay in a hotel", "wrong preposition changes meaning"])],
  prac=[("match", "Complete with the right preposition", [("We arrived ___ 9 o'clock.", "at"), ("The festival is ___ Saturday.", "on"), ("It rains ___ April.", "in"), ("The hotel is ___ the lake.", "near")]),
        ("sort", "Is it a preposition of place or time?", [("p", "Place"), ("t", "Time")], [("under", "p"), ("before", "t"), ("beside", "p"), ("after", "t"), ("between", "p"), ("during", "t")])],
  rev=("tb", "How do prepositions link words?", ["Kind", "Examples"], [["Place", "in, on, under, beside, near"], ["Time", "at, on, in, before, after"], ["Direction", "to, from, into, across, through"]], True),
  ex=("Choose: She was born (in / on) May. (1 mark)", "In."),
  quiz=[("m", "We use on with:", "days", ["months", "years", "seasons only"]), ("m", "A preposition of time is:", "after", ["under", "beside", "near"]), ("t", "A preposition links a noun to another word.", True)]),
 dict(name="Intensive Reading: Poetry Devices",
  beats=[("Poets use devices to create meaning. A simile compares using like or as: The waterfall is like a white curtain. A metaphor says one thing is another: The beach is a golden carpet. Personification gives human qualities to things: The waves whispered to the shore.", "Comparisons", ["simile: like or as", "metaphor: is another thing", "personification: human qualities", "make pictures in the mind"]),
         ("Other devices are alliteration (repeating beginning sounds: soft sand sparkled), repetition, onomatopoeia (sound words: splash, buzz) and rhyme. For each device you find, name it, quote it and say what it adds. Use devices in your own poem about a place you visited.", "More devices", ["alliteration: soft sand sparkled", "onomatopoeia: splash, buzz", "name, quote, explain", "use them in your own poem"])],
  prac=[("sort", "Which device is it?", [("s", "Simile"), ("m", "Metaphor"), ("p", "Personification")], [("The lake is as calm as glass.", "s"), ("The beach is a golden carpet.", "m"), ("The wind sang a song.", "p"), ("Her smile was like sunshine.", "s"), ("Time is a thief.", "m"), ("The sun smiled down.", "p")]),
        ("act", "Write with devices", "Write four lines on a place you visited using a simile and a metaphor.", ["Choose a place.", "Write a simile.", "Write a metaphor.", "Read it aloud."])],
  rev=("tb", "How do poets use language to create meaning?", ["Device", "Example"], [["Simile", "calm as glass"], ["Metaphor", "the beach is a golden carpet"], ["Personification", "the wind sang"], ["Alliteration", "soft sand sparkled"], ["Onomatopoeia", "splash, buzz"]], True),
  ex=("Give an example of a simile. (1 mark)", "As calm as glass."),
  quiz=[("m", "A simile uses:", "like or as", ["because", "but", "if"]), ("m", "Splash is:", "onomatopoeia", ["a simile", "a metaphor", "a rhyme"]), ("t", "Personification gives human qualities to things.", True)]),
 dict(name="Composition: Self-Assessment",
  beats=[("Self-assessment is checking your own work against a list of points. A good composition has a clear introduction, a developed body and a conclusion; stays on the topic; uses correct spelling, punctuation and grammar; has varied sentences and interesting words; and is neatly presented.", "Features of a good composition", ["introduction, body, conclusion", "stays on the topic", "correct spelling and grammar", "varied sentences; neat"]),
         ("Use a checklist: Does it have a title? Are paragraphs indented? Is the story in order? Are there describing words? Have I checked spelling and punctuation? Mark what is good, note what to improve and rewrite. Write a composition on a domestic trip, then assess it yourself and swap with a partner.", "Using a checklist", ["title and paragraphs", "events in order", "describing words", "check spelling and punctuation; improve"])],
  prac=[("sort", "Is it a feature of a good composition?", [("y", "Feature"), ("n", "Not a feature")], [("A clear introduction", "y"), ("Off the topic", "n"), ("Correct spelling", "y"), ("No paragraphs", "n"), ("Neat presentation", "y")]),
        ("act", "Self-assess", "Write a short composition about a trip and assess it with a checklist.", ["Write the composition.", "Tick each point.", "List two improvements.", "Rewrite one paragraph."])],
  rev=("ul", "How can we assess our own composition?", ["Check the <b>introduction</b>, body and conclusion.", "Check <b>spelling</b>, punctuation and neatness.", "Use a <b>checklist</b> and then improve."], True),
  ex=("Give two things to check in a composition. (2 marks)", "Spelling and paragraphs."),
  quiz=[("m", "A composition ends with a:", "conclusion", ["title", "heading", "stanza"]), ("m", "Self-assessment means:", "checking your own work", ["copying", "ignoring work", "burning work"]), ("t", "A checklist helps us to improve.", True)]),
]
GAME = [("Travel for leisure within your country", "domestic tourism"), ("A traditional story of origins", "myth"), ("A comparison using like or as", "simile"), ("A word showing relation to another", "preposition")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
