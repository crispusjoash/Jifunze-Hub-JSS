"""English Grade 7: Theme 14 Sports: Outdoor Games"""
from _h import *

ID, TITLE = "14-1", "Sports: Outdoor Games"
KIQ = ["Why is it important to pronounce sounds correctly?", "How do we summarise a text?", "Why must the verb agree with the subject?", "How does style make writing interesting?", "How do we describe a person, thing or place?"]
OUT = [("a", "Pronounce the sounds /v/, /f/, /n/ and the ng sound and use correct intonation"), ("b", "Summarise a text in your own words"), ("c", "Make verbs agree with their subjects"), ("d", "Identify and use dialogue, similes and metaphors"), ("e", "Write a descriptive composition of 200 to 240 words")]
GLOSS = [("Outdoor game", "A game played outside, such as football or rounders."), ("Intonation", "The rise and fall of the voice when speaking."), ("Summary", "A short version giving only the main points."), ("Agreement", "Matching the verb to its subject in number."), ("Simile", "A comparison using like or as."), ("Metaphor", "A comparison that says one thing is another.")]

T = [
 tp("Consonant Sounds and Intonation",
    ("The sound /v/ is made with the top teeth on the lower lip and a voice, as in van and very; /f/ is the same without voice, as in fan and few. Practise pairs: van and fan, vine and fine, save and safe. /n/ is made with the tongue behind the top teeth, as in net and run.", "Sounds v, f and n", "/v/ voiced, as in van|/f/ unvoiced, as in fan|/n/ as in net|practise pairs"),
    ("The ng sound is a nasal sound at the end of words such as sing, running and playing, with no g sound. Intonation is the rise and fall of the voice: it falls at the end of statements and commands and usually rises in yes or no questions. Practise with sports commentary.", "ng sound and intonation", "ng as in sing, running|voice falls in statements|voice rises in yes or no questions|try sports commentary"),
    ("Word pair", [("van / fan", "voiced and unvoiced v, f"), ("vine / fine", "vine has the voiced sound"), ("sin / sing", "sing ends in the ng sound"), ("net", "starts with the n sound")]),
    ("Sound practice", "Practise sounds with sports words.", "Say van and fan.|Say run and rung.|Practise a question and a statement.|Listen to your partner."),
    ("Why is it important to pronounce sounds correctly?", "Wrong sounds change <b>meaning</b>.|Know /v/, /f/, /n/ and <b>ng</b>.|Use rising and falling <b>intonation</b>."),
    ("Name a pair of words that differ in /v/ and /f/. (1 mark)", "Van and fan."),
    (("The sound /f/ is in:", "fan", "van|net|sing"), ("Intonation in a statement usually:", "falls at the end", "rises always|stays silent|jumps"), ("Intonation is the rise and fall of the voice.", True))),
 tp("Study Skills: Summarising",
    ("A summary is a short version of a text that gives only the main points. To summarise, read the text carefully, underline the main ideas and cross out examples and repetition. Keep key facts about the game, such as the rules and players.", "What is a summary?", "short version|main points only|underline main ideas|leave out examples"),
    ("Write the main ideas in your own words in complete sentences, in the same order as in the text. Join them with linking words. Keep your summary about one third of the original length. Check that you have not changed the meaning or added your opinion.", "Writing a summary", "own words|same order|about one third length|do not add opinions"),
    ("Step", [("Read", "Understand the text"), ("Underline", "Mark the main ideas"), ("Write", "Put them in your words"), ("Check", "Make sure it is short and correct")]),
    ("Summarise it", "Summarise a passage on a sport.", "Read the passage.|Underline main ideas.|Write three sentences.|Check the length."),
    ("How do we summarise a text?", "Pick out the <b>main ideas</b>.|Use your <b>own words</b>.|Keep it <b>short</b>."),
    ("What should a summary leave out? (1 mark)", "Examples and repetition."),
    (("A summary is:", "shorter than the original", "longer than the original|a copy|a poem"), ("A summary should be in:", "your own words", "someone else's words|symbols|pictures"), ("A summary keeps the main points.", True))),
 tp("Subject-Verb Agreement",
    ("The verb must agree with the subject in number. A singular subject takes a singular verb and a plural subject takes a plural verb. In the present tense, he, she, it and singular nouns take s: The player runs. The players run.", "Singular and plural", "singular subject, singular verb|plural subject, plural verb|add s for he, she, it|The player runs"),
    ("Two subjects joined by and take a plural verb: The coach and the captain are here. Collective nouns such as team usually take a singular verb: The team plays well. Words like each, every and everyone take a singular verb: Everyone enjoys the game. Be careful when words come between the subject and verb.", "Special cases", "and: plural verb|team: singular verb|each, everyone: singular|ignore words in between"),
    ("Subject", [("The boy", "plays"), ("The boys", "play"), ("Everyone", "enjoys"), ("The coach and captain", "are")]),
    ("Fix the verbs", "Correct sentences with wrong agreement.", "Write six sentences.|Find the subject.|Pick the right verb.|Read aloud."),
    ("Why must the verb agree with the subject?", "Singular subject, <b>singular</b> verb.|Plural subject, <b>plural</b> verb.|<b>Everyone</b> takes a singular verb."),
    ("Choose: The players (run / runs). (1 mark)", "Run."),
    (("Which is correct?", "Each player wears a number.", "Each player wear a number.|Each players wears a number.|Each player wearing a number."), ("The coach and the captain ___ here:", "are", "is|was|be"), ("A singular subject takes a singular verb.", True))),
 tp("Features of Style: Dialogue, Similes and Metaphors",
    ("A simile compares two things using like or as: He ran like the wind. She was as fast as a cheetah. A metaphor says one thing is another: The pitch was a sea of mud. Both make writing vivid. Find them in stories and poems about sports.", "Similes and metaphors", "simile: like or as|metaphor: is another thing|make writing vivid|spot them in stories"),
    ("Dialogue is the words that characters speak, shown in speech marks. It makes a story lively and shows what characters are like. Example: Pass the ball! shouted Achieng. Read a class reader and find examples of dialogue, similes and metaphors, then use them in your own short paragraph.", "Dialogue", "characters' spoken words|speech marks|shows personality|new line for each speaker"),
    ("Device", [("He ran like the wind.", "Simile"), ("The pitch was a sea of mud.", "Metaphor"), ("\"Pass the ball!\" she shouted.", "Dialogue"), ("as brave as a lion", "Simile using as ... as")]),
    ("Style hunt", "Find style features in a story.", "Read a page.|Find a simile.|Find a metaphor.|Find dialogue."),
    ("How does style make writing interesting?", "<b>Similes</b> use like or as.|<b>Metaphors</b> say one thing is another.|<b>Dialogue</b> makes stories lively."),
    ("Write a simile about speed. (1 mark)", "He ran like the wind."),
    (("A simile uses:", "like or as", "is only|and or but|capital letters"), ("The team was a well-oiled machine is a:", "metaphor", "simile|question|command"), ("Dialogue uses speech marks.", True))),
 tp("Descriptive Writing",
    ("A descriptive composition paints a picture in words of a person, a thing or a place. Choose your subject, such as a football stadium, and notice details through sight, sound, smell, touch and taste. List descriptive words and expressions for each sense.", "Planning a description", "choose a subject|use the five senses|list describing words|collect details"),
    ("Organise the description with an introduction, body and conclusion of about 200 to 240 words. Use adjectives, adverbs, similes and metaphors but avoid unneeded words. Write in the present or past tense consistently. Revise, edit and share your composition.", "Writing it", "introduction, body, conclusion|use similes and adjectives|stay in one tense|revise and edit"),
    ("Sense", [("Sight", "The green pitch and bright jerseys"), ("Sound", "Cheering and whistles"), ("Smell", "Fresh cut grass"), ("Touch", "Rough ball and warm sun")]),
    ("Describe a place", "Describe a playing field.", "List details by senses.|Plan three paragraphs.|Write about 200 words.|Revise it."),
    ("How do we describe a person, thing or place?", "Use the five <b>senses</b>.|Use <b>vivid</b> words.|Keep a clear <b>structure</b>."),
    ("Name two senses used in description. (1 mark)", "Sight and sound."),
    (("A descriptive composition:", "paints a picture in words", "gives a recipe|is a bill|is a map"), ("The length asked for here is about:", "200 to 240 words", "20 words|2000 words|5 words"), ("Adjectives help description.", True))),
]
GAME = [("A game played outside", "outdoor game"), ("A comparison using like or as", "simile"), ("A short version giving the main points", "summary"), ("The rise and fall of the voice", "intonation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
