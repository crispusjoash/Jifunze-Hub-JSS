"""Social Studies Grade 7: 2.2 Early Civilisation"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-2", "Early Civilisation"
KIQ = ["How has early African civilisation influenced the world today?"]
OUT = [("a", "Explore factors that led to the growth of ancient Egypt, Great Zimbabwe and the Kingdom of Kongo"), ("b", "Locate the ancient kingdoms on a map of Africa"), ("c", "Assess the contribution of ancient kingdoms to modern world civilisation")]
GLOSS = [("Civilisation", "An advanced stage of human society with organised government, trade, cities and culture."), ("Kingdom", "A state ruled by a king or queen."), ("Pharaoh", "The king of ancient Egypt."), ("Hieroglyphics", "The picture writing of ancient Egypt."), ("Manikongo", "The king of the Kingdom of Kongo.")]
T = [
 dict(name="Ancient Egypt",
  beats=[("Ancient Egypt grew along the River Nile in north-east Africa. The yearly Nile flood left rich soil, so farmers grew plenty of food. The river was also a highway for trade and travel, and the desert on both sides protected the land from attack. A strong government under the pharaoh organised the people.", "Growth of Egypt", ["River Nile: rich soil and water", "river transport and trade", "desert gave protection", "strong rule by the pharaoh"]),
         ("Egypt gave the world many things: hieroglyphic writing and papyrus paper, a 365-day calendar, mathematics and surveying, medicine, mummification, irrigation and great buildings such as the pyramids. Many ideas about government, building and learning spread from Egypt to the rest of the world.", "Contributions of Egypt", ["writing and papyrus", "calendar and mathematics", "medicine and irrigation", "pyramids and architecture"])],
  prac=[("match", "Match the item to ancient Egypt", [("Hieroglyphics", "Picture writing"), ("Papyrus", "Paper made from a reed"), ("Pyramids", "Tombs of pharaohs"), ("River Nile", "Gave water and rich soil")]), ("act", "Locate Egypt", "On a map of Africa, mark Egypt and the River Nile.", ["Draw an outline.", "Mark the Nile.", "Mark Egypt.", "Display."])],
  rev=("ul", "How did ancient Egypt grow and contribute?", ["Grew along the <b>River Nile</b>.", "Strong <b>pharaohs</b> and protection by desert.", "Gave <b>writing, calendar, mathematics, medicine, irrigation, pyramids</b>."], True),
  ex=("Name two contributions of ancient Egypt. (2 marks)", "Hieroglyphic writing and the calendar (also papyrus, mathematics, irrigation)."),
  quiz=[("m", "Ancient Egypt grew along the River:", "Nile", ["Congo", "Niger", "Tana"]), ("m", "Egyptian picture writing is called:", "hieroglyphics", ["Braille", "Swahili", "Latin"]), ("t", "The pharaoh was the king of Egypt.", True)]),
 dict(name="Great Zimbabwe",
  beats=[("Great Zimbabwe is in the south-east of Africa, in present-day Zimbabwe. It was the capital of a rich Shona kingdom from about the 11th to the 15th century. It grew because of cattle keeping, farming, gold mining and trade. Gold and ivory were traded with Swahili traders on the East African coast, for cloth, glass beads and porcelain.", "Growth of Great Zimbabwe", ["capital of the Shona kingdom", "cattle and farming", "gold and ivory trade", "links with the coast"]),
         ("Its great stone walls and towers, built without cement, show skilled builders. The Great Enclosure is the largest ancient stone structure south of the Sahara. Great Zimbabwe teaches us about trade, architecture and organised rule. The name Zimbabwe, 'stone houses', was given to the country after independence.", "Contribution of Great Zimbabwe", ["dry stone walls and towers", "Great Enclosure", "trade and organised rule", "name of the modern country"])],
  prac=[("sort", "Was it a reason for the growth of Great Zimbabwe?", [("y", "Reason"), ("n", "Not a reason")], [("Gold mining and trade", "y"), ("Cattle keeping", "y"), ("Building with cement", "n"), ("Trade with the Swahili coast", "y"), ("Space travel", "n")]), ("act", "Locate Zimbabwe", "Mark Great Zimbabwe on a map of Africa.", ["Draw outline.", "Find Zimbabwe.", "Mark the site.", "Display."])],
  rev=("ul", "Why did Great Zimbabwe grow?", ["Shona kingdom, about the <b>11th–15th century</b>.", "<b>Cattle, farming, gold and ivory trade</b>.", "Known for <b>stone walls</b> without cement."], False),
  ex=("State two things that made Great Zimbabwe rich. (2 marks)", "Gold and ivory trade, and cattle keeping."),
  quiz=[("m", "Great Zimbabwe was built of:", "stone", ["mud only", "glass", "steel"]), ("m", "Zimbabwe traders sold gold and:", "ivory", ["petrol", "tea", "cars"]), ("t", "Great Zimbabwe is in southern Africa.", True)]),
 dict(name="The Kingdom of Kongo",
  beats=[("The Kingdom of Kongo was in central-western Africa, around the lower River Congo, in parts of present-day DR Congo, Congo and Angola. Its capital was Mbanza Kongo. It was ruled by the Manikongo. The kingdom grew because of fertile land, iron working, copper, ivory and trade along the river and with the coast.", "Growth of Kongo", ["lower River Congo", "capital Mbanza Kongo", "ruled by the Manikongo", "iron, copper, ivory, trade"]),
         ("Kongo had a well-organised government with provinces and governors. Its people made fine cloth, pottery and metalwork, and later, from 1483, traded with the Portuguese. Sadly, the demand for slaves later weakened the kingdom. Kongo shows how Africans built strong states, trade and art.", "Contribution of Kongo", ["provinces and governors", "cloth, pottery, metalwork", "trade with Portugal from 1483", "slave trade weakened it"])],
  prac=[("match", "Match the kingdom to its detail", [("Egypt", "River Nile"), ("Great Zimbabwe", "Stone walls"), ("Kongo", "The Manikongo"), ("Mbanza Kongo", "Capital of Kongo")]), ("act", "Compare kingdoms", "Make a table of the three kingdoms: place, rulers, wealth, contribution.", ["Draw a table.", "Fill the rows.", "Compare.", "Present."])],
  rev=("ul", "What do we know about the Kingdom of Kongo?", ["Around the <b>lower River Congo</b>; capital <b>Mbanza Kongo</b>.", "Ruled by the <b>Manikongo</b>.", "Strong in <b>iron, copper, ivory and trade</b>.", "The <b>slave trade</b> weakened it."], False),
  ex=("Who ruled the Kingdom of Kongo? (1 mark)", "The Manikongo."),
  quiz=[("m", "The king of Kongo was called:", "Manikongo", ["Pharaoh", "Kabaka", "Oba"]), ("m", "Kongo began trading with the Portuguese in:", "1483", ["1963", "1900", "1250"]), ("t", "Kongo was in central-western Africa.", True)])
]
GAME = [("An advanced stage of society with cities and government", "civilisation"), ("The king of ancient Egypt", "pharaoh"), ("The picture writing of Egypt", "hieroglyphics"), ("King of the Kingdom of Kongo", "manikongo")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
