"""English Grade 8: Theme 12 Modern Fashion"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "12-1", "Modern Fashion"
KIQ = ["How does attitude show in speech?", "How do we understand a comprehension passage?", "How do adverbs of frequency and degree work?", "How do we write about characters?", "How do we write a dialogue?"]
OUT = [("a", "Listen and respond to show attitude"), ("b", "Answer comprehension questions on a passage"), ("c", "Use adverbs of frequency and degree"), ("d", "Write about characters in a class reader"), ("e", "Write a dialogue using the writing process")]
GLOSS = [("Fashion", "The style of clothes and appearance that is popular at a time."), ("Attitude", "The way you think and feel about something, shown in how you speak and act."), ("Comprehension", "Understanding what you read or hear."), ("Adverb of frequency", "An adverb that tells how often, such as always."), ("Character sketch", "A written description of a character."),
         ("Dialogue", "A conversation between two or more people."), ("Speech tag", "Words such as she said that show who speaks."), ("Tone of voice", "The way the voice sounds to show feeling.")]

T = [
 dict(name="Listening to Respond: Attitude",
  beats=[("Attitude is the way a speaker feels about a subject. It shows in the choice of words and in the tone of voice: approval, disapproval, enthusiasm, doubt, anger or indifference. When listening to a talk on modern fashion, notice words such as wonderful, awful or fine and how the voice sounds.", "Attitude", ["feelings about a subject", "choice of words", "tone of voice", "approval, doubt, anger"]),
         ("Respond to the speaker's attitude appropriately: show interest to an enthusiastic speaker, comfort an upset speaker, and ask politely about a doubtful one. Use phrases such as I agree, I see what you mean, I am not sure about that. Practise saying a sentence in different attitudes: happy, angry, bored.", "Responding", ["match your response to the attitude", "I agree; I see what you mean", "I am not sure about that", "practise different tones"])],
  prac=[("sort", "Which attitude does the speaker show?", [("p", "Positive"), ("n", "Negative")], [("These clothes are wonderful!", "p"), ("This style is awful.", "n"), ("I love how it looks.", "p"), ("I cannot stand it.", "n"), ("What a great design!", "p"), ("It is a waste of money.", "n")]),
        ("act", "Say it with attitude", "Say 'I like your shirt' in three different tones.", ["Say it happily.", "Say it sarcastically.", "Say it politely.", "Discuss the difference."])],
  rev=("ul", "How does attitude show in speech?", ["Attitude is a speaker's <b>feeling</b> about a subject.", "It shows in <b>word choice</b> and tone of voice.", "Respond in a way that suits the speaker's attitude."], True),
  ex=("What is attitude? (1 mark)", "The way a speaker feels about something."),
  quiz=[("m", "Tone of voice shows:", "feeling", ["spelling", "page numbers", "the date"]), ("m", "Wonderful shows a:", "positive attitude", ["negative attitude", "no attitude", "question"]), ("t", "We can show attitude with our voice.", True)]),
 dict(name="Reading Comprehension",
  beats=[("To answer comprehension questions, first skim the passage for the gist, then read it carefully, then read the questions. Questions may ask for facts in the text (literal), meanings that are suggested (inferential) or your own opinion (evaluative). A passage on fashion might include all three.", "Kinds of questions", ["skim, then read carefully", "literal: facts in the text", "inferential: suggested meaning", "evaluative: your opinion"]),
         ("Find the answer in the passage and underline it. Answer in complete sentences using your own words. For vocabulary questions, use the context. For inference questions, use clues and say why. Check that your answer fully answers the question.", "Answering", ["underline the answer", "complete sentences", "context for vocabulary", "check that it answers the question"])],
  prac=[("match", "Match the question type to what it asks", [("Literal", "What does the text say?"), ("Inferential", "What does it suggest?"), ("Evaluative", "What do you think?"), ("Vocabulary", "What does the word mean here?")]),
        ("act", "Answer questions", "Read a short passage on fashion and answer three questions of different types.", ["Read twice.", "Underline answers.", "Answer in full sentences.", "Check with a partner."])],
  rev=("ul", "How do we understand a comprehension passage?", ["<b>Skim</b>, read carefully, then read the questions.", "Question types: <b>literal</b>, inferential, evaluative.", "Answer in <b>complete sentences</b> using evidence."], True),
  ex=("Name two types of comprehension questions. (2 marks)", "Literal and inferential."),
  quiz=[("m", "A literal question asks for:", "facts in the text", ["your opinion only", "a drawing", "a song"]), ("m", "We answer in:", "complete sentences", ["one letter", "pictures", "numbers only"]), ("t", "Context helps with vocabulary questions.", True)]),
 dict(name="Adverbs of Frequency and Degree",
  beats=[("Adverbs of frequency tell how often something happens: always, usually, often, sometimes, rarely, seldom, never, daily, weekly. They usually go before the main verb but after the verb be. Example: She often wears bright colours. She is always neat.", "Frequency", ["always, usually, often", "sometimes, rarely, never", "before the main verb", "after the verb be"]),
         ("Adverbs of degree tell how much: very, quite, rather, too, extremely, fairly, almost, completely, hardly. They go before the adjective or adverb: The dress is very expensive. It was too tight. He almost forgot. Use them to describe fashion: The style is quite popular.", "Degree", ["very, quite, rather, extremely", "too, almost, hardly", "before the adjective or adverb", "quite popular"])],
  prac=[("sort", "Frequency or degree?", [("f", "Frequency"), ("d", "Degree")], [("always", "f"), ("very", "d"), ("never", "f"), ("quite", "d"), ("often", "f"), ("extremely", "d")]),
        ("match", "Choose the adverb", [("She ___ wears a hat. (every day)", "always"), ("The shoes were ___ small.", "too"), ("He ___ goes shopping. (not often)", "rarely"), ("It is ___ expensive.", "very")])],
  rev=("tb", "How do adverbs of frequency and degree work?", ["Kind", "Examples"], [["Frequency", "always, usually, often, sometimes, rarely, never"], ["Degree", "very, quite, rather, too, extremely, almost"]], True),
  ex=("Give two adverbs of frequency. (2 marks)", "Always and never."),
  quiz=[("m", "An adverb of frequency is:", "often", ["very", "quite", "too"]), ("m", "Adverbs of frequency go:", "before the main verb", ["at the end of the page", "after the full stop", "in the title"]), ("t", "Very is an adverb of degree.", True)]),
 dict(name="Class Reader: Writing about Characters",
  beats=[("A character sketch is a short piece of writing about a character. Include the character's name and role, appearance, personality traits, actions, relationships and how he or she changes. Support each point with evidence from the story. Use the present tense when writing about a character.", "Character sketch", ["name and role", "appearance and traits", "actions and relationships", "evidence; present tense"]),
         ("Plan the sketch: an introduction naming the character, body paragraphs on traits with examples, and a conclusion giving your opinion of the character. Example: Amani is determined. In chapter two she practises daily to make her own designs, which shows her determination. Use linking words such as for example, also and finally.", "Writing it", ["introduction", "traits with examples", "conclusion with your opinion", "linking words"])],
  prac=[("order", "Put a character sketch in order", ["Name the character and role", "Describe appearance and traits", "Give evidence for each trait", "Say how the character changes", "Give your opinion"]),
        ("act", "Write a sketch", "Write a character sketch of a character in your class reader.", ["Name the character.", "List three traits.", "Add evidence.", "Write a conclusion."])],
  rev=("ul", "How do we write about characters?", ["Give the <b>name</b>, role and appearance.", "Describe <b>traits</b> with evidence from the story.", "Use the <b>present tense</b> and finish with your opinion."], True),
  ex=("Name two things to include in a character sketch. (2 marks)", "Traits and evidence."),
  quiz=[("m", "A character sketch is written in the:", "present tense", ["future tense", "no tense", "capitals"]), ("m", "Evidence comes from:", "the story", ["a guess", "the cover", "the price"]), ("t", "We should give our opinion in the conclusion.", True)]),
 dict(name="Writing Process: Dialogues",
  beats=[("A dialogue is a conversation between two or more people. Follow the writing process. Plan the speakers, the setting and the topic, for example two friends choosing clothes for a school event. Draft the conversation, revise it, edit it and publish.", "Planning a dialogue", ["plan speakers and setting", "choose a topic", "draft, revise, edit, publish", "natural speech"]),
         ("Rules for writing dialogue: start a new line for each speaker; put the spoken words in quotation marks; use a comma before the quotation after said; use speech tags such as she said, asked or replied; vary them. Example: \"Which one do you like?\" asked Neema. \"The blue one,\" replied Kofi.", "Rules", ["new line for each speaker", "quotation marks", "comma after said", "speech tags: asked, replied"])],
  prac=[("order", "Put the writing stages in order", ["Plan speakers and setting", "Draft the conversation", "Revise it", "Edit punctuation", "Publish"]),
        ("act", "Write a dialogue", "Write a dialogue between two friends choosing clothes.", ["Plan speakers.", "Use quotation marks.", "Use speech tags.", "Read it aloud with a partner."])],
  rev=("ul", "How do we write a dialogue?", ["Each speaker begins a <b>new line</b>.", "Spoken words go in <b>quotation marks</b> with speech tags.", "Use the <b>writing process</b>: plan, draft, revise, edit, publish."], True),
  ex=("Write a speech tag. (1 mark)", "She asked."),
  quiz=[("m", "Spoken words go in:", "quotation marks", ["brackets", "capitals only", "bold"]), ("m", "A new speaker begins:", "a new line", ["a new page", "a title", "a number"]), ("t", "A dialogue is a conversation.", True)]),
]
GAME = [("The style of clothes that is popular", "fashion"), ("The way you feel about something", "attitude"), ("A conversation between people", "dialogue"), ("Understanding what you read", "comprehension")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
