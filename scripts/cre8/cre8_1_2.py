"""CRE Grade 8: 1.2 God's Plan for Redemption"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "1-2", "God's Plan for Redemption"
KIQ = ["Why is God's redemptive plan important to Christians today?"]
OUT = [("a", "Describe how God demonstrated His love to humankind after the fall"), ("b", "Examine how God's plan of salvation is fulfilled through Jesus Christ"), ("c", "Explain the importance of redemption and share God's love with others")]
GLOSS = [("Redemption", "Being bought back or set free from sin through the sacrifice of Jesus Christ."), ("Salvation", "Being saved from sin and its punishment."), ("Grace", "God's free and undeserved favour."), ("Saviour", "One who saves; Jesus Christ is the Saviour of the world."), ("Messiah", "The promised deliverer sent by God."),
         ("Mercy", "Kindness and forgiveness shown to those who do not deserve it.")]
T = [
 dict(name="God's Love After the Fall",
  beats=[("Even after the fall God did not abandon humankind. He clothed Adam and Eve with garments of skin (Genesis 3:21), and He promised that the offspring of the woman would crush the serpent's head (Genesis 3:15). This is the first promise of a saviour.", "God's care", ["God clothed them (Genesis 3:21)", "the first promise of a saviour", "offspring of the woman", "Genesis 3:15"]),
         ("God later called Abraham and promised that through him all nations would be blessed (Genesis 12:1-3). He sent prophets to warn and comfort His people. Isaiah foretold the suffering servant who would bear our sins (Isaiah 53:5-12). All of this shows God's love and His plan to redeem humankind.", "The plan unfolds", ["call of Abraham (Genesis 12:1-3)", "prophets sent", "Isaiah 53: the suffering servant", "God's love in action"])],
  prac=[("match", "Match the verse to the message", [("Genesis 3:15", "Promise of a saviour"), ("Genesis 12:1-3", "All nations blessed through Abraham"), ("Isaiah 53:5", "He was wounded for our sins"), ("John 3:16", "God so loved the world")]), ("act", "Awareness message", "Write an awareness message about God's love using John 3:16.", ["Read John 3:16.", "Write a short message.", "Make a poster.", "Share."])],
  rev=("ul", "How did God show His love after the fall?", ["He <b>clothed</b> Adam and Eve (Genesis 3:21).", "He gave the <b>first promise of a saviour</b> (Genesis 3:15).", "He called <b>Abraham</b> to bless all nations (Genesis 12:1-3).", "He sent <b>prophets</b>, like Isaiah, who foretold the suffering servant."], True),
  ex=("State two ways God showed love after the fall. (2 marks)", "He clothed Adam and Eve and promised a saviour."),
  quiz=[("m", "The first promise of a saviour is in:", "Genesis 3:15", ["Genesis 1:1", "Exodus 20", "Psalm 23"]), ("m", "God clothed Adam and Eve with:", "garments of skin", ["gold", "leaves only", "wool"]), ("t", "God abandoned humankind after the fall.", False)]),
 dict(name="Salvation Through Jesus Christ",
  beats=[("God's plan of salvation is fulfilled in Jesus Christ. God so loved the world that He gave His only Son, so that whoever believes in Him will not perish but have eternal life (John 3:16). Jesus died on the cross and rose again to redeem us from sin.", "Jesus the Saviour", ["John 3:16", "Jesus died for our sins", "rose again", "believe and have eternal life"]),
         ("Other verses: He gave Himself to rescue us from this present evil age (Galatians 1:3-5). He rescued us from the power of darkness and brought us into His Kingdom (Colossians 1:13-15). He wants everyone to repent and not be lost (2 Peter 3:9). We are redeemed by His blood (Ephesians 1:7).", "More scriptures", ["Galatians 1:3-5", "Colossians 1:13-15", "2 Peter 3:9", "Ephesians 1:7"])],
  prac=[("match", "Match the verse to its idea", [("John 3:16", "Eternal life through belief"), ("Colossians 1:13-15", "Rescued from darkness"), ("2 Peter 3:9", "God wants all to repent"), ("Ephesians 1:7", "Redemption through His blood")]), ("sort", "Is it part of God's plan of salvation?", [("y", "Yes"), ("n", "No")], [("Jesus died on the cross", "y"), ("Jesus rose again", "y"), ("Salvation is earned by good deeds alone", "n"), ("We are saved by grace through faith", "y")])],
  rev=("ul", "How is God's plan of salvation fulfilled through Jesus Christ?", ["God <b>gave His only Son</b> (John 3:16).", "Jesus <b>died and rose</b> to redeem us from sin.", "He <b>rescues</b> us from darkness into His kingdom (Colossians 1:13).", "God wants <b>everyone to repent</b> (2 Peter 3:9)."], False),
  ex=("Quote John 3:16 in your own words. (2 marks)", "God loved the world so much that He gave His only Son so that all who believe will have eternal life."),
  quiz=[("m", "Redemption through Jesus is by His:", "blood", ["wealth", "sermon", "miracles only"]), ("m", "God wants everyone to:", "repent", ["fear", "hide", "fight"]), ("t", "Salvation is offered to all who believe.", True)]),
 dict(name="Importance of Redemption and Sharing God's Love",
  beats=[("Redemption is important because it frees us from the power and punishment of sin, restores our friendship with God, gives us eternal life, and gives us new life and hope. It shows God's love and mercy and calls us to live holy lives.", "Why redemption matters", ["freedom from sin", "friendship with God restored", "eternal life", "new life and hope"]),
         ("Christians share God's love by showing mercy: visiting the sick, helping the needy, forgiving others and telling the good news. At school and in the community we can write awareness messages, help classmates and pray for others. We thank God for saving grace (Ephesians 1:7).", "Sharing God's love", ["visit the sick, help the needy", "forgive others", "tell the good news", "thank God for grace"])],
  prac=[("sort", "Is it an act of mercy that shares God's love?", [("y", "Act of mercy"), ("n", "Not mercy")], [("Visiting the sick", "y"), ("Ignoring a hungry child", "n"), ("Forgiving a friend", "y"), ("Laughing at someone", "n"), ("Sharing food", "y")]), ("act", "Act of mercy", "Plan an act of mercy at school or in the community.", ["Choose an act.", "Plan it.", "Carry it out.", "Report to class."])],
  rev=("ul", "Why is God's redemptive plan important to Christians today?", ["It frees us from <b>sin</b> and its punishment.", "It restores our <b>friendship with God</b> and gives <b>eternal life</b>.", "It shows God's <b>love and mercy</b>.", "It calls us to <b>share His love</b> through acts of mercy."], True),
  ex=("State two reasons why redemption is important. (2 marks)", "It frees us from sin and gives eternal life."),
  quiz=[("m", "An act of mercy is:", "visiting the sick", ["bullying", "gossip", "stealing"]), ("m", "Redemption gives us:", "eternal life", ["wealth", "fame", "power"]), ("t", "Christians should share God's love with others.", True)])
]
GAME = [("Being bought back from sin", "redemption"), ("Being saved from sin and its punishment", "salvation"), ("God's free and undeserved favour", "grace"), ("Kindness shown to those who do not deserve it", "mercy")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
