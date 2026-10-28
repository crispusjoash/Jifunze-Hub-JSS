"""English Grade 8: Theme 14 Sports: Olympics"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "14-1", "Sports: Olympics"
KIQ = ["Why do silent letters matter in pronunciation and spelling?", "How do we summarise a text?", "How do the active and passive voice differ?", "How do we relate ideas in a story to real life?", "How do we write a descriptive composition?"]
OUT = [("a", "Pronounce words with silent letters and use intonation"), ("b", "Summarise a text and make notes"), ("c", "Use the active and passive voice"), ("d", "Relate ideas in a class reader to real life"), ("e", "Write a descriptive composition")]
GLOSS = [("Olympics", "An international sports competition held every four years."), ("Silent letter", "A letter that is written but not pronounced, such as k in knee."), ("Intonation", "The rise and fall of the voice when speaking."), ("Summary", "A short account of the main points of a text."), ("Active voice", "A sentence in which the subject does the action."),
         ("Passive voice", "A sentence in which the subject receives the action."), ("Descriptive writing", "Writing that creates a picture of a person, place or event."), ("Sensory detail", "A detail that appeals to sight, sound, smell, touch or taste.")]

T = [
 dict(name="Pronunciation and Intonation: Silent Letters",
  beats=[("Some words contain silent letters, which are written but not pronounced: k in knee and know; w in write and wrist; b in lamb and climb; h in hour and honest; g in gnat and sign; l in calm and half; t in listen and castle. Learn them as part of the spelling.", "Silent letters", ["k: knee, know", "w: write, wrist", "b: lamb, climb", "h, g, l, t: hour, sign, calm, listen"]),
         ("Intonation is the rise and fall of the voice. A falling tone is used for statements and commands: We won the race. A rising tone is used for yes/no questions: Did we win? and shows surprise or doubt. Practise reading sports commentary, using intonation to show excitement.", "Intonation", ["falling tone: statements", "rising tone: yes/no questions", "shows surprise or doubt", "practise with commentary"])],
  prac=[("sort", "Which letter is silent?", [("k", "k"), ("w", "w"), ("b", "b")], [("knee", "k"), ("write", "w"), ("lamb", "b"), ("know", "k"), ("wrist", "w"), ("climb", "b")]),
        ("act", "Say it with intonation", "Say five sentences with the right intonation.", ["Say a statement with a falling tone.", "Say a question with a rising tone.", "Say an exclamation.", "Record and compare."])],
  rev=("ul", "Why do silent letters matter in pronunciation and spelling?", ["Silent letters are <b>written but not pronounced</b>: knee, write, lamb.", "Learn them as part of the <b>spelling</b>.", "<b>Intonation</b>: falling for statements, rising for questions."], True),
  ex=("Give two words with a silent letter. (2 marks)", "Knee and write."),
  quiz=[("m", "The silent letter in knee is:", "k", ["n", "e", "none"]), ("m", "A yes/no question usually has:", "a rising tone", ["a falling tone", "no tone", "a whisper"]), ("t", "Silent letters are written but not said.", True)]),
 dict(name="Study Skills: Summary and Note Making",
  beats=[("A summary is a short account of the main points of a text, in your own words. To write one: read the text, find the main idea of each paragraph, underline key points, leave out examples and details, and write the points in order in complete sentences. A summary is usually about a third of the original.", "Writing a summary", ["main idea of each paragraph", "underline key points", "leave out examples", "about one third of the original"]),
         ("Notes are shorter than a summary: key words and phrases under headings, with bullets and abbreviations. Make notes first, then expand them into a summary. Practise on a passage about the Olympics. A good summary is accurate, brief and complete, and has no personal opinion.", "Notes and summaries", ["notes: key words under headings", "expand notes into a summary", "accurate, brief, complete", "no personal opinion"])],
  prac=[("order", "Put the steps of summarising in order", ["Read the text", "Find the main idea of each paragraph", "Underline key points", "Write them in your own words", "Check the length"]),
        ("act", "Summarise", "Summarise a passage about the Olympics in four sentences.", ["Read twice.", "Underline key points.", "Write the summary.", "Check the length."])],
  rev=("ul", "How do we summarise a text?", ["Find the <b>main idea</b> of each paragraph.", "Leave out <b>examples</b> and details.", "Write in your <b>own words</b>, in order, in about a third of the length."], True),
  ex=("Give two steps of writing a summary. (2 marks)", "Underline key points and write in your own words."),
  quiz=[("m", "A summary should be:", "brief", ["longer than the text", "full of opinions", "unreadable"]), ("m", "A summary leaves out:", "examples", ["the main idea", "key points", "the order"]), ("t", "A summary is written in our own words.", True)]),
 dict(name="Active and Passive Voice",
  beats=[("In the active voice the subject does the action: The athlete broke the record. In the passive voice the subject receives the action: The record was broken by the athlete. The focus changes from the doer to the receiver.", "Two voices", ["active: subject does the action", "passive: subject receives the action", "The athlete broke the record", "The record was broken by the athlete"]),
         ("To change active to passive: make the object the new subject, use a form of be (is, was, will be, has been) plus the past participle, and put the doer after by (or leave it out). Example: The team won the medal. The medal was won by the team. Use the passive when the doer is unknown or unimportant: The stadium was built in 2012.", "Changing the voice", ["object becomes the subject", "be + past participle", "doer after by, or omitted", "use when the doer is unknown"])],
  prac=[("sort", "Active or passive?", [("a", "Active"), ("p", "Passive")], [("The coach trained the team.", "a"), ("The team was trained by the coach.", "p"), ("The athlete won a medal.", "a"), ("A medal was won by the athlete.", "p"), ("The race was cancelled.", "p"), ("The crowd cheered.", "a")]),
        ("match", "Change to the passive", [("The team won the match.", "The match was won by the team."), ("She wrote the report.", "The report was written by her."), ("They built the stadium.", "The stadium was built by them."), ("He broke the record.", "The record was broken by him.")])],
  rev=("tb", "How do the active and passive voice differ?", ["Voice", "Example"], [["Active", "The athlete broke the record."], ["Passive", "The record was broken by the athlete."]], True),
  ex=("Change to the passive: The team won the cup. (2 marks)", "The cup was won by the team."),
  quiz=[("m", "In the passive voice the subject:", "receives the action", ["does the action", "is missing", "is a verb"]), ("m", "The passive uses:", "be + past participle", ["do + verb", "will + noun", "have + adjective"]), ("t", "The doer can be left out in the passive.", True)]),
 dict(name="Class Reader: Relating Ideas to Real Life",
  beats=[("The ideas in a story, such as determination, fair play or teamwork, connect to real life. In a story about an athlete we can see how training, perseverance and sportsmanship lead to success, as in real athletes at the Olympics. Ask: Where do I see this idea in real life?", "Ideas and real life", ["determination, fair play, teamwork", "training and perseverance", "compare with real athletes", "where do I see this idea?"]),
         ("Explain the link with evidence from the story and an example from real life. State the lesson and how it applies to you at school or at home. For example, practising every day like the athlete in the story can help you improve in your own sport or lessons.", "Explaining the link", ["evidence from the story", "example from real life", "state the lesson", "apply it at school and home"])],
  prac=[("match", "Match the idea in a story to real life", [("Perseverance", "Training daily to improve"), ("Fair play", "Obeying the rules in a match"), ("Teamwork", "Passing the ball to a teammate"), ("Honesty", "Admitting a foul")]),
        ("act", "Link ideas", "Link three ideas in your class reader to real life.", ["List three ideas.", "Give story evidence.", "Give a real-life example.", "Share."])],
  rev=("ul", "How do we relate ideas in a story to real life?", ["Pick <b>ideas</b> such as perseverance and teamwork.", "Give evidence from the <b>story</b> and an example from <b>life</b>.", "State the <b>lesson</b> and how to apply it."], True),
  ex=("Give one idea from a sports story and a real-life example. (2 marks)", "Perseverance; training daily to improve."),
  quiz=[("m", "Fair play means:", "obeying the rules", ["cheating", "running away", "refusing to play"]), ("m", "Perseverance means:", "keeping trying", ["giving up", "hiding", "boasting"]), ("t", "Stories can show ideas that matter in real life.", True)]),
 dict(name="Descriptive Writing",
  beats=[("Descriptive writing paints a picture of a person, place or event. Use the five senses: what you see, hear, smell, touch and taste. Use vivid adjectives, strong verbs, adverbs and comparisons such as similes. Example: The stadium roared, and the bright flags rippled like waves.", "Painting a picture", ["use the five senses", "vivid adjectives and strong verbs", "similes and metaphors", "the stadium roared"]),
         ("Plan: an introduction giving the place and time, body paragraphs on different aspects (sights, sounds, smells, people, action) and a conclusion about your feelings. Keep to one tense. Show, do not tell: not The crowd was excited, but The crowd leapt from their seats, shouting. Revise and edit your description of an Olympic final.", "Planning and writing", ["introduction: place and time", "body: senses and action", "conclusion: feelings", "show, do not tell"])],
  prac=[("sort", "Which sense does the detail appeal to?", [("s", "Sight"), ("h", "Hearing"), ("m", "Smell")], [("bright flags rippling", "s"), ("the roar of the crowd", "h"), ("the smell of roasted maize", "m"), ("glittering medals", "s"), ("whistles blowing", "h"), ("the smell of fresh grass", "m")]),
        ("act", "Describe a match", "Describe a sports event using at least three senses.", ["Plan with a senses chart.", "Write an introduction.", "Write two body paragraphs.", "Conclude with your feelings."])],
  rev=("ul", "How do we write a descriptive composition?", ["Use the <b>five senses</b> and vivid language.", "<b>Introduction</b>, body paragraphs and conclusion.", "<b>Show, do not tell</b>; keep to one tense."], True),
  ex=("Name two features of descriptive writing. (2 marks)", "Sensory details and vivid adjectives."),
  quiz=[("m", "Descriptive writing uses:", "the five senses", ["only numbers", "only dates", "only rules"]), ("m", "A simile compares using:", "like or as", ["because", "but", "or"]), ("t", "We should keep to one tense.", True)]),
]
GAME = [("An international sports competition", "olympics"), ("A letter written but not said", "silent letter"), ("A short account of main points", "summary"), ("The subject receives the action", "passive voice")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
