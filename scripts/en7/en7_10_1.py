"""English Grade 7: Theme 10 Music"""
from _h import *

ID, TITLE = "10-1", "Music"
KIQ = ["What makes a speech effective?", "Why is it important to make notes?", "Why do we use determiners?", "How do characters show their traits?", "What should one consider when making a list?"]
OUT = [("a", "Plan and deliver a short speech"), ("b", "Make brief notes from a text or talk"), ("c", "Identify and use determiners"), ("d", "Describe characters and their traits"), ("e", "Write packing and shopping lists")]
GLOSS = [("Music", "Sounds arranged to be pleasant or to express feeling."), ("Speech", "A talk given to an audience."), ("Note making", "Writing key points in a short form."), ("Determiner", "A word before a noun that shows which or how many."), ("Trait", "A quality that shows what a character is like."), ("List", "A set of items written one under another.")]

T = [
 tp("Oral Presentations: Delivering Speeches",
    ("A speech has an introduction that greets the audience and states the topic, a body with main points and examples, and a conclusion that sums up. Plan on cards with key words, not full sentences. A topic could be The importance of music in our lives.", "Planning a speech", "introduction, body, conclusion|use key-word cards|know your audience|choose a topic"),
    ("When delivering, stand straight, look at the audience, speak clearly and not too fast, vary your voice and use gestures. Practise before you speak and welcome questions afterward. Give feedback to classmates by naming one good thing and one thing to improve.", "Delivering well", "stand straight|eye contact|clear, steady voice|give kind feedback"),
    ("Part", [("Introduction", "Greets and states the topic"), ("Body", "Gives main points"), ("Conclusion", "Sums up"), ("Gesture", "Body movement that adds meaning")]),
    ("Give a speech", "Give a one-minute speech on music.", "Plan your key points.|Practise once.|Deliver it.|Give and get feedback."),
    ("What makes a speech effective?", "A clear <b>introduction</b>, body, conclusion.|Speak <b>clearly</b> with eye contact.|<b>Practise</b> first."),
    ("Name the three parts of a speech. (1 mark)", "Introduction, body and conclusion."),
    (("A speech ends with a:", "conclusion", "greeting|title|price"), ("While speaking you should:", "look at the audience", "turn away|whisper|run"), ("Practice improves delivery.", True))),
 tp("Study Skills: Note Making",
    ("Note making means writing the key points of a text or talk in a short form. Read or listen first, then pick out main ideas and key words. Leave out unneeded words such as a and the. Use headings, numbers and bullets to organise.", "Making notes", "write key points|use headings and bullets|leave out extra words|organise clearly"),
    ("Use abbreviations and symbols such as e.g., etc., & and no. Write in your own words. Check that your notes are brief and clear enough to revise from later. Make notes from a short passage on the history of music.", "Brief notes", "use abbreviations|own words|keep them brief|revise from them"),
    ("Item", [("Heading", "Names the topic of the notes"), ("Bullet", "Marks a point"), ("e.g.", "Abbreviation for for example"), ("Key word", "A word carrying main meaning")]),
    ("Notes practice", "Make notes from a passage.", "Read the passage.|Pick out key words.|Write brief notes.|Compare with a partner."),
    ("Why is it important to make notes?", "They record <b>key points</b>.|Use <b>headings</b> and bullets.|Notes help us <b>revise</b>."),
    ("What does e.g. stand for? (1 mark)", "For example."),
    (("Notes should be:", "brief and clear", "very long|blank|copied fully"), ("Key words carry the:", "main meaning", "page number|price|date only"), ("Abbreviations can save time.", True))),
 tp("Determiners",
    ("A determiner comes before a noun and tells which or how many. Articles are a, an and the. Demonstratives are this, that, these and those. Possessives are my, your, his, her, our and their. Example: These drums are my brother's.", "Articles, demonstratives, possessives", "a, an, the|this, that, these, those|my, your, our, their|come before nouns"),
    ("Quantifiers show how much or how many: some, any, many, much, few, a little, all, several. Use many and few with count nouns and much and a little with non-count nouns. Numbers such as two and first are also determiners. Write sentences about a music event.", "Quantifiers", "some, any, many, much|few, a little, several|numbers|count and non-count"),
    ("Determiner", [("the", "Article"), ("those", "Demonstrative"), ("their", "Possessive"), ("several", "Quantifier")]),
    ("Spot determiners", "Find determiners in a passage.", "Read the passage.|Underline determiners.|Name each kind.|Write new sentences."),
    ("Why do we use determiners?", "They come before <b>nouns</b>.|They show which or <b>how many</b>.|Kinds: articles, demonstratives, <b>possessives</b>."),
    ("Give one demonstrative determiner. (1 mark)", "These."),
    (("Which is an article?", "an", "these|many|their"), ("Use much with a:", "non-count noun", "count noun only|verb|preposition"), ("Determiners come before nouns.", True))),
 tp("Characters and their Traits",
    ("A character's traits are the qualities that show what they are like, such as kind, selfish, brave or talented. We learn traits from what a character does, says, thinks and how others treat them. Read a story about a young musician.", "Learning about characters", "what they do|what they say|what they think|how others treat them"),
    ("State the trait and then prove it with evidence: Mwende is determined because she practises every day. Compare two characters and discuss which one you admire and why. Write a short character sketch.", "Traits and evidence", "state the trait|give evidence|compare characters|write a sketch"),
    ("Trait", [("brave", "Faces danger"), ("selfish", "Thinks only of self"), ("determined", "Does not give up"), ("generous", "Gives freely")]),
    ("Character sketch", "Write a sketch of a character.", "Name a character.|List two traits.|Give evidence.|Say if you admire them."),
    ("How do characters show their traits?", "By <b>actions</b> and words.|Others' <b>treatment</b> of them.|Support with <b>evidence</b>."),
    ("Give one trait of a good musician. (1 mark)", "Determination."),
    (("A trait is a:", "quality of a character", "kind of paper|type of verb|date"), ("Proof for a trait is called:", "evidence", "noise|sound|fate"), ("Actions show traits.", True))),
 tp("Functional Writing: Packing and Shopping Lists",
    ("A list is a set of items written one under another. A packing list tells what to take on a trip, such as for a music festival: water, a hat, a jersey, money and a ticket. A shopping list names the things to buy with quantities.", "Kinds of lists", "packing list: what to take|shopping list: what to buy|one item per line|add quantities"),
    ("Write a heading, number or bullet each item and keep items short. Group related things, such as food together. Tick items off as you pack or buy. Check spelling. Plan a budget so that the shopping list fits your money.", "Writing a list", "heading and bullets|short items|group related items|tick off items"),
    ("List", [("Packing list", "What to take on a trip"), ("Shopping list", "What to buy"), ("Quantity", "How many or how much"), ("Tick", "Mark of an item done")]),
    ("Make a list", "Write a packing list for a music trip.", "Add a heading.|List ten items.|Group them.|Check spelling."),
    ("What should one consider when making a list?", "A <b>heading</b> and short items.|Add <b>quantities</b>.|Group and <b>tick</b> items."),
    ("What is a packing list? (1 mark)", "A list of things to take on a trip."),
    (("A shopping list shows:", "what to buy", "what to sell|who to meet|where to sleep"), ("A list item is usually:", "short", "very long|a story|a poem"), ("Quantities make a list clearer.", True))),
]
GAME = [("A talk given to an audience", "speech"), ("Writing key points briefly", "note making"), ("A word before a noun showing which or how many", "determiner"), ("A quality that shows what a character is like", "trait")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
