"""English Grade 7: Theme 6 Drug and Substance Abuse"""
from _h import *

ID, TITLE = "6-1", "Drug and Substance Abuse"
KIQ = ["How can you make sure that you do not dominate a conversation?", "Why is it important to read fluently?", "Why is it important to describe where, when and how events happen?", "How are songs similar to poems?", "How can we avoid misspelling words?"]
OUT = [("a", "Take turns and interrupt politely in a conversation"), ("b", "Read a text at the right speed, accurately and with expression"), ("c", "Identify and use adverbs of time, place and manner"), ("d", "Identify repetition and messages in oral songs such as lullabies"), ("e", "Spell commonly misspelt words correctly")]
GLOSS = [("Substance abuse", "Using drugs or other harmful substances wrongly or too much."), ("Turn-taking", "Speaking and listening in turn during a conversation."), ("Fluency", "Reading smoothly, accurately and at a good pace."), ("Adverb", "A word that tells how, when or where something happens."), ("Lullaby", "A soft song sung to help a baby sleep."), ("Dictation", "Writing down words or sentences that are read aloud.")]

T = [
 tp("Conversation Skills: Turn-taking and Polite Interruption",
    ("In a good conversation, people take turns to speak and listen. Do not dominate: give others time, ask questions and respond to what they say. Use eye contact and nods to show you are listening. Practise this in a discussion about the dangers of drugs.", "Taking turns", "speak and listen in turn|do not dominate|ask questions|show you are listening"),
    ("Sometimes you must interrupt. Do it politely: Excuse me, may I add something? or Sorry to interrupt, but ... Wait for a short pause where you can, and thank the speaker. Avoid shouting or cutting in rudely. Role-play a dialogue where a friend is pressured to try drugs.", "Interrupting politely", "wait for a pause|say excuse me|give a reason|thank the speaker"),
    ("Expression", [("Excuse me, may I add ...", "Polite interruption"), ("Please go on.", "Letting the speaker continue"), ("Thank you for sharing.", "Closing a turn"), ("Sorry to interrupt.", "Polite apology")]),
    ("Role-play", "Role-play a polite discussion.", "Choose a topic.|Take turns to speak.|Practise one polite interruption.|Reflect on the discussion."),
    ("How can you make sure that you do not dominate a conversation?", "Take <b>turns</b> to speak.|<b>Listen</b> and respond.|Interrupt <b>politely</b>."),
    ("Give one polite way to interrupt. (1 mark)", "Excuse me, may I add something?"),
    (("A polite interruption begins with:", "Excuse me", "Shut up|Be quiet|Stop talking"), ("In a conversation you should:", "take turns", "shout|leave|dominate"), ("Eye contact shows you are listening.", True))),
 tp("Reading: Fluency",
    ("Fluent reading is smooth, accurate and at the right speed. Read neither too fast nor too slowly. Do not skip or guess words. Listen to a good reader, such as a news reader, and notice their speed and expression.", "Fluent reading", "smooth and accurate|right speed|do not skip words|listen to a good reader"),
    ("Use expression: pause at commas and full stops, raise your voice at questions and change tone for feeling. Practise paired reading, echo reading and choral reading. Time yourself and check how many words you read correctly. Read a text on the harm of drugs aloud.", "Reading with expression", "pause at punctuation|change your tone|try paired and choral reading|time yourself"),
    ("Method", [("Echo reading", "Repeat after a good reader"), ("Choral reading", "Read together as a group"), ("Paired reading", "Read with a partner"), ("Expression", "Voice shows meaning and feeling")]),
    ("Read aloud", "Practise fluent reading.", "Choose a short text.|Read it three times.|Pause at punctuation.|Ask a partner for feedback."),
    ("Why is it important to read fluently?", "Read at the right <b>speed</b>.|Be <b>accurate</b>.|Use <b>expression</b>."),
    ("What is choral reading? (1 mark)", "Reading together as a group."),
    (("Fluent reading is:", "smooth and accurate", "slow and wrong|very quick|silent"), ("You should pause at:", "full stops", "every letter|nothing|titles only"), ("Practice improves fluency.", True))),
 tp("Word Classes: Adverbs",
    ("An adverb tells us more about a verb. Adverbs of time say when: yesterday, now, soon, always. Adverbs of place say where: here, there, outside, nearby. Example: The doctor will arrive soon. The patient waited outside.", "Time and place", "time: when|place: where|yesterday, now, soon|here, there, outside"),
    ("Adverbs of manner say how an action is done: quickly, carefully, loudly, well. Many are formed by adding ly to an adjective (quick, quickly). Use them to describe events: The counsellor spoke gently to the youth. Place an adverb after the verb or at the start or end of a sentence.", "Manner", "how an action is done|add ly to adjectives|well is irregular|place near the verb"),
    ("Adverb", [("yesterday", "Time"), ("outside", "Place"), ("carefully", "Manner"), ("always", "Frequency")]),
    ("Adverb hunt", "Find adverbs in a news story.", "Read the story.|Underline adverbs.|Group by time, place, manner.|Write new sentences."),
    ("Why is it important to describe where, when and how events happen?", "Adverbs tell <b>when</b>, where and how.|Add <b>ly</b> to many adjectives.|They give <b>detail</b> to verbs."),
    ("Name one adverb of place. (1 mark)", "Outside."),
    (("Which is an adverb of manner?", "carefully", "yesterday|outside|now"), ("An adverb of time answers:", "when", "who|what|how many"), ("Adverbs of place tell where.", True))),
 tp("Oral Literature: Songs and Lullabies",
    ("Songs are part of oral literature. A lullaby is a gentle song that a parent or guardian sings to help a baby sleep. Lullabies often have repeated words and phrases and a calm rhythm. Listen to a lullaby and notice how it makes you feel.", "Lullabies", "gentle song to soothe a baby|repeated words and phrases|calm rhythm|part of oral literature"),
    ("Songs resemble poems because they use rhythm, repetition and rhyme. Their messages may be care, love or warnings about problems such as drug abuse. Perform a song using good voice, tone and actions, and say what its message is.", "Songs and messages", "rhythm and repetition|like poems|messages of care or warning|perform with actions"),
    ("Term", [("Lullaby", "Song to help a baby sleep"), ("Repetition", "Repeating words or phrases"), ("Rhythm", "Pattern of beats"), ("Message", "What the song says to us")]),
    ("Perform a song", "Perform a short song.", "Choose a song.|Repeat key lines.|Add actions.|State the message."),
    ("How are songs similar to poems?", "Both use <b>rhythm</b> and rhyme.|Songs use <b>repetition</b>.|They carry <b>messages</b>."),
    ("What is a lullaby? (1 mark)", "A gentle song that helps a baby sleep."),
    (("A lullaby is sung to:", "put a baby to sleep", "start a race|sell goods|call a meeting"), ("Repeated words in a song show:", "repetition", "silence|spelling|capital letters"), ("Songs can carry messages.", True))),
 tp("Commonly Misspelt Words",
    ("Some words are often spelt wrongly: receive, believe, necessary, separate, government, environment. Look at the word, say it, cover it, write it and check it. Notice tricky parts, such as ei after c in receive and one c and two s in necessary.", "Spelling tricky words", "look, say, cover, write, check|note tricky parts|receive, believe|necessary, separate"),
    ("Keep a personal list of words you misspell. Use a dictionary to check. Practise with dictation: a partner reads a text aloud and you write it, then you mark it together. Write a short report about avoiding drugs using the words correctly.", "Practice and dictation", "keep a spelling list|check the dictionary|do dictation|mark with a partner"),
    ("Word", [("recieve", "receive"), ("seperate", "separate"), ("neccessary", "necessary"), ("goverment", "government")]),
    ("Spelling list", "Make a list of words you often misspell.", "Write the words.|Correct each one.|Cover and test yourself.|Ask a partner to test you."),
    ("How can we avoid misspelling words?", "Use <b>look, say, cover, write, check</b>.|Keep a <b>list</b>.|Practise <b>dictation</b>."),
    ("Spell the word that means to get something. (1 mark)", "Receive."),
    (("The correct spelling is:", "separate", "seperate|separete|saparate"), ("A dictionary helps you:", "check spelling", "lose words|hide words|shorten words"), ("Dictation helps spelling.", True))),
]
GAME = [("Using harmful substances wrongly", "substance abuse"), ("Reading smoothly and accurately", "fluency"), ("A word that tells how, when or where", "adverb"), ("A song that helps a baby sleep", "lullaby")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
