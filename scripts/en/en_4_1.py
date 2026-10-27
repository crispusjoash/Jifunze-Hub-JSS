"""English Grade 9: Theme 4 Consumer Protection: Consumer Laws and Policies"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Consumer Protection"
KIQ = ["Why is selective listening important?", "How do we use predictions when we read?", "How do the present and past perfect show time?", "How do we identify the characters in a play?", "How do narrative and descriptive paragraphs differ?"]
OUT = [("a", "Select required information when listening"), ("b", "Make predictions and check them while reading"), ("c", "Use the present and past perfect aspect correctly"), ("d", "Identify characters and their roles in a play"), ("e", "Write narrative and descriptive paragraphs")]
GLOSS = [("Consumer", "A person who buys or uses goods and services."), ("Consumer rights", "The rights of buyers to safe goods, fair prices and correct information."), ("Selective listening", "Listening for particular information and ignoring the rest."), ("Prediction", "A guess about what will happen next, based on clues."), ("Perfect aspect", "Verb forms with have, has or had that link actions to another time."),
         ("Protagonist", "The main character in a play or story."), ("Narrative", "Writing that tells a story."), ("Descriptive", "Writing that paints a picture of a person, place or thing.")]

T = [
 dict(name="Selective Listening",
  beats=[("Selective listening means listening for particular information and ignoring the rest. Before you listen, find out what you need, such as a price, a date or a rule. For example, in a radio announcement about consumer rights, listen only for the rights and the number to call.", "Listen for what you need", ["decide what you need", "listen for price, date, rule", "ignore extra information", "take short notes"]),
         ("Tips: read the questions first, predict the kind of answer (a number, a name, a place), listen for key words and signal words, and write answers while you listen. Afterwards, check your notes. Consumers use this skill to follow adverts, labels and instructions.", "Tips for selective listening", ["read the questions first", "predict the kind of answer", "listen for key words", "check your notes"])],
  prac=[("sort", "Which information would you listen for?", [("p", "Price"), ("d", "Date"), ("r", "A rule")], [("The offer ends on 30 June", "d"), ("It costs 500 shillings", "p"), ("Goods must carry an expiry date", "r"), ("Returns are within 7 days", "d")]),
        ("act", "Listen for details", "Listen to a short advert and note the details.", ["Read the questions first.", "Listen for the price and date.", "Write the answers.", "Check with a partner."])],
  rev=("ul", "Why is selective listening important?", ["It helps us get the <b>information we need</b>.", "Read the questions first and <b>predict</b> the answer.", "Listen for <b>key words</b> and take notes."], True),
  ex=("What is selective listening? (2 marks)", "Listening for particular information and ignoring the rest."),
  quiz=[("m", "In selective listening you:", "listen for specific information", ["listen to everything equally", "stop listening", "talk"]), ("m", "A good first step is to:", "read the questions", ["close your eyes", "sleep", "leave"]), ("t", "Notes help in selective listening.", True)]),
 dict(name="Intensive Reading: Making Predictions",
  beats=[("A prediction is a guess about what will happen, based on clues. Before reading, look at the title, pictures and headings. While reading, use clues in the text, your own experience and what you already know to guess what happens next.", "What is a prediction?", ["a guess from clues", "look at title and pictures", "use clues in the text", "use what you already know"]),
         ("Check your predictions as you read. Were you right? If not, change your idea and say why. Predicting helps you stay interested, read actively and understand the outcome of a story about consumer rights, such as a shopper who is sold a faulty product.", "Check your predictions", ["read to check", "change wrong ideas", "say why", "stay interested"])],
  prac=[("order", "Put the steps of predicting in order", ["Read the title and look at pictures", "Make a prediction", "Read the text", "Check the prediction", "Change it if needed"]),
        ("act", "Predict and check", "Predict the ending of a short story and then check.", ["Read the title and first paragraph.", "Write your prediction.", "Read to the end.", "Compare with the real ending."])],
  rev=("ul", "How do we use predictions when we read?", ["Use <b>clues</b> in the title, pictures and text.", "<b>Check</b> your prediction as you read.", "Predicting keeps us <b>interested</b> and active."], True),
  ex=("Define a prediction. (1 mark)", "A guess about what will happen based on clues."),
  quiz=[("m", "A prediction is based on:", "clues", ["nothing", "luck only", "the page number"]), ("m", "After predicting, we should:", "check it as we read", ["ignore it", "hide it", "burn it"]), ("t", "Titles and pictures give clues.", True)]),
 dict(name="Present and Past Perfect Aspect",
  beats=[("The present perfect uses has or have plus the past participle. It shows an action that happened at an unspecified time before now, or one that continues to the present. Examples: The shopper has bought a radio. We have read the label.", "Present perfect", ["has/have + past participle", "has bought, have read", "past action with a link to now", "just, already, yet, ever, never"]),
         ("The past perfect uses had plus the past participle. It shows an action that was completed before another past action. Example: The shop had closed before we arrived. She had paid the bill when the receipt was lost. Use the right form to make the order of events clear.", "Past perfect", ["had + past participle", "completed before another past action", "had closed before we arrived", "makes the order clear"])],
  prac=[("sort", "Is the verb present perfect or past perfect?", [("p", "Present perfect"), ("a", "Past perfect")], [("has bought", "p"), ("had closed", "a"), ("have read", "p"), ("had paid", "a"), ("has returned", "p")]),
        ("match", "Complete the sentence", [("She ___ already paid the bill.", "has"), ("The shop ___ closed before we came.", "had"), ("We ___ read the label.", "have"), ("They ___ never complained.", "had never")])],
  rev=("tb", "How do the present and past perfect show time?", ["Aspect", "Form and example"], [["Present perfect", "has/have + past participle: has bought"], ["Past perfect", "had + past participle: had closed"]], True),
  ex=("Write the sentence in the past perfect: The shop closed before we arrived. (2 marks)", "The shop had closed before we arrived."),
  quiz=[("m", "The present perfect uses:", "has or have", ["will", "did", "was"]), ("m", "The past perfect uses:", "had", ["has", "will", "do"]), ("t", "The past perfect shows an action completed before another past action.", True)]),
 dict(name="Play: Identification of Characters",
  beats=[("Characters are the people in a play. The main character, the protagonist, drives the story. The opposing character is the antagonist. Other characters support the story. We learn about characters from what they say, what they do, what others say about them and the stage directions.", "Who are the characters?", ["protagonist: the main character", "antagonist: opposes", "supporting characters", "clues from speech and actions"]),
         ("List the characters in a play and describe each one: name, role, qualities and how they change. In a play about consumer protection, a trader may be dishonest and a consumer brave. Role-play the characters to show their traits.", "Describing characters", ["name and role", "qualities", "how they change", "role-play the traits"])],
  prac=[("match", "Match the term to its meaning", [("Protagonist", "The main character"), ("Antagonist", "The character who opposes"), ("Dialogue", "What characters say"), ("Stage direction", "Instruction for actors")]),
        ("act", "Character chart", "Make a chart of the characters in a play.", ["List the characters.", "Write their role.", "Write two qualities of each.", "Role-play one."])],
  rev=("ul", "How do we identify the characters in a play?", ["Find the <b>protagonist</b> and the <b>antagonist</b>.", "Learn from what characters <b>say and do</b>.", "Note their <b>qualities</b> and how they change."], True),
  ex=("Who is the protagonist? (1 mark)", "The main character."),
  quiz=[("m", "The protagonist is the:", "main character", ["audience", "writer", "stage"]), ("m", "We learn about characters from their:", "words and actions", ["shoes only", "ages only", "names only"]), ("t", "A play has stage directions.", True)]),
 dict(name="Narrative and Descriptive Paragraphs",
  beats=[("A narrative paragraph tells what happened in order. It uses past tense, time words like first, then and finally, and tells events one after another. Example: First, Mary went to the shop. Then she noticed the broken seal. Finally, she returned the item.", "Narrative paragraph", ["tells events in order", "past tense", "first, then, finally", "a sequence of actions"]),
         ("A descriptive paragraph paints a picture with details that appeal to the senses: sight, sound, smell, touch and taste. It uses adjectives and comparisons. Example: The stall was crowded with bright cloths, spice smells and the loud calls of traders.", "Descriptive paragraph", ["details for the senses", "adjectives and comparisons", "paints a picture", "present or past tense"])],
  prac=[("sort", "Is it narrative or descriptive?", [("n", "Narrative"), ("d", "Descriptive")], [("First she entered the shop, then she paid.", "n"), ("The shop was bright, noisy and smelt of fresh bread.", "d"), ("Finally he returned the item.", "n"), ("The cloth was soft, red and smooth.", "d")]),
        ("act", "Write both", "Write a narrative and a descriptive paragraph about a market.", ["Write the narrative paragraph.", "Write the descriptive paragraph.", "Use time words and adjectives.", "Compare them."])],
  rev=("tb", "How do narrative and descriptive paragraphs differ?", ["Type", "Features"], [["Narrative", "Events in order; past tense; first, then, finally"], ["Descriptive", "Sensory details; adjectives; paints a picture"]], True),
  ex=("Give two time words for a narrative. (2 marks)", "First and then."),
  quiz=[("m", "A narrative paragraph tells:", "events in order", ["only colours", "only prices", "only names"]), ("m", "A descriptive paragraph uses:", "sensory details", ["only numbers", "only dates", "only rules"]), ("t", "Adjectives help to describe.", True)]),
]
GAME = [("A buyer of goods and services", "consumer"), ("A guess about what will happen", "prediction"), ("The main character", "protagonist"), ("Writing that tells a story", "narrative")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
