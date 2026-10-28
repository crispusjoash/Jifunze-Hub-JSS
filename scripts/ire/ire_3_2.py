"""IRE Grade 9: 3.2 Belief in Qadar"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "3-2", "Belief in Qadar"
KIQ = ["What is Qadar and Qadha?", "How does belief in Qadar help a Muslim accept the Will of Allah?"]
OUT = [("a", "Describe the effects of believing in Qadar and Qadha"), ("b", "Assess the significance of believing in Qadar and Qadha"), ("c", "Appreciate belief in Qadar to accept the Will of Allah")]
GLOSS = [("Qadar", "Divine decree: Allah's knowledge and plan of everything before it happens."), ("Qadha", "The carrying out of Allah's decree in time."), ("Tawakkul", "Trusting Allah after doing one's best."), ("Sabr", "Patience in hardship."), ("Shukr", "Gratitude to Allah."), ("Free will", "The ability to choose between right and wrong."), ("Accountability", "Being answerable for one's choices."), ("Rida", "Contentment with Allah's decree.")]

T = [
 dict(name="Meaning and Effects of Belief in Qadar",
  beats=[("Qadar is the belief that Allah knows everything before it happens and has decreed it according to His wisdom. Qadha is the carrying out of that decree. It is the sixth pillar of iman: belief that good and bad are by Allah's decree, and that nothing happens outside His knowledge and will. People still have free will and are accountable for their choices.", "Qadar and Qadha"	, ["Allah knows everything beforehand", "Qadha: the decree takes place", "sixth pillar of iman", "people have free will"]),
         ("Effects of belief: trust in Allah (tawakkul) after trying one's best; patience (sabr) in hardship; gratitude (shukr) in ease; contentment (rida) with what one has; humility; freedom from despair and arrogance; hard work, because we must still strive. The Prophet (S.A.W.) said: Tie your camel, then trust in Allah.", "Effects"	, ["trust in Allah", "patience in hardship", "gratitude in ease", "tie your camel, then trust"])],
  prac=[("match", "Match the term to its meaning", [("Qadar", "Allah's decree"), ("Tawakkul", "Trust in Allah"), ("Sabr", "Patience"), ("Shukr", "Gratitude")]),
        ("act", "Discuss", "Discuss how belief in Qadar affects a person.", ["List three effects.", "Give an example for each.", "Say how it avoids despair.", "Present."])],
  rev=("ul", "What are the effects of believing in Qadar and Qadha?", ["<b>Trust</b> (tawakkul) and <b>patience</b> (sabr).", "<b>Gratitude</b> (shukr) and contentment.", "<b>Hard work</b>: tie your camel, then trust Allah."], True),
  ex=("What is Qadar? (1 mark)", "Allah's decree; His knowledge and plan of everything."),
  quiz=[("m", "Tawakkul means:", "trusting Allah after effort", ["giving up", "fighting", "boasting"]), ("m", "Qadar is the:", "sixth pillar of iman", ["first pillar", "pillar of Islam", "article of fiqh"]), ("t", "People have free will and are accountable.", True)]),
 dict(name="Significance of Belief in Qadar",
  beats=[("Belief in Qadar gives peace of mind. A Muslim who loses something or is hurt does not despair, because it is by Allah's decree and has wisdom. A believer who succeeds does not become proud, because success is by Allah's grace. It protects from stress, jealousy and regret, and strengthens faith.", "Peace of mind"	, ["no despair in loss", "no pride in success", "no jealousy or regret", "stronger faith"]),
         ("It also encourages responsibility. Belief in Qadar does not mean laziness: we study, work and plan, then trust Allah with the result. We accept what we cannot change and change what we can. The Prophet (S.A.W.) said that the strong believer is better than the weak believer, while there is good in both.", "Responsibility"	, ["we still study and work", "accept what we cannot change", "the strong believer", "good in both"])],
  prac=[("sort", "Does it show correct belief in Qadar?", [("y", "Correct belief"), ("n", "Wrong understanding")], [("Studying hard and trusting Allah with the result", "y"), ("Not studying because it is already decreed", "n"), ("Being patient after a loss", "y"), ("Despairing after failure", "n"), ("Thanking Allah for success", "y")]),
        ("act", "Case study", "Discuss a case: a student fails an exam.", ["Say how to respond.", "Link to Qadar.", "Suggest what to do next.", "Share."])],
  rev=("ul", "How does belief in Qadar help a Muslim?", ["Gives <b>peace of mind</b> in loss and success.", "Encourages <b>responsibility</b> and hard work.", "Protects from despair, pride and jealousy."], True),
  ex=("Give two benefits of believing in Qadar. (2 marks)", "Peace of mind and patience."),
  quiz=[("m", "Belief in Qadar protects from:", "despair", ["work", "study", "prayer"]), ("m", "Belief in Qadar does not mean:", "laziness", ["effort", "trust", "patience"]), ("t", "The strong believer is better than the weak believer.", True)]),
 dict(name="Accepting the Will of Allah",
  beats=[("To accept the Will of Allah is to be content with His decree: Say, Nothing will happen to us except what Allah has decreed for us (Q 9:51). When hardship comes, say Inna lillahi wa inna ilayhi raji'un (We belong to Allah and to Him we return) and be patient (Q 2:155-157). In ease, say Alhamdulillah.", "Contentment"	, ["Nothing happens but what Allah decreed", "Inna lillahi wa inna ilayhi raji'un", "patience in hardship", "Alhamdulillah in ease"]),
         ("Appreciate Qadar by working hard, planning well, making du'a, and then accepting the result with a calm heart. Learn from setbacks, help others who face loss, and thank Allah for His blessings. Share stories of people who stayed patient and hopeful in difficulty.", "In practice"	, ["work hard and plan", "make du'a", "accept the result calmly", "learn from setbacks"])],
  prac=[("match", "Match the situation to the response", [("A loss or hardship", "Inna lillahi wa inna ilayhi raji'un"), ("A blessing or success", "Alhamdulillah"), ("Before a task", "Bismillah"), ("After effort", "Trust in Allah")]),
        ("act", "Share a story", "Share a story of patience in hardship.", ["Choose a story.", "Say how the person coped.", "Link to Qadar.", "Tell it to the class."])],
  rev=("ul", "How does belief in Qadar help a Muslim accept the Will of Allah?", ["Say <b>Inna lillahi...</b> in hardship and be <b>patient</b>.", "Say <b>Alhamdulillah</b> in ease.", "Work, make <b>du'a</b>, then accept the result calmly."], True),
  ex=("What do Muslims say in hardship? (1 mark)", "Inna lillahi wa inna ilayhi raji'un."),
  quiz=[("m", "In ease a Muslim says:", "Alhamdulillah", ["Inna lillahi", "Astaghfirullah", "Allahu akbar only"]), ("m", "We still need to:", "work and plan", ["do nothing", "give up", "complain"]), ("t", "Patience is rewarded.", True)]),
]
GAME = [("Allah's decree", "qadar"), ("Trust in Allah", "tawakkul"), ("Patience", "sabr"), ("Gratitude", "shukr")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
