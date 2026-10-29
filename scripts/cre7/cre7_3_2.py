"""CRE Grade 7: 3.2 Divisions of the Bible"""
from c7 import *

ID, TITLE = "3-2", "Divisions of the Bible"
KIQ = ["Why is it important to know the divisions of the Bible?"]
OUT = [("a", "Identify the two divisions of the Bible"), ("b", "Classify the books of the Old and New Testament appropriately"), ("c", "Appreciate the Bible for reflective learning and living")]
GLOSS = [("Testament", "A main division of the Bible: Old or New."), ("Pentateuch", "The first five books of the Bible."), ("Gospel", "Good news; the four books about Jesus' life."), ("Epistle", "A letter in the New Testament."), ("Prophet", "A person who speaks God's message."), ("Canon", "The list of books accepted as the Bible.")]
T = [
 tp("The Two Divisions of the Bible",
  ("The Bible has two main divisions: the Old Testament with 39 books and the New Testament with 27 books. Together they make 66 books. The Old Testament was written before Jesus Christ was born and the New Testament after His coming.", "Two testaments", ["Old Testament: 39 books", "New Testament: 27 books", "66 books in all", "OT before Christ, NT after"]),
  ("The Old Testament is about God's creation, His covenant with Israel and the promise of a Messiah. The New Testament is about the life and teachings of Jesus Christ, the early Church and the promise of His return. The Old Testament was mostly written in Hebrew and the New Testament in Greek.", "What each tells us", ["OT: creation, law, prophets", "NT: Jesus and the Church", "OT mostly Hebrew", "NT in Greek"]),
  [("sort", "Old or New Testament?", [("o", "Old Testament"), ("n", "New Testament")], [("Genesis", "o"), ("Matthew", "n"), ("Psalms", "o"), ("Acts", "n"), ("Isaiah", "o")]), ("act", "Count", "Open a Bible and count the books in each testament.", ["Open the contents page.", "Count the Old Testament books.", "Count the New Testament books.", "Add them to check 66."])],
  "How is the Bible divided?", ["<b>Old Testament</b>: 39 books.", "<b>New Testament</b>: 27 books.", "In all, <b>66 books</b>.", "OT points to Christ; NT tells of <b>Christ and the Church</b>."],
  ("How many books are in the Old Testament and New Testament? (2 marks)", "Old Testament 39; New Testament 27."),
  [("m", "The New Testament has:", "27 books", ["39 books", "10 books", "100 books"]), ("m", "The first book of the Bible is:", "Genesis", ["Matthew", "Acts", "Psalms"]), ("t", "The Bible has 66 books.", True)]),
 tp("Classifying the Old Testament Books",
  ("The Old Testament is grouped into the Law (Genesis to Deuteronomy, 5 books), History (Joshua to Esther, 12 books), Poetry and Wisdom (Job to Song of Solomon, 5 books), Major Prophets (Isaiah to Daniel, 5 books) and Minor Prophets (Hosea to Malachi, 12 books).", "Groups of OT books", ["Law: 5 books", "History: 12 books", "Poetry and wisdom: 5 books", "Prophets: 5 major, 12 minor"]),
  ("The Law, or Pentateuch, includes Genesis, Exodus, Leviticus, Numbers and Deuteronomy. History includes Joshua, Judges, Ruth, 1 and 2 Samuel, 1 and 2 Kings, 1 and 2 Chronicles, Ezra, Nehemiah and Esther. Poetry includes Job, Psalms, Proverbs, Ecclesiastes and Song of Solomon.", "Examples", ["Law: Genesis to Deuteronomy", "History: Joshua to Esther", "Poetry: Job to Song of Solomon", "Prophets: Isaiah to Malachi"]),
  [("sort", "Which group of the Old Testament?", [("l", "Law"), ("h", "History"), ("p", "Prophets")], [("Exodus", "l"), ("Judges", "h"), ("Isaiah", "p"), ("Numbers", "l"), ("Nehemiah", "h"), ("Jeremiah", "p")]), ("act", "Chart", "Make a chart of the groups of Old Testament books.", ["Draw five columns.", "Write each group.", "List books in each.", "Display it."])],
  "How are Old Testament books grouped?", ["<b>Law</b> (Pentateuch): Genesis to Deuteronomy.", "<b>History</b>: Joshua to Esther.", "<b>Poetry and wisdom</b>: Job to Song of Solomon.", "<b>Prophets</b>: Isaiah to Malachi."],
  ("Name any four books of the Law. (4 marks)", "Genesis, Exodus, Leviticus, Numbers (or Deuteronomy)."),
  [("m", "The Pentateuch contains:", "5 books", ["12 books", "27 books", "3 books"]), ("m", "Psalms belongs to the group of:", "poetry and wisdom", ["Law", "Gospels", "Epistles"]), ("t", "Isaiah is a prophetic book.", True)]),
 tp("Classifying the New Testament Books",
  ("The New Testament has the Gospels (Matthew, Mark, Luke, John), History (Acts), the Letters or Epistles (Romans to Jude, 21 books) and Prophecy (Revelation). The Gospels tell of Jesus; Acts tells of the early Church; the Epistles teach Christians how to live.", "Groups of NT books", ["Gospels: 4 books", "History: Acts", "Epistles: 21 books", "Prophecy: Revelation"]),
  ("The Epistles include Paul's letters, such as Romans and Galatians, and general letters such as James, 1 Peter and 1 John. Knowing the divisions helps us find texts quickly, and the Bible's teaching gives us wisdom for reflection and for living faithfully every day.", "Using the divisions", ["Paul's letters: Romans to Philemon", "general letters: Hebrews to Jude", "find texts quickly", "reflect and live by the Bible"]),
  [("sort", "Which group of the New Testament?", [("g", "Gospels"), ("e", "Epistles"), ("o", "Other")], [("John", "g"), ("Romans", "e"), ("Acts", "o"), ("James", "e"), ("Luke", "g"), ("Revelation", "o")]), ("act", "Memorise", "Recite the books of the New Testament in order.", ["Learn in groups of five.", "Recite with a partner.", "Test each other.", "Recite to the class."])],
  "How are New Testament books grouped?", ["<b>Gospels</b>: Matthew, Mark, Luke, John.", "<b>Acts</b>: the early Church.", "<b>Epistles</b>: letters teaching Christian living.", "<b>Revelation</b>: prophecy."],
  ("Name the four Gospels. (4 marks)", "Matthew, Mark, Luke and John."),
  [("m", "The Gospels are:", "four", ["three", "ten", "twenty-one"]), ("m", "The last book of the Bible is:", "Revelation", ["Acts", "Jude", "Genesis"]), ("t", "Acts tells about the early Church.", True)])
]
GAME = [("A main division of the Bible", "Testament"), ("The first five books of the Bible", "Pentateuch"), ("A letter in the New Testament", "epistle"), ("Good news about Jesus", "gospel")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
