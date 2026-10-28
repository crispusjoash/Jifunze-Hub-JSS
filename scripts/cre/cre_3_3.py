"""CRE Grade 9: 3.3 Parable on Prayer: A Friend at Midnight"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-3", "Parable on Prayer: A Friend at Midnight"
KIQ = ["Why should we pray persistently?", "How does the parable of a friend at midnight guide our prayer life?"]
OUT = [("a", "Elaborate the parable of a friend at midnight"), ("b", "Interpret lessons learnt from the parable for day-to-day life"), ("c", "Appreciate prayer as a way of speaking to God")]
GLOSS = [("Parable", "A short story with a hidden spiritual meaning told by Jesus."), ("Prayer", "Talking and listening to God."), ("Persistence", "Not giving up; continuing to ask."), ("Boldness", "Confidence and courage."), ("Hospitality", "Welcoming and caring for guests."), ("Petition", "A request made to God."), ("Intercession", "Praying for others."), ("Holy Spirit", "God's Spirit, the gift to those who ask.")]

T = [
 dict(name="The Parable of a Friend at Midnight",
  beats=[("A parable is a short story with a spiritual meaning. In Luke 11:5-8 Jesus told of a man who had a visitor arriving at midnight, but had no bread to give. He went to his friend and asked for three loaves. The friend, already in bed with his children, at first refused to get up.", "The story", ["a guest arrives at midnight", "no bread to give", "he asks his friend for three loaves", "the friend refuses at first"]),
         ("But because of the man's boldness and persistence, the friend got up and gave him as much as he needed. Jesus used the story to teach about prayer. If a friend will respond to persistence, how much more will God, our loving Father, answer us?", "The outcome", ["boldness and persistence", "the friend gave him what he needed", "God is a loving Father", "how much more will God answer"])],
  prac=[("order", "Put the parable in order", ["A visitor arrives at midnight", "The man has no bread", "He asks his friend for three loaves", "The friend refuses", "Because of his persistence, the friend gives him bread"]),
        ("act", "Role play", "Role-play the parable of a friend at midnight.", ["Read Luke 11:5-8.", "Choose roles.", "Act the story.", "Say what it teaches."])],
  rev=("ol", "What happens in the parable of a friend at midnight?", ["A <b>visitor</b> comes at midnight; the man has <b>no bread</b>.", "He asks his <b>friend</b> for three loaves.", "The friend refuses, but gives because of his <b>persistence</b> (Luke 11:5-8)."], True),
  ex=("How many loaves did the man ask for? (1 mark)", "Three."),
  quiz=[("m", "The parable is found in:", "Luke 11", ["Genesis 1", "Acts 2", "John 3"]), ("m", "The friend gave because of the man's:", "persistence", ["anger", "money", "fear"]), ("t", "A parable has a spiritual meaning.", True)]),
 dict(name="Lessons on Prayer",
  beats=[("Jesus continued: Ask and it will be given to you; seek and you will find; knock and the door will be opened (Luke 11:9-10). We should pray with persistence and faith. A father would not give his child a snake for a fish; God gives good gifts, especially the Holy Spirit, to those who ask (Luke 11:11-13).", "Ask, seek, knock"	, ["ask, seek, knock", "pray with persistence", "God gives good gifts", "He gives the Holy Spirit"]),
         ("Lessons: pray regularly, do not give up, pray with faith, pray also for others' needs (the man asked for a friend), and trust that God knows what is best. Sometimes the answer is yes, no or wait. Keep a prayer journal and share how you have prayed persistently for something.", "Lessons"	, ["pray regularly; do not give up", "pray for others", "answers: yes, no or wait", "keep a prayer journal"])],
  prac=[("match", "Match the action to its meaning", [("Ask", "Make your request known"), ("Seek", "Look for God's will"), ("Knock", "Keep coming to God in prayer"), ("Persist", "Do not give up")]),
        ("act", "Prayer journal", "Start a prayer journal.", ["Write three requests.", "Write three thanks.", "Pray for others.", "Record answers over time."])],
  rev=("ul", "Why should we pray persistently?", ["Jesus said <b>ask, seek, knock</b> (Luke 11:9-10).", "God is a loving <b>Father</b> who gives good gifts.", "Pray <b>regularly</b> and do not give up."], True),
  ex=("Give a lesson on prayer from the parable. (1 mark)", "Be persistent in prayer."),
  quiz=[("m", "Ask, seek and knock teach us to:", "pray persistently", ["stop praying", "pray once", "pray to idols"]), ("m", "God gives the Holy Spirit to those who:", "ask", ["boast", "sleep", "complain"]), ("t", "God sometimes answers wait.", True)]),
 dict(name="Prayer: Speaking to God",
  beats=[("Prayer is speaking to God and listening to Him. It includes praise, thanks, confession, requests for ourselves (petition) and for others (intercession). Jesus taught the Lord's Prayer as a model (Luke 11:1-4): honour God's name, ask for daily bread, forgiveness and protection from temptation.", "What prayer is"	, ["talking and listening to God", "praise, thanks, confession", "petition and intercession", "the Lord's Prayer is a model"]),
         ("We can pray anywhere and at any time: alone, in groups, in church. Make prayer a habit, pray with faith, in Jesus' name, and listen. Prayer strengthens our relationship with God, gives peace, guidance and courage. Appreciate prayer by composing a prayer or a song about it.", "Making prayer a habit"	, ["anywhere, anytime", "pray with faith", "gives peace and guidance", "compose a prayer or song"])],
  prac=[("sort", "What type of prayer is it?", [("p", "Praise"), ("t", "Thanks"), ("r", "Request")], [("You are great, Lord", "p"), ("Thank you for my food", "t"), ("Please heal my friend", "r"), ("Holy is your name", "p"), ("Thank you for my family", "t"), ("Give us today our daily bread", "r")]),
        ("act", "Compose a prayer", "Compose a prayer or song about prayer.", ["Include praise, thanks and a request.", "Write four lines.", "Pray or sing it.", "Share."])],
  rev=("ul", "How does the parable guide our prayer life?", ["Prayer is <b>speaking to God</b> and listening.", "Include praise, thanks, <b>petition</b> and intercession.", "The <b>Lord's Prayer</b> is a model."], True),
  ex=("Define prayer. (1 mark)", "Talking and listening to God."),
  quiz=[("m", "Praying for others is called:", "intercession", ["petition", "praise", "sacrifice"]), ("m", "Jesus taught the:", "Lord's Prayer", ["Ten Commandments", "Sermon only", "Creed"]), ("t", "We can pray anywhere.", True)]),
]
GAME = [("A story Jesus told with a spiritual meaning", "parable"), ("Talking and listening to God", "prayer"), ("Not giving up; continuing to ask", "persistence"), ("Praying for others", "intercession")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
