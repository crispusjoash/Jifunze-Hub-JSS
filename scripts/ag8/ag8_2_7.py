"""Agriculture Grade 8: 2.7 Harvesting and Post-Harvest Handling (from the rationalised Grade 8 Agriculture notes; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_ag8

ID, TITLE = "2-7", "Harvesting and Post-Harvest Handling"
KIQ = ["How do we harvest and store crops so that little is lost?"]
OUT = [("a", "Explain when a crop is ready for harvest using maturity indices"), ("b", "Describe the methods and stages of harvesting"), ("c", "Describe post-harvest handling and safe grain storage")]
GLOSS = [("Harvesting", "Collecting a ripe crop from the field."), ("Maturity indices", "Signs such as colour, size and firmness that show a crop is ready to harvest."), ("Threshing", "Loosening grain from the chaff or husk."), ("Winnowing", "Separating grain from chaff using wind."), ("Post-harvest losses", "Crop lost between harvest and use through spoilage, pests or poor handling."), ("Hermetic storage", "Storing grain in airtight bags or containers.")]
T = [
 dict(name="Harvesting and Maturity Indices",
  beats=[("Harvesting is collecting the ripe crop from the field at the right time, with the least loss. Harvest too early and the produce is not full in taste, colour and market value; too late and it is overripe, spoils quickly and may be attacked by pests. Maturity indices are the signs that tell us when to harvest.",
          "Why harvest at the right time", ["harvest = collecting the ripe crop", "too early: poor quality", "too late: overripe, pests, waste", "maturity indices = the signs"]),
         ("Signs of maturity: tomatoes start changing from green to red (breaker stage); eggplants are full-sized, firm and glossy; onions have yellow leaves that fall over and dry skins; garlic when about half the leaves are yellow-brown; squash with hard skin and dry stalk; cucumbers while young and green; maize when the husks are dry and the grain hard.",
          "Maturity signs of common crops", ["tomato: breaker stage", "onion: leaves fall over, skins dry", "squash: hard skin, dry stalk", "cucumber: young and green"])],
  prac=[("match", "Match the crop to its harvest sign", [("Onion", "Leaves yellow and fall over"), ("Tomato", "Colour starts changing from green to red"), ("Squash", "Hard skin and dry stalk"), ("Cucumber", "Young, firm and green")]), ("sort", "Too early, right time or too late?", [("e", "Too early"), ("r", "Right time"), ("l", "Too late")], [("Tomatoes still green and hard", "e"), ("Onion tops fallen and skins dry", "r"), ("Cucumbers yellow and bitter", "l")])],
  rev=("ul", "How do we know when a crop is ready to harvest?", ["Harvesting is <b>collecting the ripe crop</b>.", "Use <b>maturity indices</b>: colour, size, firmness, dryness of leaves.", "Too early: <b>poor quality</b>; too late: <b>overripe, spoilt, pests</b>.", "Examples: <b>tomato</b> breaker stage, <b>onion</b> leaves fall, <b>squash</b> hard skin."], True),
  ex=("State two signs that onions are ready to be harvested. (2 marks)", "The leaves turn yellow and fall over; the outer skin is dry."),
  quiz=[("m", "Signs that show a crop is ready for harvest are called:", "maturity indices", ["pest indices", "price indices", "soil indices"]), ("m", "Onions are ready for harvest when:", "the leaves turn yellow and fall over", ["they are tiny", "they are flowering", "the soil is wet"]), ("t", "Harvesting too late can lead to spoilage and pest attack.", True)]),
 dict(name="Methods and Stages of Harvesting",
  beats=[("There are three methods of harvesting: by hand, such as picking fruits and vegetables; with hand tools such as sickles, pangas and knives; and with machinery such as combine harvesters, which cut and clean grain at the same time. Tools must not damage the plant or the produce.",
          "Methods of harvesting", ["by hand", "with hand tools: sickle, panga", "with machines: combine harvester", "avoid damaging the produce"]),
         ("The stages of harvesting grain are reaping (cutting the mature crop), field drying, threshing (loosening grain from the chaff, by hand or machine), winnowing or cleaning (wind blows away light chaff), hauling to the store, stacking and bagging.",
          "Stages of harvesting", ["reaping: cutting the crop", "field drying", "threshing and winnowing", "hauling, stacking, bagging"])],
  prac=[("order", "Put the harvest stages in order", ["Reaping", "Field drying", "Threshing", "Winnowing or cleaning", "Bagging and storage"]), ("match", "Match the method to an example", [("By hand", "Picking tomatoes"), ("Hand tool", "Cutting millet with a sickle"), ("Machine", "Combine harvester")])],
  rev=("tb", "What are the stages of harvesting grain?", ["Stage", "What happens"], [["Reaping", "Cutting the mature crop"], ["Field drying", "Drying in the sun to loosen the grain"], ["Threshing", "Separating grain from the chaff"], ["Winnowing", "Using wind to remove light chaff"], ["Hauling", "Carrying grain to the store"], ["Bagging", "Packing in clean bags"]]),
  ex=("Distinguish between threshing and winnowing. (2 marks)", "Threshing loosens the grain from the chaff; winnowing uses wind to separate the grain from the chaff."),
  quiz=[("m", "Separating grain from chaff using wind is:", "winnowing", ["threshing", "reaping", "hauling"]), ("m", "Cutting the mature crop is called:", "reaping", ["winnowing", "bagging", "stacking"]), ("t", "A sickle is a hand tool used for harvesting.", True)]),
 dict(name="Post-Harvest Handling and Grain Storage",
  beats=[("Post-harvest handling follows harvest and decides the final quality. Steps are drying to a safe moisture level (about 13 to 14 percent for maize), shelling or threshing, cleaning, safe storage and transport. Drying prevents moulds and aflatoxin, and grain from germinating in the store.",
          "Post-harvest steps", ["dry to a safe moisture level", "thresh or shell", "clean and sort", "store and transport safely"]),
         ("Grain is stored to give food all year, to keep a reserve for drought or floods and to sell at a better price. Poor storage leads to weight loss, rancidity, sprouting, moulds, damage by weevils, rats and birds, and lower nutritive value and market price. These are post-harvest losses.",
          "Why store grain and what goes wrong", ["food all year; reserve for drought", "better price later", "weevils, rats, birds, moulds", "loss of weight, quality and value"]),
         ("Good storage: clean and dry the store, fumigate or treat it, keep grain off the floor on pallets, and use clean bags for short-term storage. Hermetic (airtight) bags or silos starve insects of oxygen and protect grain without chemicals. Check the store regularly.",
          "Storing grain safely", ["clean, dry, pest-free store", "grain on pallets, in clean bags", "hermetic bags and silos", "inspect regularly"])],
  prac=[("sort", "Good or poor storage practice?", [("g", "Good"), ("p", "Poor")], [("Drying grain well before storing", "g"), ("Storing damp grain in a closed bag", "p"), ("Using airtight hermetic bags", "g"), ("Leaving sacks on the wet floor", "p")]), ("act", "Store check", "Visit a store or kitchen and list ways grain is protected from pests and moisture.", ["List the storage methods.", "Say which are good.", "Suggest improvements."])],
  rev=("ul", "How do we reduce post-harvest losses?", ["<b>Dry</b> grain well before storing.", "<b>Thresh or shell</b> and <b>clean</b> it.", "Use a <b>clean, dry, pest-free</b> store and put grain on <b>pallets</b>.", "Use <b>hermetic bags</b> or silos.", "<b>Inspect</b> the store; control rats and weevils."], True),
  ex=("State two causes of post-harvest losses. (2 marks)", "Storing damp grain and attack by weevils and rats."),
  quiz=[("m", "Airtight storage of grain is called:", "hermetic storage", ["open storage", "field drying", "winnowing"]), ("m", "Storing damp grain can cause:", "moulds and aflatoxin", ["higher yields", "faster drying", "pest control"]), ("t", "Good storage helps to keep a food reserve for droughts.", True)]),
]
GAME = [("Collecting a ripe crop from the field", "harvesting"), ("Signs that show a crop is ready", "maturity indices"), ("Using wind to separate grain from chaff", "winnowing"), ("Airtight storage of grain", "hermetic storage")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_ag8.GLOSS.get(ID, []), more_ag8.extend(ID, T), GAME, hero='baraka')
