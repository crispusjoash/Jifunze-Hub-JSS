"""CRE Grade 9: 3.4 Nicodemus' Encounter with Jesus Christ"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-4", "Nicodemus' Encounter with Jesus Christ"
KIQ = ["What does it mean to be born again?", "How is the bronze serpent related to the mission of Jesus?"]
OUT = [("a", "Explain Nicodemus' encounter with Jesus Christ"), ("b", "Relate the significance of the bronze serpent to the mission of Jesus Christ"), ("c", "Deduce lessons from John 3:5-7 for the life of a Christian")]
GLOSS = [("Pharisee", "A member of a strict Jewish religious group."), ("Sanhedrin", "The Jewish council of leaders."), ("Born again", "Receiving new spiritual life through the Holy Spirit."), ("Conversion", "A change of heart and life towards God."), ("Bronze serpent", "A snake of bronze Moses lifted up to heal the Israelites."), ("Salvation", "Being saved from sin and given eternal life."), ("Baptism", "A rite of washing with water as a sign of new life."), ("Eternal life", "Life with God that never ends.")]

T = [
 dict(name="Nicodemus Meets Jesus",
  beats=[("Nicodemus was a Pharisee and a member of the Jewish ruling council, the Sanhedrin. He came to Jesus at night, perhaps for fear of others, and said, Rabbi, we know you are a teacher who has come from God, for no one could perform the signs you are doing if God were not with him (John 3:1-2).", "Nicodemus"	, ["a Pharisee and a ruler", "came to Jesus at night", "Rabbi, you come from God", "signs show God is with Him"]),
         ("Jesus said, No one can see the kingdom of God unless they are born again. Nicodemus asked how a grown man can enter his mother's womb again. Jesus explained that one must be born of water and the Spirit, for the Spirit gives birth to spirit (John 3:3-8). Nicodemus asked, How can this be?", "Born again"	, ["no one sees the kingdom unless born again", "born of water and the Spirit", "the Spirit gives new life", "Nicodemus is puzzled"])],
  prac=[("order", "Put the encounter in order", ["Nicodemus came to Jesus at night", "He praised Jesus as a teacher from God", "Jesus said he must be born again", "Nicodemus asked how this can be", "Jesus explained born of water and the Spirit"]),
        ("act", "Role play", "Role-play Nicodemus' encounter with Jesus.", ["Read John 3:1-16.", "Choose roles.", "Act the conversation.", "Discuss being born again."])],
  rev=("ul", "What does it mean to be born again?", ["To be born of <b>water and the Spirit</b> (John 3:5).", "To receive <b>new spiritual life</b>.", "It is needed to <b>see the kingdom of God</b>."], True),
  ex=("Who was Nicodemus? (2 marks)", "A Pharisee and a member of the Sanhedrin."),
  quiz=[("m", "Nicodemus came to Jesus:", "at night", ["at noon", "at dawn", "in the market"]), ("m", "Nicodemus was a:", "Pharisee", ["tax collector", "fisherman", "soldier"]), ("t", "Jesus said one must be born again.", True)]),
 dict(name="The Bronze Serpent and Jesus' Mission",
  beats=[("Jesus compared Himself to the bronze serpent: Just as Moses lifted up the snake in the wilderness, so the Son of Man must be lifted up, that everyone who believes may have eternal life (John 3:14-15). In Numbers 21:4-9, Israel complained and was bitten by snakes; those who looked at the bronze snake lived.", "Moses' serpent"	, ["Israel complained and was bitten", "Moses lifted up a bronze serpent", "those who looked lived", "John 3:14-15"]),
         ("The serpent pointed to Jesus. He would be lifted up on the cross, and all who look to Him in faith are saved from the death of sin. Jesus' mission was to give life, heal and save (Luke 19:10; Acts 10:38). John 3:16: For God so loved the world that He gave His one and only Son, that whoever believes in Him shall not perish but have eternal life.", "Fulfilled in Jesus"	, ["Jesus lifted up on the cross", "look to Him in faith", "His mission: to save", "John 3:16"])],
  prac=[("match", "Match the bronze serpent to Jesus", [("Moses lifted the serpent", "Jesus lifted on the cross"), ("Look and live", "Believe and have eternal life"), ("Bitten by snakes", "Perishing in sin"), ("Healing in the wilderness", "Salvation through Jesus")]),
        ("act", "Memorise John 3:16", "Memorise and explain John 3:16.", ["Read John 3:16 aloud.", "Write it in your own words.", "Say who loved, whom and why.", "Recite it."])],
  rev=("ul", "How is the bronze serpent related to the mission of Jesus?", ["Looking at the serpent healed (Numbers 21:4-9).", "Jesus was <b>lifted up</b> on the cross (John 3:14-15).", "Whoever <b>believes</b> has <b>eternal life</b> (John 3:16)."], True),
  ex=("Quote John 3:16 in your own words. (2 marks)", "God loved the world so much that He gave His Son so that all who believe may have eternal life."),
  quiz=[("m", "Moses lifted up a:", "bronze serpent", ["golden calf", "staff only", "lamb"]), ("m", "John 3:16 says God:", "so loved the world", ["hated sin only", "built a temple", "sent angels"]), ("t", "The serpent pointed to Jesus on the cross.", True)]),
 dict(name="Lessons for Christian Life",
  beats=[("Lessons from John 3:5-7. A Christian must be born again: have a change of heart, believe in Jesus, repent and be baptised, and live by the Spirit. Being religious is not enough; Nicodemus was a religious leader but needed new birth. The Holy Spirit changes our character.", "Born again today"	, ["change of heart", "believe, repent, baptism", "religion is not enough", "the Spirit changes us"]),
         ("Nicodemus later defended Jesus before the Pharisees (John 7:50-51) and helped to bury Him (John 19:39). He grew in faith. We too should seek Jesus honestly, ask questions, learn from the Bible, be willing to change, and show our faith openly. Sing a song about conversion.", "Growing in faith"	, ["defended Jesus in John 7", "helped bury Him in John 19", "seek honestly and change", "show your faith openly"])],
  prac=[("sort", "Is it a sign of being born again?", [("y", "Sign"), ("n", "Not a sign")], [("A changed life", "y"), ("Only attending church", "n"), ("Believing in Jesus", "y"), ("Keeping sin", "n"), ("Living by the Spirit", "y")]),
        ("act", "Conversion song", "Sing or write a song about conversion.", ["Choose a tune.", "Write four lines on new life.", "Sing it.", "Share what it means."])],
  rev=("ul", "What lessons do we learn from Nicodemus?", ["We must be <b>born again</b> by the Spirit.", "Seek Jesus <b>honestly</b> and be willing to change.", "Show our <b>faith</b> openly as Nicodemus did (John 19:39)."], True),
  ex=("State one lesson from Nicodemus. (1 mark)", "We must be born again."),
  quiz=[("m", "Nicodemus helped to bury:", "Jesus", ["Moses", "John", "Peter"]), ("m", "Born again needs the work of the:", "Holy Spirit", ["priests", "king", "army"]), ("t", "Being religious is not enough without new birth.", True)]),
]
GAME = [("A strict Jewish religious group member", "pharisee"), ("Receiving new spiritual life", "born again"), ("Being saved from sin", "salvation"), ("A change of heart and life", "conversion")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
