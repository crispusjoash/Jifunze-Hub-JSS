"""IRE Grade 9: 3.1 Belief in the Last Day"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "3-1", "Belief in the Last Day"
KIQ = ["Why do Muslims believe in the Last Day?", "How does belief in the Last Day affect a Muslim's life?"]
OUT = [("a", "Describe the events of the Last Day"), ("b", "Explain the significance of believing in the Last Day"), ("c", "Exercise righteousness in preparation for the Last Day")]
GLOSS = [("Akhirah", "The Hereafter; life after death."), ("Qiyamah", "The Day of Resurrection and Judgement."), ("Barzakh", "The period between death and resurrection."), ("Mizan", "The scale on which deeds will be weighed."), ("Sirat", "The bridge over Hell that all must cross."),
         ("Jannah", "Paradise, the reward of the righteous."), ("Jahannam", "Hell, the punishment of the wrongdoers."), ("Hisab", "The reckoning; accountability for deeds.")]

T = [
 dict(name="Events of the Last Day",
  beats=[("Belief in the Last Day is a pillar of iman. After death a person enters the barzakh, the period of waiting until the Day of Judgement. The Last Day begins when the angel Israfil blows the trumpet. All creation dies, and on the second blowing all people are resurrected and gathered before Allah (S.W.T.).", "Resurrection and gathering"	, ["barzakh: the waiting period", "Israfil blows the trumpet", "all are resurrected", "gathering before Allah"]),
         ("Each person's record of deeds is given: the righteous receive it in the right hand, the wrongdoers in the left. Deeds are weighed on the scale (Mizan). Then all cross the bridge (Sirat). The righteous enter Paradise (Jannah) and wrongdoers are punished in Hell (Jahannam) unless Allah forgives them. Allah is just; no one will be wronged.", "Record, scale and bridge"	, ["record of deeds", "weighing on the Mizan", "crossing the Sirat", "Jannah or Jahannam"])],
  prac=[("order", "Put the events in order", ["Death and the barzakh", "The trumpet is blown", "Resurrection and gathering", "Record of deeds and the scale", "The Sirat, then Paradise or Hell"]),
        ("act", "Discussion", "Discuss the events of the Last Day.", ["List five events.", "Explain each in a sentence.", "Link to a Qur'anic verse.", "Present."])],
  rev=("ol", "What are the events of the Last Day?", ["<b>Barzakh</b>, then the trumpet and <b>resurrection</b>.", "<b>Gathering</b> before Allah.", "<b>Record of deeds</b> and the <b>scale</b>.", "<b>Sirat</b>, then <b>Jannah</b> or <b>Jahannam</b>."], True),
  ex=("Which angel blows the trumpet? (1 mark)", "Israfil."),
  quiz=[("m", "The scale of deeds is the:", "Mizan", ["Sirat", "Barzakh", "Zakat"]), ("m", "Paradise is called:", "Jannah", ["Jahannam", "Barzakh", "Mizan"]), ("t", "Belief in the Last Day is a pillar of iman.", True)]),
 dict(name="Significance of Believing in the Last Day",
  beats=[("Belief in the Last Day gives life meaning. It reminds a Muslim that this life is a test and that every deed will be accounted for. It encourages good deeds, honesty and justice, because Allah sees everything, and it discourages sin, corruption and oppression.", "Meaning and accountability"	, ["life is a test", "every deed is accounted for", "encourages good deeds", "discourages sin and oppression"]),
         ("It brings hope and comfort: the oppressed will receive justice and the patient will be rewarded. It also humbles the proud and the rich, since all are equal before Allah. Belief in the Last Day strengthens spiritual nourishment through prayer, charity, fasting and avoiding sin.", "Hope and humility"	, ["justice for the oppressed", "reward for the patient", "equal before Allah", "strengthens worship"])],
  prac=[("sort", "How does belief in the Last Day affect behaviour?", [("g", "Encourages"), ("d", "Discourages")], [("Honesty", "g"), ("Corruption", "d"), ("Giving charity", "g"), ("Oppression", "d"), ("Prayer", "g")]),
        ("act", "Reflection", "Reflect on how belief in the Last Day affects your actions.", ["List three actions.", "Say how belief guides each.", "Set a goal.", "Share."])],
  rev=("ul", "Why do Muslims believe in the Last Day?", ["It is a <b>pillar of iman</b>.", "It gives <b>accountability</b> and meaning to life.", "It brings <b>hope</b> and encourages good deeds."], True),
  ex=("Give two benefits of believing in the Last Day. (2 marks)", "It encourages good deeds and gives hope."),
  quiz=[("m", "Belief in the Last Day encourages:", "good deeds", ["sin", "oppression", "cheating"]), ("m", "On the Last Day all are:", "equal before Allah", ["unequal", "unjudged", "hidden"]), ("t", "This life is a test.", True)]),
 dict(name="Preparing for the Last Day",
  beats=[("We prepare for the Last Day by righteous deeds. These include the five daily prayers, fasting, giving zakat and charity, honesty, kindness to parents, helping the poor, seeking knowledge, avoiding sin, and repenting quickly when we err. The Qur'an says whoever does an atom's weight of good will see it (Q 99:7-8).", "Righteous deeds"	, ["prayer, fasting, zakat", "honesty and kindness to parents", "helping the poor", "an atom's weight of good (Q 99:7-8)"]),
         ("Be mindful of your account: keep your promises, return what is owed, speak the truth, and treat others justly. Remember death often, and ask Allah for forgiveness and for a good end. Make a plan of three righteous deeds for the week, and examine your day each evening.", "Plan"	, ["keep promises; speak truth", "remember death", "ask for forgiveness", "plan three righteous deeds"])],
  prac=[("sort", "Is it a way of preparing for the Last Day?", [("y", "Preparation"), ("n", "Not preparation")], [("Praying on time", "y"), ("Cheating in a test", "n"), ("Giving charity", "y"), ("Disobeying parents", "n"), ("Repenting for a mistake", "y")]),
        ("act", "Weekly plan", "Make a plan of righteous deeds.", ["List three deeds.", "Choose days.", "Do them.", "Review at the end of the week."])],
  rev=("ul", "How does belief in the Last Day affect a Muslim's life?", ["Do <b>righteous deeds</b>: prayer, fasting, zakat, honesty.", "Avoid sin and <b>repent</b> quickly.", "Remember <b>accountability</b> (Q 99:7-8)."], True),
  ex=("Give two righteous deeds. (2 marks)", "Prayer and charity."),
  quiz=[("m", "Whoever does an atom's weight of good will:", "see it", ["lose it", "forget it", "hide it"]), ("m", "A way to prepare is to:", "give charity", ["steal", "lie", "waste"]), ("t", "We should repent quickly when we err.", True)]),
]
GAME = [("The Hereafter", "akhirah"), ("Paradise", "jannah"), ("The scale of deeds", "mizan"), ("The Day of Resurrection", "qiyamah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
