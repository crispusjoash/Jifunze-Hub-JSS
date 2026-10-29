"""HRE Grade 7: 6.1 Religious Ceremonies"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Religious Ceremonies"
KIQ = ["Why are religious ceremonies significant in modern society?", "How do religious ceremonies contribute to the purification of mind, body and soul?"]
OUT = [("a", "Examine the Birth Ceremony (Jatkaram)"), ("b", "Examine the Naming Ceremony (Naamkaran)"), ("c", "Examine the Sikh naming ceremony"), ("d", "Examine the turban tying ceremony (Dastar Bandhan) and appreciate ceremonies")]
GLOSS = [("Sanskaar", "A rite of passage that marks an important stage of life."), ("Jatkaram", "The Hindu birth ceremony."), ("Naamkaran", "The Hindu naming ceremony."), ("Dastar Bandhan", "The Sikh turban tying ceremony."), ("Hukamnama", "The hymn from the Guru Granth Sahib read as the day's guidance."),
         ("Karah Prasad", "Sacred pudding shared at the gurdwara.")]
T = [
 dict(name="Birth Ceremony (Jatkaram)",
  beats=[("Jatkaram is the Sanatan or Vedic birth ceremony, performed soon after a baby is born. The family thanks God for the gift of life and prays for the baby's health, long life and good character. Mantras are recited and the baby is welcomed to the family and community. In some families a sacred sign such as Om is traced, and honey and ghee are given in a small symbolic taste.", "Jatkaram", ["After a baby is born", "Thanks to God", "Mantras and blessings", "Welcome to the family"]),
         ("The ceremony shows that a child is a gift and that the whole community shares in caring for it. Parents promise to bring the child up well. Relatives visit, bring gifts and bless the baby. It teaches gratitude, responsibility and joy in new life.", "Meaning", ["A child is a gift", "Parents promise care", "Relatives bless", "Gratitude and joy"])],
  prac=[("sort", "Is it part of Jatkaram?", [("y", "Yes"), ("n", "No")], [("Thanking God for the baby", "y"), ("Mantras and blessings", "y"), ("A graduation party", "n"), ("Welcoming the baby", "y")]), ("act", "Audio-visual", "Watch a clip or listen to an account of Jatkaram and tell your class what you learned.", ["Watch or listen.", "Note the steps.", "List the meanings.", "Present."])],
  rev=("ul", "Jatkaram", ["The <b>Hindu birth ceremony</b>.", "Thanks for the gift of <b>life</b>.", "Prayers for <b>health and good character</b>.", "Welcomes the baby to the <b>community</b>."], True),
  ex=("What is Jatkaram? (1 mark)", "The Sanatan or Vedic birth ceremony."),
  quiz=[("m", "Jatkaram marks:", "birth", ["marriage", "death", "graduation"]), ("m", "It is a ceremony of the:", "Sanatan/Vedic tradition", ["Sikhs only", "Jains only", "none"]), ("t", "The family thanks God for the baby.", True)]),
 dict(name="Naming Ceremony (Naamkaran)",
  beats=[("Naamkaran is the Sanatan or Vedic naming ceremony, held some days after the birth, often by the eleventh or twelfth day. A priest or elder leads prayers and mantras. Parents choose a name, often with a meaning of goodness, and whisper it in the baby's ear. Fire (havan) and flowers may be used in the ceremony.", "Naamkaran", ["Some days after birth", "Prayers and mantras", "Parents whisper the name", "Fire and flowers"]),
         ("A name is a person's identity. A good name reminds the child of good values to live up to. The ceremony is celebrated with relatives, a shared meal and blessings. It introduces the child to the community and keeps tradition alive.", "Meaning", ["Name gives identity", "Good meaning to live up to", "Community celebration", "Keeps tradition"])],
  prac=[("match", "Match", [("Naamkaran", "Naming ceremony"), ("Jatkaram", "Birth ceremony"), ("Name", "Gives identity"), ("Priest or elder", "Leads the prayers")]), ("act", "Essay", "Write a short paragraph on why a name is important and share it for peer review.", ["Plan your points.", "Write 5 sentences.", "Swap with a partner.", "Improve it."])],
  rev=("ul", "Naamkaran", ["The <b>naming ceremony</b>.", "Prayers and <b>blessings</b>.", "Name gives <b>identity</b>.", "Introduces the child to the <b>community</b>."], True),
  ex=("What is the purpose of Naamkaran? (2 marks)", "To give the child a name and identity with prayers and blessings in front of the family and community."),
  quiz=[("m", "Naamkaran is a ceremony of:", "naming", ["burial", "harvest", "travel"]), ("m", "A name gives a child:", "identity", ["money", "land", "a car"]), ("t", "The ceremony is celebrated with the community.", True)]),
 dict(name="Sikh Naming Ceremony",
  beats=[("In the Sikh naming ceremony, the family goes to the gurdwara with the baby, thanks God and prays for the child. The Guru Granth Sahib is opened at random and the hukamnama, a hymn on the left-hand page, is read. The first letter of the hymn is used to choose the name.", "Sikh Naming", ["Family at the gurdwara", "Thanks to God", "Guru Granth Sahib opened", "First letter gives the name"]),
         ("Boys are given the name Singh and girls Kaur as a surname or second name. These names show equality and the Sikh identity. The ceremony ends with the sharing of karah prasad and a langar meal. It teaches humility, gratitude and belonging to the Sangat.", "Singh and Kaur", ["Singh: lion", "Kaur: princess", "Karah prasad", "Langar"])],
  prac=[("order", "Order the Sikh naming ceremony", ["Family goes to the gurdwara", "The Guru Granth Sahib is opened and the hukamnama read", "The name is chosen from the first letter", "Karah prasad is shared"]), ("act", "Sing or listen", "Listen to a hymn used in a gurdwara and say what it teaches.", ["Listen carefully.", "Note the words.", "Say the message.", "Share."])],
  rev=("ul", "Sikh naming", ["Held at the <b>gurdwara</b>.", "Hymn read from the <b>Guru Granth Sahib</b>.", "Name starts with the <b>first letter</b>.", "<b>Singh</b> and <b>Kaur</b> show equality."], True),
  ex=("How is the name chosen in a Sikh naming ceremony? (2 marks)", "The Guru Granth Sahib is opened at random and the first letter of the hymn is used."),
  quiz=[("m", "The name is guided by the:", "hukamnama", ["newspaper", "calendar", "map"]), ("m", "Girls are given the name:", "Kaur", ["Singh", "Gita", "Nanak"]), ("t", "Karah prasad is shared at the end.", True)]),
 dict(name="Turban Tying (Dastar Bandhan)",
  beats=[("Dastar Bandhan is the Sikh turban tying ceremony. It is held at a gurdwara or at home when a young person is ready to wear the dastar (turban) regularly, usually as a sign of growing maturity. Elders and the community bless the young person and a respected elder ties the first turban.", "Dastar Bandhan", ["Turban tying ceremony", "Sign of maturity", "Blessed by elders", "Tied by an elder"]),
         ("The turban is a crown of honour and responsibility. It stands for equality, self-respect, courage and service, and it reminds the wearer to behave well. Like all religious ceremonies, it keeps culture alive, brings the community together and teaches the young person to live up to the values of the faith.", "Meaning", ["Honour and responsibility", "Equality and courage", "Reminds to behave well", "Keeps culture alive"])],
  prac=[("sort", "Does Dastar Bandhan stand for this?", [("y", "Yes"), ("n", "No")], [("Honour and responsibility", "y"), ("Respect and courage", "y"), ("Pride over others", "n"), ("Service to the community", "y")]), ("act", "Reflect", "Write how religious ceremonies keep culture alive and bring people together.", ["Name two ceremonies.", "State the meaning.", "Write 4 lines.", "Share."])],
  rev=("ul", "Dastar Bandhan", ["A <b>Sikh</b> ceremony of the first turban.", "Stands for <b>honour and responsibility</b>.", "Blessed by <b>elders and community</b>.", "Ceremonies <b>keep culture alive</b>."], True),
  ex=("What does the turban stand for? (2 marks)", "Honour, responsibility, equality and self-respect."),
  quiz=[("m", "Dastar means:", "turban", ["sword", "book", "drum"]), ("m", "The turban reminds the wearer of:", "responsibility and honour", ["luxury", "fear", "anger"]), ("t", "Ceremonies help preserve culture.", True)])
]
GAME = [("Hindu birth ceremony", "jatkaram"), ("Hindu naming ceremony", "naamkaran"), ("Sikh turban tying ceremony", "dastar bandhan"), ("Rite of passage", "sanskaar")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
