"""English Grade 9: Theme 10 Social and Mass Media"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "10-1", "Social and Mass Media"
KIQ = ["How do we give an impromptu speech?", "Why do we make notes?", "How do numerals and ordinals work as determiners?", "What do we learn from the outcomes of a play project?", "How do we fill in application forms?"]
OUT = [("a", "Deliver an impromptu speech with confidence"), ("b", "Make notes from a text using suitable procedures"), ("c", "Use numerals and ordinals as determiners"), ("d", "Discuss the outcomes of a play project"), ("e", "Fill in application forms accurately")]
GLOSS = [("Mass media", "Means of communicating to many people, such as radio, television and newspapers."), ("Social media", "Websites and apps on which people share content and talk to each other."), ("Impromptu speech", "A speech given with little or no preparation."), ("Note making", "Writing down the key points of a text in short form."), ("Determiner", "A word before a noun that shows which or how many, such as the, this, two."),
         ("Numeral", "A word for a number, such as three."), ("Ordinal", "A number showing position, such as first, second."), ("Bursary", "Money given to help a student pay school fees.")]

T = [
 dict(name="Impromptu Speeches",
  beats=[("An impromptu speech is given with little or no preparation. You may be asked to speak on a topic such as the effect of social media. Stay calm, take a few seconds to think, choose two or three main points and organise them into a beginning, middle and end.", "Speaking on the spot", ["stay calm", "think for a few seconds", "choose two or three points", "beginning, middle, end"]),
         ("Use a simple structure: introduce the topic, give your points with an example each, then conclude. Speak clearly, look at the audience, use gestures and avoid filler words like um and you know. Practise by picking a topic at random and speaking for one minute.", "Structure and delivery", ["introduce, points, conclude", "an example for each point", "look at the audience", "avoid um and you know"])],
  prac=[("order", "Put the steps of an impromptu speech in order", ["Take a moment to think", "Choose two or three points", "Introduce the topic", "Give points with examples", "Conclude"]),
        ("act", "One-minute speech", "Speak for one minute on a topic from a card.", ["Pick a topic at random.", "Think for ten seconds.", "Speak for one minute.", "Get feedback from the class."])],
  rev=("ul", "How do we give an impromptu speech?", ["Stay <b>calm</b> and think briefly.", "Choose <b>two or three points</b>.", "Use <b>introduction</b>, points, <b>conclusion</b>.", "Speak clearly and avoid filler words."], True),
  ex=("What is an impromptu speech? (1 mark)", "A speech given with little or no preparation."),
  quiz=[("m", "An impromptu speech is given with:", "little preparation", ["a long script", "a week of practice", "no audience"]), ("m", "Which is a filler word?", "um", ["first", "finally", "because"]), ("t", "A speech should have a beginning, middle and end.", True)]),
 dict(name="Note Making",
  beats=[("Note making is writing the key points of a text in short form. Read the text, find the main idea of each paragraph, then write only key words and phrases. Use headings, numbers, bullets and abbreviations such as e.g. and etc.", "Making notes", ["find the main idea", "key words and phrases only", "headings, numbers, bullets", "abbreviations"]),
         ("Good notes are brief, organised and in your own words. Leave out examples and repeated information. Use indentation for sub-points. Make notes on a passage about the media, then use them to write a summary or to revise later.", "Good notes", ["brief and organised", "your own words", "leave out repetition", "use for summaries and revision"])],
  prac=[("sort", "Should it go in notes?", [("y", "Include"), ("n", "Leave out")], [("The main idea of each paragraph", "y"), ("A long example", "n"), ("Key dates and names", "y"), ("Repeated information", "n")]),
        ("act", "Make notes", "Make notes on a passage about mass media.", ["Read the passage.", "Underline key words.", "Write brief notes under headings.", "Use them to write a summary."])],
  rev=("ul", "Why do we make notes?", ["To record <b>key points</b> in short form.", "To help us <b>revise</b> and summarise.", "Use headings, bullets and abbreviations."], True),
  ex=("Give two features of good notes. (2 marks)", "They are brief and organised."),
  quiz=[("m", "Notes should be:", "brief", ["very long", "unreadable", "copied word for word"]), ("m", "e.g. means:", "for example", ["every day", "end game", "each one"]), ("t", "We can use notes to revise.", True)]),
 dict(name="Determiners: Numerals and Ordinals",
  beats=[("Determiners come before a noun to show which one or how many. Numerals (cardinal numbers) show quantity: one, two, three, ten. Example: three newspapers, five radio stations. Ordinals show position or order: first, second, third, fourth, twentieth. Example: the first page, the third channel.", "Numerals and ordinals", ["numerals: one, two, three", "three newspapers", "ordinals: first, second, third", "the first page"]),
         ("Ordinals are formed by adding -th to most numbers: fourth, fifth, tenth. Irregular ones: first, second, third, fifth (five → fifth), ninth (nine → ninth), twelfth. Use the before ordinals: the second channel. Use numerals without the: two channels.", "Forming ordinals", ["add -th: fourth, tenth", "first, second, third", "five → fifth; nine → ninth", "the + ordinal"])],
  prac=[("match", "Change to the ordinal", [("One", "First"), ("Two", "Second"), ("Five", "Fifth"), ("Twelve", "Twelfth")]),
        ("sort", "Numeral or ordinal?", [("n", "Numeral"), ("o", "Ordinal")], [("three", "n"), ("third", "o"), ("ten", "n"), ("tenth", "o"), ("five", "n"), ("fifth", "o")])],
  rev=("tb", "How do numerals and ordinals work as determiners?", ["Type", "Examples"], [["Numeral", "one, two, three newspapers"], ["Ordinal", "first, second, third page"]], True),
  ex=("Write the ordinal for twelve. (1 mark)", "Twelfth."),
  quiz=[("m", "The ordinal for three is:", "third", ["threeth", "thrice", "tree"]), ("m", "Which is a numeral?", "seven", ["seventh", "first", "second"]), ("t", "Ordinals show position.", True)]),
 dict(name="Play: Project Outcomes",
  beats=[("A play project involves reading, planning, rehearsing and performing a play. The outcomes are skills and lessons: speaking clearly, working in a team, understanding characters and learning the message. Watch video clips of performances and note what worked well.", "Play project", ["read and plan", "rehearse", "perform", "learn from the outcomes"]),
         ("After the project, discuss what the audience learnt, what the cast learnt and how to improve. Social and mass media can be used to share the play: post clips, advertise performances and collect feedback. Respect others' work and do not share clips without permission.", "Reflecting", ["what did the audience learn?", "what did the cast learn?", "share clips with permission", "ask for feedback"])],
  prac=[("order", "Put the stages of a play project in order", ["Read the play", "Plan roles", "Rehearse", "Perform", "Reflect on the outcomes"]),
        ("act", "Project review", "Review a class play project.", ["List what went well.", "List what to improve.", "Say what the audience learnt.", "Share feedback politely."])],
  rev=("ul", "What do we learn from the outcomes of a play project?", ["Skills: <b>speaking</b>, teamwork, understanding characters.", "The <b>message</b> of the play.", "How to <b>improve</b> next time."], True),
  ex=("Name two skills gained in a play project. (2 marks)", "Speaking clearly and teamwork."),
  quiz=[("m", "We should share clips:", "with permission", ["without asking", "secretly", "never"]), ("m", "After a project we:", "reflect on outcomes", ["ignore it", "hide it", "burn it"]), ("t", "A play project builds teamwork.", True)]),
 dict(name="Filling Forms: Application Forms",
  beats=[("Application forms ask for information in an organised way. Examples are bursary and scholarship forms. Read all the instructions first. Use block letters if asked, use blue or black ink, and write clearly in the spaces provided.", "Before you fill in", ["read all instructions first", "block letters if asked", "blue or black ink", "write in the spaces"]),
         ("Give accurate and honest information: full name, date of birth, address, school, class and reasons for applying. Do not leave blanks; write N/A (not applicable) when something does not apply. Check your form, sign and date it, and attach any documents required.", "Filling in", ["full name, date of birth, address", "reasons for applying", "write N/A when not applicable", "check, sign and date"])],
  prac=[("sort", "Is it good practice when filling a form?", [("g", "Good"), ("b", "Poor")], [("Reading the instructions first", "g"), ("Leaving blanks", "b"), ("Writing N/A where needed", "g"), ("Giving false information", "b"), ("Checking before signing", "g")]),
        ("act", "Fill a form", "Fill in a sample bursary application form.", ["Read the instructions.", "Use block letters.", "Fill all spaces.", "Check, sign and date."])],
  rev=("ul", "How do we fill in application forms?", ["Read the <b>instructions</b> first.", "Give <b>accurate</b> and honest information.", "Write <b>N/A</b> if not applicable; no blanks.", "Check, <b>sign</b> and date."], True),
  ex=("What does N/A mean? (1 mark)", "Not applicable."),
  quiz=[("m", "Before filling a form we:", "read the instructions", ["sign it", "post it", "tear it"]), ("m", "A bursary helps pay:", "school fees", ["bus fare only", "a phone bill", "rent for a shop"]), ("t", "Information on a form must be honest.", True)]),
]
GAME = [("Speech given with no preparation", "impromptu"), ("Writing key points in short form", "note making"), ("A number showing position", "ordinal"), ("Money to help pay school fees", "bursary")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
