"""CRE Grade 7: 4.1 Prophecies about the Messiah and John the Baptist"""
from c7 import *

ID, TITLE = "4-1", "Prophecies about the Messiah and John the Baptist"
KIQ = ["How were the Old Testament prophecies about the Messiah fulfilled?", "How is John the Baptist a pre-cursor of the Messiah?"]
OUT = [("a", "Outline the Old Testament prophecies about the Messiah"), ("b", "Describe how the prophecies were fulfilled in Jesus Christ"), ("c", "Describe the annunciation and birth of John the Baptist and relate it to the coming of Jesus"), ("d", "Utilise the values of sharing and integrity and desire to be God-fearing like John the Baptist")]
GLOSS = [("Prophecy", "A message from God about the future, spoken by a prophet."), ("Messiah", "The anointed one promised by God; Christ."), ("Fulfilment", "When a promise or prophecy comes true."), ("Annunciation", "The announcement by an angel of a coming birth."), ("Forerunner", "One who comes before to prepare the way."), ("Repentance", "Turning away from sin and back to God.")]
T = [
 tp("Old Testament Prophecies about the Messiah",
  ("Messiah means the anointed one, the saviour God promised to send. The prophets foretold his coming. Isaiah 7:14 said a virgin would give birth to Immanuel, meaning God with us. Isaiah 9:6-7 said a child would be born, called Wonderful Counsellor, Mighty God, Everlasting Father and Prince of Peace.", "Isaiah's prophecies", ["Messiah means the anointed one", "Isaiah 7:14: virgin birth", "Isaiah 9:6-7: a child to be born", "Prince of Peace"]),
  ("Jeremiah 23:5-6 promised a righteous branch from David who would reign wisely and do what is just. Micah 5:2 foretold that the ruler would come from Bethlehem. These prophecies gave Israel hope for a saviour from the line of David.", "Other prophecies", ["Jeremiah 23:5-6: righteous king", "from David's line", "Micah 5:2: born in Bethlehem", "gave Israel hope"]),
  [("match", "Match the prophecy to its message", [("Isaiah 7:14", "A virgin will bear a son"), ("Isaiah 9:6-7", "A child will be born, Prince of Peace"), ("Jeremiah 23:5-6", "A righteous branch from David"), ("Micah 5:2", "Ruler to come from Bethlehem")]), ("act", "Flash cards", "Write each prophecy on a flash card.", ["Write the reference.", "Write the message.", "Decorate.", "Keep in your notebook."])],
  "What did the prophets say about the Messiah?", ["Messiah means the <b>anointed one</b>.", "Isaiah 7:14: the <b>virgin birth</b> of Immanuel.", "Isaiah 9:6-7: a child, the <b>Prince of Peace</b>.", "Jeremiah 23:5-6: a <b>righteous king</b> from David."],
  ("Name two Old Testament books with prophecies about the Messiah. (2 marks)", "Isaiah and Jeremiah."),
  [("m", "Messiah means:", "the anointed one", ["a teacher", "a priest", "a farmer"]), ("m", "Isaiah 7:14 foretold the birth of:", "Immanuel", ["Moses", "Elijah", "Samuel"]), ("t", "The prophets foretold the coming of the Messiah.", True)]),
 tp("Fulfilment of the Prophecies in Jesus",
  ("Matthew 1:18-23 shows Isaiah 7:14 fulfilled: Mary was a virgin and conceived by the Holy Spirit. The angel told Joseph to name the child Jesus and said He would be called Immanuel. Luke 1:26-38 tells of the angel Gabriel's announcement to Mary.", "Jesus' birth", ["Matthew 1:18-23", "Mary a virgin", "named Jesus and Immanuel", "Luke 1:26-38: Gabriel's message"]),
  ("Jesus was born in Bethlehem and belonged to David's line (Luke 2:4-7), as the prophets said. Through His birth, life, death and resurrection, Jesus fulfilled the hope of a saviour. Christians appreciate that God keeps His promises.", "Fulfilled in Jesus", ["born in Bethlehem", "from David's family", "saviour of the world", "God keeps His promises"]),
  [("order", "Order the events leading to the birth of Jesus", ["Prophecy of Isaiah", "Gabriel visits Mary", "Joseph is told in a dream", "Jesus is born in Bethlehem"]), ("act", "Read", "Read Matthew 1:18-23 and Luke 1:26-38 and summarise.", ["Read each passage.", "Note the prophecy fulfilled.", "Write a summary.", "Present."])],
  "How did Jesus fulfil the prophecies?", ["Born of a <b>virgin</b> (Matthew 1:18-23).", "Named <b>Jesus</b> and called Immanuel.", "Born in <b>Bethlehem</b>, of David's line.", "God <b>keeps His promises</b>."],
  ("Which Gospel passages show the fulfilment of Isaiah 7:14? (2 marks)", "Matthew 1:18-23 and Luke 1:26-38."),
  [("m", "Jesus was born in:", "Bethlehem", ["Nazareth", "Jerusalem", "Jericho"]), ("m", "The angel who spoke to Mary was:", "Gabriel", ["Michael", "Raphael", "Peter"]), ("t", "The birth of Jesus fulfilled prophecy.", True)]),
 tp("John the Baptist: Annunciation and Birth",
  ("John the Baptist was the son of Zechariah, a priest, and Elizabeth, who was old and had no child (Luke 1:5-25). The angel Gabriel told Zechariah that his wife would bear a son named John, who would prepare the way for the Lord. Zechariah doubted and became unable to speak until the birth.", "Annunciation", ["Zechariah and Elizabeth", "angel Gabriel's message", "Zechariah doubted", "unable to speak"]),
  ("John was born as promised and Zechariah wrote that his name was John, after which he spoke again (Luke 1:57-80). John was the forerunner of Jesus. He preached repentance and baptised in the Jordan (Luke 3:1-20), saying he must become less and Christ more (John 3:30).", "Birth and mission", ["born as promised", "Zechariah named him John", "forerunner of Jesus", "preached repentance"]),
  [("order", "Order the events", ["Gabriel appears to Zechariah", "Zechariah loses his speech", "Elizabeth conceives", "John is born", "Zechariah names him John"]), ("act", "Role play", "Role-play the annunciation and birth of John the Baptist.", ["Assign roles.", "Act the story.", "Record it.", "Discuss."])],
  "Who was John the Baptist?", ["Son of <b>Zechariah</b> and <b>Elizabeth</b> (Luke 1).", "Announced by <b>Gabriel</b>.", "<b>Forerunner</b> of Jesus.", "Preached <b>repentance</b> and baptised."],
  ("Name John the Baptist's parents. (2 marks)", "Zechariah and Elizabeth."),
  [("m", "John the Baptist prepared the way for:", "Jesus", ["Moses", "David", "Elijah"]), ("m", "Zechariah was a:", "priest", ["king", "soldier", "farmer"]), ("t", "John preached repentance.", True)]),
 tp("Lessons from John the Baptist",
  ("John told the crowd to share: whoever has two shirts should give one to the one with none, and whoever has food should do the same (Luke 3:10-11). He told tax collectors not to collect more than required and told soldiers not to extort money or accuse falsely (Luke 3:12-14).", "John's teaching", ["share clothes and food", "tax collectors: be honest", "soldiers: no false accusations", "be content with your pay"]),
  ("From John we learn sharing, integrity, courage and humility. He feared God more than Herod and spoke the truth. We can share with the needy, be honest, avoid evils such as false accusation and live a God-fearing life.", "Applying John's values", ["share with the needy", "be honest in all things", "speak the truth bravely", "fear God"]),
  [("match", "Match the group to John's advice", [("The crowd", "Share clothes and food"), ("Tax collectors", "Collect no more than required"), ("Soldiers", "Do not extort or accuse falsely")]), ("act", "Drama", "Dramatise how to apply John's message today.", ["Pick a situation.", "Show honesty or sharing.", "Act it.", "Discuss."])],
  "What values do we learn from John?", ["<b>Share</b> with those in need (Luke 3:11).", "Be <b>honest</b>; do not cheat or accuse falsely.", "Be <b>courageous</b> and truthful.", "<b>Fear God</b> and live a God-fearing life."],
  ("State two values we learn from John the Baptist. (2 marks)", "Sharing and honesty."),
  [("m", "John told tax collectors to:", "collect no more than required", ["steal", "stop working", "hide money"]), ("m", "A value from John the Baptist is:", "sharing", ["greed", "revenge", "pride"]), ("t", "John taught that we should share with the needy.", True)])
]
GAME = [("The anointed one promised by God", "Messiah"), ("A message from God about the future", "prophecy"), ("A promise coming true", "fulfilment"), ("Turning away from sin", "repentance")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
