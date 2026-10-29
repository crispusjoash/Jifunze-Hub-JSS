"""CRE Grade 8: 5.1 The Holy Spirit"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "5-1", "The Holy Spirit"
KIQ = ["How do you experience the Holy Spirit in your day-to-day life?"]
OUT = [("a", "Describe the events of the day of Pentecost"), ("b", "Analyse ways Christians experience the Holy Spirit today"), ("c", "Take part in church activities that show the work of the Holy Spirit")]
GLOSS = [("Holy Spirit", "The third person of the Trinity, whom Jesus promised to send."), ("Pentecost", "The Jewish feast fifty days after Passover, when the Holy Spirit came upon the disciples."), ("Tongues", "Languages the disciples spoke by the Spirit's power."), ("Apostles", "The twelve disciples Jesus chose and sent."), ("Fruit of the Spirit", "Good qualities the Spirit produces, such as love, joy and peace."),
         ("Gifts of the Spirit", "Abilities given by the Spirit to serve the church.")]
T = [
 dict(name="The Day of Pentecost",
  beats=[("Before returning to heaven, Jesus told His disciples to wait in Jerusalem for the gift the Father had promised, the Holy Spirit (Acts 1:4-8). On the day of Pentecost they were all together in one place, in prayer.", "Waiting for the promise", ["Jesus promised the Holy Spirit", "wait in Jerusalem", "Acts 1:4-8", "together in prayer"]),
         ("Suddenly a sound like a violent wind filled the house. They saw what seemed to be tongues of fire that separated and came to rest on each of them. All were filled with the Holy Spirit and began to speak in other languages (Acts 2:1-4). Crowds from many nations heard them in their own languages, and about three thousand were baptised after Peter preached (Acts 2:5-41).", "The Spirit comes", ["sound like a violent wind", "tongues of fire", "speaking in other languages", "3000 baptised after Peter's sermon"])],
  prac=[("order", "Put the events in order", ["Jesus promises the Spirit", "The disciples pray together", "A sound like wind fills the house", "Tongues of fire rest on each", "Peter preaches and 3000 are baptised"]), ("act", "Watch and note", "Watch a video on the day of Pentecost and note the key points.", ["Watch.", "Write 5 points.", "Compare with Acts 2.", "Share."])],
  rev=("ol", "What happened on the day of Pentecost?", ["Jesus had promised the <b>Holy Spirit</b> (Acts 1:4-8).", "The disciples were <b>together in prayer</b>.", "A sound like <b>wind</b> and <b>tongues of fire</b> appeared; they spoke in other languages (Acts 2:1-4).", "<b>Peter preached</b> and about <b>3000</b> were baptised."], True),
  ex=("Name two signs that accompanied the coming of the Holy Spirit at Pentecost. (2 marks)", "A sound like a violent wind and tongues of fire."),
  quiz=[("m", "Pentecost took place in:", "Jerusalem", ["Rome", "Nazareth", "Egypt"]), ("m", "The Spirit appeared as:", "tongues of fire", ["a dove only", "a cloud", "a star"]), ("t", "The disciples spoke in other languages.", True)]),
 dict(name="Experiencing the Holy Spirit Today",
  beats=[("The Holy Spirit works in Christians today. He gives us power to witness, helps us to pray, guides us into truth, comforts us, convicts us of sin, gives us gifts to serve and produces the fruit of the Spirit: love, joy, peace, patience, kindness, goodness, faithfulness, gentleness and self-control (Galatians 5:22-23).", "The Spirit's work", ["power to witness", "guides and comforts", "convicts of sin", "fruit of the Spirit: Galatians 5:22-23"]),
         ("We experience the Spirit through prayer, reading the Bible, worship and singing, fellowship, obedience and good character. We feel His guidance as we make decisions, His conviction when we do wrong and His peace in trouble. Christians receive Him at baptism and when they believe.", "How we experience Him", ["prayer and Bible reading", "worship and fellowship", "guidance in decisions", "peace in trouble"])],
  prac=[("match", "Match the fruit to its meaning", [("Love", "Caring for others"), ("Patience", "Waiting calmly"), ("Self-control", "Mastering desires"), ("Kindness", "Being gentle and helpful")]), ("sort", "Is it a fruit of the Spirit?", [("y", "Fruit of the Spirit"), ("n", "Not fruit of the Spirit")], [("Love", "y"), ("Hatred", "n"), ("Joy", "y"), ("Jealousy", "n"), ("Peace", "y")])],
  rev=("ul", "How do Christians experience the Holy Spirit today?", ["He gives <b>power</b> to witness, <b>guidance</b> and <b>comfort</b>.", "He produces the <b>fruit of the Spirit</b> (Galatians 5:22-23).", "We experience Him through <b>prayer, the Bible, worship</b> and fellowship.", "He convicts us of <b>sin</b> and gives <b>peace</b>."], True),
  ex=("List three fruits of the Spirit. (3 marks)", "Love, joy and peace."),
  quiz=[("m", "Galatians 5:22-23 lists the:", "fruit of the Spirit", ["Ten Commandments", "armour of God", "beatitudes"]), ("m", "A fruit of the Spirit is:", "self-control", ["anger", "greed", "envy"]), ("t", "The Holy Spirit guides Christians.", True)]),
 dict(name="Church Activities and the Work of the Holy Spirit",
  beats=[("The Holy Spirit works through the church. Church activities include prayer meetings, worship and singing, Bible study, fellowship, the sacraments, evangelism and outreach, and caring for the needy. In each, the Spirit empowers, unites and teaches the believers.", "Church activities", ["prayer and worship", "Bible study and fellowship", "evangelism and outreach", "caring for the needy"]),
         ("Young people can take part by joining the choir, Sunday school, youth group or Christian Union, reading Scripture, praying, serving as ushers or helpers and taking part in community service. We use our talents to serve, and we show love, kindness and self-control by the Spirit's help.", "Taking part", ["choir and youth group", "reading and praying", "ushers and helpers", "community service"])],
  prac=[("sort", "Is it a church activity through which the Spirit works?", [("y", "Yes"), ("n", "No")], [("Prayer meeting", "y"), ("Bible study", "y"), ("Gossip", "n"), ("Outreach to the needy", "y"), ("Fighting", "n")]), ("act", "Plan", "Plan how you will take part in a church activity.", ["Choose an activity.", "Plan your role.", "Take part.", "Report."])],
  rev=("ul", "How do we take part in church activities that show the Holy Spirit at work?", ["The Spirit works in <b>prayer, worship, Bible study, fellowship</b> and <b>outreach</b>.", "Young people join the <b>choir, Sunday school, youth group</b> and helpers.", "Use your <b>talents</b> to serve.", "Show the <b>fruit of the Spirit</b>."], False),
  ex=("State two church activities in which young people can take part. (2 marks)", "Singing in the choir and Bible study."),
  quiz=[("m", "A church activity is:", "Bible study", ["cheating", "fighting", "stealing"]), ("m", "The Holy Spirit empowers believers to:", "serve", ["hate", "fear", "cheat"]), ("t", "Young people can serve in church.", True)])
]
GAME = [("The third person of the Trinity", "holy spirit"), ("The feast when the Spirit came", "pentecost"), ("Good qualities the Spirit produces", "fruit of the spirit"), ("Abilities given by the Spirit to serve", "gifts of the spirit")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
