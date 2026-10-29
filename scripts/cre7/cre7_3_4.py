"""CRE Grade 7: 3.4 Leadership in Israel: Moses"""
from c7 import *

ID, TITLE = "3-4", "Leadership in Israel: Moses"
KIQ = ["Why was leadership in Israel important?", "What qualities should a good leader have?"]
OUT = [("a", "Describe how God prepared Moses for leadership"), ("b", "Identify the roles played by Moses during the Exodus"), ("c", "Outline leadership qualities to emulate from Moses, apply them in daily life and choose leaders of integrity for the good of society")]
GLOSS = [("Leader", "A person who guides and directs others."), ("Exodus", "The Israelites' departure from slavery in Egypt."), ("Covenant", "A sacred agreement between God and His people."), ("Integrity", "Honesty and strong moral principles."), ("Plagues", "Disasters sent on Egypt before Pharaoh let Israel go."), ("Humility", "Not being proud; thinking of others first.")]
T = [
 tp("God Prepares Moses",
  ("Moses was born to Hebrew parents in Egypt when Pharaoh ordered baby boys to be killed. His mother hid him and later placed him in a basket on the river. Pharaoh's daughter found him and he grew up in the palace, learning Egypt's education and skills (Exodus 2:1-10).", "Early life", ["born in Egypt as a Hebrew", "saved from Pharaoh's order", "raised in the palace", "learned Egypt's skills"]),
  ("Moses fled to Midian after killing an Egyptian and became a shepherd, learning patience and the desert. At the burning bush God called him to lead Israel out of Egypt (Exodus 3). God gave him signs and made Aaron his helper (Exodus 4:10-17).", "Called by God", ["fled to Midian", "became a shepherd", "called at the burning bush", "Aaron was his helper"]),
  [("order", "Order the events in Moses' preparation", ["Born in Egypt", "Hidden in a basket", "Raised in Pharaoh's palace", "Fled to Midian", "Called at the burning bush"]), ("act", "Discuss", "Discuss how each stage of Moses' life prepared him to lead.", ["List the stages.", "Say what he learnt.", "Note how it helped.", "Present."])],
  "How did God prepare Moses?", ["Moses was <b>saved</b> as a baby (Exodus 2).", "He learnt skills in <b>Pharaoh's palace</b>.", "He became a <b>shepherd</b> in Midian.", "God <b>called</b> him at the burning bush (Exodus 3)."],
  ("State two ways God prepared Moses for leadership. (2 marks)", "He was educated in Pharaoh's palace and trained as a shepherd in Midian."),
  [("m", "God called Moses through:", "a burning bush", ["a flood", "a dream of Pharaoh", "an angel in a temple"]), ("m", "Moses' helper was:", "Aaron", ["Joshua", "Caleb", "Jethro"]), ("t", "Moses spent years in Midian as a shepherd.", True)]),
 tp("Roles of Moses in the Exodus",
  ("Moses went to Pharaoh with Aaron to ask him to let Israel go. He announced the plagues and, after the tenth plague, led the Israelites out of Egypt at the first Passover (Exodus 5 to 12). God used him to part the Red Sea (Exodus 14).", "Leading out of Egypt", ["asked Pharaoh to let Israel go", "announced the plagues", "led the Passover", "crossed the Red Sea"]),
  ("In the wilderness, Moses was a leader, prophet, judge and intercessor. He prayed for the people, settled disputes, received the Ten Commandments at Mount Sinai (Exodus 19 to 20), led them in worship, and taught the law (Exodus 18, 20, Deuteronomy).", "In the wilderness", ["prayed for the people", "settled disputes (Exodus 18)", "received the Ten Commandments", "taught the law"]),
  [("match", "Match the role to the event", [("Deliverer", "Led Israel out of Egypt"), ("Lawgiver", "Received the Ten Commandments"), ("Judge", "Settled disputes"), ("Intercessor", "Prayed for the people")]), ("act", "Read", "Read Exodus 12, 14 and 20 and note what Moses did.", ["Read each chapter.", "List Moses' actions.", "Make short notes.", "Present."])],
  "What roles did Moses play?", ["<b>Deliverer</b>: led Israel out of Egypt.", "<b>Lawgiver</b>: received the Ten Commandments.", "<b>Judge</b> and <b>teacher</b> of the law.", "<b>Intercessor</b>: prayed for the people."],
  ("State two roles played by Moses during the Exodus. (2 marks)", "He led Israel out of Egypt and received the Ten Commandments."),
  [("m", "Moses received the Ten Commandments at:", "Mount Sinai", ["Mount Carmel", "Jordan", "Jericho"]), ("m", "The Exodus was the:", "departure from slavery in Egypt", ["building of the temple", "return from exile", "birth of Jesus"]), ("t", "Moses prayed for the Israelites.", True)]),
 tp("Leadership Qualities from Moses",
  ("Moses showed humility (Numbers 12:3), obedience to God, courage in facing Pharaoh, patience with a complaining people, faith in God, concern for his people and willingness to listen to advice, as when Jethro advised him to share leadership (Exodus 18).", "Qualities of Moses", ["humble", "obedient to God", "courageous", "patient and listens to advice"]),
  ("Today we can show these qualities as class prefects, club leaders and team captains: serve others, be honest, listen, delegate duties, pray and trust God. We should also choose leaders of integrity who are honest, fair and hardworking, for the good of society.", "Applying them today", ["serve others", "be honest and fair", "listen and delegate", "choose leaders of integrity"]),
  [("sort", "Is it a quality of a good leader?", [("y", "Good leader"), ("n", "Poor leader")], [("Humility", "y"), ("Corruption", "n"), ("Listening to advice", "y"), ("Pride and selfishness", "n"), ("Honesty", "y")]), ("act", "Journal", "Write on a leader you admire and the qualities they show.", ["Name the leader.", "List three qualities.", "Compare with Moses.", "Share one quality you will copy."])],
  "What can we learn from Moses?", ["He was <b>humble</b> and <b>obedient</b> to God.", "He was <b>courageous</b> and <b>patient</b>.", "He <b>listened to advice</b> (Exodus 18).", "Choose leaders of <b>integrity</b>."],
  ("State two leadership qualities of Moses. (2 marks)", "Humility and courage."),
  [("m", "Numbers 12:3 describes Moses as very:", "humble", ["proud", "angry", "rich"]), ("m", "A leader of integrity is:", "honest and fair", ["corrupt", "lazy", "selfish"]), ("t", "A good leader listens to advice.", True)])
]
GAME = [("A person who guides others", "leader"), ("Leaving slavery in Egypt", "Exodus"), ("A sacred agreement between God and His people", "covenant"), ("Honesty and strong moral principles", "integrity")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
