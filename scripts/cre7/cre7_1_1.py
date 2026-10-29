"""CRE Grade 7: 1.1 Importance of Studying Christian Religious Education"""
from c7 import *

ID, TITLE = "1-1", "Importance of Studying Christian Religious Education"
KIQ = ["Why is it important to study Christian Religious Education?"]
OUT = [("a", "Analyse the importance of learning Christian Religious Education and how it promotes sound moral and religious values"), ("b", "Compile five values needed to foster responsible living"), ("c", "Apply the values acquired in daily interactions to lead morally upright lives")]
GLOSS = [("Christian Religious Education", "The study of God, the Bible and Christian teachings about how to live."), ("Value", "A belief or quality that guides how we behave."), ("Moral", "Concerned with what is right and wrong."), ("Responsible", "Able to be trusted to do the right thing."), ("Integrity", "Being honest and having strong moral principles."), ("Reflection", "Thinking carefully about our own actions and attitudes.")]
T = [
 tp("Why We Study CRE",
  ("Christian Religious Education (CRE) is the study of God, the Bible and the teachings of Jesus Christ. It helps us know God and understand our faith. It also helps us understand other people's beliefs and live peacefully with them.", "What is CRE?", ["study of God and the Bible", "teachings of Jesus Christ", "knowing God and our faith", "living peacefully with others"]),
  ("CRE promotes sound moral and religious values. It teaches us right from wrong, builds good character, guides decisions, helps us to be honest and respectful, and prepares us for responsible roles in the family, church and nation.", "How CRE helps us", ["teaches right from wrong", "builds good character", "guides our decisions", "prepares us for responsible living"]),
  [("sort", "Does it show the importance of CRE?", [("y", "Importance"), ("n", "Not an importance")], [("Builds good character", "y"), ("Teaches right from wrong", "y"), ("Encourages cheating", "n"), ("Helps us respect others", "y"), ("Promotes laziness", "n")]), ("act", "Brainstorm", "Brainstorm the meaning and importance of CRE.", ["Work in small groups.", "Write the meaning of CRE.", "List three benefits.", "Present to the class."])],
  "Why do we study CRE?", ["CRE helps us to <b>know God</b> and the Bible.", "It teaches <b>right from wrong</b>.", "It builds <b>good character</b> and moral values.", "It helps us to <b>respect others</b> and live responsibly."],
  ("State two reasons why Christian Religious Education is important. (2 marks)", "It builds good character and teaches right from wrong."),
  [("m", "CRE mainly helps learners to:", "grow in moral and religious values", ["avoid all work", "become rich quickly", "ignore others"]), ("m", "CRE teaches us to know:", "God and right living", ["only sports", "only mathematics", "nothing"]), ("t", "CRE helps us to live peacefully with others.", True)]),
 tp("Five Values for Responsible Living",
  ("Values are qualities that guide our behaviour. Five values needed for responsible living are honesty, respect, love, responsibility and self-control. Others are obedience, kindness, integrity and forgiveness.", "Key values", ["honesty", "respect and love", "responsibility", "self-control"]),
  ("Honesty builds trust. Respect honours others. Love makes us care for people. Responsibility makes us do our duties well. Self-control helps us avoid wrongdoing and bad company. Together they help us to live harmoniously.", "What each value does", ["honesty builds trust", "respect honours others", "love shows care", "self-control avoids wrong"]),
  [("match", "Match the value to what it means", [("Honesty", "Telling the truth"), ("Respect", "Honouring others"), ("Responsibility", "Doing your duties well"), ("Self-control", "Mastering your desires")]), ("act", "Charts", "Make a chart listing five values.", ["List five values.", "Add a short meaning.", "Illustrate each value.", "Display in class."])],
  "Which values foster responsible living?", ["<b>Honesty</b> builds trust.", "<b>Respect</b> and <b>love</b> build good relationships.", "<b>Responsibility</b> makes us do our duties.", "<b>Self-control</b> helps us avoid wrong."],
  ("List four values that help us to live responsibly. (4 marks)", "Honesty, respect, love and responsibility."),
  [("m", "Telling the truth is:", "honesty", ["theft", "pride", "laziness"]), ("m", "Honouring other people is:", "respect", ["anger", "gossip", "bullying"]), ("t", "Self-control is a value that helps us avoid wrong.", True)]),
 tp("Living by Christian Values Daily",
  ("We apply the values we learn at home by obeying parents and helping with chores. At school we apply them by respecting teachers, working hard, being honest in exams and keeping rules. In the community we apply them by helping the needy and caring for the environment.", "Where we apply values", ["at home: obey and help", "at school: honest and hardworking", "in the community: help and share", "everywhere: be a good example"]),
  ("A reflection journal helps us notice how learning CRE changes our behaviour. We write what we did, whether it was right, and how we will improve. Living a morally upright life means doing what is right even when no one is watching.", "Reflection and change", ["write a reflection journal", "check your behaviour", "plan to improve", "do right even when unseen"]),
  [("order", "Order the steps of keeping a reflection journal", ["Write what you did", "Ask if it was right", "Compare with Christian values", "Plan to improve"]), ("act", "Journal", "Write a short journal on how CRE has changed your behaviour.", ["Write the date.", "Describe one change.", "Name the value used.", "Plan an improvement."])],
  "How do we apply Christian values daily?", ["At home: <b>obey</b> and <b>help</b>.", "At school: be <b>honest</b> and <b>respectful</b>.", "In the community: <b>share</b> and <b>help</b>.", "Keep a <b>reflection journal</b> to improve."],
  ("State two ways of applying the values learnt in CRE at school. (2 marks)", "Respecting teachers and being honest in exams."),
  [("m", "A morally upright person:", "does what is right always", ["cheats when unseen", "lies often", "ignores rules"]), ("m", "A reflection journal helps us to:", "improve our behaviour", ["hide mistakes", "waste time", "blame others"]), ("t", "We should do right even when nobody is watching.", True)])
]
GAME = [("The study of God, the Bible and Christian teachings", "CRE"), ("A quality that guides our behaviour", "value"), ("Telling the truth", "honesty"), ("Mastering our desires", "self-control")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
