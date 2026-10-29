"""English Grade 7: Theme 5 Family"""
from _h import *

ID, TITLE = "5-1", "Family"
KIQ = ["Why is it important to articulate sounds correctly?", "Why do we use synonyms and antonyms?", "Why is it important to make comparisons in life?", "Why is it important to read oral narratives?", "Why do we write friendly letters?"]
OUT = [("a", "Pronounce consonant and vowel sounds correctly and use word stress"), ("b", "Identify and use synonyms and antonyms"), ("c", "Use comparative and superlative adjectives"), ("d", "Identify the features of oral narratives and their messages"), ("e", "Write a friendly letter in the correct format")]
GLOSS = [("Family", "A group of people related by blood, marriage or adoption."), ("Word stress", "The syllable of a word said with most force."), ("Synonym", "A word with nearly the same meaning as another."), ("Antonym", "A word with the opposite meaning."), ("Comparative", "An adjective form that compares two, such as taller."), ("Superlative", "An adjective form for the most, such as tallest.")]

T = [
 tp("Pronunciation: Sounds and Word Stress",
    ("English has consonant sounds such as /b/, /p/, /t/ and /d/ and vowel sounds such as those in bin and bean. Listen to pairs of words and say them aloud: bit and beat, ship and sheep, pat and bat. Notice the difference in your mouth and in meaning.", "Consonant and vowel sounds", "listen to word pairs|say them aloud|feel the mouth position|note the change in meaning"),
    ("Word stress is the force on one syllable of a word. In family the stress is on the first syllable; in relation it is on the second. Stress can change meaning: a present and to present. Use a dictionary to find stress marks and practise with family words.", "Word stress", "stress is the strong syllable|family: first|relation: second|check the dictionary"),
    ("Word", [("family", "Stress on the first syllable"), ("relation", "Stress on the second syllable"), ("ship / sheep", "Different vowel sounds"), ("bat / pat", "Different consonant sounds")]),
    ("Sound practice", "Practise sound pairs with a partner.", "Say the first word.|Say the second.|Ask your partner to tell which you said.|Swap."),
    ("Why is it important to articulate sounds correctly?", "Correct <b>sounds</b> give clear meaning.|Stress the right <b>syllable</b>.|Use a <b>dictionary</b> for stress."),
    ("What is word stress? (1 mark)", "The force placed on one syllable of a word."),
    (("Which pair differs in a vowel sound?", "ship, sheep", "pat, bat|top, pot|cat, cat"), ("A strong syllable is the:", "stressed syllable", "silent letter|capital letter|blank"), ("Stress can change the meaning of a word.", True))),
 tp("Synonyms and Antonyms",
    ("A synonym is a word that means nearly the same as another: big and large, happy and glad, begin and start. Use a dictionary or thesaurus to find synonyms. Synonyms make writing less repetitive. Spell them correctly.", "Synonyms", "same or similar meaning|big, large|happy, glad|use a thesaurus"),
    ("An antonym is a word with the opposite meaning: old and young, love and hate, strong and weak. Use both in sentences about the family: My grandmother is old but my cousin is young. Make a crossword using synonyms and antonyms.", "Antonyms", "opposite meaning|old, young|strong, weak|use in sentences"),
    ("Word", [("big", "large"), ("happy", "glad"), ("old", "young"), ("strong", "weak")]),
    ("Word chart", "Make a chart of synonyms and antonyms.", "List six words.|Add a synonym to each.|Add an antonym.|Use two in sentences."),
    ("Why do we use synonyms and antonyms?", "Synonyms avoid <b>repeating</b> words.|Antonyms show <b>opposites</b>.|They improve <b>communication</b>."),
    ("Give an antonym of strong. (1 mark)", "Weak."),
    (("A synonym of begin is:", "start", "end|stop|finish"), ("An antonym of young is:", "old", "small|new|little"), ("Synonyms have nearly the same meaning.", True))),
 tp("Comparative and Superlative Adjectives",
    ("Adjectives describe nouns. To compare two things use the comparative: tall, taller; big, bigger. To compare three or more use the superlative: tallest, biggest. Short adjectives add er and est. Example: My father is taller than my uncle, and Grandfather is the tallest.", "Comparing with er and est", "comparative for two: taller|superlative for three or more: tallest|add er and est|use than"),
    ("Longer adjectives use more and most: more beautiful, most beautiful. Some are irregular: good, better, best; bad, worse, worst. Compare members of your family using these forms, and use the before the superlative.", "More, most and irregular forms", "long adjectives: more, most|good, better, best|bad, worse, worst|the before the superlative"),
    ("Adjective", [("tall", "taller, tallest"), ("good", "better, best"), ("bad", "worse, worst"), ("beautiful", "more beautiful, most beautiful")]),
    ("Compare your family", "Write sentences comparing family members.", "Compare two people.|Compare three.|Use than.|Underline the adjectives."),
    ("Why is it important to make comparisons in life?", "Comparative compares <b>two</b>.|Superlative compares <b>three or more</b>.|Some forms are <b>irregular</b>."),
    ("Give the superlative of good. (1 mark)", "Best."),
    (("The comparative of tall is:", "taller", "tallest|more tall|tall"), ("The superlative of bad is:", "worst", "badder|worse|baddest"), ("The tallest compares three or more.", True))),
 tp("Intensive Reading: Oral Narratives",
    ("Oral narratives are stories passed on by word of mouth. They include myths, legends, folktales and fables. Many are about family and community life. Read or listen to an oral narrative, then name its characters, setting and the events.", "What are oral narratives?", "passed on by mouth|myths, legends, fables|about families and community|characters, setting, events"),
    ("Oral narratives have features: an opening and closing formula, repetition, songs, and a lesson. They teach values such as respect for elders and love in the family. Discuss the message and tell how you can apply it at home.", "Features and messages", "opening and closing formulas|repetition and songs|a lesson|values such as respect"),
    ("Term", [("Folktale", "A story from a community's tradition"), ("Legend", "A story about a hero from the past"), ("Formula", "Fixed words that open or close"), ("Moral", "Lesson of the story")]),
    ("Tell a tale", "Tell a story from your community.", "Pick a story.|Use an opening formula.|Tell the events.|End with the lesson."),
    ("Why is it important to read oral narratives?", "Stories are passed on by <b>mouth</b>.|They have <b>formulas</b> and songs.|They teach <b>values</b>."),
    ("Name one feature of an oral narrative. (1 mark)", "An opening formula."),
    (("An oral narrative is told:", "by word of mouth", "only on paper|by email only|in silence"), ("A fable's lesson is its:", "moral", "stage|index|price"), ("Oral narratives teach values.", True))),
 tp("Functional Writing: Friendly Letters",
    ("A friendly letter is written to a friend or relative. Its parts are the address of the writer, the date, a greeting such as Dear Atieno, the body, a closing like Yours lovingly, and the signature. Use an easy, warm tone and clear paragraphs.", "Parts of a friendly letter", "writer's address and date|greeting|body in paragraphs|closing and signature"),
    ("In the body, greet the reader, give your news and ask about theirs. Start each paragraph on a new line and check spelling and punctuation. Swap letters with a partner to see if the format is right. Letters can also be typed on a computer.", "Writing the letter", "greet the reader|give news|ask questions|check the format"),
    ("Part", [("Date", "Day the letter is written"), ("Greeting", "Dear Atieno,"), ("Body", "The message"), ("Closing", "Yours lovingly,")]),
    ("Write a letter", "Write to a relative about your family.", "Write the address and date.|Add a greeting.|Write two paragraphs.|Close and sign."),
    ("Why do we write friendly letters?", "To keep in <b>touch</b> with friends and family.|Include <b>address</b>, date, greeting.|Use a warm <b>tone</b>."),
    ("Name one part of a friendly letter. (1 mark)", "The greeting."),
    (("A friendly letter begins with a:", "greeting", "bill|menu|map"), ("Yours lovingly belongs to the:", "closing", "address|date|body"), ("A friendly letter has a warm tone.", True))),
]
GAME = [("A group of people related by blood or marriage", "family"), ("A word with the opposite meaning", "antonym"), ("An adjective form for the most", "superlative"), ("A word with similar meaning", "synonym")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
