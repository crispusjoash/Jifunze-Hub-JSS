"""CRE Grade 8: 2.3 Leadership in Israel: Saul"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "2-3", "Leadership in Israel: Saul"
KIQ = ["Why did King Saul fail in his leadership?"]
OUT = [("a", "Discuss reasons for and against kingship in Israel"), ("b", "Evaluate King Saul's failures and their consequences"), ("c", "Deduce lessons from the failures of Saul and desire to be a God-fearing leader")]
GLOSS = [("King", "A male ruler of a nation."), ("Kingship", "Rule by a king."), ("Prophet", "A person who speaks for God."), ("Samuel", "The last judge and prophet who anointed Saul."), ("Disobedience", "Failing to do what one has been told."),
         ("Leadership", "Guiding and influencing others towards a goal."), ("Integrity", "Honesty and doing right even when no one is watching.")]
T = [
 dict(name="Reasons for and Against Kingship in Israel",
  beats=[("The Israelites asked Samuel for a king because Samuel was old and his sons Joel and Abijah did not follow his ways; they took bribes and perverted justice. The people wanted to be like other nations, wanted a leader to lead them in war and wanted a stable government (1 Samuel 8:1-9).", "Reasons for a king", ["Samuel was old", "his sons took bribes", "to be like other nations", "a leader to fight their battles"]),
         ("Samuel warned them against kingship (1 Samuel 8:10-20). A king would take their sons for his army and chariots, their daughters as servants, their fields, vineyards and flocks, and tax them. They would become his slaves. Also, God was their true king and asking for a king rejected Him. Yet the people insisted.", "Reasons against", ["king will take sons and daughters", "he will take land and tax", "people become slaves", "rejecting God as king"])],
  prac=[("sort", "Was it a reason for or against kingship?", [("f", "For"), ("a", "Against")], [("Samuel's sons took bribes", "f"), ("A king will tax the people", "a"), ("To be like other nations", "f"), ("The king will take your sons", "a"), ("To rule on God's behalf", "f")]), ("act", "Debate", "Debate: Should Israel have a king?", ["Read 1 Samuel 8.", "List arguments.", "Debate.", "Report."])],
  rev=("tb", "Why did Israel ask for a king and what did Samuel say against it?", ["For a king (1 Samuel 8:1-9)", "Against a king (1 Samuel 8:10-20)"], [["Samuel was old; his sons took bribes", "The king would take sons for war and daughters as servants"], ["To be like other nations", "He would take land, vineyards and flocks and tax them"], ["A leader to fight their battles", "The people would become slaves; God was their true king"]], False),
  ex=("State two reasons why the Israelites demanded a king. (2 marks)", "Samuel's sons were corrupt and they wanted to be like other nations."),
  quiz=[("m", "Samuel's sons were:", "corrupt", ["wise", "kings", "priests of Baal"]), ("m", "Samuel warned that a king would:", "take their sons for war", ["give them land", "lower taxes", "bring peace only"]), ("t", "Israel wanted a king to be like other nations.", True)]),
 dict(name="The Failures of King Saul",
  beats=[("Saul failed in leadership by disobeying God. At Gilgal he grew impatient waiting for Samuel and offered the burnt offering himself, which only a priest could do (1 Samuel 13:8-14). Samuel told him his kingdom would not endure and that God had sought a man after His own heart.", "Offering the sacrifice", ["Saul did not wait for Samuel", "offered the sacrifice himself", "1 Samuel 13:8-14", "his kingdom would not last"]),
         ("Later God told Saul to destroy the Amalekites completely. Saul spared King Agag and kept the best sheep and cattle (1 Samuel 15:7-25). Samuel said: To obey is better than sacrifice. Saul blamed the people. God rejected him as king. The consequences: loss of the throne, God's Spirit left him, fear, jealousy of David and a tragic death.", "Disobeying in Amalek", ["spared Agag and the best animals", "to obey is better than sacrifice", "God rejected him as king", "jealousy of David, tragic death"])],
  prac=[("match", "Match the failure to the consequence", [("Offering the sacrifice himself", "Kingdom would not endure"), ("Sparing Agag and the best animals", "God rejected him as king"), ("Blaming the people", "Showed he did not repent"), ("Jealousy of David", "Tried to kill him")]), ("act", "Notes", "Read 1 Samuel 13:8-14 and 15:7-25 and note Saul's failures and consequences.", ["Read.", "List failures.", "List consequences.", "Present."])],
  rev=("tb", "What were Saul's failures and their consequences?", ["Failure", "Consequence"], [["Offered the sacrifice himself (1 Samuel 13)", "His kingdom would not endure"], ["Spared Agag and the best animals (1 Samuel 15)", "God rejected him as king"], ["Blamed the people, jealous of David", "God's Spirit left him; tragic death"]], True),
  ex=("State two failures of King Saul. (2 marks)", "He offered the sacrifice himself and spared Agag against God's command."),
  quiz=[("m", "Samuel said: To obey is better than:", "sacrifice", ["wealth", "sleep", "war"]), ("m", "Saul spared:", "King Agag", ["David", "Samuel", "the Philistines"]), ("t", "Saul blamed the people for his disobedience.", True)]),
 dict(name="Lessons from Saul and Being a God-fearing Leader",
  beats=[("Lessons from Saul's failures: obey God fully and promptly, be patient and wait for God's timing, do not blame others but accept responsibility, avoid pride and jealousy, repent sincerely, and fear God rather than people. Disobedience has serious consequences.", "Lessons", ["obey God fully", "be patient", "accept responsibility", "avoid pride and jealousy"]),
         ("A God-fearing leader at home, school and in the community is honest, serves others, listens to advice, sets a good example and does the right thing even when no one is watching. Prefects, class monitors, club leaders and older siblings can all lead this way. Keep a journal of how you lead.", "A God-fearing leader", ["honest and serves others", "listens to advice", "sets a good example", "integrity when unseen"])],
  prac=[("sort", "Is it a quality of a God-fearing leader?", [("y", "Yes"), ("n", "No")], [("Honesty", "y"), ("Blaming others", "n"), ("Obedience to God", "y"), ("Pride", "n"), ("Serving others", "y")]), ("act", "Leadership journal", "Write a journal on how you exercise leadership at home, school and in the community.", ["Write three examples.", "Reflect on Saul.", "Set one goal.", "Share."])],
  rev=("ul", "What lessons do we learn from the failures of King Saul?", ["<b>Obey God</b> fully; to obey is better than sacrifice.", "Be <b>patient</b> and wait for God's timing.", "<b>Accept responsibility</b>; do not blame others.", "Avoid <b>pride and jealousy</b>; lead with <b>integrity</b>."], True),
  ex=("State three lessons from Saul's failures. (3 marks)", "Obey God, be patient and accept responsibility."),
  quiz=[("m", "A God-fearing leader is:", "honest and serves others", ["proud", "jealous", "selfish"]), ("m", "A lesson from Saul is:", "obey God fully", ["trust your own plan", "blame others", "seek power"]), ("t", "Integrity means doing right even when no one is watching.", True)])
]
GAME = [("A male ruler of a nation", "king"), ("A person who speaks for God", "prophet"), ("Failing to do what one is told", "disobedience"), ("Honesty and doing right when unseen", "integrity")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
