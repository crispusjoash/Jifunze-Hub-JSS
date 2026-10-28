"""CRE Grade 9: 3.5 Jesus' Ministry in Jerusalem"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-5", "Jesus' Ministry in Jerusalem"
KIQ = ["Why was Jesus in conflict with the Jewish leaders?", "How can we avoid conflicts today?"]
OUT = [("a", "Elaborate Jesus Christ's triumphant entry into Jerusalem"), ("b", "Illustrate Jesus Christ's cleansing of the temple"), ("c", "Analyse Jesus Christ's conflict with the Jewish leaders")]
GLOSS = [("Triumphant entry", "Jesus' ride into Jerusalem on a donkey, welcomed by crowds."), ("Palm Sunday", "The Sunday before Easter that remembers the triumphant entry."), ("Hosanna", "A cry of praise meaning save us."), ("Temple", "The house of God in Jerusalem."), ("Money changers", "People who exchanged foreign money for temple coins."), ("Chief priests", "Senior Jewish religious leaders."), ("Scribes", "Experts in the Jewish law."), ("Conflict", "A serious disagreement.")]

T = [
 dict(name="The Triumphant Entry",
  beats=[("Near Jerusalem, Jesus sent two disciples to bring a colt that had never been ridden (Luke 19:28-35). They put their cloaks on it and Jesus rode into the city. This fulfilled the prophecy that the king would come humble, riding on a donkey (Zechariah 9:9).", "Preparing the colt"	, ["two disciples sent", "a colt never ridden", "cloaks as a saddle", "Zechariah 9:9 fulfilled"]),
         ("People spread cloaks on the road and the crowd of disciples praised God, shouting, Blessed is the king who comes in the name of the Lord! Peace in heaven and glory in the highest! (Luke 19:36-38). Some Pharisees told Jesus to rebuke His disciples, but He said that if they kept quiet, the stones would cry out (Luke 19:39-40). Christians remember this on Palm Sunday.", "The crowd"	, ["cloaks on the road", "Blessed is the king!", "Pharisees object", "remembered on Palm Sunday"])],
  prac=[("order", "Put the entry in order", ["Jesus sent two disciples for a colt", "They put cloaks on the colt", "Jesus rode into Jerusalem", "The crowd praised God", "The Pharisees objected"]),
        ("act", "Palm Sunday song", "Compose a song for Palm Sunday.", ["Read Luke 19:28-40.", "Write four lines of praise.", "Sing it.", "Explain its message."])],
  rev=("ol", "Describe the triumphant entry.", ["Jesus sent two disciples for a <b>colt</b> (Luke 19:28-35).", "He rode into <b>Jerusalem</b> as people spread cloaks.", "The crowd shouted <b>Blessed is the king!</b>", "The Pharisees objected; remembered on <b>Palm Sunday</b>."], True),
  ex=("Which animal did Jesus ride? (1 mark)", "A colt (donkey)."),
  quiz=[("m", "The entry is remembered on:", "Palm Sunday", ["Easter Monday", "Christmas", "Pentecost"]), ("m", "The crowd shouted:", "Blessed is the king", ["Crucify him", "Be quiet", "Go away"]), ("t", "Jesus rode a colt into Jerusalem.", True)]),
 dict(name="Cleansing of the Temple",
  beats=[("Jesus entered the temple and began to drive out those who were selling. He said, It is written, My house will be a house of prayer; but you have made it a den of robbers (Luke 19:45-46). Traders and money changers cheated worshippers in the temple courts, making a place for prayer into a market.", "Driving them out"	, ["drove out those selling", "My house shall be a house of prayer", "a den of robbers", "traders cheated worshippers"]),
         ("Every day Jesus taught in the temple. The chief priests, teachers of the law and leaders looked for a way to kill Him, but the people hung on His words (Luke 19:47-48). Jesus showed zeal for God's house. Lessons: respect places of worship, keep them for prayer, and do not use religion for selfish gain.", "Lessons"	, ["Jesus taught daily in the temple", "leaders wanted to kill Him", "respect places of worship", "do not use religion for gain"])],
  prac=[("sort", "Does it respect the house of God?", [("y", "Respects"), ("n", "Does not respect")], [("Praying quietly", "y"), ("Selling goods in church for profit", "n"), ("Keeping the building clean", "y"), ("Making noise during worship", "n"), ("Teaching God's word", "y")]),
        ("act", "Draw the scene", "Draw the cleansing of the temple.", ["Read Luke 19:45-48.", "Draw Jesus and the traders.", "Write what Jesus said.", "Explain the lesson."])],
  rev=("ul", "Why did Jesus cleanse the temple?", ["It was a <b>house of prayer</b>, turned into a market (Luke 19:46).", "Traders and money changers <b>cheated</b> worshippers.", "Jesus showed <b>zeal</b> for God's house."], True),
  ex=("What did Jesus say the temple was meant to be? (1 mark)", "A house of prayer."),
  quiz=[("m", "Jesus called the temple traders:", "a den of robbers", ["friends", "angels", "kings"]), ("m", "The temple was meant for:", "prayer", ["trade", "sleep", "games"]), ("t", "Jesus taught in the temple daily.", True)]),
 dict(name="Conflict with Jewish Leaders",
  beats=[("The Jewish leaders opposed Jesus because He challenged them. He cleansed the temple, healed on the Sabbath, claimed authority from God, forgave sins and criticised their hypocrisy. They also feared losing power. They questioned His authority (Luke 20:1-8) and tried to trap Him with questions about taxes (Luke 20:20-26).", "Why the conflict"	, ["He cleansed the temple", "He claimed God's authority", "He criticised hypocrisy", "they feared losing power"]),
         ("Causes of conflict include jealousy, pride, greed, and misunderstanding. Jesus responded with truth, wisdom and calm. To avoid conflict today we should listen, be humble, forgive, speak the truth in love, respect others' views and use peaceful dialogue. Role-play a conflict and its peaceful resolution.", "Avoiding conflict"	, ["listen and be humble", "forgive", "speak truth in love", "peaceful dialogue"])],
  prac=[("sort", "Does it cause or avoid conflict?", [("c", "Causes conflict"), ("a", "Avoids conflict")], [("Jealousy", "c"), ("Listening", "a"), ("Pride", "c"), ("Forgiving", "a"), ("Gossip", "c")]),
        ("act", "Role play", "Role-play a conflict and resolve it peacefully.", ["Choose a conflict.", "Show the cause.", "Resolve peacefully.", "Discuss what helped."])],
  rev=("ul", "Why was Jesus in conflict with the Jewish leaders, and how can we avoid conflicts?", ["He challenged their <b>authority</b> and <b>hypocrisy</b>.", "They feared losing <b>power</b>.", "We avoid conflict by <b>listening</b>, forgiving and speaking with love."], True),
  ex=("Give two causes of conflict. (2 marks)", "Jealousy and pride."),
  quiz=[("m", "The leaders opposed Jesus because He:", "challenged them", ["agreed with them", "ignored them", "paid them"]), ("m", "A way to avoid conflict is:", "forgiving", ["gossiping", "boasting", "lying"]), ("t", "Jesus responded to leaders with wisdom.", True)]),
]
GAME = [("Jesus' ride into Jerusalem", "triumphant entry"), ("A cry of praise meaning save us", "hosanna"), ("House of God in Jerusalem", "temple"), ("A serious disagreement", "conflict")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
