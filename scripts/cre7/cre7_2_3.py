"""CRE Grade 7: 2.3 Responsibility over Plants"""
from c7 import *

ID, TITLE = "2-3", "Responsibility over Plants"
KIQ = ["Why should we take care of plants?"]
OUT = [("a", "Describe the biblical responsibilities given to human beings over plants"), ("b", "Apply biblical teachings to conserve the environment"), ("c", "Discuss how responsible use of plants contributes to economic growth and a healthy ecosystem")]
GLOSS = [("Plant", "A living thing that grows in soil, such as a tree, crop or grass."), ("Ecosystem", "Living things and their surroundings working together."), ("Conservation", "Caring for and using resources wisely so they last."), ("Deforestation", "Cutting down forests without replacing them."), ("Afforestation", "Planting trees where there were none."), ("Biodiversity", "The variety of living things in a place.")]
T = [
 tp("Biblical Responsibilities over Plants",
  ("God made plants on the third day and said they were good (Genesis 1:11-12). He gave plants to human beings and animals for food (Genesis 1:29-30). Psalm 104:14 praises God for making grass for cattle and plants for people to grow.", "God made plants", ["Genesis 1:11-12: plants made", "Genesis 1:29-30: food for all", "Psalm 104:14: God provides", "plants are good and useful"]),
  ("Human beings were told to work and take care of the garden (Genesis 2:15). Deuteronomy 20:19 warns against cutting down fruit trees needlessly. Our responsibilities are to plant, water, protect and use plants wisely, and to give thanks to God.", "Our duties", ["work and care for plants", "plant and water", "do not destroy needlessly", "give thanks to God"]),
  [("match", "Match the verse to the teaching", [("Genesis 1:11-12", "God made plants"), ("Genesis 1:29-30", "Plants as food"), ("Psalm 104:14", "God provides grass and crops"), ("Deuteronomy 20:19", "Do not cut fruit trees needlessly")]), ("act", "Nature walk", "Walk around the school and name the plants you see.", ["List five plants.", "Say what each is used for.", "Find a plant needing care.", "Care for it."])],
  "What duties do we have over plants?", ["God made plants and said they were <b>good</b>.", "Plants provide <b>food</b> for humans and animals.", "We must <b>plant, water and protect</b> them.", "Do not <b>destroy</b> trees needlessly (Deuteronomy 20:19)."],
  ("State two responsibilities human beings have over plants. (2 marks)", "To plant and water them and to protect them from destruction."),
  [("m", "Plants were created on the:", "third day", ["first day", "fifth day", "seventh day"]), ("m", "Deuteronomy 20:19 teaches against:", "cutting fruit trees needlessly", ["planting trees", "watering crops", "sharing food"]), ("t", "God said the plants were good.", True)]),
 tp("Conserving the Environment",
  ("To conserve plants and the environment we plant trees, prevent bush fires, avoid cutting trees without replacing them, protect water catchments, practise terracing and crop rotation, use organic manure, and keep our compound clean.", "Ways of conserving", ["plant and replace trees", "prevent bush fires", "protect water catchments", "terrace and rotate crops"]),
  ("Deforestation causes soil erosion, drought, loss of animals and climate change. Afforestation and reforestation restore forests. Joining school environment clubs, tree planting days and clean-up activities shows that we apply the Bible's teaching on caring for creation.", "Why it matters", ["deforestation causes erosion", "it brings drought and loss of habitat", "afforestation restores forests", "join environment clubs"]),
  [("sort", "Does it conserve or destroy?", [("c", "Conserves"), ("d", "Destroys")], [("Plant seedlings", "c"), ("Burn the forest", "d"), ("Terracing", "c"), ("Cut trees and not replace them", "d"), ("Prevent bush fires", "c")]), ("act", "Tree planting", "Plant and take care of a tree.", ["Dig a hole.", "Plant the seedling.", "Water it.", "Check on it every week."])],
  "How do we conserve the environment?", ["<b>Plant</b> and replace trees.", "<b>Prevent</b> bush fires and protect catchments.", "Practise <b>terracing</b> and crop rotation.", "<b>Deforestation</b> causes erosion and drought."],
  ("State two effects of deforestation. (2 marks)", "Soil erosion and drought."),
  [("m", "Planting trees where there were none is called:", "afforestation", ["deforestation", "erosion", "pollution"]), ("m", "Deforestation leads to:", "soil erosion", ["more rain always", "better soil", "more habitat"]), ("t", "Bush fires help conserve forests.", False)]),
 tp("Plants, Economy and a Healthy Ecosystem",
  ("Responsible use of plants helps economic growth. Plants give food, timber, medicine, fibre, firewood and raw materials for industries, and they provide jobs in farming, forestry and tourism. Cash crops like tea and coffee earn Kenya foreign money.", "Plants and the economy", ["food and timber", "medicine and fibre", "jobs and income", "tea and coffee exports"]),
  ("Plants also keep the ecosystem healthy. They give oxygen, absorb carbon dioxide, prevent soil erosion, attract rain, give shade and habitats, and feed animals. When we use plants responsibly, the environment stays healthy for future generations.", "Plants and the ecosystem", ["give oxygen", "prevent soil erosion", "give shelter and habitat", "support rainfall"]),
  [("match", "Match the plant benefit", [("Tea and coffee", "Earn foreign exchange"), ("Trees", "Give oxygen and shade"), ("Roots", "Hold soil and prevent erosion"), ("Herbs", "Provide medicine")]), ("act", "Debate", "Debate the topic: Plants are important to our country's economy.", ["Form two groups.", "List the points.", "Debate.", "Summarise."])],
  "Why are plants important?", ["Plants give <b>food, timber and medicine</b>.", "They provide <b>jobs and income</b>.", "They give <b>oxygen</b> and prevent <b>erosion</b>.", "Use them <b>responsibly</b> for future generations."],
  ("State two ways in which plants contribute to economic growth. (2 marks)", "They provide jobs and raw materials for industries."),
  [("m", "A plant used to earn foreign exchange is:", "tea", ["weeds", "sand", "stones"]), ("m", "Plants help the ecosystem by giving:", "oxygen", ["smoke", "pollution", "noise"]), ("t", "Responsible use of plants helps future generations.", True)])
]
GAME = [("Cutting down forests without replacing them", "deforestation"), ("Planting trees where there were none", "afforestation"), ("The variety of living things in a place", "biodiversity"), ("Living things and their surroundings", "ecosystem")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
