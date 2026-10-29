"""CRE Grade 8: 3.2 Calming the Storm"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "3-2", "Calming the Storm"
KIQ = ["How does the miracle of calming the storm relate to challenges facing Christians today?"]
OUT = [("a", "Describe the miracle of calming the storm"), ("b", "Outline lessons learnt from the miracle"), ("c", "Identify challenges in day-to-day life and apply the lessons to overcome them")]
GLOSS = [("Storm", "A violent disturbance of wind and rain; also a hard time in life."), ("Disciples", "The followers and students of Jesus."), ("Peace", "Calm, free from trouble and fear."), ("Trust", "Firm belief in God's care."), ("Challenge", "A difficult situation that tests us."),
         ("Refuge", "A place of safety and protection.")]
T = [
 dict(name="The Miracle of Calming the Storm",
  beats=[("In the evening Jesus told His disciples: Let us go over to the other side of the lake. They left the crowd and took Him in the boat. Other boats went with them. A furious squall came up and waves broke over the boat so that it was nearly swamped, but Jesus was in the stern, sleeping on a cushion (Mark 4:35-38).", "The storm"	, ["cross the lake in the evening", "a furious squall", "waves fill the boat", "Jesus asleep on a cushion"]),
         ("The disciples woke Him: Teacher, don't you care if we drown? He got up, rebuked the wind and said to the waves: Quiet! Be still! The wind died down and it was completely calm. He asked them: Why are you so afraid? Do you still have no faith? They were terrified and asked: Who is this? Even the wind and the waves obey Him (Mark 4:38-41).", "Jesus calms the storm", ["Teacher, don't you care?", "Quiet! Be still!", "the wind died, completely calm", "Why are you afraid?"])],
  prac=[("order", "Put in order", ["Jesus and disciples cross the lake", "A furious storm arises", "The disciples wake Jesus", "Jesus calms the storm", "The disciples are amazed"]), ("act", "Role play", "Role-play the miracle of calming the storm.", ["Choose roles.", "Act the storm.", "Act Jesus' command.", "Discuss."])],
  rev=("ol", "What happened when Jesus calmed the storm?", ["Jesus and the disciples <b>crossed the lake</b> (Mark 4:35).", "A furious <b>storm</b> filled the boat while Jesus <b>slept</b>.", "The disciples woke Him; He said, <b>Quiet! Be still!</b>", "The wind stopped and they were <b>amazed</b> (Mark 4:41)."], True),
  ex=("What did Jesus say to the storm? (1 mark)", "Quiet! Be still!"),
  quiz=[("m", "Jesus was sleeping:", "on a cushion in the stern", ["on the shore", "in the water", "at the front"]), ("m", "After the storm, the disciples were:", "amazed", ["bored", "angry", "asleep"]), ("t", "Jesus rebuked the wind and waves.", True)]),
 dict(name="Lessons from the Calming of the Storm",
  beats=[("Lessons: Jesus has power over nature, so nothing is too hard for Him. He is with us even in the storms of life, though He may seem silent. We should have faith and not fear. We should call on Him in prayer when in trouble, and trust Him to give peace.", "Lessons"	, ["Jesus has power over nature", "He is with us in storms", "have faith, not fear", "call on Him in prayer"]),
         ("Jesus' question, Why are you so afraid? shows that fear and faith do not go together. Read Psalm 91:1-6: He who dwells in the shelter of the Most High will rest in the shadow of the Almighty. God is our refuge and fortress. We can trust Him in sickness, loss, exams and danger.", "God our refuge", ["fear and faith do not go together", "Psalm 91:1-6", "God is our refuge", "trust in sickness, loss and danger"])],
  prac=[("match", "Match the lesson to its meaning", [("Power over nature", "Nothing is too hard for Jesus"), ("Present in storms", "He is with us in trouble"), ("Why are you afraid?", "Have faith, not fear"), ("Psalm 91", "God is our refuge")]), ("act", "Meditate", "Read and meditate on Psalm 91:1-6.", ["Read.", "Underline key words.", "Pray.", "Share."])],
  rev=("ul", "What lessons do we learn from the calming of the storm?", ["Jesus has <b>power over nature</b>.", "He is <b>with us</b> in the storms of life.", "We should have <b>faith, not fear</b>.", "<b>Pray</b> in trouble; God is our <b>refuge</b> (Psalm 91)."], False),
  ex=("State two lessons from the miracle. (2 marks)", "Jesus has power over nature and we should have faith, not fear."),
  quiz=[("m", "Psalm 91 teaches that God is our:", "refuge", ["enemy", "teacher only", "judge only"]), ("m", "Faith is opposite to:", "fear", ["hope", "love", "joy"]), ("t", "Jesus is with us in the storms of life.", True)]),
 dict(name="Challenges in Daily Life and Overcoming Them",
  beats=[("The storms of life are challenges. Young people face exam failure, peer pressure, bullying, sickness, death of a loved one, poverty, family problems, drug abuse and loneliness. These can bring fear and worry, just as the storm frightened the disciples.", "Storms of life", ["exams and peer pressure", "bullying and loneliness", "sickness, death, poverty", "family problems and drugs"]),
         ("To overcome challenges: pray and trust God, read the Bible, talk to parents, teachers and counsellors, make good decisions and keep hope. Write a journal on how you depend on God every day. Compose a song about overcoming the storms of life, with Jesus as your helper.", "Overcoming"	, ["pray and trust God", "talk to parents and counsellors", "make good decisions", "keep a journal, sing a song"])],
  prac=[("sort", "Is it a challenge or a way of overcoming it?", [("c", "Challenge"), ("o", "Way to overcome")], [("Bullying", "c"), ("Praying", "o"), ("Exam failure", "c"), ("Talking to a counsellor", "o"), ("Loneliness", "c"), ("Reading the Bible", "o")]), ("act", "Journal", "Write a journal on how you depend on God in daily life.", ["List challenges.", "Write prayers.", "Note answers.", "Share."])],
  rev=("ul", "How does the calming of the storm relate to challenges facing Christians today?", ["Our <b>challenges</b> (exams, sickness, bullying, loss) are the <b>storms of life</b>.", "Jesus is <b>with us</b> and has <b>power</b> over them.", "<b>Pray</b>, read the Bible and seek <b>guidance</b>.", "Depend on God in <b>every</b> situation."], True),
  ex=("Name two challenges young people face today and one way of overcoming them. (3 marks)", "Bullying and peer pressure; overcome by praying and talking to a counsellor."),
  quiz=[("m", "A storm of life is a:", "difficult situation", ["happy event", "holiday", "game"]), ("m", "To overcome challenges we should:", "trust God and seek guidance", ["give up", "run away", "hide"]), ("t", "Jesus is able to help us in every challenge.", True)])
]
GAME = [("A violent disturbance of wind and rain", "storm"), ("Followers of Jesus", "disciples"), ("A place of safety and protection", "refuge"), ("Firm belief in God's care", "trust")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
