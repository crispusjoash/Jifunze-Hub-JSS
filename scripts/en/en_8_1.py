"""English Grade 9: Theme 8 Tourism: International"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "8-1", "Tourism: International"
KIQ = ["Why do we enjoy oral poetry?", "How does point of view affect a story?", "How do complex prepositions link ideas?", "How do we study the persona in a poem?", "What makes a good composition?"]
OUT = [("a", "Listen to and perform oral poetry"), ("b", "Identify the point of view in a text"), ("c", "Use complex prepositions correctly"), ("d", "Identify the persona and characters in a poem"), ("e", "Assess a composition against a checklist")]
GLOSS = [("Tourism", "Travelling to visit places for pleasure and learning."), ("Oral poetry", "Poems that are recited or sung rather than written."), ("Point of view", "The position from which a story is told, such as first person or third person."), ("Persona", "The speaker or voice in a poem."), ("Preposition", "A word that shows the relation of a noun to another word."),
         ("Complex preposition", "A preposition made of two or more words, such as because of and in front of."), ("Tone", "The attitude of a writer or speaker."), ("Checklist", "A list of points used to check a piece of work.")]

T = [
 dict(name="Oral Poetry",
  beats=[("Oral poetry is poetry that is spoken or sung. Examples include songs, chants, lullabies, praise poems and recitations. It uses rhythm, repetition, rhyme and the voice. Listen to audio recordings of oral poetry about tourist places and notice how the voice carries the feelings.", "What is oral poetry?", ["spoken or sung", "songs, chants, praise poems", "rhythm, repetition, rhyme", "the voice carries feeling"]),
         ("When performing, speak clearly, use the right pace, show feeling with your voice and face, and use gestures. Praise poems about mountains, game parks and beaches can promote tourism. Respond to a recitation by saying what you liked and what it tells us.", "Performing", ["speak clearly", "right pace", "voice and face show feeling", "respond to a recitation"])],
  prac=[("sort", "Is it a feature of oral poetry?", [("y", "Feature"), ("n", "Not a feature")], [("Rhythm", "y"), ("Repetition", "y"), ("A page number", "n"), ("Use of the voice", "y"), ("A table of contents", "n")]),
        ("act", "Recite", "Recite or sing a short poem about a tourist place.", ["Choose a place.", "Compose four lines.", "Practise with rhythm.", "Perform and respond."])],
  rev=("ul", "Why do we enjoy oral poetry?", ["It is <b>spoken or sung</b>, with rhythm and rhyme.", "The <b>voice</b> carries feeling.", "It can <b>praise</b> places and promote tourism."], True),
  ex=("Name two examples of oral poetry. (2 marks)", "Songs and chants."),
  quiz=[("m", "Oral poetry is:", "spoken or sung", ["only written", "only drawn", "only printed"]), ("m", "A feature of oral poetry is:", "rhythm", ["a table", "a map", "a bill"]), ("t", "A praise poem can promote tourism.", True)]),
 dict(name="Reading for Interpretation: Point of View",
  beats=[("Point of view is the position from which a story is told. In the first person, the narrator is a character and uses I and we: I visited the park. In the third person, the narrator is outside the story and uses he, she and they: She visited the park.", "Point of view", ["first person: I, we", "narrator is a character", "third person: he, she, they", "narrator outside the story"]),
         ("The point of view affects what we know. A first-person narrator shows only their own thoughts and may be biased. A third-person narrator can describe many characters. To identify it, look at the pronouns. Read a travel story and say who is telling it and how it would change if told by someone else.", "Why it matters", ["first person: one view, biased", "third person: wider view", "look at the pronouns", "imagine another narrator"])],
  prac=[("sort", "Is the narration first person or third person?", [("f", "First person"), ("t", "Third person")], [("I climbed to the top.", "f"), ("She climbed to the top.", "t"), ("We saw the lions.", "f"), ("They saw the lions.", "t")]),
        ("act", "Change the view", "Rewrite a paragraph from first person to third person.", ["Read the paragraph.", "Change I to he or she.", "Change my to his or her.", "Compare the effect."])],
  rev=("tb", "How does point of view affect a story?", ["View", "Pronouns"], [["First person", "I, we, my, our"], ["Third person", "he, she, they, his, her"]], True),
  ex=("Which pronoun shows first-person narration? (1 mark)", "I."),
  quiz=[("m", "A first-person narrator uses:", "I", ["he", "she", "they"]), ("m", "A third-person narrator is:", "outside the story", ["the main character", "the reader", "the author's pet"]), ("t", "Point of view affects what we know.", True)]),
 dict(name="Complex Prepositions",
  beats=[("A complex preposition is made up of two or more words but works as one preposition. Examples: because of, in front of, in spite of, according to, instead of, on behalf of, in addition to, with regard to, by means of, owing to.", "Complex prepositions", ["because of, owing to", "in front of, next to", "in spite of, instead of", "according to, on behalf of"]),
         ("Examples in sentences: Because of the rain, the safari was cancelled. They stood in front of the lodge. In spite of the heat, we walked. According to the guide, lions rest by day. Use the complex preposition that fits the meaning.", "Using them", ["because of the rain", "in front of the lodge", "in spite of the heat", "according to the guide"])],
  prac=[("match", "Complete the sentence", [("___ the rain, the trip was cancelled.", "Because of"), ("They stood ___ the lodge.", "in front of"), ("We walked ___ the heat.", "in spite of"), ("___ the guide, lions sleep by day.", "According to")]),
        ("sort", "Is the preposition complex?", [("y", "Complex"), ("n", "Simple")], [("because of", "y"), ("on", "n"), ("in spite of", "y"), ("at", "n"), ("instead of", "y")])],
  rev=("ul", "How do complex prepositions link ideas?", ["They are <b>two or more words</b> working as one.", "Examples: <b>because of</b>, in front of, in spite of, according to.", "Choose the one that fits the <b>meaning</b>."], True),
  ex=("Give two complex prepositions. (2 marks)", "Because of and in front of."),
  quiz=[("m", "A complex preposition is:", "in spite of", ["on", "at", "in"]), ("m", "___ the rain, we stayed inside.", "Because of", ["On", "At", "By"]), ("t", "A complex preposition has more than one word.", True)]),
 dict(name="Poetry: The Persona and Characters",
  beats=[("The persona is the voice speaking in a poem. It may be the poet or an imagined speaker, such as a tour guide, a traveller or a mountain. Find the persona by asking Who is speaking? and To whom? Notice the pronouns and the attitude, or tone.", "The persona", ["the voice in the poem", "poet or an imagined speaker", "who is speaking? to whom?", "tone: the attitude"]),
         ("Poems can also have characters, people or things the poem is about. Describe each, saying what they do and feel. Read a grade-appropriate poem about travel and answer questions about the persona, the characters and the theme of the poem.", "Characters in poems", ["people or things in the poem", "what they do and feel", "persona, characters, theme", "answer questions"])],
  prac=[("match", "Match the poetry term to its meaning", [("Persona", "The speaker in the poem"), ("Tone", "The attitude of the speaker"), ("Theme", "The central message"), ("Stanza", "A group of lines")]),
        ("act", "Study the persona", "Read a poem and describe its persona.", ["Ask who is speaking.", "Describe the tone.", "Name any characters.", "State the theme."])],
  rev=("ul", "How do we study the persona in a poem?", ["Ask <b>who is speaking</b> and to whom.", "Describe the <b>tone</b>.", "Identify the <b>characters</b> and the <b>theme</b>."], True),
  ex=("What is a persona? (1 mark)", "The voice speaking in a poem."),
  quiz=[("m", "The persona is the:", "voice in the poem", ["title", "page", "stanza count"]), ("m", "Tone shows the speaker's:", "attitude", ["height", "address", "age"]), ("t", "The persona may be an imagined speaker.", True)]),
 dict(name="Assessing Writing",
  beats=[("A good composition has a clear introduction, a body with developed paragraphs and a conclusion. It stays on the topic, uses varied and correct sentences, spells and punctuates correctly, and has a neat presentation. Read a passage on the qualities of a good composition.", "Qualities", ["clear introduction", "developed body paragraphs", "conclusion", "correct language and neatness"]),
         ("Use a checklist to assess a composition: Is there a title? Are paragraphs indented? Is the topic clear? Is spelling correct? Are there varied sentences? Give a partner kind feedback, list what is good and what to improve, and revise your own work after getting feedback.", "Checklist", ["title and indented paragraphs", "clear topic", "correct spelling", "kind feedback and revision"])],
  prac=[("sort", "Is it a quality of a good composition?", [("y", "Quality"), ("n", "Not a quality")], [("Clear introduction", "y"), ("Off the topic", "n"), ("Correct spelling", "y"), ("No paragraphs", "n"), ("Neat presentation", "y")]),
        ("act", "Peer assessment", "Assess a partner's composition using a checklist.", ["Read the composition.", "Tick the checklist.", "Write two good points.", "Suggest one improvement."])],
  rev=("ul", "What makes a good composition?", ["Clear <b>introduction</b>, <b>body</b> and <b>conclusion</b>.", "Correct <b>spelling</b> and punctuation.", "Stays on the <b>topic</b>; neat presentation."], True),
  ex=("Give two things on a composition checklist. (2 marks)", "A title and correct spelling."),
  quiz=[("m", "A composition ends with a:", "conclusion", ["title", "heading", "stanza"]), ("m", "Feedback should be:", "kind and helpful", ["rude", "silent", "angry"]), ("t", "A checklist helps us assess writing.", True)]),
]
GAME = [("Travelling to visit places", "tourism"), ("Poetry that is spoken or sung", "oral poetry"), ("The voice in a poem", "persona"), ("The position from which a story is told", "point of view")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
