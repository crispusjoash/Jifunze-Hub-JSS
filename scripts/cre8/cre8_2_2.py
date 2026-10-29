"""CRE Grade 8: 2.2 Abrahamic Covenant"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "2-2", "Abrahamic Covenant"
KIQ = ["Why is the Abrahamic covenant important to Christians today?"]
OUT = [("a", "Discuss the meaning of covenant and identify covenants in modern life"), ("b", "Evaluate characteristics of ungodly covenants today"), ("c", "Explain the importance of God's covenant with Abraham and of circumcision")]
GLOSS = [("Covenant", "A solemn agreement between two parties, with promises and conditions."), ("Ungodly covenant", "An agreement that goes against God's will."), ("Circumcision", "The cutting of the foreskin, the sign of God's covenant with Abraham."), ("Descendants", "Children and later generations of a person."), ("Witness", "A person who sees and confirms an agreement."),
         ("Discernment", "The ability to tell what is right from wrong.")]
T = [
 dict(name="The Meaning of Covenant and Covenants Today",
  beats=[("A covenant is a solemn agreement between two parties in which each makes promises. In the Bible, God made covenants with people, such as Noah, Abraham and Moses. A covenant has two sides, conditions, a sign and witnesses. It is serious and meant to be kept.", "What is a covenant?", ["a solemn agreement", "two parties, promises", "conditions and a sign", "serious and binding"]),
         ("Modern covenants include marriage, the Constitution, a contract of employment, a loan agreement, a school pledge and a peace treaty. They matter because they protect rights, create trust and order, and make people responsible. Breaking a covenant leads to broken trust and punishment.", "Covenants in modern life", ["marriage", "the Constitution", "employment contract", "loan agreement and treaties"])],
  prac=[("sort", "Is it a covenant?", [("y", "Covenant"), ("n", "Not a covenant")], [("Marriage vows", "y"), ("A casual chat", "n"), ("A loan agreement", "y"), ("A peace treaty", "y"), ("A game", "n")]), ("act", "Brainstorm", "List modern covenants and why they are important.", ["List six.", "Say why each matters.", "Make notes.", "Share."])],
  rev=("ul", "What is a covenant and where do we see covenants today?", ["A covenant is a <b>solemn agreement</b> between two parties with promises and conditions.", "Examples: <b>marriage, the Constitution, contracts, loan agreements, treaties</b>.", "They protect <b>rights</b>, build <b>trust</b> and make people <b>responsible</b>."], False),
  ex=("Define the term covenant and give two modern examples. (3 marks)", "A solemn agreement between two parties; marriage and a loan agreement."),
  quiz=[("m", "A covenant is:", "a solemn agreement", ["a game", "a dream", "a prayer only"]), ("m", "A modern covenant is:", "a marriage vow", ["a rumour", "a song", "a joke"]), ("t", "A covenant has promises on both sides.", True)]),
 dict(name="Ungodly Covenants and How to Resist Them",
  beats=[("Ungodly covenants go against God's will. Characteristics: they involve worshipping other gods or evil spirits, secrecy and oaths, harm to others, drugs and immorality, forced loyalty, bribery and corruption, and they bring bondage rather than freedom. Examples are satanic groups, gangs, cults and witchcraft.", "Characteristics", ["worship of other gods", "secret oaths", "violence, drugs, immorality", "bondage and fear"]),
         ("To resist, be self-aware, pray and know God's Word. Submit to God and resist the devil, and he will flee (James 4:7). Jesus resisted the devil with Scripture (Matthew 4:8-10). Stay alert (1 Peter 5:8-9) and test teachers by their fruits (Matthew 7:15-20). Avoid bad groups and seek counsel from parents and church leaders.", "Resisting", ["submit to God (James 4:7)", "Jesus used Scripture (Matthew 4)", "stay alert (1 Peter 5:8-9)", "test by fruits (Matthew 7:15-20)"])],
  prac=[("sort", "Godly or ungodly covenant?", [("g", "Godly"), ("u", "Ungodly")], [("A marriage vow before God", "g"), ("A gang oath of secrecy and violence", "u"), ("A baptism promise", "g"), ("A pact to take drugs", "u"), ("A promise to help the needy", "g")]), ("match", "Match the verse to the advice", [("James 4:7", "Submit to God, resist the devil"), ("1 Peter 5:8-9", "Be alert"), ("Matthew 4:8-10", "Jesus resists with Scripture"), ("Matthew 7:15-20", "Know them by their fruits")])],
  rev=("ul", "What are the characteristics of ungodly covenants and how do we resist them?", ["They involve <b>other gods</b>, <b>secrecy</b>, oaths, violence, drugs and immorality.", "They bring <b>bondage and fear</b>.", "<b>Submit to God</b> and resist the devil (James 4:7).", "Use <b>Scripture</b> (Matthew 4:8-10), stay alert and test by <b>fruits</b>."], False),
  ex=("State three characteristics of ungodly covenants. (3 marks)", "Secrecy, worship of other gods, harm to others."),
  quiz=[("m", "James 4:7 tells us to:", "resist the devil", ["obey the devil", "hide", "complain"]), ("m", "An ungodly covenant brings:", "bondage", ["freedom", "peace", "joy"]), ("t", "Jesus resisted the devil with Scripture.", True)]),
 dict(name="God's Covenant with Abraham and Circumcision",
  beats=[("God made a covenant with Abraham (Genesis 15:1-18). He promised him land, descendants and blessing. Abraham believed, and it was credited to him as righteousness. God sealed it with a ceremony of animal sacrifices. The covenant is important because it shows God's faithfulness, begins the nation of Israel and points to Jesus.", "The covenant", ["promised land and descendants", "Abraham believed", "sealed with sacrifices", "Genesis 15:1-18"]),
         ("Circumcision was the sign of the covenant (Genesis 17:1-14). Every male was to be circumcised on the eighth day. It marked Abraham's descendants as God's people, showed obedience and set them apart. Christians do not need physical circumcision but are marked by faith and baptism.", "Circumcision", ["sign of the covenant", "every male at eight days", "marked God's people", "Genesis 17:1-14"])],
  prac=[("match", "Match", [("Genesis 15", "Covenant sealed with sacrifices"), ("Genesis 17", "Circumcision as a sign"), ("Abraham's response", "He believed God"), ("Circumcision on day", "The eighth day")]), ("act", "Notes", "Read Genesis 17:1-14 and make notes on the importance of circumcision.", ["Read.", "List reasons.", "Discuss.", "Share."])],
  rev=("ul", "Why is the Abrahamic covenant important to Christians today?", ["It shows God's <b>faithfulness</b> to His promises.", "It started the nation of <b>Israel</b> and leads to <b>Jesus</b>, through whom all nations are blessed.", "<b>Circumcision</b> was the <b>sign</b> of the covenant (Genesis 17:1-14).", "It teaches <b>faith and obedience</b>."], True),
  ex=("State two reasons why circumcision was important to Abraham's descendants. (2 marks)", "It was the sign of the covenant and it marked them as God's people."),
  quiz=[("m", "The sign of God's covenant with Abraham was:", "circumcision", ["a rainbow", "a ram", "a cross"]), ("m", "Circumcision was done on day:", "eight", ["one", "three", "forty"]), ("t", "The covenant shows God's faithfulness.", True)])
]
GAME = [("A solemn agreement between two parties", "covenant"), ("The sign of God's covenant with Abraham", "circumcision"), ("Children and later generations", "descendants"), ("Telling right from wrong", "discernment")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
