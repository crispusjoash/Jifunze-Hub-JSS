"""HRE Grade 7: 5.1 Concepts of Yog"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Concepts of Yog"
KIQ = ["How is Yog beneficial in developing life skills?", "Why is Yog significant in spiritual nourishment?"]
OUT = [("a", "Explore the meaning of Yog and its three concepts"), ("b", "Distinguish Bhakti, Jnana and Karma Yog"), ("c", "Illustrate circumstances where Yog applies in daily life"), ("d", "Acknowledge the role of Yog in spiritual growth")]
GLOSS = [("Yog", "A path that joins the person with God or with the highest goodness."), ("Bhakti", "Devotion and love for God."), ("Jnana", "Knowledge and wisdom."), ("Karma", "Action; selfless duty."), ("Satsang", "Gathering to learn and discuss the truth."),
         ("Meditation", "Quietly focusing the mind.")]
T = [
 dict(name="Meaning and Three Concepts of Yog",
  beats=[("The word Yog means to join or unite. In religious teaching it is a path that joins a person with God or with the highest goodness. Yog also trains the body, mind and heart. It helps a learner to stay calm, to concentrate and to behave well, which are important life skills.", "What is Yog?", ["To join or unite", "A path to God", "Trains body and mind", "Builds life skills"]),
         ("The Bhagavad Gita teaches three main paths: Bhakti Yog (devotion), Jnana Yog (knowledge) and Karma Yog (action). They are not rivals. Different people may feel more drawn to one path, but a balanced person combines all three.", "Three Paths", ["Bhakti: devotion", "Jnana: knowledge", "Karma: action", "Used together"])],
  prac=[("match", "Match the Yog to its meaning", [("Bhakti Yog", "Path of devotion"), ("Jnana Yog", "Path of knowledge"), ("Karma Yog", "Path of action"), ("Yog", "To join or unite")]), ("act", "Research", "Find the meaning of Yog and the three paths from a resource person or library.", ["Prepare questions.", "Take notes.", "Tabulate the three paths.", "Present."])],
  rev=("ul", "Yog", ["<b>Yog</b> means to join or unite.", "It trains <b>body, mind and heart</b>.", "Three paths: <b>Bhakti, Jnana, Karma</b>.", "A balanced person uses <b>all three</b>."], True),
  ex=("Name the three paths of Yog studied. (3 marks)", "Bhakti Yog, Jnana Yog and Karma Yog."),
  quiz=[("m", "Yog means to:", "join or unite", ["fight", "sleep", "sell"]), ("m", "Jnana Yog is the path of:", "knowledge", ["action", "devotion", "wealth"]), ("t", "The three paths are enemies of each other.", False)]),
 dict(name="Bhakti, Jnana and Karma Yog Distinguished",
  beats=[("Bhakti Yog is the path of devotion and love. A devotee prays, sings, chants the name of God and trusts in God. Jnana Yog is the path of knowledge. A seeker studies the Scriptures, asks questions and reflects to understand what is true and lasting. Karma Yog is the path of selfless action: doing one's duty well without expecting rewards.", "Differences", ["Bhakti: love and prayer", "Jnana: study and reflection", "Karma: selfless service", "Different ways, same goal"]),
         ("Here is how to tell them apart. Singing a hymn with love is Bhakti. Studying a Scripture and asking what it means is Jnana. Cleaning the compound for the community without payment is Karma. Each path helps to spiritual growth in its own way.", "Examples", ["Singing a hymn: Bhakti", "Studying a text: Jnana", "Selfless cleaning: Karma", "All lead to growth"])],
  prac=[("sort", "Which Yog is this?", [("b", "Bhakti"), ("j", "Jnana"), ("k", "Karma")], [("Chanting the name of God lovingly", "b"), ("Studying a Scripture and reflecting", "j"), ("Volunteering to clean the community", "k"), ("Singing devotional songs", "b"), ("Asking deep questions of a teacher", "j")]), ("act", "Tabulate", "Make a table of the three paths with an example of each.", ["Draw a table.", "Write the path.", "Write an example.", "Share."])],
  rev=("tb", "Compare the three Yogs", ["Yog", "Focus", "Example"], [["Bhakti", "Devotion", "Prayer and chanting"], ["Jnana", "Knowledge", "Studying Scripture"], ["Karma", "Action", "Selfless service"]]),
  ex=("Distinguish Bhakti Yog from Karma Yog. (2 marks)", "Bhakti Yog is the path of devotion and love; Karma Yog is the path of selfless action."),
  quiz=[("m", "Selfless service is:", "Karma Yog", ["Bhakti Yog", "Jnana Yog", "none"]), ("m", "Studying Scripture with reflection is:", "Jnana Yog", ["Karma Yog", "Bhakti Yog", "none"]), ("t", "Chanting with love is Bhakti Yog.", True)]),
 dict(name="Yog in Daily Life",
  beats=[("We can use Yog every day. When a learner is worried before a test, calm breathing and prayer (Bhakti) bring peace. When a learner does not understand something, study and questions (Jnana) help. When there is work to do at home or school, doing it cheerfully without expecting praise (Karma) is Yog.", "Everyday Yog", ["Before a test: calm and pray", "Not understanding: study", "Duties: do cheerfully", "Practise daily"]),
         ("Yog also teaches patience, honesty, self-control and helping others. Joining charity activities, such as sharing food or cleaning a public area, practises Karma Yog, while kind speech and prayer practise Bhakti. Make a presentation that shows the situations where Yog helps.", "Situations", ["Patience", "Honesty and self-control", "Charity", "Kind words and prayer"])],
  prac=[("scen", "Worried before an exam", "You are worried about an exam. How might Yog help?", ("Breathe calmly, pray and study steadily", "Good: this uses calm, devotion and knowledge."), [("Skip studying", "No: this does not help."), ("Cheat", "No: this breaks honesty.")]), ("act", "Present", "Present three situations in daily life where Yog helps.", ["Choose three situations.", "Name the path.", "Explain how it helps.", "Present."])],
  rev=("ul", "Using Yog", ["Calm and prayer: <b>Bhakti</b>.", "Study and questions: <b>Jnana</b>.", "Selfless duty: <b>Karma</b>.", "Yog builds <b>patience, honesty, self-control</b>."], True),
  ex=("Give one situation where Karma Yog is used. (1 mark)", "Cleaning the school or helping the needy without expecting a reward."),
  quiz=[("m", "Doing a duty cheerfully without expecting praise is:", "Karma Yog", ["Jnana Yog", "pride", "laziness"]), ("t", "Yog helps with life skills like patience.", True), ("t", "Yog is only for adults.", False)]),
 dict(name="Yog and Spiritual Growth",
  beats=[("Yog helps spiritual growth because it trains the mind to be quiet and turns attention to what is good and lasting. Through devotion we grow in love, through knowledge in wisdom, and through action in service. A person who practises Yog finds peace, self-control and strength in difficulty.", "Growth", ["Love through devotion", "Wisdom through knowledge", "Service through action", "Peace and strength"]),
         ("Spiritual growth also happens in the community. Charitable activities, such as feeding the hungry or caring for the elderly, practise all three paths. Learners can recite a Yog concept with parents or a teacher and join in such activities. Acknowledge that Yog nourishes the spirit.", "Community", ["Charity and service", "Recite with elders", "Practise together", "Nourishes the spirit"])],
  prac=[("sort", "Does it help spiritual growth?", [("y", "Yes"), ("n", "No")], [("Daily prayer or meditation", "y"), ("Helping the elderly", "y"), ("Gossiping", "n"), ("Studying Scripture", "y")]), ("act", "Reflect", "Write one thing you will do each week to grow spiritually.", ["Choose a path.", "Write the action.", "Do it.", "Report."])],
  rev=("ul", "Yog and the spirit", ["Devotion grows <b>love</b>.", "Knowledge grows <b>wisdom</b>.", "Action grows <b>service</b>.", "Yog gives <b>peace and strength</b>."], True),
  ex=("How does Yog help spiritual growth? (2 marks)", "It trains the mind, grows love, wisdom and service, and brings peace."),
  quiz=[("m", "Karma Yog grows:", "service", ["pride", "fear", "wealth"]), ("t", "Charity can practise Yog.", True), ("t", "Yog gives peace and strength.", True)])
]
GAME = [("To join or unite", "yog"), ("Path of devotion", "bhakti yog"), ("Path of knowledge", "jnana yog"), ("Path of selfless action", "karma yog")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
