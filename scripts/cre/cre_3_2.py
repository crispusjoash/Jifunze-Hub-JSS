"""CRE Grade 9: 3.2 Healing of the Ten Lepers"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-2", "Healing of the Ten Lepers"
KIQ = ["How can we show gratitude to God in day-to-day life?", "What lessons do we learn from the healing of the ten lepers?"]
OUT = [("a", "Describe the healing of the ten lepers"), ("b", "Devise ways of showing gratitude to God in day-to-day life"), ("c", "Demonstrate faith by praying to God when faced with challenges")]
GLOSS = [("Leprosy", "A skin disease that in Bible times made people outcasts."), ("Leper", "A person with leprosy."), ("Outcast", "A person rejected by society."), ("Gratitude", "Thankfulness."), ("Samaritan", "A person from Samaria, despised by many Jews."), ("Faith", "Trust in God."), ("Priest", "A religious leader who examined the healed and declared them clean."), ("Thanksgiving", "Expressing thanks to God.")]

T = [
 dict(name="The Ten Lepers Healed",
  beats=[("On the way to Jerusalem, Jesus entered a village where ten men who had leprosy met Him. They stood at a distance and called out, Jesus, Master, have pity on us! (Luke 17:11-13). Lepers were outcasts who had to live apart and warn others to keep away.", "Ten lepers"	, ["ten men with leprosy", "stood at a distance", "Jesus, have pity on us!", "outcasts in society"]),
         ("Jesus told them to go and show themselves to the priests. As they went, they were cleansed (Luke 17:14). One of them, a Samaritan, when he saw he was healed, came back, praising God in a loud voice, threw himself at Jesus' feet and thanked Him (Luke 17:15-16).", "One returns", ["go and show yourselves to the priests", "they were cleansed on the way", "one returned, a Samaritan", "he praised God and thanked Jesus"])],
  prac=[("order", "Put the story in order", ["Ten lepers cried for pity", "Jesus told them to go to the priests", "They were cleansed on the way", "One returned to give thanks", "Jesus asked, Where are the other nine?"]),
        ("act", "Role play", "Role-play the healing of the ten lepers.", ["Choose roles.", "Read Luke 17:11-19.", "Act it out.", "Discuss the ending."])],
  rev=("ol", "How were the ten lepers healed?", ["They cried, <b>Jesus, have pity on us!</b>", "Jesus said, <b>Go, show yourselves to the priests</b>.", "They were <b>cleansed</b> as they went.", "<b>One</b>, a Samaritan, returned to thank Him (Luke 17:11-19)."], True),
  ex=("How many lepers were healed? (1 mark)", "Ten."),
  quiz=[("m", "How many came back to thank Jesus?", "One", ["Ten", "Nine", "Five"]), ("m", "The one who returned was a:", "Samaritan", ["Roman", "Greek", "Egyptian"]), ("t", "The lepers were healed as they went.", True)]),
 dict(name="Showing Gratitude to God",
  beats=[("Jesus asked, Were not all ten cleansed? Where are the other nine? (Luke 17:17-18). Only the Samaritan gave thanks. Gratitude is a mark of a thankful heart. Ingratitude hurts God and others. We should thank God for health, food, family, school and life.", "Why give thanks"	, ["Where are the other nine?", "only one thanked Him", "thank God for His gifts", "ingratitude hurts"]),
         ("Ways to show gratitude to God: pray and sing songs of thanks, praise Him in church, obey Him, give offerings, help others, take care of our health and tell others what He has done. Also thank people who show us kindness: parents, teachers, friends. Compose a poem to thank God.", "Ways"	, ["prayer and songs", "obedience and offerings", "help others", "thank people too"])],
  prac=[("sort", "Is it a way of showing gratitude?", [("y", "Gratitude"), ("n", "Ingratitude")], [("Saying thank you in prayer", "y"), ("Forgetting to thank anyone", "n"), ("Giving an offering", "y"), ("Complaining about everything", "n"), ("Helping others", "y")]),
        ("act", "Thank-you poem", "Compose a poem to thank God.", ["List five things to thank God for.", "Write four lines.", "Recite it.", "Share with the class."])],
  rev=("ul", "How can we show gratitude to God in day-to-day life?", ["<b>Pray</b> and sing songs of thanks.", "<b>Obey</b> God and give offerings.", "<b>Help</b> others and thank people."], True),
  ex=("Give two ways of showing gratitude to God. (2 marks)", "Prayer and giving offerings."),
  quiz=[("m", "Gratitude means:", "thankfulness", ["pride", "fear", "anger"]), ("m", "Jesus asked, Where are the other:", "nine", ["ten", "five", "twelve"]), ("t", "We should thank people who show kindness.", True)]),
 dict(name="Faith and Lessons",
  beats=[("The lepers showed faith: they obeyed Jesus' word and went before they were healed. Faith is trusting God even when we cannot yet see the result. Jesus told the Samaritan, Rise and go; your faith has made you well (Luke 17:19).", "Faith"	, ["they obeyed and went", "faith: trust before seeing", "your faith has made you well", "Luke 17:19"]),
         ("Lessons: God cares for the outcast; Jesus heals people of all nations (the Samaritan was a foreigner); be thankful; and pray to God when you face challenges, such as sickness or exams. Share how you thank God and those who show you kindness, and encourage your parents and friends to do likewise.", "Lessons"	, ["God cares for outcasts", "Jesus welcomes all nations", "be thankful", "pray in challenges"])],
  prac=[("match", "Match the lesson to the story", [("They obeyed and went", "Faith"), ("One returned", "Gratitude"), ("A Samaritan was healed", "God welcomes all"), ("They cried for pity", "Prayer in need")]),
        ("act", "Prayer in challenges", "Write a prayer for a challenge you face.", ["Name the challenge.", "Ask for God's help.", "Thank God in advance.", "Pray silently."])],
  rev=("ul", "What lessons do we learn from the healing of the ten lepers?", ["Show <b>gratitude</b> to God.", "Have <b>faith</b> and obey.", "God cares for <b>all people</b>, including outcasts.", "<b>Pray</b> when faced with challenges."], True),
  ex=("State one lesson from the story. (1 mark)", "We should be thankful."),
  quiz=[("m", "Your faith has made you well was said to:", "the Samaritan", ["Peter", "Herod", "Pilate"]), ("m", "The lepers showed faith by:", "obeying Jesus", ["arguing", "running away", "sleeping"]), ("t", "God cares for outcasts.", True)]),
]
GAME = [("Thankfulness", "gratitude"), ("A skin disease in Bible times", "leprosy"), ("A person from Samaria", "samaritan"), ("Trust in God", "faith")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
