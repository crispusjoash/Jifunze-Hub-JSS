"""CRE Grade 9: 4.2 The Gifts of the Holy Spirit"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "4-2", "The Gifts of the Holy Spirit"
KIQ = ["What is the role of the Holy Spirit in the life of a Christian?", "How should the gifts of the Holy Spirit be used?"]
OUT = [("a", "Discuss the teachings of Jesus Christ on the role of the Holy Spirit"), ("b", "Identify the nine gifts of the Holy Spirit"), ("c", "Classify the gifts of the Holy Spirit and explain how to use them")]
GLOSS = [("Holy Spirit", "The third person of the Trinity, God's Spirit living in believers."), ("Advocate", "Another name for the Holy Spirit: a helper and counsellor."), ("Spiritual gift", "An ability given by the Holy Spirit for serving others."), ("Prophecy", "Speaking a message from God."), ("Discernment", "The ability to tell what is from God and what is not."), ("Tongues", "A spiritual gift of speaking in other languages."), ("Fruit of the Spirit", "Character qualities produced by the Spirit, such as love and joy."), ("Edification", "Building up others in faith.")]

T = [
 dict(name="Jesus' Teaching on the Holy Spirit",
  beats=[("Jesus promised the Holy Spirit before He left. In John 14:15-26 He said the Father would send another Advocate, the Spirit of truth, to be with the disciples for ever. The Spirit would teach them all things and remind them of everything Jesus had said. He gives peace.", "The promise"	, ["another Advocate", "the Spirit of truth", "teaches and reminds", "gives peace"]),
         ("In John 16:5-15 Jesus said the Spirit would convict the world about sin, righteousness and judgement, guide believers into all truth and glorify Jesus. In Acts 1:7-8 He said, You will receive power when the Holy Spirit comes on you, and you will be my witnesses to the ends of the earth.", "The Spirit's work"	, ["convicts of sin", "guides into truth", "glorifies Jesus", "gives power to witness"])],
  prac=[("match", "Match the verse to the Spirit's role", [("John 14:26", "Teaches and reminds"), ("John 16:8", "Convicts of sin"), ("John 16:13", "Guides into truth"), ("Acts 1:8", "Gives power to witness")]),
        ("act", "Notes on the Spirit", "Make notes on the role of the Holy Spirit.", ["Read John 14:15-26.", "Read John 16:5-15.", "List five roles.", "Present to the class."])],
  rev=("ul", "What is the role of the Holy Spirit in the life of a Christian?", ["<b>Teaches</b> and reminds (John 14:26).", "<b>Guides</b> into truth and convicts of sin (John 16).", "Gives <b>power</b> to witness (Acts 1:8)."], True),
  ex=("Name two roles of the Holy Spirit. (2 marks)", "Teaching and guiding into truth."),
  quiz=[("m", "Another name for the Holy Spirit is:", "Advocate", ["Pharaoh", "Prophet only", "Judge"]), ("m", "The Spirit gives power to:", "witness", ["fight", "rule", "trade"]), ("t", "Jesus promised the Holy Spirit.", True)]),
 dict(name="The Nine Gifts",
  beats=[("1 Corinthians 12:8-11 lists nine gifts of the Holy Spirit: the message of wisdom, the message of knowledge, faith, gifts of healing, miraculous powers, prophecy, distinguishing between spirits, speaking in different kinds of tongues, and the interpretation of tongues.", "The nine gifts"	, ["wisdom and knowledge", "faith and healing", "miraculous powers and prophecy", "discernment, tongues and interpretation"]),
         ("The Spirit gives them to each person as He determines, for the common good (1 Corinthians 12:7, 11). The gifts are not for show or pride. Different gifts form one body, the church, as the parts of a body work together (1 Corinthians 12:12-31). All gifts are needed.", "Given for the common good"	, ["to each as He decides", "for the common good", "not for pride", "one body, many parts"])],
  prac=[("sort", "Is it a gift of the Holy Spirit listed in 1 Corinthians 12?", [("y", "A gift"), ("n", "Not listed")], [("Prophecy", "y"), ("Healing", "y"), ("Wealth", "n"), ("Faith", "y"), ("Speaking in tongues", "y"), ("Physical beauty", "n")]),
        ("act", "List the gifts", "List the nine gifts and explain two.", ["Read 1 Corinthians 12:8-11.", "Write the nine gifts.", "Explain two.", "Present."])],
  rev=("ol", "What are the nine gifts of the Holy Spirit?", ["<b>Wisdom</b> and <b>knowledge</b>.", "<b>Faith</b> and <b>healing</b>.", "<b>Miracles</b> and <b>prophecy</b>.", "<b>Discernment</b>, <b>tongues</b> and <b>interpretation</b>."], True),
  ex=("Name three gifts of the Holy Spirit. (3 marks)", "Wisdom, faith and healing."),
  quiz=[("m", "How many gifts are listed in 1 Corinthians 12:8-11?", "Nine", ["Three", "Seven", "Twelve"]), ("m", "The gifts are given for the:", "common good", ["private gain", "pride", "money"]), ("t", "The church is compared to one body.", True)]),
 dict(name="Classifying and Using the Gifts",
  beats=[("The gifts can be grouped in three categories. Gifts of revelation, which reveal something: the message of wisdom, the message of knowledge and discernment. Gifts of power, which do something: faith, healing and miracles. Gifts of utterance, which say something: prophecy, tongues and interpretation of tongues.", "Three groups"	, ["revelation: wisdom, knowledge, discernment", "power: faith, healing, miracles", "utterance: prophecy, tongues, interpretation", "each has a purpose"]),
         ("Use the gifts with love (1 Corinthians 13), to build up the church and serve others (1 Corinthians 14:12). Do not be proud or compare. Discover your gifts, develop them, work with others, and respect leaders. The gifts are different from the fruit of the Spirit (love, joy, peace and others in Galatians 5:22-23), which show Christian character.", "Using them well"	, ["use with love", "build up others", "discover and develop", "fruit of the Spirit: Galatians 5:22-23"])],
  prac=[("sort", "Which group does the gift belong to?", [("r", "Revelation"), ("p", "Power"), ("u", "Utterance")], [("Wisdom", "r"), ("Healing", "p"), ("Prophecy", "u"), ("Discernment", "r"), ("Miracles", "p"), ("Tongues", "u")]),
        ("act", "Use your gifts", "Plan how you will use a gift to serve others.", ["Name a gift or talent.", "Say who it can help.", "Plan an action.", "Pray for guidance."])],
  rev=("tb", "How are the gifts classified?", ["Category", "Gifts"], [["Revelation", "wisdom, knowledge, discernment"], ["Power", "faith, healing, miracles"], ["Utterance", "prophecy, tongues, interpretation"]], True),
  ex=("Which category does prophecy belong to? (1 mark)", "Utterance."),
  quiz=[("m", "Healing belongs to the gifts of:", "power", ["revelation", "utterance", "fruit"]), ("m", "The gifts should be used with:", "love", ["pride", "greed", "anger"]), ("t", "The fruit of the Spirit is listed in Galatians 5:22-23.", True)]),
]
GAME = [("God's Spirit living in believers", "holy spirit"), ("A helper and counsellor", "advocate"), ("An ability given by the Spirit", "spiritual gift"), ("Speaking a message from God", "prophecy")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
