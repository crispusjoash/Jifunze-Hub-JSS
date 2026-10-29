"""English Grade 7: Theme 4 Leadership"""
from _h import *

ID, TITLE = "4-1", "Leadership"
KIQ = ["What can you do to capture relevant information from a speaker?", "How can you improve your reading?", "Why is it necessary to indicate when an activity takes place?", "What would you consider when selecting a storybook to read?", "How can you organise your ideas logically?"]
OUT = [("a", "Tell specific information from general information and listen selectively"), ("b", "Pick out the main ideas and details in a text"), ("c", "Use the simple present and simple past tense in sentences"), ("d", "Identify characters and make predictions from a class reader"), ("e", "Develop a paragraph using examples and incidents")]
GLOSS = [("Leadership", "Guiding and inspiring others towards a goal."), ("Selective listening", "Listening for particular information."), ("Detail", "A small piece of information that supports a main idea."), ("Prediction", "A guess about what will happen next."), ("Incident", "A particular event, used as an example."), ("Supporting sentence", "A sentence that gives more detail on the topic.")]

T = [
 tp("Listening Comprehension: Selective Listening",
    ("General listening means getting the overall idea of a talk, while selective listening means listening for particular information, such as a name, date or place. Decide what you need before the speaker begins, then focus on it. Practise with a talk on leadership.", "General and specific listening", "general: the overall idea|specific: names, dates, places|decide what you need|focus on it"),
    ("Take short notes of the specific information you hear. Look at the speaker, avoid distractions and think about what is said. After listening, answer questions about the talk. Listening well is a mark of a good leader.", "Listening skills", "face the speaker|avoid distractions|jot key points|answer questions"),
    ("Listening type", [("General listening", "Get the overall idea"), ("Selective listening", "Listen for particular facts"), ("Note taking", "Write key points"), ("Focus", "Pay full attention")]),
    ("Listen for facts", "Listen to a talk about a leader.", "Read the questions first.|Listen for the answers.|Write short notes.|Check with a partner."),
    ("What can you do to capture relevant information from a speaker?", "Decide what you <b>need</b> to hear.|Take brief <b>notes</b>.|<b>Focus</b> on the speaker."),
    ("What is selective listening? (1 mark)", "Listening for particular information."),
    (("Before a talk you should decide:", "what information you need", "to sleep|to leave|to talk loudly"), ("Notes should be:", "short", "very long|blank|copied fully"), ("Good leaders listen well.", True))),
 tp("Intensive Reading: Main Ideas and Details",
    ("Every paragraph has a main idea, often found in the first or last sentence. The details are the facts, examples and reasons that support it. Read a text on gender and leadership, then underline the main idea in each paragraph.", "Main ideas", "main idea in each paragraph|often first or last sentence|underline it|details support it"),
    ("To read for details, ask who, what, when, where, why and how. Fill in a mind map with the main idea in the centre and the details around it. Share how you read: previewing, skimming and rereading help you understand more.", "Details and mind maps", "ask who, what, when, where|main idea in the centre|details around it|reread to understand"),
    ("Element", [("Main idea", "The key point of a paragraph"), ("Detail", "Fact or example supporting it"), ("Mind map", "Diagram of ideas"), ("Previewing", "Looking before reading")]),
    ("Mind map", "Make a mind map of a passage.", "Read the passage.|Write the main idea in the centre.|Add three details.|Present it."),
    ("How can you improve your reading?", "Find the <b>main idea</b> of each paragraph.|<b>Details</b> support the main idea.|Use a <b>mind map</b>."),
    ("Where is a main idea often found? (1 mark)", "In the first or last sentence."),
    (("Facts that support the main idea are:", "details", "titles|authors|margins"), ("A mind map has the main idea:", "in the centre", "at the edge|nowhere|hidden"), ("Rereading can help understanding.", True))),
 tp("Verbs and Tense: Present and Past",
    ("Use the simple present tense for regular actions and facts: The leader listens to the people. With he, she and it, the verb takes s. Use the simple past for finished actions: The leader listened yesterday. Time words guide the choice.", "Present and past", "present: regular actions|add s for he, she, it|past: finished actions|use time words"),
    ("Make questions and negatives with do and did: Does she lead? She does not lead. Did he speak? He did not speak. After did, the verb returns to its base form. Write sentences about leadership issues, such as how leaders treat everyone fairly.", "Questions and negatives", "do and does in the present|did in the past|base form after did|write about leadership"),
    ("Sentence", [("She leads the club.", "Present"), ("She led the club.", "Past"), ("Did he speak?", "Past question"), ("He does not speak.", "Present negative")]),
    ("Tense sentences", "Write sentences about a leader.", "Write three present sentences.|Write three past sentences.|Add a question.|Check the verbs."),
    ("Why is it necessary to indicate when an activity takes place?", "Tense shows <b>time</b>.|Add <b>s</b> for he, she, it.|Use <b>did</b> for past questions."),
    ("Give the present tense with she of the verb lead. (1 mark)", "Leads."),
    (("He speaks every day is in the:", "simple present", "simple past|future|perfect"), ("After did, the verb is in the:", "base form", "past form|s form|ing form"), ("Yesterday goes with the simple past.", True))),
 tp("Intensive Reading: Class Readers",
    ("A class reader is a book the whole class reads. Study its main characters: who they are, how they act and what they say. The characters may be leaders or followers, brave or fearful. Discuss how they make the story flow.", "Main characters", "who they are|how they act|what they say|how they move the story"),
    ("Make predictions from the title and the sections already read. Say what you think will happen and why. Then read on and check. Outline the role of each character and write a short summary of a chapter in your own words.", "Predicting and summarising", "predict from the title|give a reason|read on and check|summarise a chapter"),
    ("Term", [("Character", "A person or animal in a story"), ("Prediction", "Guess about what comes next"), ("Summary", "Short account of what happened"), ("Chapter", "A section of a book")]),
    ("Character chart", "Make a chart of characters.", "List main characters.|Describe each one.|Predict what each will do.|Check as you read."),
    ("What would you consider when selecting a storybook to read?", "Know the main <b>characters</b>.|<b>Predict</b> and check.|Write a <b>summary</b>."),
    ("What is a prediction? (1 mark)", "A guess about what will happen next."),
    (("A person in a story is a:", "character", "stanza|verse|page"), ("A short account of a chapter is a:", "summary", "title|price|map"), ("Characters help the story move on.", True))),
 tp("Paragraphing: Using Examples and Incidents",
    ("A paragraph develops one idea. It begins with a topic sentence, followed by supporting sentences that give examples and incidents, then a closing sentence. An example is a case that shows the idea; an incident is a particular event that happened.", "Developing a paragraph", "topic sentence first|supporting sentences|examples and incidents|a closing sentence"),
    ("Topic sentence: A good leader sets a good example. Example: The head girl always arrives early. Incident: Last term she cleaned the dining hall with the others. Plan ideas on a mind map, write the paragraph and ask a classmate to review it.", "Writing a paragraph", "state the idea|add an example|add an incident|peer review"),
    ("Part", [("Topic sentence", "Main idea"), ("Example", "A case showing the idea"), ("Incident", "A particular event"), ("Closing sentence", "Rounds off the paragraph")]),
    ("Write it", "Write a paragraph on a good leader.", "Write the topic sentence.|Add an example.|Add an incident.|End with a closing sentence."),
    ("How can you organise your ideas logically?", "Begin with a <b>topic</b> sentence.|Support with <b>examples</b> and incidents.|<b>Review</b> with a peer."),
    ("What is an incident? (1 mark)", "A particular event that happened."),
    (("An example in a paragraph:", "supports the main idea", "ends the text|is the title|repeats the topic only"), ("A paragraph has how many main ideas?", "one", "ten|none|five"), ("Peers can help improve writing.", True))),
]
GAME = [("Guiding others towards a goal", "leadership"), ("Listening for particular information", "selective listening"), ("A guess about what happens next", "prediction"), ("A particular event used as an example", "incident")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
