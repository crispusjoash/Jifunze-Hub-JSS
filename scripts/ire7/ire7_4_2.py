"""IRE Grade 7: 4.2 Zakat"""
from h7 import *

ID, TITLE = "4-2", "Zakat"
KIQ = ["Why is it important to pay Zakat?"]
OUT = [("a", "Describe Zakatul Maal and Zakatul Fitr as obligations and differentiate them"), ("b", "Identify items exempted from Zakat"), ("c", "Explain the importance of Zakat to society and appreciate its role in development")]
GLOSS = [("Zakat", "The compulsory yearly charity, the third pillar of Islam."), ("Zakatul Maal", "Zakat on wealth that reaches the nisab and is held for a year."), ("Zakatul Fitr", "Charity given at the end of Ramadan before the Eid prayer."), ("Nisab", "The minimum amount of wealth on which Zakat becomes due."), ("Mustahiq", "A person entitled to receive Zakat."), ("Haul", "A full lunar year.")]
T = [
 tp("Zakatul Maal and Zakatul Fitr",
  ("Zakat is the third pillar of Islam, a duty on every Muslim who owns wealth above the nisab for a full year (2:43). Zakatul Maal is paid on savings, gold and silver, trade goods, livestock and crops, in the set amounts. The usual rate on savings and trade goods is 2.5 per cent.", "Zakatul Maal", ["third pillar of Islam", "wealth above the nisab for a year", "savings, gold, trade, livestock, crops", "usual rate 2.5 per cent"]),
  ("Zakatul Fitr is a fixed measure of staple food, or its value, given by every Muslim, including children, for themselves and their dependants at the end of Ramadan before the Eid prayer. It purifies the fasting person from small mistakes and feeds the poor on Eid. It does not depend on owning wealth for a year.", "Zakatul Fitr", ["paid at the end of Ramadan", "before the Eid prayer", "staple food, per person", "purifies the fast; feeds the poor"]),
  [("sort", "Zakatul Maal or Zakatul Fitr?", [("m", "Zakatul Maal"), ("f", "Zakatul Fitr")], [("Paid on savings above the nisab", "m"), ("Given before the Eid prayer", "f"), ("Due after a full year", "m"), ("Given per person, including children", "f"), ("Purifies the fast", "f")]), ("act", "Presentation", "Make a chart showing the differences between Zakatul Maal and Zakatul Fitr.", ["Research.", "Make columns.", "Fill in.", "Present."])],
  ("What are Zakatul Maal and Zakatul Fitr?", ["<b>Zakatul Maal</b>: yearly Zakat on wealth above the <b>nisab</b>.", "<b>Zakatul Fitr</b>: given at the end of Ramadan <b>before Eid prayer</b>.", "Both are <b>obligations</b> and acts of ibadah."]),
  ("State two differences between Zakatul Maal and Zakatul Fitr. (2 marks)", "Maal is on wealth after a year; Fitr is given per person at the end of Ramadan."),
  [("m", "Zakat is the ___ pillar of Islam.", "third", ["first", "fifth", "second"]), ("m", "Zakatul Fitr is paid:", "before the Eid prayer", ["after Hajj", "in Rajab", "on Friday only"]), ("t", "Zakatul Maal is paid on wealth above the nisab.", True)]),
 tp("Items Exempted from Zakat",
  ("Some things are not subject to Zakat: a person's house to live in, clothes, household furniture, the car or bicycle used for personal travel, tools used for work, and wealth below the nisab. Wealth that has not been held for a full year is also exempt.", "Exempted items", ["house lived in", "clothes and furniture", "personal car or tools of work", "wealth below the nisab"]),
  ("A person who owes debts may subtract them in some cases before calculating. Zakat is given to those entitled: the poor, the needy, those who collect it, new Muslims, those in debt, freeing captives, in the cause of Allah and the stranded traveller (9:60). Anyone who is not eligible must not receive it.", "Who receives it", ["debts may be subtracted", "poor and needy", "those in debt", "stranded traveller (9:60)"]),
  [("sort", "Is Zakat paid on it?", [("y", "Zakat is due"), ("n", "Exempt")], [("Savings above the nisab for a year", "y"), ("The house a family lives in", "n"), ("Clothes", "n"), ("Trade goods above the nisab", "y"), ("Wealth below the nisab", "n")]), ("act", "Research", "Research items exempted from Zakat and present with PowerPoint or a chart.", ["Search.", "List.", "Prepare slides.", "Present."])],
  ("Which items are exempted from Zakat?", ["The <b>house</b> a person lives in, <b>clothes</b>, furniture and tools of work.", "Wealth <b>below the nisab</b>.", "Wealth <b>not held for a full year</b>."]),
  ("State two items exempted from Zakat. (2 marks)", "A house lived in and clothes."),
  [("m", "An item exempt from Zakat is:", "clothes", ["gold above nisab", "trade goods above nisab", "savings above nisab"]), ("m", "The Qur'an lists those entitled to Zakat in:", "9:60", ["1:1", "112:1", "2:1"]), ("t", "A house lived in is exempt from Zakat.", True)]),
 tp("Importance of Zakat to Society",
  ("Zakat purifies a Muslim's wealth and heart from greed (9:103). It reduces poverty by supporting the poor, the needy and the indebted. It builds love between the rich and the poor, reduces crime caused by hunger, and trains Muslims to be generous and thankful to Allah (S.W.T.).", "Importance", ["purifies wealth and heart", "reduces poverty", "love between rich and poor", "teaches generosity"]),
  ("Zakat supports the development of the Muslim society: it can pay for schools, health, water and small businesses for those who qualify, and it keeps money moving in the economy. The giver earns reward and increase in blessing. A person who refuses to pay Zakat commits a grave sin. We link this to business skills in Pre-Technical Studies.", "Development", ["pays for schools, health, water", "helps small businesses", "money keeps moving", "refusing is a grave sin"]),
  [("match", "Match the benefit of Zakat", [("To the giver", "Purifies wealth and heart"), ("To the poor", "Meets basic needs"), ("To society", "Reduces poverty and crime"), ("To the economy", "Money circulates")]), ("act", "Brainstorm", "Brainstorm the importance of Zakat and make notes.", ["List benefits.", "Group them.", "Make notes.", "Share."])],
  ("Why is Zakat important to society?", ["<b>Purifies</b> wealth and heart (9:103).", "<b>Reduces poverty</b> and brings love between people.", "Helps <b>development</b> and keeps the economy moving."]),
  ("State two benefits of Zakat to society. (2 marks)", "It reduces poverty and builds love between the rich and the poor."),
  [("m", "Zakat purifies:", "a Muslim's wealth", ["the weather", "the clothes only", "the market"]), ("m", "Zakat helps to:", "reduce poverty", ["increase hunger", "cause divisions", "waste money"]), ("t", "Refusing to pay Zakat is a grave sin.", True)])
]
GAME = [("Compulsory yearly charity", "zakat"), ("Minimum wealth for Zakat", "nisab"), ("Charity at the end of Ramadan", "zakatul fitr"), ("A full lunar year", "haul")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
