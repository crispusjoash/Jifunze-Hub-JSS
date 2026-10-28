"""CRE Grade 9: 4.1 The Early Church"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "4-1", "The Early Church"
KIQ = ["How can you grow spiritually as a Christian?", "How does the church today show the characteristics of the Early Church?"]
OUT = [("a", "Discuss the characteristics of the Early Church"), ("b", "Describe the miracles performed in the Early Church"), ("c", "Analyse the story of Paul and Silas and its relevance to Christians today")]
GLOSS = [("Early Church", "The first community of Christians after Jesus' ascension."), ("Apostle", "One sent out by Jesus to preach, especially the Twelve."), ("Fellowship", "Sharing and togetherness among believers."), ("Pentecost", "The day the Holy Spirit came upon the believers."), ("Miracle", "An act of God's power beyond natural laws."), ("Persecution", "Mistreating people for their beliefs."), ("Jailer", "A person in charge of a prison."), ("Spiritual growth", "Growing closer to God and in Christian character.")]

T = [
 dict(name="Characteristics of the Early Church",
  beats=[("After Pentecost the believers formed the Early Church in Jerusalem. Acts 2:41-47 tells how about three thousand were baptised and the believers devoted themselves to the apostles' teaching, to fellowship, to the breaking of bread and to prayer.", "The first believers"	, ["Pentecost, 3,000 baptised", "the apostles' teaching", "fellowship", "breaking of bread and prayer"]),
         ("They shared everything: they sold property and gave to anyone in need. They met daily in the temple and in homes, ate together with glad hearts, praised God and enjoyed the favour of all the people. The Lord added to their number daily. They worked with one heart (Acts 4:32).", "Their life together"	, ["shared everything", "met daily", "glad hearts and praise", "the Lord added to their number"])],
  prac=[("sort", "Is it a characteristic of the Early Church?", [("y", "Early Church"), ("n", "Not Early Church")], [("Sharing with those in need", "y"), ("Selfishness", "n"), ("Praying together", "y"), ("Ignoring the apostles' teaching", "n"), ("Meeting daily", "y")]),
        ("act", "Church visit", "Interview a church leader on how your church lives like the Early Church.", ["Prepare three questions.", "Visit or invite a leader.", "Note the answers.", "Report to the class."])],
  rev=("ul", "What were the characteristics of the Early Church?", ["Devotion to the <b>apostles' teaching</b>, fellowship, bread and prayer (Acts 2:42).", "<b>Sharing</b> with those in need (Acts 4:32).", "<b>Praise</b>, joy and growth."], True),
  ex=("Give two characteristics of the Early Church. (2 marks)", "Fellowship and sharing."),
  quiz=[("m", "The Early Church shared:", "everything", ["nothing", "only books", "only food"]), ("m", "About how many were baptised at Pentecost?", "Three thousand", ["Twelve", "One hundred", "Five hundred"]), ("t", "The believers prayed together.", True)]),
 dict(name="Miracles in the Early Church",
  beats=[("Many wonders and miracles were done by the apostles (Acts 2:43; 5:12). In Acts 3:1-16 Peter and John healed a man lame from birth at the temple gate called Beautiful, saying, In the name of Jesus Christ of Nazareth, walk! The man jumped up, walking and praising God.", "Healing the lame man"	, ["wonders by the apostles", "Peter and John at the temple gate", "In the name of Jesus, walk!", "the man walked and praised God"]),
         ("Other miracles include Peter's shadow healing the sick (Acts 5:15), the raising of Dorcas (Acts 9:36-42), the healing of Aeneas (Acts 9:32-35) and Peter's release from prison by an angel (Acts 12:6-11). The miracles brought people to faith and showed that Jesus' power continued through the Holy Spirit.", "More miracles"	, ["Dorcas raised", "Aeneas healed", "Peter freed from prison", "people came to faith"])],
  prac=[("match", "Match the miracle to the person", [("Healed the lame man at the gate", "Peter and John"), ("Dorcas raised", "Peter at Joppa"), ("Freed from prison by an angel", "Peter in Acts 12"), ("Healed the paralysed Aeneas", "Peter at Lydda")]),
        ("act", "Read Acts 3", "Read Acts 3:1-16 and make notes.", ["Note who was healed.", "Note by whose name.", "Note how people reacted.", "Share lessons."])],
  rev=("ul", "Which miracles were done in the Early Church?", ["Healing of the <b>lame man</b> (Acts 3:1-16).", "Raising of <b>Dorcas</b> (Acts 9:36-42).", "<b>Peter</b> freed from prison (Acts 12).", "Miracles brought people to <b>faith</b>."], True),
  ex=("Name one miracle performed by Peter. (1 mark)", "Healing the lame man."),
  quiz=[("m", "The lame man was healed at the gate called:", "Beautiful", ["Golden", "Eastern", "Fish"]), ("m", "Dorcas was raised by:", "Peter", ["Paul", "John", "Stephen"]), ("t", "Miracles were done in the name of Jesus.", True)]),
 dict(name="Paul and Silas in Prison",
  beats=[("In Philippi, Paul and Silas freed a slave girl from an evil spirit. Her owners, who lost their income, had them seized, beaten and thrown into prison, with their feet in stocks (Acts 16:16-24). At midnight, Paul and Silas were praying and singing hymns to God, and the other prisoners were listening.", "In prison"	, ["freed a slave girl", "beaten and jailed", "feet in stocks", "praying and singing at midnight"]),
         ("Suddenly there was an earthquake; the prison doors flew open and everyone's chains came loose. The jailer was about to kill himself, but Paul shouted that they were all there. He asked, What must I do to be saved? They answered, Believe in the Lord Jesus, and you will be saved, you and your household. He and his family were baptised (Acts 16:25-34).", "The jailer saved"	, ["earthquake opened the doors", "the jailer almost killed himself", "Believe in the Lord Jesus", "he and his family were baptised"])],
  prac=[("order", "Put the events in order", ["Paul and Silas freed a slave girl", "They were beaten and jailed", "They prayed and sang at midnight", "An earthquake opened the doors", "The jailer and his family believed"]),
        ("act", "Lessons for today", "Discuss lessons from Paul and Silas for Christians today.", ["Read Acts 16:16-34.", "List three lessons.", "Say how you would respond to suffering.", "Share."])],
  rev=("ul", "What does the story of Paul and Silas teach?", ["Pray and <b>praise God</b> even in suffering.", "God <b>rescues</b> and answers prayer.", "Our <b>witness</b> can lead others to faith (Acts 16:31)."], True),
  ex=("What did Paul tell the jailer to do to be saved? (1 mark)", "Believe in the Lord Jesus."),
  quiz=[("m", "Paul and Silas were in prison at:", "Philippi", ["Rome", "Jerusalem", "Antioch"]), ("m", "At midnight they were:", "praying and singing", ["sleeping", "arguing", "escaping"]), ("t", "The jailer and his family were baptised.", True)]),
]
GAME = [("The first community of Christians", "early church"), ("Togetherness among believers", "fellowship"), ("Mistreating people for their beliefs", "persecution"), ("One sent by Jesus to preach", "apostle")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
