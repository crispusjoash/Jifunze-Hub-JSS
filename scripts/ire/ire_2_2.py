"""IRE Grade 9: 2.2 Selected Hadith"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "2-2", "Selected Hadith"
KIQ = ["How can Muslims live in unity?", "Why should Muslims avoid ill motives?"]
OUT = [("a", "Deduce lessons from the Hadith on unity among Muslims"), ("b", "Explain the relevance of the Hadith on avoidance of ill motives"), ("c", "Apply the Hadith in daily life")]
GLOSS = [("Ummah", "The worldwide community of Muslims."), ("Unity", "Being united and working together."), ("Compassion", "Feeling for and helping others in need."), ("Envy (hasad)", "Wishing that another loses a blessing."), ("Suspicion", "Thinking badly of others without proof."), ("Brotherhood", "The bond of faith among Muslims."), ("Niyyah", "Intention."), ("Ihsan", "Doing good with excellence.")]

T = [
 dict(name="Hadith on Unity among Muslims",
  beats=[("The Prophet (S.A.W.) said: The similitude of the believers in their mutual love, mercy and fellow-feeling is that of one body; when any part complains, the whole body responds with sleeplessness and fever (Bukhari and Muslim). This Hadith teaches that Muslims form one community that feels each other's pain.", "One body"	, ["believers are like one body", "mutual love and mercy", "when one part hurts, all feel it", "one community"]),
         ("He also said: A believer to a believer is like a building whose parts support each other (Bukhari and Muslim), and he intertwined his fingers. Lessons: help each other in need, share joys and sorrows, settle disputes with justice, never hurt another Muslim, and remain united despite differences of tribe and nation.", "A building"	, ["parts support each other", "help each other in need", "settle disputes with justice", "united despite differences"])],
  prac=[("match", "Match the image to its lesson", [("One body", "Muslims feel each other's pain"), ("A building", "Muslims support each other"), ("Fingers intertwined", "Strength in unity"), ("Sleeplessness and fever", "Shared suffering")]),
        ("act", "Unity project", "Plan a project that unites your class.", ["Choose a need.", "Plan how to help together.", "Carry it out.", "Reflect."])],
  rev=("ul", "How can Muslims live in unity?", ["Believers are like <b>one body</b> (Bukhari and Muslim).", "They are like a <b>building</b> whose parts support each other.", "<b>Help</b> one another and settle disputes with justice."], True),
  ex=("Give a comparison used by the Prophet for believers. (1 mark)", "One body."),
  quiz=[("m", "The believers are like one:", "body", ["tree", "river", "market"]), ("m", "Unity requires:", "helping one another", ["fighting", "envy", "boasting"]), ("t", "Muslims should share joys and sorrows.", True)]),
 dict(name="Hadith on Avoidance of Ill Motives",
  beats=[("The Prophet (S.A.W.) said: Beware of suspicion, for suspicion is the worst of false tales; do not look for others' faults, do not spy, do not envy one another, do not hate one another, and be servants of Allah, brothers (Bukhari and Muslim). These are ill motives that destroy relationships.", "Beware of ill motives"	, ["beware of suspicion", "do not spy or seek faults", "do not envy or hate", "be brothers"]),
         ("He also said: None of you truly believes until he loves for his brother what he loves for himself (Bukhari and Muslim). Ill motives such as envy, hatred and deceit weaken faith and break the community. Good intentions and love for others build it. All actions are judged by their intentions (Bukhari and Muslim).", "Love for your brother"	, ["love for your brother what you love for yourself", "envy and hatred weaken faith", "actions are by intentions", "good intentions build the community"])],
  prac=[("sort", "Is it an ill motive or a good motive?", [("i", "Ill motive"), ("g", "Good motive")], [("Envy", "i"), ("Wishing for your brother what you wish for yourself", "g"), ("Spying on others", "i"), ("Sincere advice", "g"), ("Hatred", "i"), ("Forgiveness", "g")]),
        ("act", "Self-check", "Check your own intentions for a week.", ["List three actions.", "Write your intention for each.", "Correct any ill motive.", "Share what you learnt."])],
  rev=("ul", "Why should Muslims avoid ill motives?", ["Avoid <b>suspicion</b>, spying, <b>envy</b> and hatred.", "Love for your brother what you love for <b>yourself</b>.", "Actions are judged by <b>intentions</b>."], True),
  ex=("Give two ill motives the Prophet warned against. (2 marks)", "Suspicion and envy."),
  quiz=[("m", "Actions are judged by:", "intentions", ["appearance", "wealth", "speed"]), ("m", "A believer loves for his brother:", "what he loves for himself", ["nothing", "what he hates", "his wealth"]), ("t", "Envy damages relationships.", True)]),
 dict(name="Applying the Hadith",
  beats=[("Apply the Hadith on unity: greet and help classmates and neighbours, visit the sick, share what you have, settle quarrels by peaceful talk and include everyone. Apply the Hadith on ill motives: think well of others, do not spread gossip, rejoice in others' success, and renew your intention to please Allah (S.W.T.).", "In daily life"	, ["greet and help others", "visit the sick; share", "think well of others", "renew your intention"]),
         ("The Muslim ummah faces many challenges, and unity gives strength. Within the school and community, practise brotherhood and sisterhood, respect elders, and support those in need. Make a poster or short talk on unity and avoiding ill motives and share it.", "Spreading the message"	, ["unity gives strength", "brotherhood and sisterhood", "support those in need", "poster or talk"])],
  prac=[("sort", "Does the action apply the Hadith?", [("y", "Applies"), ("n", "Does not apply")], [("Visiting a sick neighbour", "y"), ("Spreading gossip", "n"), ("Sharing lunch", "y"), ("Envying a friend's success", "n"), ("Rejoicing in someone's success", "y")]),
        ("act", "Poster", "Make a poster on unity and avoiding ill motives.", ["Choose a Hadith.", "Add a picture.", "Write a slogan.", "Display it."])],
  rev=("ul", "How do we apply the Hadith on unity and ill motives?", ["<b>Help</b> and include others.", "<b>Think well</b> of others and avoid gossip.", "Keep a sincere <b>intention</b>."], True),
  ex=("Give one way to apply the Hadith on unity. (1 mark)", "Helping a classmate in need."),
  quiz=[("m", "We should think well of:", "others", ["nobody", "only ourselves", "enemies only"]), ("m", "A way to show unity is to:", "share with others", ["quarrel", "boast", "hide"]), ("t", "Unity gives the ummah strength.", True)]),
]
GAME = [("The worldwide Muslim community", "ummah"), ("Wishing another loses a blessing", "envy"), ("Intention", "niyyah"), ("Being united", "unity")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
