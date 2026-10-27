"""HRE Grade 9: 4.1 Rituals and Protocols"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Rituals and Protocols"
KIQ = ["Why is it important to observe rituals and protocols during religious activities?", "How does participation in rituals help one to be spiritually grounded?"]
OUT = [("a", "Enumerate common rituals and protocols during religious practices"), ("b", "Describe rituals and protocols performed during religious activities"), ("c", "Model the mandatory religious etiquette")]
GLOSS = [("Ritual", "A set of actions performed in a religious ceremony."), ("Protocol", "The proper rules of conduct to follow."), ("Etiquette", "Polite and respectful behaviour."), ("Akhand Path", "A continuous, uninterrupted reading of the Guru Granth Sahib over about 48 hours."), ("Akhand Ramayan Path", "A continuous recitation of the Ramayan."),
         ("Kalpa Sutra", "A sacred Jain text recited at the festival of Paryushan."), ("Katha", "A sacred discourse or storytelling of scriptures."), ("Prasad", "Blessed food shared after worship.")]

T = [
 dict(name="Common Rituals and Protocols",
  beats=[("Every religion has rituals, which are sets of actions in worship, and protocols, which are the rules of proper conduct. They help worshippers to focus, show respect and keep tradition. Common rituals include prayer and recitation, offering and sharing blessed food, lighting a lamp, and listening to scripture.", "Rituals"	, ["prayer and recitation", "offerings and prasad", "lighting a lamp", "listening to scripture"]),
         ("Common protocols include removing shoes before entering a place of worship, covering the head where required, washing hands and feet, sitting in an orderly way, keeping silent or speaking softly, switching off phones, and showing respect to the scripture and the priests or elders.", "Protocols"	, ["remove shoes", "cover the head where required", "wash hands and feet", "silence, no phones"])],
  prac=[("sort", "Is it a ritual or a protocol?", [("r", "Ritual"), ("p", "Protocol")], [("Reciting scripture", "r"), ("Removing shoes", "p"), ("Lighting a lamp", "r"), ("Switching off phones", "p"), ("Sharing prasad", "r"), ("Sitting quietly", "p")]),
        ("act", "Compare faiths", "Share what rituals you know in different faiths.", ["List rituals in your faith.", "Ask friends about theirs.", "Find similarities.", "Present."])],
  rev=("ul", "Why is it important to observe rituals and protocols during religious activities?", ["<b>Rituals</b> are actions of worship.", "<b>Protocols</b> are rules of respectful conduct.", "They help us focus, show <b>respect</b> and keep tradition."], True),
  ex=("Give two common protocols in places of worship. (2 marks)", "Removing shoes and keeping silent."),
  quiz=[("m", "A protocol is a:", "rule of proper conduct", ["song", "meal", "journey"]), ("m", "Before entering a place of worship we often:", "remove our shoes", ["run", "shout", "eat"]), ("t", "Rituals help worshippers to focus.", True)]),
 dict(name="Akhand Path, Akhand Ramayan Path, Kalpa Sutra and Katha",
  beats=[("Akhand Ramayan Path is a continuous recitation of the Ramayan by relays of readers, held at homes and temples. The Akhand Path is a continuous reading of the Guru Granth Sahib from beginning to end in about 48 hours, with readers taking turns. Both bring families together in devotion.", "Continuous recitations"	, ["Akhand Ramayan Path", "Akhand Path of Guru Granth Sahib", "relays of readers", "bring families together"]),
         ("The Kalpa Sutra is a sacred Jain text read aloud during the festival of Paryushan, telling the lives of the Tirthankars. Katha is the telling and explaining of scriptural stories by a learned person to a gathering. Participants sit quietly, listen with respect and reflect. These rituals strengthen faith and community.", "Kalpa Sutra and Katha"	, ["Kalpa Sutra at Paryushan", "lives of the Tirthankars", "Katha: scriptural storytelling", "listen with respect"])],
  prac=[("match", "Match the ritual to its tradition or meaning", [("Akhand Ramayan Path", "Continuous recitation of the Ramayan"), ("Akhand Path", "Continuous reading of the Guru Granth Sahib"), ("Kalpa Sutra recitation", "Jain reading at Paryushan"), ("Katha", "Telling and explaining scriptural stories")]),
        ("act", "Visit and report", "Visit a place of worship or watch a video of a ritual.", ["Note what happens.", "Note the protocols.", "Write a short report.", "Share with the class."])],
  rev=("tb", "How does participation in rituals help one to be spiritually grounded?", ["Ritual", "Description"], [["Akhand Ramayan Path", "Continuous recitation of the Ramayan"], ["Akhand Path", "Continuous reading of the Guru Granth Sahib"], ["Kalpa Sutra", "Jain text read at Paryushan"], ["Katha", "Storytelling of scripture"]], True),
  ex=("Which text is read at Paryushan? (1 mark)", "The Kalpa Sutra."),
  quiz=[("m", "The Akhand Path is a continuous reading of the:", "Guru Granth Sahib", ["Torah", "Quran", "Dhammapada"]), ("m", "Katha is:", "storytelling of scripture", ["a dance", "a game", "a market"]), ("t", "Readers take turns in the Akhand Path.", True)]),
 dict(name="Religious Etiquette",
  beats=[("Religious etiquette is respectful behaviour in places of worship. Dress modestly, greet others politely, arrive on time, remove shoes and cover the head where required, sit as directed, keep silence during prayers and do not point your feet at the scripture. Never disturb the worship.", "Mandatory etiquette"	, ["dress modestly", "arrive on time", "shoes off, head covered where required", "do not point your feet at the scripture"]),
         ("Respect other faiths too. If you visit a place of worship of another faith, ask beforehand what is expected, follow the protocols, and do not mock. Recite poems and share experiences about rituals, and model good etiquette at school events. Respect builds understanding between the four faiths.", "Respect for all"	, ["ask what is expected", "follow the protocols", "do not mock", "model good etiquette"])],
  prac=[("sort", "Is it good etiquette?", [("g", "Good etiquette"), ("b", "Poor etiquette")], [("Arriving on time", "g"), ("Talking loudly during prayer", "b"), ("Removing shoes", "g"), ("Pointing your feet at the scripture", "b"), ("Asking before taking photos", "g")]),
        ("act", "Role play", "Role-play a visit to a place of worship.", ["Choose a place of worship.", "Show correct etiquette.", "Show poor etiquette.", "Discuss the difference."])],
  rev=("ul", "Why is religious etiquette important?", ["It shows <b>respect</b> for God and others.", "Dress modestly, arrive on time, <b>keep silent</b> in prayer.", "Respect <b>other faiths</b> when visiting."], True),
  ex=("Give two rules of religious etiquette. (2 marks)", "Dress modestly and keep silent during prayers."),
  quiz=[("m", "Good etiquette includes:", "arriving on time", ["shouting", "eating in prayer", "mocking"]), ("m", "When visiting another faith we should:", "follow their protocols", ["mock them", "ignore the rules", "argue"]), ("t", "Respect builds understanding between faiths.", True)]),
]
GAME = [("A set of actions in a ceremony", "ritual"), ("Polite and respectful behaviour", "etiquette"), ("Blessed food shared after worship", "prasad"), ("Scriptural storytelling", "katha")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
