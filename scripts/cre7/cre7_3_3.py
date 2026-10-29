"""CRE Grade 7: 3.3 Bible Translations"""
from c7 import *

ID, TITLE = "3-3", "Bible Translations"
KIQ = ["Why is Bible translation important?"]
OUT = [("a", "Identify different Bible translations used in Kenya today"), ("b", "Discuss reasons for translating the Bible into local languages"), ("c", "Examine the social and economic effects of translating the Bible into local languages and appreciate this work")]
GLOSS = [("Translation", "Putting words from one language into another."), ("Version", "A particular translation of the Bible."), ("Mother tongue", "The language a person first learns at home."), ("Literacy", "The ability to read and write."), ("Missionary", "A person sent to share the Christian faith."), ("Vernacular", "The language spoken by the people of a particular area.")]
T = [
 tp("Bible Translations Used in Kenya",
  ("The Bible was first written in Hebrew, Aramaic and Greek. It has been translated into many languages. In Kenya today the common English versions include the King James Version (KJV), the New International Version (NIV), the Good News Bible, the Revised Standard Version (RSV) and the New Living Translation (NLT).", "English versions", ["KJV", "NIV", "Good News Bible", "RSV and NLT"]),
  ("Kiswahili has Biblia Habari Njema and Swahili Union Version. The Bible is also in many local languages, such as Kikuyu, Dholuo, Kikamba, Luhya and Kalenjin. Digital Bibles and Bible apps give access to these versions on phones and computers.", "Kiswahili and local languages", ["Kiswahili Bibles", "Kikuyu, Dholuo, Kikamba", "Luhya and Kalenjin", "Bible apps and digital Bibles"]),
  [("sort", "Is it a Bible version?", [("y", "Bible version"), ("n", "Not a version")], [("King James Version", "y"), ("Good News Bible", "y"), ("A maths textbook", "n"), ("New International Version", "y"), ("A newspaper", "n")]), ("act", "Survey", "List the Bible translations your family or church uses.", ["Ask at home.", "List versions.", "Note the languages.", "Share in class."])],
  "Which translations are used in Kenya?", ["The Bible was written in <b>Hebrew, Aramaic and Greek</b>.", "English: <b>KJV, NIV, Good News</b>.", "<b>Kiswahili</b> and many local languages.", "<b>Digital Bibles</b> and apps are available."],
  ("Name two English translations of the Bible. (2 marks)", "King James Version and Good News Bible."),
  [("m", "The original New Testament was mainly written in:", "Greek", ["English", "Kiswahili", "French"]), ("m", "KJV stands for:", "King James Version", ["Kenya Judges Version", "Key Jesus Verses", "King John Version"]), ("t", "The Bible has been translated into many languages.", True)]),
 tp("Reasons for Translating the Bible",
  ("The Bible is translated so that people can read God's word in their mother tongue and understand it. It spreads the gospel to all people (Matthew 28:19), helps new believers to grow in faith, and preserves local languages and cultures.", "Why translate", ["read in mother tongue", "spread the gospel", "help believers grow", "preserve languages"]),
  ("Translation also helps those who cannot read other languages, makes church services in local languages easier to follow, encourages literacy as people learn to read the Bible, and shows that God speaks to every nation. Missionaries and translators worked for years to translate the Bible.", "More reasons", ["many cannot read other languages", "encourages literacy", "worship in local languages", "God speaks to all nations"]),
  [("match", "Match the reason to its benefit", [("Mother tongue", "People understand God's word clearly"), ("Spread the gospel", "All nations hear the good news"), ("Literacy", "People learn to read"), ("Preserve culture", "Local languages are written down")]), ("act", "Debate", "Debate: Is Bible translation still necessary today?", ["Form two groups.", "Gather points.", "Debate.", "Summarise."])],
  "Why translate the Bible?", ["So people read in their <b>mother tongue</b>.", "To <b>spread the gospel</b> to all (Matthew 28:19).", "It <b>encourages literacy</b>.", "It <b>preserves</b> local languages."],
  ("State two reasons for translating the Bible into local languages. (2 marks)", "So people understand it in their mother tongue and to spread the gospel."),
  [("m", "Translating into local languages helps people to:", "understand God's word", ["avoid reading", "forget the faith", "stop worship"]), ("m", "Matthew 28:19 is about:", "making disciples of all nations", ["building a temple", "harvest", "healing"]), ("t", "Translation can promote literacy.", True)]),
 tp("Social and Economic Effects",
  ("Social effects: more people can read and understand the Bible, literacy increases, local languages are written and preserved, people are united in worship, and moral values spread. Churches and schools were established where the Bible was translated.", "Social effects", ["more literacy", "local languages preserved", "unity in worship", "schools and churches started"]),
  ("Economic effects: printing, publishing and selling Bibles creates jobs; translators, editors and printers earn income; schools and mission stations bring skills and development. Appreciating this work means supporting it and using our Bibles well.", "Economic effects", ["jobs in printing and publishing", "income for translators", "schools bring skills", "support Bible translation"]),
  [("sort", "Social or economic effect?", [("s", "Social"), ("e", "Economic")], [("Local languages are written down", "s"), ("Printers earn income", "e"), ("More people become literate", "s"), ("Bookshops sell Bibles", "e"), ("Unity in worship", "s")]), ("act", "Interview", "Interview a pastor or elder on the effects of Bible translation.", ["Prepare three questions.", "Interview.", "Write notes.", "Report to the class."])],
  "What are the effects of Bible translation?", ["<b>Social</b>: literacy, unity and preserved languages.", "<b>Economic</b>: jobs in printing and selling.", "Schools and churches started.", "We should <b>appreciate and support</b> the work."],
  ("State one social and one economic effect of Bible translation. (2 marks)", "Increased literacy; jobs in printing and publishing."),
  [("m", "A social effect of Bible translation is:", "increased literacy", ["more pollution", "war", "poverty"]), ("m", "An economic effect is:", "jobs in publishing", ["drought", "floods", "erosion"]), ("t", "Translation helps preserve local languages.", True)])
]
GAME = [("Putting words from one language into another", "translation"), ("The language you first learn at home", "mother tongue"), ("A particular translation of the Bible", "version"), ("Ability to read and write", "literacy")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
