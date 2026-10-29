"""CRE Grade 8: 3.1 Healing of Blind Bartimaeus"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "3-1", "Healing of Blind Bartimaeus"
KIQ = ["How does the healing of Blind Bartimaeus build your faith in God?"]
OUT = [("a", "Explain the healing of Blind Bartimaeus"), ("b", "Discuss lessons learnt from the healing"), ("c", "Apply the lessons when faced with health challenges and appreciate God's healing power")]
GLOSS = [("Miracle", "A wonderful act done by the power of God that cannot be explained by natural law."), ("Bartimaeus", "A blind beggar of Jericho healed by Jesus; the name means son of Timaeus."), ("Faith", "Trust in God and belief in His power."), ("Persistence", "Not giving up."), ("Compassion", "Feeling pity for others and acting to help."),
         ("Healing", "Making a sick person well.")]
T = [
 dict(name="The Healing of Blind Bartimaeus",
  beats=[("Bartimaeus, son of Timaeus, was a blind beggar sitting by the roadside at Jericho. When he heard that Jesus of Nazareth was passing, he shouted: Jesus, Son of David, have mercy on me! Many people told him to be quiet, but he shouted even louder (Mark 10:46-48).", "Bartimaeus calls out", ["blind beggar at Jericho", "Jesus of Nazareth passing", "Son of David, have mercy!", "the crowd told him to be quiet"]),
         ("Jesus stopped and called him. Bartimaeus threw off his cloak, jumped up and came. Jesus asked: What do you want me to do for you? He answered: Rabbi, I want to see. Jesus said: Go, your faith has healed you. Immediately he received his sight and followed Jesus along the road (Mark 10:49-52).", "Jesus heals him", ["Jesus stops and calls him", "What do you want me to do?", "Rabbi, I want to see", "your faith has healed you"])],
  prac=[("order", "Put the events in order", ["Bartimaeus hears Jesus is passing", "He shouts for mercy", "The crowd tells him to be quiet", "Jesus calls him", "He receives his sight"]), ("act", "Notes", "Read Mark 10:46-52 and make notes on the miracle.", ["Read the passage.", "List the events.", "Note Jesus' words.", "Share."])],
  rev=("ul", "How did Jesus heal Blind Bartimaeus?", ["Bartimaeus, a <b>blind beggar</b> at Jericho, cried out: Jesus, Son of David, have mercy (Mark 10:46-48).", "The crowd tried to silence him but he <b>shouted louder</b>.", "Jesus called him and said, <b>Your faith has healed you</b>.", "He received his <b>sight</b> and followed Jesus (Mark 10:49-52)."], True),
  ex=("State what Bartimaeus asked Jesus for. (1 mark)", "He asked to see."),
  quiz=[("m", "Bartimaeus lived near:", "Jericho", ["Nain", "Cana", "Bethlehem"]), ("m", "Jesus said Bartimaeus was healed by his:", "faith", ["wealth", "cloak", "shouting only"]), ("t", "The crowd encouraged Bartimaeus to call Jesus.", False)]),
 dict(name="Lessons from the Healing of Blind Bartimaeus",
  beats=[("The miracle teaches us lessons. Bartimaeus had faith in Jesus. He was persistent and did not give up when others discouraged him. He was humble in asking for mercy. He acted immediately when Jesus called, throwing off his cloak. After he was healed he followed Jesus and gave thanks.", "Lessons about faith"	, ["faith in Jesus", "persistence", "humility", "gratitude and following Jesus"]),
         ("It also shows that Jesus cares for the poor, the sick and the outcast. He stops for those in need, listens to them and heals them. We too should be kind and not silence those in need. God can heal today through prayer, doctors and medicine, and we should trust Him in every situation.", "Jesus cares", ["Jesus cares for the poor and sick", "He stops and listens", "do not silence those in need", "trust God in every situation"])],
  prac=[("match", "Match the action to the lesson", [("He shouted louder", "Persistence"), ("He asked for mercy", "Humility"), ("He followed Jesus", "Gratitude"), ("He believed Jesus could heal", "Faith")]), ("act", "Sharing", "Share an experience in which you applied faith in a difficult situation.", ["Recall an experience.", "Say how you prayed.", "Share with the class.", "Pray together."])],
  rev=("ul", "What lessons do we learn from the healing of Bartimaeus?", ["Have <b>faith</b> in Jesus.", "Be <b>persistent</b>; do not let others discourage you.", "Be <b>humble</b> and ask for help; be <b>grateful</b> and follow Jesus.", "Jesus <b>cares for the poor and sick</b>."], False),
  ex=("State two lessons from the healing of Bartimaeus. (2 marks)", "Have faith and be persistent."),
  quiz=[("m", "Bartimaeus shows:", "persistence", ["laziness", "pride", "fear"]), ("m", "After healing, Bartimaeus:", "followed Jesus", ["went home alone", "complained", "begged again"]), ("t", "Jesus cares about the sick and poor.", True)]),
 dict(name="Applying the Lessons in Health Challenges",
  beats=[("Young people face sicknesses and health challenges such as malaria, typhoid, disability, HIV and AIDS, stress and addiction. When faced with these, we should pray with faith, seek medical care, follow the doctor's advice and keep hope. We should also encourage and pray for others who are sick.", "Health challenges", ["pray with faith", "seek medical care", "follow the doctor's advice", "encourage others who are sick"]),
         ("We appreciate God's healing power by thanking Him when we recover, visiting the sick at school and in the community, and sharing what He has done for us. Write a prayer for healing: Lord, heal me and those who are sick, give us faith like Bartimaeus. Thank God for the gift of health.", "Appreciating God's healing", ["thank God when we recover", "visit the sick", "write a prayer for healing", "faith like Bartimaeus"])],
  prac=[("sort", "Is it a good response to sickness?", [("y", "Good response"), ("n", "Poor response")], [("Praying with faith", "y"), ("Skipping medicine", "n"), ("Visiting the sick", "y"), ("Despair and hopelessness", "n"), ("Following the doctor's advice", "y")]), ("act", "Visit", "Visit someone who is sick in school and pray for them.", ["Plan the visit.", "Take a gift.", "Pray.", "Report."])],
  rev=("ul", "How can we apply the lessons of the healing of Bartimaeus?", ["<b>Pray with faith</b> when sick, and seek <b>medical help</b>.", "<b>Encourage</b> and pray for the sick.", "<b>Thank God</b> for healing and for health.", "Share <b>faith and hope</b> with others."], True),
  ex=("State two ways of responding to sickness as a Christian. (2 marks)", "Pray with faith and seek medical care."),
  quiz=[("m", "When we are sick we should:", "pray and seek medical care", ["ignore it", "blame God", "hide it"]), ("m", "To appreciate God's healing power we:", "thank Him", ["boast", "forget", "ignore"]), ("t", "We should visit and encourage the sick.", True)])
]
GAME = [("A wonderful act done by God's power", "miracle"), ("Trust in God and belief in His power", "faith"), ("Not giving up", "persistence"), ("Feeling pity and acting to help", "compassion")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
