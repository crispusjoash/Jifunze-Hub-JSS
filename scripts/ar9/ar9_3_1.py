"""Arabic Grade 9: 3.1 Guided Writing, Paragraph Writing (greetings)"""
from _h import *

ID, TITLE = "3-1", "Writing Paragraphs: Greetings"
KIQ = ["Why is it important to organise ideas coherently?", "How do linking words improve a paragraph?"]
OUT = [("a", "Organise sentences on greetings in a logical order"), ("b", "Compose a well-organised paragraph about greetings"), ("c", "Develop interest in writing Arabic paragraphs")]
GLOSS = [("فقرة (fiqra)", "A paragraph."), ("جملة (jumla)", "A sentence."), ("Topic sentence", "The sentence that states the main idea of a paragraph."), ("و (wa)", "And."), ("ثم (thumma)", "Then."), ("لكن (lakin)", "But.")]

T = [
 tp("Arranging Sentences in Order",
    ("A paragraph is a group of sentences about one idea. They must follow a sensible order. Here are jumbled sentences: ثم أقول كيف حالك. أولا أقول السلام عليكم. أخيرا أقول شكرا. In order they read: أولا ... ثم ... أخيرا.", "Sentence order", "أولا: first sentence|ثم: middle sentence|أخيرا: last sentence|read it aloud to check"),
    ("To reorganise jumbled sentences, look for the sequence words and the logical order. A greeting comes before a question, and thanks come at the end. Cut the sentences on strips of paper and move them until the paragraph makes sense.", "Jumbled sentences", "find sequence words|greeting before a question|thanks at the end|use paper strips or a game"),
    ("Order", [("أولا", "First"), ("ثم", "Then"), ("بعد ذلك", "After that"), ("أخيرا", "Finally")]),
    ("Arrange it", "Put the jumbled sentences in order.", "أقول السلام عليكم (I say peace be upon you)|أسأل كيف حالك (I ask how are you)|أقول شكرا (I say thank you)|أذهب إلى الصف (I go to class)"),
    ("Why is it important to organise ideas coherently?", "The reader <b>follows</b> the idea.|Sequence words give <b>order</b>.|A jumble is <b>confusing</b>."),
    ("Which word shows the last sentence? (1 mark)", "أخيرا (akhiran)."),
    (("The word for then is:", "ثم", "أولا|أخيرا|لكن"), ("A greeting usually comes:", "before a question", "after goodbye|at the end of a letter|nowhere"), ("A paragraph is about one idea.", True))),
 tp("Writing a Paragraph on Greetings",
    ("A good paragraph has a topic sentence, supporting sentences and a closing sentence. Example: التحية مهمة في حياتنا. أقول السلام عليكم لكل من ألقاه، وأبتسم له. ثم أسأل عن حاله. لذلك نحن نحب بعضنا.", "Three parts", "topic sentence first|supporting sentences next|closing sentence last|one idea only"),
    ("Linking words join ideas. و wa, and; ثم thumma, then; لكن lakin, but; لأن li-anna, because; لذلك li-dhalika, therefore. Example: أقول السلام عليكم لأن السلام تحية جميلة.", "Linking words", "و: and|ثم: then|لكن: but|لأن: because"),
    ("Linker", [("و", "And"), ("ثم", "Then"), ("لكن", "But"), ("لأن", "Because")]),
    ("Write it", "Write a paragraph about greetings.", "Write a topic sentence.|Add three details.|Use linking words.|Close with a final sentence."),
    ("How do linking words improve a paragraph?", "They <b>join</b> ideas smoothly.|They show <b>reasons</b> and order.|They make the writing <b>flow</b>."),
    ("Write the Arabic word for because. (1 mark)", "لأن (li-anna)."),
    (("A paragraph begins with a:", "topic sentence", "closing sentence|question mark|title only"), ("لكن means:", "but", "and|because|then"), ("A closing sentence ends the paragraph.", True))),
 tp("Checking and Enjoying Your Writing",
    ("Check your paragraph. Is it about one idea? Are the sentences in order? Is each sentence complete, with a subject and a verb? Check the spelling, the dots on letters, and the full stops.", "Checklist", "one idea only|sentences in order|spelling and dots|punctuation: ، and ."),
    ("Swap with a partner and read each other's paragraphs. Say what you like and suggest one change. Then rewrite neatly. Write for real readers: a letter to a pen friend in Arabic or a poster of greetings for the class.", "Share and improve", "swap and read|say what you like|suggest one change|rewrite neatly"),
    ("Mark", [(".", "Full stop"), ("،", "Arabic comma"), ("؟", "Question mark"), ("!", "Exclamation mark")]),
    ("Edit it", "Check and rewrite a paragraph.", "Read it aloud.|Use the checklist.|Swap with a partner.|Rewrite neatly."),
    ("Why do we check and share our writing?", "To find and fix <b>mistakes</b>.|Partners give new <b>ideas</b>.|Real readers give a <b>purpose</b>."),
    ("Name one thing to check in a paragraph. (1 mark)", "Spelling, order of sentences, punctuation or one idea."),
    (("The Arabic comma is:", "،", ".|؟|!"), ("Each sentence should be:", "complete", "unfinished|empty|copied"), ("Rewriting neatly improves the work.", True))),
]
GAME = [("A paragraph, in Arabic", "fiqra"), ("The sentence that states the main idea", "topic sentence"), ("Then, in Arabic", "thumma"), ("A sentence, in Arabic", "jumla")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
