"""English Grade 8: Theme 2 Scientific Innovations"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Scientific Innovations"
KIQ = ["Why do we perform songs?", "What makes a poem enjoyable?", "How do collective nouns describe groups?", "How does setting affect a story?", "Why do we use punctuation marks?"]
OUT = [("a", "Perform songs with expression"), ("b", "Identify the features of simple poems"), ("c", "Use collective nouns correctly"), ("d", "Describe the setting of a class reader"), ("e", "Use punctuation marks correctly")]
GLOSS = [("Innovation", "A new idea, method or invention."), ("Song", "A piece of music with words that is sung."), ("Refrain", "A line or group of lines repeated in a song or poem."), ("Collective noun", "A noun naming a group, such as a herd or a team."), ("Setting", "The time and place of a story."), ("Punctuation", "Marks such as full stops and commas that make writing clear."), ("Apostrophe", "A mark (') showing possession or a missing letter."), ("Imagery", "Words that create pictures in the mind.")]

T = [
 dict(name="Oral Presentations: Songs",
  beats=[("A song is words set to music. It has a tune, rhythm and often a refrain, a line that repeats. Songs can tell stories, praise people or teach lessons, such as a song on a scientific innovation like the mobile phone or solar power.", "Parts of a song", ["words set to a tune", "rhythm and rhyme", "refrain: repeated line", "tell stories or teach"]),
         ("To perform a song, learn the words and tune, stand straight, breathe well, sing clearly and loudly enough, keep the rhythm and show the feeling with your face and gestures. Practise with a group, and listen to the audience's response. Compose a short song about an invention.", "Performing", ["learn words and tune", "clear voice; keep rhythm", "face and gestures show feeling", "practise with a group"])],
  prac=[("match", "Match the part of a song to its meaning", [("Refrain", "A line repeated in the song"), ("Tune", "The musical pattern"), ("Rhythm", "The beat of the song"), ("Verse", "A group of lines")]),
        ("act", "Compose a song", "Compose a four-line song about a scientific innovation.", ["Choose an invention.", "Write four rhyming lines.", "Add a refrain.", "Perform it."])],
  rev=("ul", "Why do we perform songs?", ["Songs <b>entertain</b>, teach and tell stories.", "A song has a <b>tune</b>, rhythm and often a <b>refrain</b>.", "Perform with a clear voice, rhythm and expression."], True),
  ex=("What is a refrain? (1 mark)", "A line or lines repeated in a song."),
  quiz=[("m", "A refrain is:", "a repeated line", ["a title", "a page", "a name"]), ("m", "When singing we should:", "sing clearly and keep rhythm", ["whisper", "shout", "stay silent"]), ("t", "Songs can teach lessons.", True)]),
 dict(name="Simple Poems",
  beats=[("A poem uses words in a special way to share feelings and ideas. A simple poem has lines grouped in stanzas. Its features include rhyme (words with matching end sounds), rhythm, repetition and imagery. Read poems aloud to enjoy their sound.", "Features of a poem", ["lines and stanzas", "rhyme: matching end sounds", "rhythm and repetition", "imagery: pictures in words"]),
         ("To study a poem, read it aloud several times, find the topic and the feelings, pick out rhyming words and repeated words, and say what pictures the words create. Then explain the message, for example the value of science and innovation, and recite a favourite stanza.", "Studying a poem", ["read aloud several times", "find topic and feelings", "pick out rhyme and repetition", "explain the message"])],
  prac=[("sort", "Does the pair rhyme?", [("y", "Rhymes"), ("n", "Does not rhyme")], [("light, night", "y"), ("book, door", "n"), ("sky, high", "y"), ("rain, plane", "y"), ("star, moon", "n")]),
        ("act", "Recite", "Recite a simple poem and name its features.", ["Read it aloud.", "Find two rhymes.", "Find a repeated word.", "Say what it means."])],
  rev=("ul", "What makes a poem enjoyable?", ["<b>Rhyme</b> and rhythm give it music.", "<b>Repetition</b> stresses ideas.", "<b>Imagery</b> creates pictures and feelings."], True),
  ex=("What is rhyme? (1 mark)", "Words with matching end sounds."),
  quiz=[("m", "A group of lines in a poem is a:", "stanza", ["chapter", "page", "act"]), ("m", "Which two words rhyme?", "light and night", ["book and door", "star and moon", "sun and rain"]), ("t", "Poems can be read aloud.", True)]),
 dict(name="Word Classes: Collective Nouns",
  beats=[("A collective noun names a group of people, animals or things as one unit. Examples: a team of players, a class of learners, a herd of cattle, a flock of birds, a swarm of bees, a bunch of keys, a pride of lions, a fleet of ships.", "What are collective nouns?", ["a group as one unit", "team, class, herd", "flock of birds, swarm of bees", "pride of lions, bunch of keys"]),
         ("Collective nouns usually take a singular verb when the group acts as one: The team is winning. They take a plural verb when members act separately: The team are arguing. Use them in sentences about scientists: A group of scientists has made a discovery.", "Using them", ["singular verb: the team is winning", "plural verb when members act separately", "choose the right noun for the group", "group of scientists"])],
  prac=[("match", "Match the group to its collective noun", [("Lions", "Pride"), ("Bees", "Swarm"), ("Cattle", "Herd"), ("Ships", "Fleet")]),
        ("sort", "Is the verb correct?", [("y", "Correct"), ("n", "Wrong")], [("The team is winning.", "y"), ("The herd are grazing as one.", "n"), ("The class is quiet.", "y"), ("A swarm of bees are flying as one.", "n")])],
  rev=("tb", "How do collective nouns describe groups?", ["Group", "Collective noun"], [["lions", "pride"], ["bees", "swarm"], ["cattle", "herd"], ["birds", "flock"], ["ships", "fleet"]], True),
  ex=("Give the collective noun for bees. (1 mark)", "Swarm."),
  quiz=[("m", "A flock is a group of:", "birds", ["lions", "cars", "books"]), ("m", "The collective noun for players is:", "team", ["herd", "swarm", "pride"]), ("t", "A collective noun names a group.", True)]),
 dict(name="Class Reader: Setting",
  beats=[("The setting of a story is the time and place where it happens. Place can be a village, a laboratory or a city. Time can be the period in history, the season or the time of day. The setting tells us about the weather, the surroundings and the way people live.", "Time and place", ["place: village, laboratory, city", "time: period, season, time of day", "weather and surroundings", "way people live"]),
         ("The setting creates the mood, such as peace or danger, and influences what characters do. To describe it, find words that tell where and when, list details of the surroundings and say how they make you feel. Ask: How would the story change if it happened somewhere else?", "Describing the setting", ["find where and when words", "list details of the surroundings", "mood of the setting", "how would it change elsewhere?"])],
  prac=[("sort", "Does it show time or place?", [("t", "Time"), ("p", "Place")], [("In the morning", "t"), ("In a laboratory", "p"), ("Long ago", "t"), ("On the hill", "p"), ("During the rainy season", "t"), ("At the market", "p")]),
        ("act", "Describe the setting", "Describe the setting of a scene in your class reader.", ["Find where it happens.", "Find when it happens.", "List three details.", "Say the mood."])],
  rev=("ul", "How does setting affect a story?", ["Setting is the <b>time</b> and <b>place</b>.", "It creates the <b>mood</b> and affects what characters do.", "Look for words that tell where and when."], True),
  ex=("What is the setting of a story? (1 mark)", "The time and place where it happens."),
  quiz=[("m", "Setting is:", "time and place", ["the author", "the title", "the price"]), ("m", "A time detail is:", "long ago", ["in the market", "on the hill", "at the river"]), ("t", "Setting can create mood.", True)]),
 dict(name="Punctuation Marks",
  beats=[("Punctuation marks make writing clear. A full stop ends a statement. A question mark ends a question. An exclamation mark shows strong feeling. A comma separates items in a list and parts of a sentence. Example: The scientist invented a pen, a lamp and a clock.", "Common marks", ["full stop: ends a statement", "question mark and exclamation mark", "comma: lists and pauses", "capital letters begin sentences and names"]),
         ("An apostrophe shows possession (the scientist's lab) or a missing letter in a contraction (don't, it's). Quotation marks enclose direct speech: She said, \"The experiment worked.\" A colon introduces a list and a semicolon joins related sentences. Punctuate carefully so that meaning is clear.", "Apostrophe, quotation marks and more", ["apostrophe: possession; contractions", "quotation marks for direct speech", "colon introduces a list", "semicolon joins related sentences"])],
  prac=[("match", "Match the mark to its use", [("Full stop", "Ends a statement"), ("Question mark", "Ends a question"), ("Comma", "Separates items in a list"), ("Apostrophe", "Shows possession")]),
        ("sort", "Is the sentence correctly punctuated?", [("y", "Correct"), ("n", "Wrong")], [("Where is the lab?", "y"), ("Where is the lab.", "n"), ("It's raining today.", "y"), ("Its raining today.", "n")])],
  rev=("tb", "Why do we use punctuation marks?", ["Mark", "Use"], [["Full stop", "Ends a statement"], ["Question mark", "Ends a question"], ["Comma", "Lists and pauses"], ["Apostrophe", "Possession and contractions"], ["Quotation marks", "Direct speech"]], True),
  ex=("Punctuate: where is the library (1 mark)", "Where is the library?"),
  quiz=[("m", "A question ends with:", "a question mark", ["a full stop", "a comma", "a colon"]), ("m", "An apostrophe shows:", "possession", ["a question", "a list", "an ending"]), ("t", "Commas separate items in a list.", True)]),
]
GAME = [("A new idea or invention", "innovation"), ("A line repeated in a song", "refrain"), ("A noun naming a group", "collective noun"), ("The time and place of a story", "setting")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
