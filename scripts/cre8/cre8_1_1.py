"""CRE Grade 8: 1.1 Origin and Consequences of Sin"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "1-1", "Origin and Consequences of Sin"
KIQ = ["Why is it important to consider the consequences of something before acting?"]
OUT = [("a", "Identify the origin of sin from the scriptures"), ("b", "Examine the consequences of sin after the fall of man"), ("c", "Analyse the causes of sin today and discuss values and life skills needed to overcome temptations")]
GLOSS = [("Sin", "Disobeying God's will and going against His commands."), ("The fall", "The disobedience of Adam and Eve in the Garden of Eden that brought sin into the world."), ("Temptation", "A strong pull to do what is wrong."), ("Consequence", "A result that follows an action."), ("Repentance", "Being truly sorry for sin and turning away from it."),
         ("Confession", "Admitting our sins to God."), ("Self-control", "The ability to master our desires and actions.")]
T = [
 dict(name="The Origin of Sin",
  beats=[("Sin began in the Garden of Eden. God created Adam and Eve, put them in the garden and told them not to eat the fruit of the tree of the knowledge of good and evil. The serpent tempted Eve, saying she would not die but would become like God (Genesis 3:1-5).", "The temptation", ["God's command: do not eat", "the serpent tempted Eve", "you will be like God", "Genesis 3:1-5"]),
         ("Eve saw that the fruit was good to eat, pleasing to the eye and desirable for gaining wisdom. She ate and gave some to Adam, who also ate (Genesis 3:6-13). When God asked, Adam blamed Eve and Eve blamed the serpent. This disobedience is the origin of sin.", "The fall", ["Eve ate and gave to Adam", "good to eat, pleasing to the eye", "they blamed others", "disobedience = origin of sin"])],
  prac=[("order", "Put the events of the fall in order", ["God forbids the fruit", "The serpent tempts Eve", "Eve eats the fruit", "Adam eats", "God questions them"]), ("act", "Short notes", "Read Genesis 3:1-13 and write short notes on the origin of sin.", ["Read the passage.", "List the events.", "Name the tempter.", "Share in class."])],
  rev=("ol", "How did sin come into the world?", ["God told Adam and Eve not to eat the fruit of the <b>tree of knowledge</b>.", "The <b>serpent tempted</b> Eve (Genesis 3:1-5).", "Eve and Adam <b>ate the fruit</b> and disobeyed God (Genesis 3:6).", "They <b>blamed others</b> (Genesis 3:12-13)."], True),
  ex=("State two ways the serpent tempted Eve. (2 marks)", "He asked whether God really said so; he said she would not die but be like God."),
  quiz=[("m", "Sin began when Adam and Eve:", "disobeyed God", ["obeyed God", "built a house", "planted a garden"]), ("m", "Who tempted Eve?", "the serpent", ["Cain", "Satan's angel from heaven", "Noah"]), ("t", "Adam blamed Eve for eating the fruit.", True)]),
 dict(name="Consequences of Sin After the Fall",
  beats=[("After the fall God pronounced consequences. The serpent was cursed to crawl on its belly. The woman would have pain in childbirth. The ground was cursed so that man would work hard to grow food and would return to dust (Genesis 3:14-19). They were driven out of the Garden of Eden (Genesis 3:23).", "Genesis 3", ["serpent cursed", "pain in childbirth", "hard work, thorns and weeds", "driven out of Eden"]),
         ("Sin has more results. Cain killed Abel and became a wanderer (Genesis 4:6-12). At Babel people were proud and God confused their language and scattered them (Genesis 11:1-9). Sin brings broken fellowship with God, shame, death, quarrels, pride and punishment.", "Other consequences", ["Cain killed Abel (Genesis 4)", "Tower of Babel (Genesis 11)", "broken fellowship with God", "death, shame, quarrels"])],
  prac=[("match", "Match the event to its consequence", [("Eating the fruit", "Driven out of Eden"), ("Cain killing Abel", "Became a wanderer"), ("Building the tower of Babel", "Language confused and scattered"), ("The serpent's deceit", "Cursed to crawl")]), ("act", "Notes", "Read Genesis 3:14-19 and 4:6-12 and make notes.", ["Read the verses.", "List consequences.", "Match to each sin.", "Present."])],
  rev=("tb", "What were the consequences of sin after the fall?", ["Sin", "Consequence"], [["Eating the fruit", "Pain, hard work, death, expelled from Eden (Genesis 3:14-19, 23)"], ["Cain killing Abel", "Cursed, became a wanderer (Genesis 4:6-12)"], ["Pride at Babel", "Language confused, people scattered (Genesis 11:1-9)"]], True),
  ex=("Give two consequences of Adam and Eve's sin. (2 marks)", "They were driven out of Eden and the ground was cursed so they had to work hard."),
  quiz=[("m", "As a result of the fall Adam would:", "work hard for food", ["live in Eden", "never die", "rule the angels"]), ("m", "At Babel God:", "confused their language", ["gave them bread", "sent rain", "built a tower"]), ("t", "Cain became a wanderer after killing Abel.", True)]),
 dict(name="Causes of Sin Today and Overcoming Temptation",
  beats=[("Young people sin today because of peer pressure, curiosity, a desire for money or power, bad company, drugs, immoral media, lack of self-control and ignorance. Sins include stealing, lying, cheating, drug abuse, sexual immorality and disrespect. Sin starts in the heart through wrong choices.", "Causes of sin today", ["peer pressure and curiosity", "bad company, drugs", "immoral media", "lack of self-control"]),
         ("To overcome temptation, use values and skills: self-control, honesty, assertiveness, decision-making and obedience. Avoid tempting places, choose good friends, study the Bible and pray daily for grace. When you fall, repent: If we confess our sins, he is faithful and just to forgive us (1 John 1:9).", "Overcoming temptation", ["self-control, honesty", "assertiveness, decision-making", "pray daily for grace", "repent: 1 John 1:9"])],
  prac=[("sort", "Is it a cause of sin or a way to overcome it?", [("c", "Cause"), ("o", "Overcoming")], [("Peer pressure", "c"), ("Praying daily", "o"), ("Bad company", "c"), ("Self-control", "o"), ("Drug abuse", "c"), ("Reading the Bible", "o")]), ("act", "Flashcard", "Write 1 John 1:9 on a flashcard and meditate on it.", ["Write the verse.", "Memorise it.", "Say a prayer for grace.", "Share how it helps."])],
  rev=("ul", "How can a young person overcome temptation?", ["Know the <b>causes</b>: peer pressure, bad company, drugs, lack of self-control.", "Use <b>values and skills</b>: self-control, honesty, assertiveness, decision-making.", "<b>Pray</b> for grace and read the Bible.", "<b>Repent</b> when you fall (1 John 1:9)."], True),
  ex=("State two ways of overcoming temptation. (2 marks)", "Pray daily and avoid bad company."),
  quiz=[("m", "1 John 1:9 teaches us to:", "confess our sins", ["hide our sins", "blame others", "stop praying"]), ("m", "A way of overcoming temptation is:", "praying for grace", ["joining bad friends", "ignoring God", "copying others"]), ("t", "Peer pressure can lead young people into sin.", True)])
]
GAME = [("Disobeying God's will", "sin"), ("A strong pull to do what is wrong", "temptation"), ("Being truly sorry and turning away from sin", "repentance"), ("Mastering our desires", "self-control")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
