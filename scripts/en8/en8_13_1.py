"""English Grade 8: Theme 13 Consumer Protection"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "13-1", "Consumer Protection"
KIQ = ["How do we listen to poems?", "Which strategies help us to comprehend a text?", "How do compound sentences join ideas?", "How does personification work?", "How do we write a narrative composition?"]
OUT = [("a", "Listen to poems and respond"), ("b", "Use comprehension strategies to read intensively"), ("c", "Write compound sentences"), ("d", "Identify style: personification and other devices"), ("e", "Write a narrative composition")]
GLOSS = [("Consumer protection", "Laws and measures that protect buyers from unfair or unsafe goods and services."), ("Compound sentence", "Two or more simple sentences joined by a conjunction such as and, but or or."), ("Clause", "A group of words with a subject and a verb."), ("Personification", "Giving human qualities to non-human things."), ("Inference", "A conclusion drawn from clues in a text."),
         ("Rights", "Things a person is entitled to, such as safe goods and correct information."), ("Complaint", "A statement that something is wrong or unsatisfactory."), ("Receipt", "A paper showing that you have paid.")]

T = [
 dict(name="Extensive Listening: Poems",
  beats=[("When you listen to a poem, listen for the topic, the feelings, the sounds and the pictures the words create. Poems about consumer protection may warn about cheating traders or urge buyers to check labels. Listen for rhyme, rhythm and repeated words.", "Listening to a poem", ["topic and feelings", "rhyme and rhythm", "repeated words", "pictures in words"]),
         ("After listening, say what the poem is about, who is speaking and what the message is, and give your opinion. Retell it in your own words. You can listen to recorded poems or a performance by a poet, and notice how the voice shows feeling. Then recite a short poem yourself.", "Responding", ["what is it about?", "who is speaking? what message?", "retell in your own words", "recite a poem yourself"])],
  prac=[("sort", "Is it a sound feature or a meaning feature of a poem?", [("s", "Sound"), ("m", "Meaning")], [("Rhyme", "s"), ("Message", "m"), ("Rhythm", "s"), ("Topic", "m"), ("Repetition", "s"), ("Feeling", "m")]),
        ("act", "Listen to a poem", "Listen to a poem and respond.", ["Listen twice.", "Say the topic.", "Say the message.", "Give your opinion."])],
  rev=("ul", "How do we listen to poems?", ["Listen for the <b>topic</b>, feelings and message.", "Notice <b>rhyme</b>, rhythm and repetition.", "Respond by retelling and giving your <b>opinion</b>."], True),
  ex=("Name two sound features of a poem. (2 marks)", "Rhyme and rhythm."),
  quiz=[("m", "Rhyme is:", "matching end sounds", ["a title", "a page", "a number"]), ("m", "After listening we should:", "say what the message is", ["leave", "sleep", "shout"]), ("t", "A poet's voice can show feeling.", True)]),
 dict(name="Intensive Reading: Comprehension Strategies",
  beats=[("Good readers use strategies. Before reading: preview the title, headings and pictures and predict. During reading: visualise, question, connect to what you know and re-read confusing parts. After reading: summarise, check predictions and decide what you think. A text on consumer rights can be read this way.", "Before, during and after", ["before: preview and predict", "during: visualise and question", "re-read confusing parts", "after: summarise"]),
         ("To infer, combine clues in the text with your own knowledge. If a shopkeeper hides the receipt book, you can infer that he may not want to give receipts. Use context to work out new words and write short notes. Choose the strategy that fits the task.", "Inferring and context", ["clues + your knowledge", "context for new words", "short notes", "choose the right strategy"])],
  prac=[("sort", "When do you use the strategy?", [("b", "Before reading"), ("d", "During reading"), ("a", "After reading")], [("Predict from the title", "b"), ("Visualise the scene", "d"), ("Summarise the text", "a"), ("Preview the headings", "b"), ("Re-read a confusing part", "d"), ("Check your predictions", "a")]),
        ("act", "Use the strategies", "Use strategies before, during and after reading a text on consumer rights.", ["Predict from the title.", "Question as you read.", "Write a summary.", "Check your prediction."])],
  rev=("ul", "Which strategies help us to comprehend a text?", ["<b>Before</b>: preview and predict.", "<b>During</b>: visualise, question, re-read.", "<b>After</b>: summarise and check predictions."], True),
  ex=("Name two strategies used while reading. (2 marks)", "Visualising and questioning."),
  quiz=[("m", "Summarising is done:", "after reading", ["before the title", "never", "only on holiday"]), ("m", "To infer is to:", "work out meaning from clues", ["copy", "guess wildly", "skip"]), ("t", "Predicting uses the title and pictures.", True)]),
 dict(name="Compound Sentences",
  beats=[("A compound sentence has two or more independent clauses, each with its own subject and verb, joined by a coordinating conjunction: and, but, or, so, yet, for, nor. Example: The shop sold fake goods, and the customers complained. A comma usually comes before the conjunction.", "Compound sentences", ["two independent clauses", "joined by and, but, or, so, yet", "each has a subject and verb", "comma before the conjunction"]),
         ("Choose the conjunction for the meaning: and adds, but contrasts, or gives a choice, so shows a result. Example: She checked the label, but it was missing. We can complain, or we can return the item. Join short sentences into compound ones to make writing smoother. A semicolon can also join two related clauses.", "Choosing the conjunction", ["and: adds", "but: contrasts", "or: choice", "so: result"])],
  prac=[("match", "Choose the conjunction", [("The shirt was cheap, ___ it tore at once.", "but"), ("We can return it, ___ we can exchange it.", "or"), ("The label was missing, ___ she complained.", "so"), ("He checked the date ___ read the label.", "and")]),
        ("sort", "Is the sentence compound or simple?", [("c", "Compound"), ("s", "Simple")], [("The shop closed early.", "s"), ("The shop closed, and we went home.", "c"), ("She read the label.", "s"), ("She read the label, but it was unclear.", "c")])],
  rev=("ul", "How do compound sentences join ideas?", ["Two <b>independent clauses</b> joined by a conjunction.", "<b>And</b> adds, <b>but</b> contrasts, <b>or</b> gives a choice, <b>so</b> shows a result.", "A comma usually comes before the conjunction."], True),
  ex=("Join with a conjunction: It was cheap. It broke. (1 mark)", "It was cheap, but it broke."),
  quiz=[("m", "A conjunction showing contrast is:", "but", ["and", "or", "so"]), ("m", "A compound sentence has:", "two or more independent clauses", ["one word", "no verb", "only a noun"]), ("t", "So shows a result.", True)]),
 dict(name="Class Reader: Style and Personification",
  beats=[("Style is the way a writer uses language. Personification is a device in which human qualities are given to things, animals or ideas. Examples: The wind whispered; the market shouted for attention; the shop door welcomed us. It makes descriptions lively and helps readers to imagine.", "Personification", ["human qualities for non-human things", "the wind whispered", "makes writing lively", "helps us to imagine"]),
         ("Other style features: similes and metaphors, repetition, dialogue, description and humour. To study style, find an example, name the device, explain its effect and say what it tells us about a character or mood. Write your own sentence with personification about a busy market.", "Studying style", ["find an example", "name the device", "explain its effect", "write your own"])],
  prac=[("sort", "Is it personification?", [("y", "Personification"), ("n", "Not personification")], [("The wind whispered secrets.", "y"), ("The wind blew hard.", "n"), ("The shop door welcomed us.", "y"), ("The shop was big.", "n"), ("The sun smiled at the market.", "y")]),
        ("act", "Write it", "Write three sentences with personification.", ["Choose a place.", "Give it a human action.", "Write three sentences.", "Read them aloud."])],
  rev=("ul", "How does personification work?", ["It gives <b>human qualities</b> to things.", "It makes writing <b>vivid</b>.", "To study it, name the device and explain its <b>effect</b>."], True),
  ex=("What is personification? (2 marks)", "Giving human qualities to non-human things."),
  quiz=[("m", "The wind whispered is:", "personification", ["a simile", "a fact", "a title"]), ("m", "Style is:", "how a writer uses language", ["the page size", "the price", "the cover"]), ("t", "Personification makes descriptions lively.", True)]),
 dict(name="Narrative Composition",
  beats=[("A narrative composition tells a story with a beginning, a middle and an end. For a story about consumer protection, a buyer may be cheated, complain, and get justice. Plan characters, setting, the problem, events, climax and ending, and give the story a title.", "Planning", ["characters and setting", "problem and events", "climax", "ending; title"]),
         ("Write in the past tense. Open with an interesting beginning, use time words, dialogue and describing words, show feelings, and end with a lesson. Check that events are in order. Revise for clarity, edit spelling and punctuation, and write a neat final copy.", "Writing it", ["interesting beginning", "time words and dialogue", "feelings and description", "ending with a lesson; edit"])],
  prac=[("order", "Put the narrative in order", ["A buyer is cheated", "She complains to the shopkeeper", "She reports to the authorities", "She gets her money back", "She learns to check goods and keep receipts"]),
        ("act", "Write a story", "Write a narrative about a consumer who stands up for his or her rights.", ["Plan the events.", "Write the story.", "Add dialogue.", "Edit and give a title."])],
  rev=("ul", "How do we write a narrative composition?", ["Plan <b>characters</b>, setting, problem, climax, ending.", "Write in the <b>past tense</b> with time words and dialogue.", "End with a <b>lesson</b>; revise and edit."], True),
  ex=("Name two parts of a narrative. (2 marks)", "The problem and the ending."),
  quiz=[("m", "A narrative needs:", "a beginning, middle and end", ["only a title", "only a list", "only dates"]), ("m", "We write a narrative mainly in:", "the past tense", ["the future tense", "commands", "questions"]), ("t", "We should edit our work.", True)]),
]
GAME = [("Laws that protect buyers", "consumer protection"), ("Two clauses joined by and, but or or", "compound sentence"), ("Giving human qualities to things", "personification"), ("A paper showing you have paid", "receipt")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
