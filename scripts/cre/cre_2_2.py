"""CRE Grade 9: 2.2 Woman Judge: Deborah"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "2-2", "Woman Judge: Deborah"
KIQ = ["What qualities make a good leader?", "How can we support those in leadership?"]
OUT = [("a", "Analyse qualities portrayed by Deborah as a judge in Israel"), ("b", "Deduce lessons learnt from the leadership of Judge Deborah"), ("c", "Appreciate those in leadership by praying for them")]
GLOSS = [("Judge", "In the Old Testament, a leader raised by God to rule and deliver Israel."), ("Prophetess", "A woman who speaks God's message."), ("Leadership", "Guiding and influencing others towards a goal."), ("Courage", "Bravery to face danger or difficulty."), ("Obedience", "Doing what God or those in authority command."), ("Deliverance", "Rescue from danger or oppression."), ("Faith", "Trust in God."), ("Intercession", "Praying on behalf of others.")]

T = [
 dict(name="Deborah as a Judge",
  beats=[("Deborah was a prophetess and a judge in Israel (Judges 4:4-5). She sat under the palm tree of Deborah between Ramah and Bethel, and the Israelites came to her to settle disputes. She was wife of Lappidoth. Israel was oppressed by King Jabin of Canaan and his commander Sisera.", "Who was Deborah?", ["prophetess and judge", "palm tree of Deborah", "settled disputes", "Israel oppressed by Jabin and Sisera"]),
         ("Deborah called Barak and told him that God commanded him to gather ten thousand men at Mount Tabor. Barak agreed to go only if she went with him. Deborah went and said that the Lord would give the victory into the hands of a woman. God defeated Sisera, who was killed by Jael (Judges 4:6-24). Then Deborah and Barak sang a victory song (Judges 5).", "Deborah and Barak", ["Barak to gather 10,000 men", "Deborah went with him", "God gave the victory", "Judges 5: the victory song"])],
  prac=[("order", "Put the events in order", ["Israel was oppressed by Jabin", "Deborah called Barak", "Barak gathered ten thousand men", "God defeated Sisera", "Deborah and Barak sang a song"]),
        ("act", "Role play", "Role-play the story of Deborah in Judges 4.", ["Choose roles: Deborah, Barak, Sisera, Jael.", "Read Judges 4:1-24.", "Act the story.", "Discuss the lessons."])],
  rev=("ul", "Who was Deborah?", ["A <b>prophetess</b> and <b>judge</b> in Israel (Judges 4:4).", "She called <b>Barak</b> to fight Sisera.", "God gave <b>victory</b>; Deborah and Barak sang (Judges 5)."], True),
  ex=("Name the commander Deborah and Barak defeated. (1 mark)", "Sisera."),
  quiz=[("m", "Deborah was a:", "judge and prophetess", ["king", "priest only", "soldier"]), ("m", "Barak gathered men at:", "Mount Tabor", ["Mount Sinai", "Mount Carmel", "Mount Zion"]), ("t", "Deborah sat under a palm tree to judge Israel.", True)]),
 dict(name="Qualities and Lessons from Deborah",
  beats=[("Deborah showed the qualities of a good leader: courage, wisdom, faith in God, obedience, fairness and willingness to serve. She listened to people's disputes, spoke God's word, encouraged Barak and led the people to victory. She gave glory to God, not herself.", "Qualities"	, ["courage and wisdom", "faith in God", "fairness; willing to serve", "gave glory to God"]),
         ("Lessons: God uses women as well as men to lead. Good leaders trust God, encourage others, work in teams and give honour to God. People should obey God's call even when it is hard. Today, women lead in schools, churches and government, and young people can learn from Deborah to develop their leadership.", "Lessons"	, ["God uses women and men", "trust God and encourage others", "work in teams", "obey God's call"])],
  prac=[("sort", "Is it a quality of a good leader?", [("y", "Good leader"), ("n", "Poor leader")], [("Courage", "y"), ("Pride", "n"), ("Fairness", "y"), ("Selfishness", "n"), ("Faith in God", "y")]),
        ("act", "Women leaders", "List women leaders in your school, church or government.", ["List three women leaders.", "Write a quality of each.", "Compare with Deborah.", "Share with the class."])],
  rev=("ul", "What qualities make a good leader?", ["<b>Courage</b> and wisdom.", "<b>Faith</b> in God and obedience.", "<b>Fairness</b> and willingness to serve.", "Gives glory to God."], True),
  ex=("Give two qualities of Deborah. (2 marks)", "Courage and wisdom."),
  quiz=[("m", "A good leader is:", "fair and courageous", ["selfish", "proud", "lazy"]), ("m", "Deborah gave glory to:", "God", ["herself", "Barak", "Sisera"]), ("t", "Women can be leaders.", True)]),
 dict(name="Praying for Our Leaders",
  beats=[("The Bible tells us to pray for those in authority: I urge that prayers be made for kings and all those in authority, so that we may live peaceful and quiet lives (1 Timothy 2:1-2). Romans 13:1 says that authorities are instituted by God. We respect leaders and pray for their wisdom.", "Pray for leaders", ["1 Timothy 2:1-2", "Romans 13:1", "pray for wisdom", "respect and obey"]),
         ("We can appreciate leaders by praying for them, obeying just rules, thanking them and encouraging them. Pray for leaders at home, school, church and in the country. Write a prayer or card of appreciation to a leader such as your head teacher or a local leader.", "Appreciating leaders", ["pray for them", "obey just rules", "thank and encourage them", "write a prayer or card"])],
  prac=[("match", "Match the scripture to the teaching", [("1 Timothy 2:1-2", "Pray for those in authority"), ("Romans 13:1", "Authorities are from God"), ("Judges 4:4", "Deborah was a judge"), ("Judges 5", "The song of victory")]),
        ("act", "Prayer for leaders", "Write a short prayer for your leaders.", ["Name the leaders.", "Pray for wisdom and fairness.", "Thank God for them.", "Pray together."])],
  rev=("ul", "How can we support those in leadership?", ["<b>Pray</b> for them (1 Timothy 2:1-2).", "<b>Respect</b> and obey just rules (Romans 13:1).", "<b>Thank</b> and encourage them."], True),
  ex=("Quote a verse about praying for leaders. (1 mark)", "1 Timothy 2:1-2."),
  quiz=[("m", "We should pray for leaders for:", "wisdom", ["failure", "trouble", "pride"]), ("m", "1 Timothy 2:1-2 urges prayers for:", "those in authority", ["animals", "crops", "weather"]), ("t", "We can write cards of appreciation to leaders.", True)]),
]
GAME = [("A leader raised by God to rule Israel", "judge"), ("A woman who speaks God's message", "prophetess"), ("Trust in God", "faith"), ("Bravery to face danger", "courage")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
