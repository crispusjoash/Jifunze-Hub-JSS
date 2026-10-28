"""IRE Grade 9: 4.2 Tawbah (Repentance)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "4-2", "Tawbah (Repentance)"
KIQ = ["Why is tawbah important in the life of a Muslim?", "What are the conditions for acceptable tawbah?"]
OUT = [("a", "State the conditions of tawbah as a basis for forgiveness from Allah (S.W.T.)"), ("b", "Assess the significance of tawbah in the life of a Muslim"), ("c", "Practise actions that lead to tawbah as a way of purifying oneself")]
GLOSS = [("Tawbah", "Repentance: turning back to Allah, regretting sin and resolving not to repeat it."), ("Istighfar", "Asking Allah for forgiveness."), ("Nadam", "Sincere regret for a sin."), ("Ikhlas", "Sincerity; doing something only for Allah."), ("Maghfirah", "Forgiveness from Allah."),
         ("Sin", "An act that disobeys Allah."), ("Hak al-ibad", "The rights of people, which must be returned or forgiven."), ("Rahmah", "Mercy.")]

T = [
 dict(name="Conditions of Tawbah",
  beats=[("Tawbah is turning back to Allah (S.W.T.) after sin. The scholars list the conditions for acceptable tawbah. First, give up the sin at once. Second, feel sincere regret (nadam). Third, resolve firmly never to return to it. Fourth, if the sin involved another person's rights, return what is owed or seek that person's forgiveness. The intention must be sincere, for the sake of Allah alone.", "Conditions"	, ["give up the sin", "sincere regret", "firm resolve not to return", "return others' rights"]),
         ("Allah says: Turn to Allah in sincere repentance (Q 66:8) and: Say, O My servants who have transgressed against themselves, do not despair of Allah's mercy; Allah forgives all sins (Q 39:53). Tawbah is accepted until the soul reaches the throat at death or the sun rises from the west.", "Allah's mercy"	, ["sincere repentance (Q 66:8)", "do not despair (Q 39:53)", "accepted until the soul reaches the throat", "Allah forgives all sins"])],
  prac=[("order", "Put the conditions of tawbah in order", ["Give up the sin", "Feel sincere regret", "Resolve not to repeat it", "Return others' rights", "Ask Allah for forgiveness"]),
        ("act", "Discuss", "Discuss the conditions of tawbah.", ["List four conditions.", "Explain each.", "Give an example.", "Present."])],
  rev=("ol", "What are the conditions for acceptable tawbah?", ["<b>Give up</b> the sin.", "<b>Regret</b> it sincerely.", "<b>Resolve</b> never to return.", "<b>Return</b> others' rights."], True),
  ex=("State two conditions of tawbah. (2 marks)", "Giving up the sin and sincere regret."),
  quiz=[("m", "Tawbah means:", "repentance", ["travel", "trade", "fasting"]), ("m", "A condition of tawbah is:", "firm resolve not to repeat the sin", ["boasting", "delay", "repeating the sin"]), ("t", "Allah forgives all sins for those who repent sincerely.", True)]),
 dict(name="Significance of Tawbah",
  beats=[("Tawbah is important because every human being makes mistakes. The Prophet (S.A.W.) said: Every son of Adam sins, and the best of sinners are those who repent often (Tirmidhi). Tawbah wipes away sins, brings Allah's love (Q 2:222), and purifies the heart.", "Why tawbah matters"	, ["everyone sins", "the best are those who repent", "wipes away sins", "brings Allah's love"]),
         ("It also gives peace, hope and a new start. It removes guilt and despair, builds humility and strengthens the relationship with Allah. Tawbah protects the community: when people return what they owe and forgive each other, society becomes more just. A Muslim should repent daily, as the Prophet (S.A.W.) did.", "Peace and a new start"	, ["peace and hope", "removes guilt", "humility", "a more just society"])],
  prac=[("sort", "Is it a benefit of tawbah?", [("y", "Benefit"), ("n", "Not a benefit")], [("Forgiveness of sins", "y"), ("Despair", "n"), ("Peace of heart", "y"), ("Greater pride", "n"), ("A new start", "y")]),
        ("act", "Reflection", "Reflect on why tawbah is important.", ["List three benefits.", "Link to a verse or Hadith.", "Write a short paragraph.", "Share."])],
  rev=("ul", "Why is tawbah important in the life of a Muslim?", ["Everyone <b>sins</b>; the best repent often.", "Wipes away sins and brings Allah's <b>love</b>.", "Gives <b>peace</b>, hope and a new start."], True),
  ex=("Give one benefit of tawbah. (1 mark)", "Forgiveness of sins."),
  quiz=[("m", "The best of sinners are those who:", "repent often", ["hide", "boast", "give up"]), ("m", "Tawbah brings:", "Allah's love", ["Allah's anger", "despair", "pride"]), ("t", "Muslims should repent daily.", True)]),
 dict(name="Actions That Lead to Tawbah",
  beats=[("Actions that lead to tawbah include recognising sin, saying Astaghfirullah (I seek Allah's forgiveness), praying two rak'ahs of repentance, making du'a, giving charity, doing good deeds to follow bad ones (the Prophet said: follow a bad deed with a good one and it will wipe it out), and keeping good company.", "What to do"	, ["admit the sin", "Astaghfirullah", "pray and make du'a", "follow a bad deed with a good one"]),
         ("Also avoid places and friends that lead to sin, read the Qur'an, remember death, make amends to those you wronged, and be patient on the path of change. If you fall again, repent again; never give up hope in Allah's mercy. Make a personal plan to keep away from a habit you want to leave.", "Staying pure"	, ["avoid places and friends of sin", "read the Qur'an", "make amends to those wronged", "repent again if you fall"])],
  prac=[("sort", "Does the action lead to tawbah?", [("y", "Leads to tawbah"), ("n", "Does not")], [("Saying Astaghfirullah", "y"), ("Hiding the sin", "n"), ("Making amends", "y"), ("Keeping bad company", "n"), ("Giving charity", "y")]),
        ("act", "My plan", "Make a personal plan to avoid a bad habit.", ["Name the habit.", "List three steps.", "Choose a helper.", "Review weekly."])],
  rev=("ul", "How can we practise tawbah?", ["Say <b>Astaghfirullah</b>; pray and make du'a.", "<b>Follow</b> a bad deed with a good one.", "Avoid bad company; make <b>amends</b>."], True),
  ex=("What does Astaghfirullah mean? (1 mark)", "I seek Allah's forgiveness."),
  quiz=[("m", "Astaghfirullah means:", "I seek Allah's forgiveness", ["Allah is great", "Praise be to Allah", "In the name of Allah"]), ("m", "If we fall again we should:", "repent again", ["give up", "hide", "boast"]), ("t", "Good company helps us stay pure.", True)]),
]
GAME = [("Repentance", "tawbah"), ("Asking for forgiveness", "istighfar"), ("Sincere regret", "nadam"), ("Mercy", "rahmah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
