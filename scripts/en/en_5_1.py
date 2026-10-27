"""English Grade 9: Theme 5 Relationships: Community"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Relationships: Community"
KIQ = ["Why should we pronounce the semi-vowels /j/ and /w/ correctly?", "Why do we use reference materials?", "In what order do adjectives come?", "How does a play use oral literature?", "How do we write a letter of application?"]
OUT = [("a", "Pronounce the semi-vowels /j/ and /w/ correctly"), ("b", "Use reference materials such as dictionaries and encyclopaedias"), ("c", "Order adjectives correctly before a noun"), ("d", "Identify oral literature and style in a play"), ("e", "Write a formal letter of application")]
GLOSS = [("Semi-vowel", "A sound that is like a vowel but acts as a consonant, such as /j/ in yes and /w/ in we."), ("Reference material", "A source you consult for facts, such as a dictionary or encyclopaedia."), ("Dictionary", "A book or app that gives the meaning, spelling and pronunciation of words."), ("Adjective", "A word that describes a noun."), ("Oral literature", "Stories, riddles, songs and proverbs passed on by speech."),
         ("Letter of application", "A formal letter that asks for a job or a place."), ("Salutation", "The greeting at the start of a letter, such as Dear Sir."), ("Subscription", "The ending of a letter, such as Yours faithfully.")]

T = [
 dict(name="Pronunciation: Semi-vowels /j/ and /w/",
  beats=[("The sounds /j/ and /w/ are semi-vowels. /j/ is the y sound in yes, yellow and young. /w/ is the sound in we, water and west. The letter y can make the /j/ sound at the start of a word, while w makes /w/. Pay attention to the lips: /w/ rounds the lips, /j/ spreads them.", "The two sounds", ["/j/: yes, yellow, young", "/w/: we, water, west", "/w/ rounds the lips", "/j/ spreads the lips"]),
         ("Practise in pairs with word pairs: yet and wet, yeast and west, year and weir. Read tongue twisters: We went with the wind to the yellow valley. Say them slowly, then faster. Clear sounds help neighbours and members of a community to understand each other.", "Practice", ["yet and wet", "year and weir", "tongue twisters", "slow, then fast"])],
  prac=[("sort", "Does the word begin with /j/ or /w/?", [("j", "/j/ as in yes"), ("w", "/w/ as in we")], [("Yellow", "j"), ("Water", "w"), ("Young", "j"), ("West", "w"), ("Yes", "j"), ("Wind", "w")]),
        ("act", "Say it right", "Practise words with /j/ and /w/.", ["Say yet and wet.", "Say year and weir.", "Read a tongue twister.", "Record and listen."])],
  rev=("tb", "Why should we pronounce the semi-vowels /j/ and /w/ correctly?", ["Sound", "Examples"], [["/j/", "yes, yellow, young, year"], ["/w/", "we, water, west, wind"]], True),
  ex=("Give two words with the /w/ sound. (2 marks)", "Water and west."),
  quiz=[("m", "/j/ is the sound at the start of:", "yes", ["we", "water", "west"]), ("m", "/w/ is the sound at the start of:", "wind", ["yes", "young", "year"]), ("t", "Clear pronunciation helps people to understand each other.", True)]),
 dict(name="Reference Skills",
  beats=[("Reference materials give facts. A dictionary gives the meaning, spelling, pronunciation and part of speech of a word. An encyclopaedia gives detailed information on topics. An atlas gives maps, and a thesaurus gives synonyms. You can use print or online versions.", "Reference materials", ["dictionary: meaning, spelling", "encyclopaedia: detailed topics", "atlas: maps", "thesaurus: synonyms"]),
         ("To use a dictionary, find the word using alphabetical order and guide words at the top of each page. Read the entry: pronunciation, part of speech, meaning and example sentences. Choose the meaning that fits your sentence. Use references to learn about communities and relationships.", "Using a dictionary", ["alphabetical order", "guide words", "read the entry", "choose the right meaning"])],
  prac=[("match", "Match the reference to what it gives", [("Dictionary", "Meanings of words"), ("Atlas", "Maps"), ("Thesaurus", "Synonyms"), ("Encyclopaedia", "Detailed information on topics")]),
        ("act", "Use a dictionary", "Look up five words in a dictionary.", ["Use guide words.", "Write the part of speech.", "Write the meaning.", "Use each word in a sentence."])],
  rev=("ul", "Why do we use reference materials?", ["To find <b>facts</b>, meanings and spellings.", "<b>Dictionary</b>: meaning; <b>atlas</b>: maps; <b>thesaurus</b>: synonyms.", "Use alphabetical order and guide words."], True),
  ex=("Name two things a dictionary tells you. (2 marks)", "The meaning and the spelling of a word."),
  quiz=[("m", "A thesaurus gives:", "synonyms", ["maps", "recipes", "news"]), ("m", "Guide words help you to:", "find a word quickly", ["spell", "count", "draw"]), ("t", "Dictionaries are arranged alphabetically.", True)]),
 dict(name="Order of Adjectives",
  beats=[("When we use more than one adjective before a noun, they follow a general order: opinion, size, age, shape, colour, origin, material, purpose. Example: a lovely small old round brown Kenyan wooden storage box. Not all eight are usually used together.", "The order", ["opinion", "size, age, shape", "colour, origin", "material, purpose"]),
         ("More examples: a beautiful tall green tree; a kind old Kenyan woman; two big red plastic buckets. Opinion adjectives such as lovely and kind come first, and material adjectives such as wooden and plastic come last, closest to the noun. Use the right order to sound natural.", "Examples", ["a beautiful tall green tree", "a kind old Kenyan woman", "opinion first", "material last"])],
  prac=[("order", "Put the adjectives in the right order", ["lovely", "small", "old", "brown", "wooden"]),
        ("sort", "Is the phrase in the correct order?", [("y", "Correct"), ("n", "Wrong")], [("a big red ball", "y"), ("a red big ball", "n"), ("a kind old woman", "y"), ("an old kind woman", "n")])],
  rev=("ol", "In what order do adjectives come?", ["<b>Opinion</b> (lovely)", "<b>Size, age, shape</b>", "<b>Colour, origin</b>", "<b>Material, purpose</b>"], True),
  ex=("Order: red, big, a, ball. (1 mark)", "A big red ball."),
  quiz=[("m", "Which adjective comes first?", "Opinion", ["Material", "Purpose", "Origin"]), ("m", "Correct order:", "a small brown dog", ["a brown small dog", "a dog small brown", "small a brown dog"]), ("t", "Material adjectives come close to the noun.", True)]),
 dict(name="Play: Style and Oral Literature",
  beats=[("Playwrights borrow from oral literature. A play may include songs, proverbs, riddles, narratives, chants and dances from the community. These make the play lively, show the culture and teach lessons. Look for them as you read.", "Oral literature in plays", ["songs and chants", "proverbs and riddles", "narratives", "dances"]),
         ("Style is the way the playwright uses language. It includes dialogue, humour, imagery, symbolism and the language of the characters. Identify the oral forms, say what each adds and describe the style. Perform an excerpt with a song or a proverb to show the effect.", "Style", ["dialogue and imagery", "humour and symbolism", "language of characters", "perform an excerpt"])],
  prac=[("sort", "Is it an oral literature form?", [("y", "Oral literature"), ("n", "Not oral literature")], [("A proverb", "y"), ("A riddle", "y"), ("A stage direction", "n"), ("A song", "y"), ("A scene number", "n")]),
        ("act", "Find the oral forms", "Find the oral literature in a scene of a play.", ["Read the scene.", "List the songs and proverbs.", "Say what each adds.", "Perform a short excerpt."])],
  rev=("ul", "How does a play use oral literature?", ["Includes <b>songs</b>, proverbs, riddles and narratives.", "Shows the <b>culture</b> and teaches lessons.", "<b>Style</b> is the playwright's use of language."], True),
  ex=("Name two oral forms found in plays. (2 marks)", "Songs and proverbs."),
  quiz=[("m", "A proverb is a form of:", "oral literature", ["map", "table", "diagram"]), ("m", "Style is how the writer uses:", "language", ["paper", "ink", "a ruler"]), ("t", "Plays can include songs.", True)]),
 dict(name="Letter of Application",
  beats=[("A letter of application is a formal letter asking for a job, a place or a position. The parts are: the sender's address and the date; the receiver's address; the salutation, such as Dear Sir or Madam; the heading (a subject line); the body; and the subscription with the signature and name.", "Parts of the letter", ["sender's address and date", "receiver's address", "salutation and heading", "body, subscription, signature"]),
         ("In the body, say which post you are applying for and where you saw it, give your qualifications and experience, and say why you are suitable. End politely: I hope to hear from you. Yours faithfully (when you used Dear Sir or Madam). Keep the language formal, brief and correct.", "Writing the body", ["state the post", "give qualifications", "say why you are suitable", "end with Yours faithfully"])],
  prac=[("order", "Put the parts of the letter in order", ["Sender's address and date", "Receiver's address", "Salutation", "Heading", "Body", "Subscription and signature"]),
        ("act", "Write a letter", "Write a letter applying to be a volunteer in a community project.", ["Write the addresses and date.", "Write a heading.", "State your qualifications.", "End politely."])],
  rev=("ul", "How do we write a letter of application?", ["Sender's and receiver's <b>addresses</b>, date, salutation.", "<b>Heading</b> and body: post, qualifications, suitability.", "Subscription: <b>Yours faithfully</b>, signature and name.", "Formal, brief and correct language."], True),
  ex=("Name two parts of a letter of application. (2 marks)", "The salutation and the heading."),
  quiz=[("m", "After Dear Sir or Madam we end with:", "Yours faithfully", ["Yours sincerely", "Love", "Bye"]), ("m", "A letter of application is:", "formal", ["slang", "a poem", "a song"]), ("t", "The heading states the subject of the letter.", True)]),
]
GAME = [("A sound like a vowel but acting as a consonant", "semi-vowel"), ("Gives meanings and spellings of words", "dictionary"), ("A word that describes a noun", "adjective"), ("A formal letter asking for a job", "letter of application")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
