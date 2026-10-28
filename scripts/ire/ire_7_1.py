"""IRE Grade 9: 7.1 Islam in Kenya"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "7-1", "Islam in Kenya"
KIQ = ["How did Islam spread in Kenya?", "What are the effects of contact between early Muslims and the natives?"]
OUT = [("a", "Describe the factors that facilitated the spread of Islam in Kenya"), ("b", "Explain the effects of the contact between early Muslims and the natives"), ("c", "Describe the spread of Islam in different regions of Kenya")]
GLOSS = [("Coast", "The Indian Ocean coastal region of Kenya, where Islam first spread."), ("Swahili", "The language and culture of the coast, mixing Bantu and Arabic influences."), ("Trade", "Buying and selling that brought Muslim traders to East Africa."), ("Monsoon winds", "Seasonal winds that carried dhows between Arabia and East Africa."), ("Dhow", "A traditional sailing boat."),
         ("Madrasa", "A school for Islamic education."), ("Intermarriage", "Marriage between members of different groups."), ("Sheikh", "A respected Muslim scholar or leader.")]

T = [
 dict(name="Factors That Spread Islam in Kenya",
  beats=[("Islam reached the Kenyan coast very early through Arab and Persian traders. Dhows carried by the monsoon winds travelled between Arabia and East Africa for trade. The traders settled at Lamu, Malindi, Mombasa and other ports and formed Muslim communities.", "Coming of Islam"	, ["Arab and Persian traders", "monsoon winds and dhows", "settled in Lamu, Malindi, Mombasa", "Muslim communities formed"]),
         ("Factors that helped Islam to spread: trade, intermarriage between Muslim traders and local people, the good character of Muslim traders, Islamic teaching in mosques and madrasas, the work of scholars (sheikhs), the simplicity of Islam, the Swahili language, and the welcome given by local rulers. Later, inland trade and caravans spread Islam to other parts of Kenya.", "Factors"	, ["trade", "intermarriage", "good character of traders", "mosques, madrasas and scholars"])],
  prac=[("sort", "Is it a factor that spread Islam in Kenya?", [("y", "Factor"), ("n", "Not a factor")], [("Trade with Arabia", "y"), ("Intermarriage", "y"), ("Isolation of the coast", "n"), ("Madrasas and scholars", "y"), ("Good character of traders", "y")]),
        ("act", "Map work", "Mark the coastal towns where Islam first spread.", ["Draw a sketch map.", "Mark Lamu, Malindi, Mombasa.", "Show the trade routes.", "Present."])],
  rev=("ul", "How did Islam spread in Kenya?", ["Through Arab and Persian <b>traders</b> and monsoon winds.", "<b>Intermarriage</b> and good character.", "<b>Madrasas</b>, mosques and scholars."], True),
  ex=("Name two coastal towns where Islam spread early. (2 marks)", "Lamu and Mombasa."),
  quiz=[("m", "Islam first reached Kenya through:", "traders", ["soldiers", "farmers", "hunters"]), ("m", "A dhow is a:", "sailing boat", ["school", "house", "drum"]), ("t", "Intermarriage helped Islam to spread.", True)]),
 dict(name="Effects of Contact between Early Muslims and Natives",
  beats=[("Effects of the contact: the spread of Islam and of mosques; the growth of coastal towns such as Mombasa, Malindi and Lamu; the Swahili language and culture, a mix of Bantu and Arabic; new architecture, with coral stone houses and mosques; Arabic writing and learning; and new crafts, foods and clothes.", "Cultural effects"	, ["spread of Islam and mosques", "growth of coastal towns", "Swahili language and culture", "coral stone buildings and writing"]),
         ("Others: growth of trade, with exports of ivory, gold and slaves and imports of cloth and beads; new political systems such as sultanates; the Islamic way of dress and food; Islamic law and education; and improved links with the outside world. There were also negative effects such as the slave trade, which Islam does not support, and conflicts between city-states.", "Trade and politics"	, ["growth of trade", "sultanates", "Islamic law and education", "slave trade and conflicts"])],
  prac=[("match", "Match the effect to the area", [("Swahili language", "Culture"), ("Coral stone mosques", "Architecture"), ("Ivory and cloth exchange", "Trade"), ("Sultanates", "Politics")]),
        ("act", "Research", "Research the effects of contact on the coast.", ["Find five effects.", "Group them.", "Make a chart.", "Present."])],
  rev=("ul", "What were the effects of contact between early Muslims and the natives?", ["The <b>Swahili</b> language and culture.", "Growth of <b>coastal towns</b> and trade.", "<b>Mosques</b>, Arabic learning and sultanates."], True),
  ex=("Give two effects of the coming of Muslim traders. (2 marks)", "The Swahili language and growth of trade."),
  quiz=[("m", "Swahili is a mix of Bantu and:", "Arabic", ["Latin", "Greek", "Hindi"]), ("m", "Coastal houses were built of:", "coral stone", ["glass", "plastic", "iron"]), ("t", "Trade grew because of the contact.", True)]),
 dict(name="Islam in the Regions of Kenya",
  beats=[("The Kenyan coast, with Mombasa, Lamu and Malindi, was the first and strongest area for Islam. Today the coast has many Muslims and ancient mosques, such as at Gedi and Lamu. Western Kenya has Muslim communities in Kisumu, Bungoma and Kakamega that grew through traders and settlers. Central Kenya has Muslims in Nairobi, Nyeri and Muranga from the 19th century.", "Coast, West and Central"	, ["coast: first and strongest", "mosques in Lamu and Gedi", "Western Kenya: Kisumu, Bungoma", "Central: Nairobi, Nyeri"]),
         ("North Eastern Kenya, including Garissa, Wajir and Mandera, has mainly Muslim Somali communities. Eastern Kenya has Muslims in Isiolo, Meru and Machakos from caravan traders. Islam spread inland by caravan routes, by traders from the coast and by Swahili settlers. Today Muslims live all over Kenya and contribute to the nation.", "North Eastern and Eastern"	, ["North Eastern: Garissa, Wajir, Mandera", "Eastern: Isiolo, Meru", "spread by caravans", "Muslims live all over Kenya"])],
  prac=[("match", "Match the region to the town", [("Coast", "Lamu"), ("North Eastern", "Garissa"), ("Western", "Kisumu"), ("Central", "Nyeri")]),
        ("act", "Map", "Draw a map of Kenya showing regions of Islam.", ["Mark five regions.", "Name a town in each.", "Show the caravan routes.", "Present."])],
  rev=("tb", "How did Islam spread to the regions of Kenya?", ["Region", "Notes"], [["Coast", "Lamu, Malindi, Mombasa; the first area"], ["North Eastern", "Garissa, Wajir, Mandera"], ["Western", "Kisumu, Bungoma, Kakamega"], ["Central", "Nairobi, Nyeri"]], True),
  ex=("Which region was the first area of Islam in Kenya? (1 mark)", "The coast."),
  quiz=[("m", "The first area of Islam in Kenya was the:", "coast", ["north", "west", "centre"]), ("m", "Islam spread inland by:", "caravan routes", ["air", "rail only", "radio"]), ("t", "Muslims live all over Kenya.", True)]),
]
GAME = [("A sailing boat of the coast", "dhow"), ("The language of the coast", "swahili"), ("A school for Islamic education", "madrasa"), ("Marriage between different groups", "intermarriage")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
