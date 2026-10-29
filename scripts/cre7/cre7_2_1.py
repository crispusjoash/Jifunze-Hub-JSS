"""CRE Grade 7: 2.1 Accounts of Creation"""
from c7 import *

ID, TITLE = "2-1", "Accounts of Creation"
KIQ = ["How is the first account of creation different from the second?", "Why is it important to learn about creation accounts?"]
OUT = [("a", "Describe the biblical accounts of creation"), ("b", "Discuss the similarities and differences between the two accounts"), ("c", "Identify the attributes of God from the creation accounts and care for the environment")]
GLOSS = [("Creation", "God's act of making the universe and everything in it."), ("Genesis", "The first book of the Bible, meaning beginning."), ("Attribute", "A quality or characteristic, such as God's power."), ("Sabbath", "The seventh day, on which God rested."), ("Image of God", "Human beings made to be like God in some ways."), ("Environment", "The surroundings in which people, animals and plants live.")]
T = [
 tp("The Two Accounts of Creation",
  ("The first account is in Genesis 1:1 to 2:4a. God created in six days: light, sky, land and plants, sun, moon and stars, sea creatures and birds, then land animals and human beings. God saw that it was good and rested on the seventh day.", "First account", ["Genesis 1:1 to 2:4a", "six days of creating", "humans last, male and female", "God rested on day seven"]),
  ("The second account is in Genesis 2:4b-25. God formed the man from the dust and breathed life into him, planted the Garden of Eden, put the man there to care for it, made animals and formed the woman from the man's rib to be his helper.", "Second account", ["Genesis 2:4b-25", "man formed from dust", "Garden of Eden", "woman made from the rib"]),
  [("order", "Order the first creation account", ["Light", "Sky and waters", "Land and plants", "Sun, moon and stars", "Animals and human beings"]), ("act", "Nature walk", "Take a nature walk and name things God created.", ["Walk around the school.", "List ten things.", "Match them to Genesis 1.", "Share with the class."])],
  "What do the two accounts say?", ["First account: Genesis <b>1:1 - 2:4a</b>, six days, then rest.", "Human beings are created <b>last</b>, male and female.", "Second account: Genesis <b>2:4b-25</b>, the <b>Garden of Eden</b>.", "The man is made <b>first</b>, then the woman."],
  ("Name the two books and chapters that contain the creation accounts. (2 marks)", "Genesis 1:1 to 2:4a and Genesis 2:4b-25."),
  [("m", "The first account says humans were created on the:", "sixth day", ["first day", "third day", "seventh day"]), ("m", "In the second account the woman was made from:", "the man's rib", ["dust", "water", "a tree"]), ("t", "God rested on the seventh day.", True)]),
 tp("Similarities and Differences",
  ("Similarities: both accounts say God is the creator of everything, human beings are the most important of God's creation, God created male and female, and God cared for what He made. Both show that creation is good and orderly.", "Similarities", ["God is the creator", "humans are special", "male and female created", "creation is good"]),
  ("Differences: the first account has six days and an order of creation, with humans last; the second does not use days, begins with man made from dust, places him in a garden and makes the woman later from the rib. The first calls God Elohim; the second uses the Lord God.", "Differences", ["first: six days, humans last", "second: man first, then animals", "second: garden and rib", "different names for God"]),
  [("sort", "Which account?", [("f", "First account"), ("s", "Second account")], [("Creation in six days", "f"), ("Man formed from dust", "s"), ("Humans created last", "f"), ("Garden of Eden", "s"), ("God rested on day seven", "f")]), ("act", "Pairs", "Discuss similarities and differences and write notes.", ["Make two columns.", "List similarities.", "List differences.", "Report back."])],
  "How are the two accounts alike and different?", ["Both say <b>God created</b> everything and it was good.", "Both say humans are <b>male and female</b>.", "First account: <b>six days</b>, humans last.", "Second account: <b>man first</b>, garden, rib."],
  ("State two similarities between the two accounts of creation. (2 marks)", "God is the creator; He made male and female."),
  [("m", "A similarity in both accounts is that:", "God is the creator", ["there are seven angels", "man created last", "no animals existed"]), ("m", "A difference is that the second account has:", "the Garden of Eden", ["six days", "a rest day", "a flood"]), ("t", "Both accounts say creation came by chance.", False)]),
 tp("Attributes of God and Caring for Creation",
  ("From the accounts we learn that God is powerful, creating by His word; wise, making an ordered world; good, as everything was good; loving and caring, providing a garden and a helper; eternal, existing before creation; and one who rests and blesses the Sabbath.", "Attributes of God", ["almighty, creating by His word", "wise and orderly", "good, loving and caring", "provider of all we need"]),
  ("Because God made everything, we should thank Him and care for creation. We plant trees, keep our compound clean, avoid pollution, protect animals and water sources, and use resources wisely. This shows that we appreciate God's work.", "Caring for creation", ["thank God for creation", "plant trees", "keep the environment clean", "protect animals and water"]),
  [("match", "Match the attribute to the evidence", [("Powerful", "He created by speaking"), ("Provider", "He planted a garden for man"), ("Loving", "He gave the man a helper"), ("Good", "He saw that it was good")]), ("act", "Environment", "Do a clean-up of your school compound.", ["Collect litter.", "Sort the waste.", "Plant a tree.", "Report how you cared for creation."])],
  "What do the accounts teach about God?", ["God is <b>almighty</b> and <b>wise</b>.", "God is <b>good</b>, <b>loving</b> and a <b>provider</b>.", "We <b>care for creation</b> to thank God.", "Plant trees, keep clean and <b>protect</b> animals."],
  ("State two attributes of God shown in the creation accounts. (2 marks)", "God is powerful and loving."),
  [("m", "God creating by His word shows He is:", "powerful", ["weak", "absent", "unfair"]), ("m", "A way to appreciate God's creation is to:", "plant trees", ["pollute rivers", "kill animals for fun", "litter"]), ("t", "We care for the environment to show thanks to God.", True)])
]
GAME = [("The first book of the Bible", "Genesis"), ("God's act of making the universe", "creation"), ("The garden where God placed the man", "Eden"), ("The seventh day of rest", "Sabbath")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
