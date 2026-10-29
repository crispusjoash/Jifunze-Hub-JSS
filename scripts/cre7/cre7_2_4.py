"""CRE Grade 7: 2.4 Use of Natural Resources"""
from c7 import *

ID, TITLE = "2-4", "Use of Natural Resources"
KIQ = ["How can we use natural resources in a way that pleases God?"]
OUT = [("a", "Explain the ways human beings use and misuse natural resources"), ("b", "Explore the effects of misusing natural resources"), ("c", "Discuss biblical teachings on good use of God's creation and conserve the environment as responsible citizens")]
GLOSS = [("Natural resource", "Something from nature that people use, such as water, soil, forests and minerals."), ("Misuse", "Using something in a wrong or harmful way."), ("Pollution", "Making air, water or soil dirty and harmful."), ("Sustainable", "Used in a way that does not finish it for the future."), ("Conserve", "Protect and use carefully."), ("Citizen", "A member of a country with rights and duties.")]
T = [
 tp("Using and Misusing Natural Resources",
  ("Natural resources include water, soil, forests, minerals, wildlife, air and sunlight. We use water for drinking and farming, soil for crops, forests for timber, minerals for industry and wildlife for tourism. These uses support life and the economy.", "Uses of resources", ["water: drinking and farming", "soil: crops", "forests: timber and firewood", "wildlife: tourism"]),
  ("Resources are misused through pollution of rivers and air, cutting trees without replacing them, overgrazing, poaching, overfishing, wasting water and electricity, dumping waste, and mining that leaves the land damaged.", "Misuse of resources", ["pollution", "deforestation", "overgrazing and poaching", "wasting water and energy"]),
  [("sort", "Use or misuse?", [("u", "Good use"), ("m", "Misuse")], [("Planting trees for timber", "u"), ("Dumping waste in a river", "m"), ("Irrigating crops carefully", "u"), ("Overgrazing land", "m"), ("Poaching", "m")]), ("act", "Debate", "Discuss how people use and misuse natural resources.", ["List resources near you.", "Say how each is used.", "Say how each is misused.", "Present on a chart."])],
  "How do people use and misuse resources?", ["We use <b>water, soil, forests</b> and <b>minerals</b>.", "Resources support <b>life</b> and the <b>economy</b>.", "Misuse includes <b>pollution</b> and <b>deforestation</b>.", "Wasting water and energy is also <b>misuse</b>."],
  ("State two ways in which human beings misuse natural resources. (2 marks)", "Polluting rivers and cutting trees without replacing them."),
  [("m", "Dumping waste into a river is:", "misuse of resources", ["good use", "conservation", "stewardship"]), ("m", "A natural resource is:", "water", ["a car", "a phone", "a school bag"]), ("t", "Forests are natural resources.", True)]),
 tp("Effects of Misusing Natural Resources",
  ("Misusing resources causes soil erosion, drought, floods, loss of habitats and extinction of species, water and air pollution, climate change, diseases, food shortages and poverty. It also leads to conflict over scarce resources like water and land.", "Effects", ["erosion, drought and floods", "extinction of species", "pollution and diseases", "food shortage and conflict"]),
  ("The effects are felt by people and animals alike. Polluted rivers cause cholera and typhoid; deforestation reduces rainfall; plastic waste harms animals. Future generations will have fewer resources if we continue to misuse them.", "Who is affected", ["people get diseases", "animals lose homes", "crops fail without rain", "future generations suffer"]),
  [("order", "Order the effects of deforestation", ["Trees are cut", "Soil is exposed", "Erosion occurs", "Rivers dry up", "Food shortage"]), ("act", "Debate", "Debate: Effects of misusing natural resources on the environment.", ["Form two teams.", "Gather facts.", "Debate.", "Summarise."])],
  "What happens when resources are misused?", ["It causes <b>erosion, drought</b> and <b>floods</b>.", "Species may become <b>extinct</b>.", "<b>Pollution</b> spreads diseases.", "<b>Future generations</b> have fewer resources."],
  ("State two effects of misusing natural resources. (2 marks)", "Soil erosion and drought."),
  [("m", "Polluted water can cause:", "cholera", ["better health", "more rain", "stronger crops"]), ("m", "Deforestation may lead to:", "reduced rainfall", ["more forests", "cleaner air", "more habitats"]), ("t", "Misuse of resources can lead to poverty and conflict.", True)]),
 tp("Biblical Teaching on Good Use of Creation",
  ("Genesis 2:15 tells us to work and take care of the garden. Deuteronomy 20:19 forbids cutting down fruit trees needlessly during war. Psalm 24:1 reminds us that the earth is the Lord's. We are God's stewards and must use resources wisely.", "What the Bible teaches", ["Genesis 2:15: take care", "Deuteronomy 20:19: do not destroy needlessly", "Psalm 24:1: earth belongs to God", "we are stewards"]),
  ("As responsible citizens we clean our compound, plant trees, save water and electricity, recycle and reuse waste, avoid littering and join environment clubs. Using resources sustainably keeps them for the next generation and pleases God.", "Being responsible citizens", ["clean and plant trees", "save water and energy", "reduce, reuse, recycle", "join environment clubs"]),
  [("match", "Match the verse to the teaching", [("Genesis 2:15", "Work and take care of the garden"), ("Deuteronomy 20:19", "Do not destroy fruit trees needlessly"), ("Psalm 24:1", "The earth belongs to the Lord")]), ("act", "Song", "Compose a song on caring for God's creation.", ["Pick a tune.", "Write four lines.", "Add a Bible verse.", "Sing for the class."])],
  "How should we use creation?", ["The earth <b>belongs to the Lord</b> (Psalm 24:1).", "<b>Take care</b> of creation (Genesis 2:15).", "<b>Do not destroy</b> needlessly (Deuteronomy 20:19).", "<b>Reduce, reuse, recycle</b> and plant trees."],
  ("Name one Bible text that teaches that the earth belongs to God. (1 mark)", "Psalm 24:1."),
  [("m", "Psalm 24:1 says the earth belongs to:", "the Lord", ["human beings", "kings", "nobody"]), ("m", "A way to conserve resources is:", "reduce, reuse and recycle", ["litter", "waste water", "burn plastic"]), ("t", "Good stewards use resources wisely.", True)])
]
GAME = [("Something from nature that people use", "resource"), ("Making water or air dirty", "pollution"), ("Used so it does not run out", "sustainable"), ("Protect and use carefully", "conserve")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
