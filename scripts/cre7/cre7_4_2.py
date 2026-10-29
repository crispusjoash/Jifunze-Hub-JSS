"""CRE Grade 7: 4.2 The Birth and Childhood of Jesus Christ"""
from c7 import *

ID, TITLE = "4-2", "The Birth and Childhood of Jesus Christ"
KIQ = ["What can we learn from the birth and childhood of Jesus Christ?"]
OUT = [("a", "Outline the events during the annunciation and birth of Jesus Christ"), ("b", "Describe the dedication of baby Jesus and relate it to similar practices in the church today"), ("c", "Analyse the story of Jesus in the Temple at the age of twelve"), ("d", "Identify values learnt from the birth and childhood of Jesus Christ")]
GLOSS = [("Annunciation", "The angel's announcement to Mary that she would bear Jesus."), ("Manger", "A feeding trough for animals, where baby Jesus was laid."), ("Shepherd", "A person who looks after sheep."), ("Dedication", "Presenting a child to God."), ("Temple", "The Jewish house of worship in Jerusalem."), ("Passover", "The Jewish feast remembering the escape from Egypt.")]
T = [
 tp("The Annunciation and Birth of Jesus",
  ("The angel Gabriel visited Mary in Nazareth and told her she would conceive by the Holy Spirit and bear a son named Jesus (Luke 1:26-38). Mary accepted God's will humbly, saying she was the Lord's servant. Joseph, who was engaged to Mary, was told in a dream not to fear (Matthew 1:18-25).", "Annunciation", ["Gabriel visits Mary", "she will bear Jesus", "Mary accepts humbly", "Joseph told in a dream"]),
  ("Because of a census called by Caesar Augustus, Mary and Joseph travelled to Bethlehem. There Jesus was born and laid in a manger because there was no room at the inn (Luke 2:1-7). Angels announced His birth to shepherds, who went to see Him and praised God (Luke 2:8-20).", "Birth", ["census: travel to Bethlehem", "born and laid in a manger", "angels told the shepherds", "shepherds praised God"]),
  [("order", "Order the events", ["Gabriel visits Mary", "Joseph's dream", "Journey to Bethlehem", "Jesus is born in a manger", "Shepherds visit"]), ("act", "Drama", "Role-play the annunciation and the birth of Jesus.", ["Choose characters.", "Read Luke 1 and 2.", "Act it out.", "Discuss what it teaches."])],
  "What happened at the annunciation and birth?", ["<b>Gabriel</b> told Mary she would bear Jesus (Luke 1:26-38).", "<b>Joseph</b> was told in a dream.", "Jesus was born in <b>Bethlehem</b>, laid in a manger.", "<b>Shepherds</b> were told by angels (Luke 2:8-20)."],
  ("Name the angel who announced the birth of Jesus to Mary. (1 mark)", "Gabriel."),
  [("m", "Jesus was laid in a:", "manger", ["palace", "boat", "temple"]), ("m", "The first people told of Jesus' birth were:", "shepherds", ["kings", "priests", "soldiers"]), ("t", "Mary accepted God's will humbly.", True)]),
 tp("Dedication of Baby Jesus",
  ("According to the Law of Moses, a firstborn son was presented to the Lord, and the mother offered a sacrifice for purification after forty days. Mary and Joseph took Jesus to the Temple in Jerusalem with a pair of doves or pigeons (Luke 2:22-24).", "At the Temple", ["firstborn presented to God", "purification offering", "doves or pigeons", "Luke 2:22-24"]),
  ("Simeon, who was devout, took the child in his arms and praised God for the salvation he had seen. Anna the prophetess also gave thanks and spoke about the child (Luke 2:25-38). Today parents bring children to church for dedication or christening, thank God and promise to bring them up in the faith.", "Simeon, Anna and today", ["Simeon praised God", "Anna gave thanks", "dedication of babies today", "parents promise to teach the faith"]),
  [("match", "Match the person to the event", [("Simeon", "Held Jesus and praised God"), ("Anna", "Prophetess who gave thanks"), ("Mary and Joseph", "Presented Jesus at the Temple"), ("Parents today", "Dedicate their children in church")]), ("act", "Share", "Share how children are dedicated in your church.", ["Describe what happens.", "Say who takes part.", "Compare with Luke 2.", "Report."])],
  "What happened at the dedication?", ["Jesus was <b>presented</b> at the Temple (Luke 2:22-24).", "A <b>pair of doves</b> was offered.", "<b>Simeon</b> and <b>Anna</b> praised God.", "Today parents <b>dedicate</b> babies in church."],
  ("Name two people who blessed baby Jesus in the Temple. (2 marks)", "Simeon and Anna."),
  [("m", "Simeon praised God for:", "salvation", ["a feast", "a harvest", "an army"]), ("m", "Presenting a child to God is:", "dedication", ["circumcision of adults", "a wedding", "a funeral"]), ("t", "Anna was a prophetess.", True)]),
 tp("Jesus in the Temple at Twelve",
  ("Each year Jesus' parents went to Jerusalem for the Passover. When Jesus was twelve, He stayed behind in the Temple after the feast. Mary and Joseph searched for three days and found Him sitting among the teachers, listening and asking questions (Luke 2:41-47).", "The story", ["went for Passover", "Jesus stayed behind", "parents searched three days", "found Him with the teachers"]),
  ("Everyone was amazed at His understanding. Jesus said He had to be in His Father's house, then returned to Nazareth and was obedient to His parents, growing in wisdom, stature and favour with God and people (Luke 2:48-52).", "Lessons", ["amazed at His understanding", "in His Father's house", "obeyed His parents", "grew in wisdom and favour"]),
  [("order", "Order the story", ["Family goes to Jerusalem", "Jesus stays behind", "Parents search", "Found in the Temple", "Returns to Nazareth"]), ("act", "Map", "Draw a map of the journey of Jesus' family to Jerusalem and back.", ["Mark Nazareth.", "Mark Jerusalem.", "Draw the route.", "Add the Temple."])],
  "What do we learn from the Temple story?", ["Jesus was in the <b>Temple</b> at age twelve (Luke 2:41-52).", "He <b>listened and asked questions</b>.", "He <b>obeyed</b> His parents.", "He grew in <b>wisdom</b> and favour."],
  ("State two lessons from the story of Jesus in the Temple. (2 marks)", "We should obey our parents and love learning about God."),
  [("m", "Jesus was found in the Temple after:", "three days", ["one hour", "one year", "ten days"]), ("m", "When He was twelve, Jesus was sitting among:", "teachers", ["soldiers", "fishermen", "tax collectors"]), ("t", "Jesus obeyed His parents.", True)]),
 tp("Values from the Birth and Childhood of Jesus",
  ("From the birth of Jesus we learn humility, obedience to God, faith, trust in God's plan, and thanksgiving. Mary and Joseph obeyed God, the shepherds shared the good news, and the family showed faithfulness in worship by keeping the law and feasts.", "Values from His birth", ["humility and obedience", "faith in God's plan", "thanksgiving", "sharing the good news"]),
  ("From His childhood we learn obedience to parents, love of learning, a desire for God's house, respect for teachers and growth in wisdom. We should obey our parents, study hard, take part in worship and give thanks to God.", "Values from His childhood", ["obedience to parents", "love of learning", "worship and prayer", "respect for teachers"]),
  [("sort", "Which is a value from Jesus' childhood?", [("y", "Value"), ("n", "Not a value")], [("Obeying parents", "y"), ("Running away from home", "n"), ("Love of learning", "y"), ("Disrespect for teachers", "n"), ("Worship", "y")]), ("act", "Pairs", "List how Christians today show these values.", ["List values.", "Give one example each.", "Discuss.", "Report."])],
  "What values do we learn from Jesus' early life?", ["<b>Humility</b> and obedience to God.", "<b>Obedience</b> to parents.", "<b>Love of learning</b> and worship.", "<b>Thanksgiving</b> and sharing the good news."],
  ("State two values we learn from the childhood of Jesus. (2 marks)", "Obedience to parents and love of learning."),
  [("m", "A value from Jesus' childhood is:", "obedience", ["pride", "laziness", "greed"]), ("m", "The shepherds showed:", "sharing of good news", ["fear only", "revenge", "gossip"]), ("t", "We should respect our teachers.", True)])
]
GAME = [("The angel's announcement to Mary", "annunciation"), ("Where baby Jesus was laid", "manger"), ("Presenting a child to God", "dedication"), ("The Jewish house of worship in Jerusalem", "Temple")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
