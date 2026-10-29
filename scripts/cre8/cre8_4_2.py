"""CRE Grade 8: 4.2 The Lost Sheep"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "4-2", "The Lost Sheep"
KIQ = ["How does the parable of the lost sheep show God's love for the lost?"]
OUT = [("a", "Analyse God's love for sinners through the parable of the lost sheep"), ("b", "Take part in reaching out to the lost"), ("c", "Desire to exemplify God's love in day-to-day life")]
GLOSS = [("Parable", "A short story that uses everyday events to teach a spiritual truth."), ("Lost", "Away from God because of sin."), ("Shepherd", "A person who looks after sheep."), ("Repentance", "Turning away from sin to God."), ("Rejoice", "To be very happy."),
         ("Outreach", "Reaching out to help and bring others to God.")]
T = [
 dict(name="The Parable of the Lost Sheep",
  beats=[("The tax collectors and sinners were gathering to hear Jesus, but the Pharisees and teachers of the law muttered: This man welcomes sinners and eats with them. So Jesus told them a parable (Luke 15:1-3). Parables are stories from daily life that teach spiritual truths.", "Why Jesus told it", ["tax collectors and sinners came", "the Pharisees complained", "Jesus told a parable", "Luke 15:1-3"]),
         ("Suppose one of you has a hundred sheep and loses one. Doesn't he leave the ninety-nine in the open country and go after the lost sheep until he finds it? When he finds it, he joyfully puts it on his shoulders and goes home. He calls his friends: Rejoice with me! I have found my lost sheep (Luke 15:4-6).", "The story", ["100 sheep, one lost", "leaves the 99 and searches", "carries it home on his shoulders", "Rejoice with me!"])],
  prac=[("order", "Put the parable in order", ["A shepherd has a hundred sheep", "One sheep gets lost", "He leaves the ninety-nine", "He finds it and carries it home", "He calls friends to rejoice"]), ("act", "Notes", "Read Luke 15:1-7 and make notes on the parable.", ["Read.", "Identify characters.", "Explain the meaning.", "Share."])],
  rev=("ol", "What does the parable of the lost sheep say?", ["A shepherd has <b>100 sheep</b> and one is <b>lost</b>.", "He leaves the 99 and <b>searches</b> until he finds it.", "He carries it <b>home</b> and calls friends to <b>rejoice</b>.", "Jesus told it because the Pharisees <b>complained</b> that He welcomed sinners (Luke 15:1-7)."], True),
  ex=("Why did Jesus tell the parable of the lost sheep? (2 marks)", "Because the Pharisees complained that He welcomed and ate with sinners."),
  quiz=[("m", "In the parable, the shepherd left:", "ninety-nine sheep", ["ten sheep", "one sheep", "no sheep"]), ("m", "The parable is in:", "Luke 15", ["Mark 1", "John 20", "Acts 2"]), ("t", "The shepherd rejoiced when he found the sheep.", True)]),
 dict(name="God's Love for the Lost and Reaching Out",
  beats=[("The shepherd represents Jesus and God, and the lost sheep represents sinners. God loves every person, searches for those who are away from Him and rejoices when one repents. I tell you that in the same way there will be more rejoicing in heaven over one sinner who repents than over ninety-nine righteous persons who do not need to repent (Luke 15:7).", "The meaning", ["shepherd = God / Jesus", "lost sheep = sinners", "God searches for the lost", "joy in heaven over one who repents"]),
         ("Christians are called to reach out to the lost: young people who have gone astray, who abuse drugs or have dropped out of school. We can pray for them, befriend them, share the gospel, counsel and invite them to church, and visit them without judging. We do this as part of church outreach and school Christian Union activities.", "Reaching out", ["pray for those who have gone astray", "befriend and counsel them", "share the good news", "invite them without judging"])],
  prac=[("match", "Match the character to its meaning", [("The shepherd", "God / Jesus"), ("The lost sheep", "A sinner"), ("The ninety-nine", "Those who think they need no repentance"), ("The party", "Joy in heaven over one who repents")]), ("sort", "Is it a way of reaching out to the lost?", [("y", "Yes"), ("n", "No")], [("Befriending someone who has strayed", "y"), ("Laughing at them", "n"), ("Praying for them", "y"), ("Judging them harshly", "n"), ("Inviting them to a youth meeting", "y")])],
  rev=("ul", "How does the parable show God's love for the lost?", ["The <b>shepherd</b> is God / Jesus; the <b>lost sheep</b> is the sinner.", "God <b>searches</b> for the lost and <b>rejoices</b> when one repents (Luke 15:7).", "We should <b>reach out</b> to the lost by prayer, friendship, counselling and invitation.", "Do it <b>without judging</b>."], True),
  ex=("What does the lost sheep represent? (1 mark)", "A sinner who is away from God."),
  quiz=[("m", "There is joy in heaven over:", "one sinner who repents", ["a rich man", "an angel", "a warrior"]), ("m", "A way of reaching out is:", "befriending and praying", ["judging", "ignoring", "mocking"]), ("t", "God loves every person.", True)]),
 dict(name="Showing God's Love Daily",
  beats=[("We exemplify God's love by being like the shepherd. We care for those who are lost, lonely or in trouble, forgive those who wrong us and welcome the outcast, such as a new student or a child who is bullied. We do not give up on people.", "Be like the shepherd", ["care for the lost and lonely", "forgive those who wrong us", "welcome the outcast", "do not give up on anyone"]),
         ("Practical ways at home, school and church: invite a new student to join your group, share your lunch, visit a classmate who is absent, report a friend in danger to a teacher, and pray for others. Write a caring message, join a Christian Union outreach and spread God's love through kindness.", "Practical ways", ["welcome new students", "share and visit", "report friends in danger", "join outreach activities"])],
  prac=[("act", "Outreach plan", "Plan an outreach activity to help a lost or lonely schoolmate.", ["Identify a need.", "Plan what to do.", "Do it.", "Report back."]), ("sort", "Does it show God's love?", [("y", "Yes"), ("n", "No")], [("Welcoming a new student", "y"), ("Excluding a classmate", "n"), ("Sharing lunch with someone", "y"), ("Spreading rumours", "n"), ("Forgiving a friend", "y")])],
  rev=("ul", "How can we show God's love to the lost today?", ["Care for the <b>lonely</b> and the <b>outcast</b>.", "<b>Forgive</b> and never give up on people.", "<b>Welcome</b> new students and <b>share</b> with others.", "Join <b>outreach</b> activities and pray for those who have strayed."], False),
  ex=("State two ways of showing God's love to the lost. (2 marks)", "Welcoming the lonely and praying for them."),
  quiz=[("m", "We show God's love by:", "welcoming the lonely", ["bullying", "ignoring", "gossiping"]), ("m", "We should treat people who have strayed with:", "love", ["hatred", "scorn", "silence only"]), ("t", "We should never give up on others.", True)])
]
GAME = [("A short story that teaches a spiritual truth", "parable"), ("A person who looks after sheep", "shepherd"), ("Turning away from sin to God", "repentance"), ("To be very happy", "rejoice")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
