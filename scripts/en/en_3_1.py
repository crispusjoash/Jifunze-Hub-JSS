"""English Grade 9: Theme 3 Environmental Conservation"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Environmental Conservation"
KIQ = ["Why is it important to listen for the main idea?", "How do we work out the meaning of words from context?", "How do modal auxiliaries express different moods?", "How do poets use structure and personification?", "Why is it important to write well-developed paragraphs?"]
OUT = [("a", "Identify the main idea and specific details in a listening text"), ("b", "Infer the meaning of words and relate texts to real life"), ("c", "Use modal auxiliaries to express different moods"), ("d", "Describe the structure of a poem and use personification"), ("e", "Write a well-developed paragraph")]
GLOSS = [("Main idea", "The most important point of a text."), ("Inference", "A conclusion drawn from clues in a text."), ("Context", "The words around a word that help explain its meaning."), ("Modal auxiliary", "A helping verb such as can, may, must, should or would that shows ability, permission or obligation."), ("Personification", "Giving human qualities to an object or idea."),
         ("Stanza", "A group of lines in a poem."), ("Topic sentence", "The sentence that states the main idea of a paragraph."), ("Clincher sentence", "The last sentence of a paragraph that closes the idea.")]

T = [
 dict(name="Listening Comprehension",
  beats=[("When you listen to an argumentative text, such as a talk on protecting forests, listen for the main idea, which is the central point the speaker is making, and for specific details like times, places, names and reasons. Take brief notes while you listen.", "Main idea and details", ["main idea: the central point", "details: who, where, when, why", "take brief notes", "listen for reasons given"]),
         ("An argumentative text gives a claim and supports it with evidence. Listen for words that signal reasons, such as because, therefore and for example. After listening, answer questions, summarise the speaker's argument and say whether you agree and why.", "Listening for an argument", ["claim and evidence", "signal words: because, therefore", "summarise the argument", "say whether you agree"])],
  prac=[("sort", "Is it the main idea or a detail?", [("m", "Main idea"), ("d", "Detail")], [("Trees must be protected", "m"), ("They planted 200 trees in March", "d"), ("Conservation saves our future", "m"), ("The river is 5 km long", "d")]),
        ("act", "Listen and note", "Listen to a talk on conservation and take notes.", ["Listen for the main idea.", "Note three details.", "Write the speaker's reasons.", "State your opinion."])],
  rev=("ul", "Why is it important to listen for the main idea?", ["It tells us the <b>central point</b> of the talk.", "<b>Details</b> support the main idea.", "Signal words show <b>reasons</b>: because, therefore."], True),
  ex=("What is the main idea? (1 mark)", "The central point of a text."),
  quiz=[("m", "An argumentative text gives:", "a claim with evidence", ["only a story", "only a song", "a map"]), ("m", "A signal word for a reason is:", "because", ["blue", "run", "quickly"]), ("t", "We take notes to remember details.", True)]),
 dict(name="Reading for Information and Meaning",
  beats=[("To infer is to work out something that is not directly stated, using clues. When you meet a new word, look at the words around it, called the context. Look for synonyms, examples or explanations nearby. If the context does not help, look it up in a dictionary.", "Using context", ["infer: use clues", "read the words around it", "look for examples", "check a dictionary"]),
         ("Good readers also connect the text to real life. Ask: Where have I seen something like this? Which character or place reminds me of my own area? Making predictions and connections helps you understand and remember what you read about the environment.", "Making connections", ["make predictions", "connect to real life", "compare characters and places", "answer questions from the text"])],
  prac=[("match", "Match the word to its meaning from context", [("Barren", "Unable to grow crops"), ("Conserve", "Protect and save"), ("Degrade", "Make worse"), ("Sustain", "Keep going")]),
        ("act", "Context clues", "Find the meaning of three new words from a passage.", ["Underline each new word.", "Read the sentence around it.", "Guess the meaning.", "Check in a dictionary."])],
  rev=("ul", "How do we work out the meaning of words from context?", ["Read the <b>words around</b> it.", "Look for <b>synonyms</b>, examples and explanations.", "Check a <b>dictionary</b> if needed.", "Connect the text to <b>real life</b>."], True),
  ex=("What does infer mean? (1 mark)", "To work out meaning using clues."),
  quiz=[("m", "Context means:", "the words around a word", ["the title", "the author", "the cover"]), ("m", "To conserve is to:", "protect and save", ["waste", "destroy", "ignore"]), ("t", "Predictions help us understand a text.", True)]),
 dict(name="Modal Auxiliaries",
  beats=[("Modal auxiliaries are helping verbs that show mood: can, could, may, might, will, would, shall, should, must and ought to. They show ability (I can plant trees), permission (You may enter), possibility (It might rain), advice (We should recycle) and obligation (We must protect water).", "What modals show", ["ability: can", "permission: may", "possibility: might", "advice: should; obligation: must"]),
         ("Modals are followed by the base form of the verb with no -s or -ing: She can swim, not She can swims. Questions put the modal first: Should we plant trees? Negatives add not: We must not litter. Make dialogues with modals about caring for the environment.", "Using modals", ["followed by the base verb", "can swim, not can swims", "questions: modal first", "negative: add not"])],
  prac=[("match", "Match the modal to its meaning", [("Can", "Ability"), ("May", "Permission"), ("Might", "Possibility"), ("Must", "Obligation")]),
        ("sort", "Is the modal used correctly?", [("y", "Correct"), ("n", "Wrong")], [("She can swim", "y"), ("She can swims", "n"), ("We must protect trees", "y"), ("We should to plant", "n")])],
  rev=("tb", "How do modal auxiliaries express different moods?", ["Modal", "Meaning"], [["can, could", "Ability"], ["may, might", "Permission, possibility"], ["should, ought to", "Advice"], ["must", "Obligation"]], True),
  ex=("Complete: We ___ protect our forests. (obligation) (1 mark)", "Must."),
  quiz=[("m", "A modal for advice is:", "should", ["can", "swim", "yesterday"]), ("m", "Choose: He can ___", "run", ["runs", "running", "ran"]), ("t", "Modals are followed by the base form of a verb.", True)]),
 dict(name="Poems: Structure and Personification",
  beats=[("A poem is made up of lines grouped into stanzas. Look at the number of lines in each stanza, short and long lines, the rhyme scheme and the rhythm. The structure helps to carry the poet's message, such as a plea to protect the earth.", "Structure of a poem", ["lines and stanzas", "short and long lines", "rhyme scheme", "rhythm"]),
         ("Personification gives human qualities to non-human things: The river whispered to the trees. The earth cries for help. It makes the poem vivid and moves the reader. Find examples in poems, say what each means, then write your own short poem on an environmental topic.", "Personification", ["river whispered", "earth cries for help", "makes the poem vivid", "write your own poem"])],
  prac=[("sort", "Is it personification?", [("y", "Personification"), ("n", "Not personification")], [("The wind whispered secrets", "y"), ("The wind blew hard", "n"), ("The sun smiled on us", "y"), ("The sun was hot", "n")]),
        ("act", "Write a poem", "Write a short poem about the environment using personification.", ["Choose a topic, such as a river.", "Write two stanzas.", "Use one example of personification.", "Read it aloud."])],
  rev=("ul", "How do poets use structure and personification?", ["Poems have <b>lines</b> grouped into <b>stanzas</b>.", "<b>Personification</b> gives human qualities to things.", "It makes the poem <b>vivid</b>."], True),
  ex=("What is personification? (2 marks)", "Giving human qualities to non-human things."),
  quiz=[("m", "A group of lines in a poem is a:", "stanza", ["paragraph", "chapter", "act"]), ("m", "The earth cries for help is:", "personification", ["a fact", "a title", "a question"]), ("t", "Personification makes poems more vivid.", True)]),
 dict(name="Structure of a Paragraph",
  beats=[("A well-formed paragraph has four features: unity (all sentences are about one main idea), coherence (sentences flow logically), adequate development (enough supporting details) and a clear structure. It has a topic sentence, supporting sentences and a clincher sentence.", "Features of a paragraph", ["unity: one main idea", "coherence: logical flow", "enough supporting details", "topic, supporting, clincher"]),
         ("Steps: write a topic sentence that states the main idea; add supporting sentences with facts, examples and reasons; link them with words like first, also and finally; end with a clincher sentence. Example topic sentence: Planting trees helps our environment in many ways.", "Writing a paragraph", ["topic sentence first", "supporting sentences", "linking words", "clincher sentence last"])],
  prac=[("order", "Put the parts of a paragraph in order", ["Topic sentence", "Supporting sentence 1", "Supporting sentence 2", "Clincher sentence"]),
        ("act", "Write a paragraph", "Write a paragraph on how to conserve water.", ["Write a topic sentence.", "Add three supporting sentences.", "Use linking words.", "End with a clincher sentence."])],
  rev=("ul", "Why is it important to write well-developed paragraphs?", ["It makes ideas <b>clear</b> and organised.", "Parts: <b>topic sentence</b>, supporting sentences, <b>clincher</b>.", "Features: unity, coherence, adequate development."], True),
  ex=("Name the first sentence of a paragraph. (1 mark)", "The topic sentence."),
  quiz=[("m", "The sentence that states the main idea is the:", "topic sentence", ["clincher sentence", "title", "question"]), ("m", "Unity means:", "one main idea", ["many ideas", "no ideas", "a long sentence"]), ("t", "A clincher sentence closes the paragraph.", True)]),
]
GAME = [("The most important point", "main idea"), ("Helping verbs like can and must", "modal"), ("Human qualities given to things", "personification"), ("The sentence that states the main idea", "topic sentence")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
