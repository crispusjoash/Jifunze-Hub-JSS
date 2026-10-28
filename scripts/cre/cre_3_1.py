"""CRE Grade 9: 3.1 Raising the Widow's Son at Nain"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-1", "Raising the Widow's Son at Nain"
KIQ = ["How can we show compassion to those who are grieving?", "How does God's power help us in times of loss?"]
OUT = [("a", "Elaborate the miracle of raising the widow's son at Nain"), ("b", "Interpret lessons learnt from the miracle for day-to-day life"), ("c", "Model the value of compassion as portrayed by Jesus Christ")]
GLOSS = [("Miracle", "An act of God's power that cannot be explained by natural laws."), ("Widow", "A woman whose husband has died."), ("Compassion", "Deep sympathy and a desire to help those who suffer."), ("Grief", "Deep sorrow, especially after a death."), ("Bier", "A stand on which a dead body is carried."), ("Resurrection", "Rising from the dead."), ("Mourn", "To show sorrow for someone who has died."), ("Comfort", "To console someone who is sad.")]

T = [
 dict(name="The Miracle at Nain",
  beats=[("Jesus went to a town called Nain with His disciples and a large crowd (Luke 7:11). At the town gate they met a funeral procession carrying the only son of a widow. The woman had lost her husband, and now her only son, her support. Many people from the town were with her.", "The funeral procession", ["Jesus went to Nain", "a funeral at the gate", "only son of a widow", "her only support gone"]),
         ("When the Lord saw her, His heart went out to her and He said, Do not cry. He touched the bier and said, Young man, I say to you, get up! The dead man sat up and began to talk, and Jesus gave him back to his mother. The people were filled with awe and praised God (Luke 7:13-16).", "Jesus raises him", ["His heart went out to her", "Do not cry", "Young man, get up!", "people praised God"])],
  prac=[("order", "Put the miracle in order", ["Jesus went to Nain", "He met the funeral procession", "He said, Do not cry", "He said, Young man, get up", "The people praised God"]),
        ("act", "Read and note", "Read Luke 7:11-16 and make notes.", ["Read the passage.", "Write who, where, what.", "Note how people reacted.", "Share in pairs."])],
  rev=("ol", "What happened at Nain?", ["Jesus met a <b>funeral</b> at the gate of Nain (Luke 7:11-12).", "A <b>widow's only son</b> had died.", "Jesus said, <b>Young man, get up!</b>", "The people <b>praised God</b>."], True),
  ex=("Where did the miracle take place? (1 mark)", "At Nain."),
  quiz=[("m", "The dead man was the:", "only son of a widow", ["king", "priest", "soldier"]), ("m", "Jesus said to the young man:", "Get up!", ["Go home", "Be quiet", "Pay tax"]), ("t", "The miracle is recorded in Luke 7.", True)]),
 dict(name="Compassion and Lessons",
  beats=[("Jesus was moved by compassion: He saw her pain and acted without being asked. We see that Jesus cares for the poor, the widows and the grieving; He is the Lord of life and has power over death; and He gives hope.", "Jesus' compassion", ["saw her pain", "acted without being asked", "cares for the vulnerable", "Lord of life and death"]),
         ("Lessons for us: show compassion to those who have lost loved ones, visit and comfort them, give food, time and prayer, and help widows and orphans (James 1:27). Trust in God's power in times of grief and loss. People often face loss, so share how you coped and how others helped you.", "Lessons"	, ["comfort and visit the grieving", "help widows and orphans", "trust God in loss", "share how we coped"])],
  prac=[("sort", "Is it a way of showing compassion?", [("y", "Compassion"), ("n", "Not compassion")], [("Visiting a grieving family", "y"), ("Laughing at someone's loss", "n"), ("Giving food to a widow", "y"), ("Ignoring a sad classmate", "n"), ("Praying for the bereaved", "y")]),
        ("act", "Show compassion", "Plan a way to help a grieving family.", ["Identify a need.", "Plan what to give.", "Write a comforting note.", "Pray for the family."])],
  rev=("ul", "How can we show compassion to those who are grieving?", ["<b>Visit</b> and comfort them.", "Give <b>food</b>, time and prayer.", "Help <b>widows</b> and orphans (James 1:27)."], True),
  ex=("Define compassion. (1 mark)", "Deep sympathy and a desire to help those who suffer."),
  quiz=[("m", "Compassion is:", "sympathy with a desire to help", ["anger", "laughter", "pride"]), ("m", "James 1:27 asks us to care for:", "widows and orphans", ["kings", "soldiers", "traders"]), ("t", "We can comfort those who grieve.", True)]),
 dict(name="God's Power over Death",
  beats=[("The miracle shows that Jesus has power over death. This points to His own resurrection and to the hope of life after death for believers (John 11:25-26). Christians do not grieve like those without hope (1 Thessalonians 4:13).", "Power over death", ["power over death", "points to His resurrection", "John 11:25-26", "hope for believers"]),
         ("In sorrow we can pray, rely on God and the support of the church and family. Appreciate God's power by praising Him, as the people did at Nain, and by living in faith. Write a prayer or poem of thanks for God's care in difficult times.", "Our response"	, ["pray and trust God", "support of church and family", "praise God", "write a prayer"])],
  prac=[("match", "Match the verse to its message", [("Luke 7:13", "Jesus' compassion"), ("Luke 7:14", "Jesus' command to the dead man"), ("John 11:25", "Jesus is the resurrection"), ("1 Thessalonians 4:13", "Hope for those who grieve")]),
        ("act", "Prayer of thanks", "Write a prayer thanking God for His power and care.", ["Praise God for His power.", "Thank Him for comfort.", "Pray for the grieving.", "Share it."])],
  rev=("ul", "How does God's power help us in times of loss?", ["Jesus has <b>power over death</b>.", "He gives <b>hope</b> (John 11:25-26).", "We <b>pray</b>, trust God and support one another."], True),
  ex=("What does the miracle show about Jesus? (1 mark)", "He has power over death."),
  quiz=[("m", "The miracle points to Jesus':", "resurrection", ["birth", "baptism", "travel"]), ("m", "Christians grieve with:", "hope", ["no hope", "anger", "fear only"]), ("t", "We can praise God in difficult times.", True)]),
]
GAME = [("An act of God's power", "miracle"), ("A woman whose husband has died", "widow"), ("Deep sympathy and desire to help", "compassion"), ("Rising from the dead", "resurrection")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
