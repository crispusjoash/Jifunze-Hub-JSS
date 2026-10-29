"""CRE Grade 8: 6.6 Leisure"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "6-6", "Leisure"
KIQ = ["How do you use your leisure time?"]
OUT = [("a", "Outline ways in which young people spend leisure and why some misuse it"), ("b", "Analyse the consequences of misusing leisure time"), ("c", "Examine constructive ways of using leisure and apply the Bible teaching")]
GLOSS = [("Leisure", "Free time when one is not working or studying."), ("Recreation", "Activities done for enjoyment and renewal."), ("Idleness", "Being lazy and doing nothing useful."), ("Constructive", "Useful and helping to build or improve."), ("Hobby", "An activity done regularly for pleasure."),
         ("Rest", "A break from work to regain strength.")]
T = [
 dict(name="Ways of Spending Leisure and Why It Is Misused",
  beats=[("Leisure is free time. Young people spend leisure watching television, playing games on phones and consoles, using social media, playing football and other sports, reading, singing, drawing, visiting friends, attending youth meetings, doing community service, farming and helping at home, or just sleeping.", "Ways of spending leisure"	, ["TV, phones, social media", "sports and games", "reading, singing, drawing", "youth meetings and service"]),
         ("Some young people misuse leisure by being idle, abusing drugs, drinking alcohol, gambling, spending hours on phones and social media, watching pornography, joining bad groups, engaging in immoral behaviour and sleeping too much. Reasons: peer pressure, boredom, curiosity, lack of guidance, poor planning and lack of constructive activities.", "Why some misuse it"	, ["boredom, peer pressure", "curiosity", "lack of guidance", "poor planning"])],
  prac=[("sort", "Is it constructive or a misuse of leisure?", [("c", "Constructive"), ("m", "Misuse")], [("Reading a book", "c"), ("Drug abuse", "m"), ("Playing football", "c"), ("Gambling", "m"), ("Doing community service", "c")]), ("act", "Debate", "Debate why and how youth misuse leisure.", ["List ways.", "List reasons.", "Debate.", "Report."])],
  rev=("ul", "How do young people spend leisure and why do some misuse it?", ["They <b>play, read, sing, watch TV, use phones, do sports</b>, attend youth meetings.", "Some misuse it for <b>drugs, alcohol, gambling, pornography, idleness</b>.", "Causes: <b>peer pressure, boredom, curiosity, lack of guidance</b>."], True),
  ex=("State two ways of misusing leisure. (2 marks)", "Drug abuse and gambling."),
  quiz=[("m", "Leisure is:", "free time", ["work time", "exam time", "sleep only"]), ("m", "Misuse of leisure is:", "drug abuse", ["reading", "sports", "service"]), ("t", "Peer pressure can lead to misuse of leisure.", True)]),
 dict(name="Consequences of Misusing Leisure Time",
  beats=[("Misusing leisure has negative results: poor academic performance, addiction to drugs, alcohol, gambling or phones, ill health, school dropout, immorality, teenage pregnancy, STIs, crime and violence, loss of money, wasted talents, broken relationships and loss of faith in God.", "Negative results"	, ["poor performance, dropout", "addiction and ill health", "immorality and STIs", "crime and wasted talents"]),
         ("The Bible warns about idleness and wasted time. An idle mind is the devil's workshop. Proverbs teaches that the lazy become poor, while hard work brings wealth. We are told to make the most of every opportunity (Ephesians 5:15-16). Misusing time is a sin of waste.", "God's warning"	, ["idleness leads to poverty", "make the most of every opportunity", "Ephesians 5:15-16", "time is a gift"])],
  prac=[("sort", "Is it a consequence of misusing leisure?", [("y", "Yes"), ("n", "No")], [("Poor performance in exams", "y"), ("Good health", "n"), ("Addiction", "y"), ("Wasted talents", "y"), ("Success in studies", "n")]), ("act", "Discuss", "Discuss the negative results of misusing leisure time.", ["List results.", "Give an example.", "Suggest remedies.", "Present."])],
  rev=("ul", "What are the consequences of misusing leisure time?", ["<b>Poor performance, dropout, addiction, ill health</b>.", "<b>Immorality, crime, violence</b> and loss of money.", "<b>Wasted talents</b> and broken relationships.", "The Bible says <b>make the most of every opportunity</b> (Ephesians 5:15-16)."], True),
  ex=("State two consequences of misusing leisure. (2 marks)", "Poor performance in school and addiction."),
  quiz=[("m", "Ephesians 5:15-16 advises us to:", "make the most of every opportunity", ["waste time", "sleep more", "be idle"]), ("m", "Idleness leads to:", "poverty and sin", ["wealth", "peace", "health"]), ("t", "Misuse of leisure can cause school dropout.", True)]),
 dict(name="Constructive Use of Leisure",
  beats=[("Constructive ways of using leisure include reading and studying, sports and exercise, music, drama and art, farming and gardening, learning skills such as computer, tailoring or carpentry, volunteering, joining clubs and the Christian Union, helping at home, praying and resting. These build the mind, body and spirit.", "Good uses"	, ["reading and sports", "music, drama, art", "learning skills", "volunteering and church"]),
         ("The Bible teaches rest and balance. God rested on the seventh day (Exodus 20:11). Whatever you eat or drink or whatever you do, do it all for the glory of God (1 Corinthians 10:31). Everything is permissible but not everything is beneficial (1 Corinthians 10:23). Think about what is true, noble, right, pure, lovely and admirable (Philippians 4:8).", "What the Bible says"	, ["God rested: Exodus 20:11", "do all for God's glory: 1 Corinthians 10:31", "not everything is beneficial: 1 Corinthians 10:23", "think on noble things: Philippians 4:8"])],
  prac=[("match", "Match the verse to the teaching", [("Exodus 20:11", "God rested on the seventh day"), ("1 Corinthians 10:31", "Do all for God's glory"), ("1 Corinthians 10:23", "Not everything is beneficial"), ("Philippians 4:8", "Think about noble things")]), ("act", "Timetable", "Make a timetable for using your leisure time well.", ["List free periods.", "Plan activities.", "Include prayer and rest.", "Share."])],
  rev=("ul", "How should we use our leisure time?", ["Use it <b>constructively</b>: reading, sports, skills, volunteering, church, family.", "Keep <b>balance</b> between work, rest and recreation (Exodus 20:11).", "<b>Do all for God's glory</b> (1 Corinthians 10:31).", "Choose what is <b>beneficial</b> and <b>noble</b> (1 Corinthians 10:23; Philippians 4:8)."], True),
  ex=("State two constructive ways of using leisure. (2 marks)", "Reading and playing sports."),
  quiz=[("m", "1 Corinthians 10:31 says to do everything for:", "the glory of God", ["fame", "money", "pleasure"]), ("m", "A constructive use of leisure is:", "volunteering", ["gambling", "idleness", "drug use"]), ("t", "Rest is part of God's plan.", True)])
]
GAME = [("Free time when one is not working", "leisure"), ("Activities done for enjoyment and renewal", "recreation"), ("Useful and helping to build", "constructive"), ("Being lazy and doing nothing useful", "idleness")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
