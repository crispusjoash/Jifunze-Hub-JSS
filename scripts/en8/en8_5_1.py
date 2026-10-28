"""English Grade 8: Theme 5 Relationships: Peers"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Relationships: Peers"
KIQ = ["Why is correct pronunciation important?", "How do reference materials help us?", "How do adjectives describe nouns?", "How do dialogue and repetition affect a story?", "How do we write a friendly letter?"]
OUT = [("a", "Pronounce sounds correctly"), ("b", "Use reference materials such as dictionaries"), ("c", "Use adjectives correctly"), ("d", "Identify style: dialogue and repetition"), ("e", "Write a friendly letter")]
GLOSS = [("Peer", "A person of your own age or group."), ("Pronunciation", "The way a word is said."), ("Reference material", "A source such as a dictionary or atlas that gives facts."), ("Adjective", "A word that describes a noun."), ("Dialogue", "The words spoken by characters."),
         ("Repetition", "Saying a word or phrase again for effect."), ("Friendly letter", "An informal letter to a friend or relative."), ("Salutation", "The greeting at the start of a letter.")]

T = [
 dict(name="Pronunciation",
  beats=[("Correct pronunciation helps others to understand you. Some sounds are easily confused: /s/ and /z/ as in bus and buzz; /i:/ and /ɪ/ as in sheep and ship; /θ/ and /ð/ as in think and this. Listen to a model speaker and repeat.", "Confusing sounds", ["/s/ and /z/: bus, buzz", "/i:/ and /ɪ/: sheep, ship", "/θ/ and /ð/: think, this", "listen and repeat"]),
         ("Practise minimal pairs, words that differ by one sound: ship and sheep, bit and beat, full and fool. Say them slowly, then in sentences: The ship has a sheep on board. Record yourself and compare with a good speaker. Friends who pronounce clearly are easier to understand.", "Minimal pairs", ["ship and sheep", "bit and beat", "full and fool", "record and compare"])],
  prac=[("match", "Match the word to its sound", [("sheep", "/i:/"), ("ship", "/ɪ/"), ("think", "/θ/"), ("this", "/ð/")]),
        ("act", "Say it right", "Practise minimal pairs with a partner.", ["Say ship and sheep.", "Say bit and beat.", "Use each in a sentence.", "Correct each other."])],
  rev=("ul", "Why is correct pronunciation important?", ["It helps others to <b>understand</b> you.", "Confusing sounds: /s/ and /z/, /i:/ and /ɪ/, /θ/ and /ð/.", "Practise <b>minimal pairs</b> such as ship and sheep."], True),
  ex=("Give a minimal pair. (1 mark)", "Ship and sheep."),
  quiz=[("m", "Minimal pairs differ by:", "one sound", ["all letters", "the meaning only", "nothing"]), ("m", "Think begins with the sound:", "/θ/", ["/ð/", "/s/", "/z/"]), ("t", "Listening to a model speaker helps.", True)]),
 dict(name="Study Skills: Reference Materials",
  beats=[("Reference materials give facts. A dictionary gives the meaning, spelling, pronunciation and part of speech of a word. A thesaurus gives synonyms and antonyms. An atlas gives maps. An encyclopaedia gives detailed information on many topics. They may be printed or online.", "Kinds of reference", ["dictionary: meaning, spelling", "thesaurus: synonyms", "atlas: maps", "encyclopaedia: detailed topics"]),
         ("To use a dictionary, find the word in alphabetical order, using the guide words at the top of each page. Read the entry: pronunciation, part of speech, meanings and examples. Choose the meaning that fits your sentence. Use references to learn about friendship and relationships.", "Using a dictionary", ["alphabetical order", "guide words", "read the whole entry", "choose the meaning that fits"])],
  prac=[("match", "Match the reference to what it gives", [("Dictionary", "Meanings of words"), ("Thesaurus", "Synonyms"), ("Atlas", "Maps"), ("Encyclopaedia", "Detailed information on topics")]),
        ("act", "Dictionary practice", "Look up five words and note their meaning and part of speech.", ["Use the guide words.", "Write the part of speech.", "Write the meaning.", "Use each in a sentence."])],
  rev=("ul", "How do reference materials help us?", ["<b>Dictionary</b>: meaning and spelling.", "<b>Thesaurus</b>: synonyms. <b>Atlas</b>: maps.", "Use alphabetical order and <b>guide words</b>."], True),
  ex=("Name two things a dictionary tells you. (2 marks)", "Meaning and spelling."),
  quiz=[("m", "A thesaurus gives:", "synonyms", ["maps", "recipes", "news"]), ("m", "Guide words help us to:", "find a word quickly", ["draw", "count", "sing"]), ("t", "Dictionaries use alphabetical order.", True)]),
 dict(name="Adjectives",
  beats=[("An adjective describes a noun or a pronoun. It tells what kind (kind friend), how many (three friends), which one (this friend) or whose (my friend). Adjectives come before the noun or after the verb be: a loyal friend; The friend is loyal.", "What adjectives do", ["describe a noun", "what kind, how many, which", "before the noun", "after the verb be"]),
         ("Adjectives can be compared. Positive: tall. Comparative: taller (compares two). Superlative: tallest (compares three or more). Longer adjectives use more and most: more helpful, most helpful. Irregular: good, better, best; bad, worse, worst. Use them to describe your peers.", "Comparison", ["tall, taller, tallest", "more helpful, most helpful", "good, better, best", "bad, worse, worst"])],
  prac=[("match", "Give the comparative or superlative", [("tall", "taller"), ("good", "better"), ("bad", "worst"), ("helpful", "most helpful")]),
        ("sort", "Is the word an adjective?", [("y", "Adjective"), ("n", "Not an adjective")], [("kind", "y"), ("run", "n"), ("loyal", "y"), ("quickly", "n"), ("three", "y")])],
  rev=("tb", "How do adjectives describe nouns?", ["Positive", "Comparative", "Superlative"], [["tall", "taller", "tallest"], ["helpful", "more helpful", "most helpful"], ["good", "better", "best"], ["bad", "worse", "worst"]], True),
  ex=("Give the superlative of good. (1 mark)", "Best."),
  quiz=[("m", "An adjective describes a:", "noun", ["verb", "sentence", "page"]), ("m", "The comparative of tall is:", "taller", ["tallest", "more tall", "tallish"]), ("t", "Adjectives can come after the verb be.", True)]),
 dict(name="Class Reader: Style, Dialogue and Repetition",
  beats=[("Dialogue is the words spoken by characters. In writing it is set in quotation marks with the speaker named: Mary said, \"I will help you.\" Dialogue shows personality, makes the story lively and moves the plot on. Each new speaker starts a new line.", "Dialogue", ["words spoken by characters", "quotation marks and speaker named", "shows personality; lively", "new speaker, new line"]),
         ("Repetition is saying a word, phrase or idea again for effect. A writer repeats to stress an important idea, to create rhythm or to build tension. Find examples of dialogue and repetition in your class reader and say what they add, such as showing the friendship between two peers.", "Repetition", ["saying again for effect", "stresses an idea", "creates rhythm and tension", "find examples and say what they add"])],
  prac=[("sort", "Is it dialogue or repetition?", [("d", "Dialogue"), ("r", "Repetition")], [("\"Come with me,\" said Neema.", "d"), ("He ran and ran and ran.", "r"), ("\"I am here,\" Otieno replied.", "d"), ("Never, never, never give up.", "r")]),
        ("act", "Find the style", "Find an example of dialogue and one of repetition in your class reader.", ["Copy each example.", "Say who speaks.", "Say what repetition adds.", "Share with a partner."])],
  rev=("ul", "How do dialogue and repetition affect a story?", ["<b>Dialogue</b> shows personality and makes the story lively.", "<b>Repetition</b> stresses ideas and creates rhythm.", "Both are part of the writer's <b>style</b>."], True),
  ex=("What is dialogue? (1 mark)", "The words spoken by characters."),
  quiz=[("m", "Dialogue is placed in:", "quotation marks", ["brackets", "capitals", "bold only"]), ("m", "Repetition is:", "saying something again for effect", ["silence", "a title", "an ending"]), ("t", "A new speaker starts a new line.", True)]),
 dict(name="Friendly Letter",
  beats=[("A friendly letter is written to a friend or relative in an informal style. Its parts are: the sender's address, the date, the salutation (Dear Wanjiru), the opening, the body with the news, the closing, the subscription (Yours, Your friend) and the sender's name.", "Parts of the letter", ["address and date", "salutation: Dear Wanjiru", "opening and body", "subscription and name"]),
         ("In the body, give your news in clear paragraphs, ask about your friend, and use a warm, simple style. Use correct punctuation, and check spelling. End with good wishes and the closing. Write a friendly letter to a peer about how you spend your time together.", "Writing it", ["greet and open warmly", "news in paragraphs", "ask about your friend", "end with good wishes"])],
  prac=[("order", "Put the parts of a friendly letter in order", ["Sender's address and date", "Salutation", "Opening", "Body", "Closing and name"]),
        ("act", "Write a letter", "Write a friendly letter to a friend.", ["Write the address and date.", "Greet your friend.", "Give your news.", "Close warmly."])],
  rev=("ul", "How do we write a friendly letter?", ["<b>Address</b>, date and <b>salutation</b>.", "<b>Body</b> with news in paragraphs.", "<b>Closing</b>, subscription and name."], True),
  ex=("Give two parts of a friendly letter. (2 marks)", "The salutation and the closing."),
  quiz=[("m", "A friendly letter is:", "informal", ["formal", "a poem", "a legal paper"]), ("m", "A salutation is:", "Dear Wanjiru", ["Yours", "Thank you", "The end"]), ("t", "We write the date on the letter.", True)]),
]
GAME = [("A person of your own age group", "peer"), ("The way a word is said", "pronunciation"), ("A word that describes a noun", "adjective"), ("Words spoken by characters", "dialogue")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
