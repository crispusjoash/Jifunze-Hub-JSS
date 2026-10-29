"""Pre-Technical Studies Grade 7: 3.1 Economic Resources (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "3-1", "Economic Resources"
KIQ = ["What are resources?", "How can economic resources be used sustainably?"]
OUT = [("a", "Explain the meaning and characteristics of economic resources"), ("b", "Classify economic resources in Kenya"), ("c", "Distinguish metallic from non-metallic materials as resources"), ("d", "Analyse and practise sustainable use of economic resources")]
GLOSS = [("Economic resource", "Anything used to produce goods and services."), ("Scarcity", "Not having enough of a resource to meet all wants."), ("Natural resource", "A resource that comes from nature, such as soil, water and minerals."), ("Sustainable use", "Using resources in a way that leaves enough for the future."), ("Renewable", "A resource that can grow or be replaced, such as trees and water.")]
T = [
 tp("Meaning and Characteristics of Economic Resources",
  "Economic resources are things used to produce goods and services. Examples are land, workers, money, tools, machines and raw materials. A farm uses soil, seeds and labour to grow maize. A workshop uses wood, tools and skilled workers to make a chair.",
  "What economic resources are", ["used to produce goods and services", "land, labour, capital", "raw materials and tools", "farm and workshop examples"],
  "Economic resources share some characteristics. They are scarce, meaning never enough for every want. They have alternative uses, so wood can make a chair or fuel a fire. They have value and can be bought or sold. They can be improved by skill and technology. Because of scarcity we must choose wisely.",
  "Characteristics of economic resources", ["scarce", "alternative uses", "have value", "improved by skills"],
  [("match", "Match the characteristic to its meaning", [("Scarcity", "Never enough for all wants"), ("Alternative uses", "Can be used in more than one way"), ("Value", "Can be bought or sold")])],
  "What are economic resources?", ["Used to <b>produce goods and services</b>.", "They are <b>scarce</b>.", "They have <b>alternative uses</b>.", "They have <b>value</b>."],
  "State two characteristics of economic resources. (2 marks)", "Any two: scarce, have alternative uses, have value, can be improved.",
  [("m", "Not having enough of a resource for all wants is called:", "scarcity", ["plenty", "sharing", "waste"]), ("t", "Wood is a resource with more than one use.", True), ("m", "Economic resources are used to:", "produce goods and services", ["waste time", "make noise", "stay idle"])]),
 tp("Classifying Economic Resources in Kenya",
  "Economic resources in Kenya fall into three groups. Natural resources come from nature: land, water, forests, minerals, wildlife and climate. Human resources are people with skills and labour. Capital resources are made by people to help production: money, tools, machines, buildings and roads.",
  "Three classes of resources", ["natural: land, water, forests", "human: skilled workers", "capital: machines, roads, money", "all three are needed"],
  "Many are found across Kenya. Fertile land supports farming in the highlands, the Indian Ocean and lakes give fish, forests give timber, minerals such as soda ash at Lake Magadi are mined, and sunshine and wind produce power. Resource mapping of your local community shows what is found near you and who uses it.",
  "Resources around Kenya", ["land for farming", "fish from lakes and the ocean", "minerals and timber", "map your local resources"],
  [("sort", "Which class of resource?", [("n", "Natural"), ("h", "Human"), ("c", "Capital")], [("A river", "n"), ("A welder with skills", "h"), ("A lathe machine", "c"), ("A forest", "n"), ("A teacher", "h"), ("A road", "c")])],
  "How are economic resources classified?", ["<b>Natural</b>: land, water, forests, minerals.", "<b>Human</b>: workers and skills.", "<b>Capital</b>: machines, money, buildings."],
  "Name three classes of economic resources. (3 marks)", "Natural resources, human resources and capital resources.",
  [("m", "A machine in a factory is a:", "capital resource", ["natural resource", "human resource", "weather"]), ("m", "A forest is a:", "natural resource", ["capital resource", "human resource", "machine"]), ("t", "Skilled workers are human resources.", True)]),
 tp("Metallic and Non-Metallic Materials as Resources",
  "Many raw materials are metallic or non-metallic. Metallic materials come from metals such as iron, aluminium and copper. They are usually hard and strong, shiny when polished, and conduct heat and electricity. Steel is made from iron, and is used for nails, bridges and machines.",
  "Metallic materials", ["from metals like iron, copper", "hard, strong, shiny", "conduct heat and electricity", "steel for bridges and machines"],
  "Non-metallic materials do not come from metals. They include wood, stone, plastic, rubber, glass, paper, cement and ceramics. Many do not conduct electricity well, so they are used as insulators, for example the plastic cover on wires. Both kinds are economic resources because they are used to make goods.",
  "Non-metallic materials", ["wood, stone, glass, paper", "plastic and rubber", "poor conductors of electricity", "both are economic resources"],
  [("sort", "Metallic or non-metallic?", [("m", "Metallic"), ("n", "Non-metallic")], [("Copper wire", "m"), ("Wood", "n"), ("Aluminium sheet", "m"), ("Glass", "n"), ("Rubber", "n"), ("Steel nail", "m")])],
  "How do metallic and non-metallic materials differ?", ["<b>Metallic</b>: iron, copper, aluminium.", "<b>Non-metallic</b>: wood, glass, rubber.", "Metals <b>conduct</b> heat and electricity.", "Many non-metals are <b>insulators</b>."],
  "Name two metallic and two non-metallic materials. (4 marks)", "Metallic: any two of iron, copper, aluminium, steel. Non-metallic: any two of wood, glass, rubber, plastic.",
  [("m", "Which is a non-metallic material?", "wood", ["copper", "steel", "aluminium"]), ("t", "Copper conducts electricity.", True), ("m", "A plastic cover on a wire is used because plastic is:", "an insulator", ["a metal", "a magnet", "a fire"])]),
 tp("Sustainable Use of Economic Resources",
  "Sustainable use means using resources so that enough is left for the future. Ways to do this: reduce waste, reuse items, recycle paper, plastic and metal, repair instead of throwing away, plant trees to replace those cut, save water and electricity, and use renewable resources such as sun and wind.",
  "Ways to use resources sustainably", ["reduce, reuse, recycle", "repair instead of throwing away", "plant trees", "save water and power"],
  "Misuse harms people and nature. Cutting trees without replanting causes soil erosion, careless mining leaves damaged land, and dumping waste pollutes water. In our community we can start a recycling corner, clean up, or plant trees at school, and show respect for the environment.",
  "Why it matters and what we can do", ["misuse harms nature", "erosion and pollution", "start a recycling corner", "plant trees at school"],
  [("match", "Match the action to how it helps", [("Planting trees", "Replaces trees that were cut"), ("Recycling metal", "Reduces the need for new ore"), ("Repairing a chair", "Avoids waste"), ("Switching off lights", "Saves electricity")])],
  "How can we use resources sustainably?", ["<b>Reduce, reuse, recycle</b>.", "<b>Repair</b> things.", "<b>Plant trees</b>.", "<b>Save</b> water and power."],
  "State three ways of using economic resources sustainably. (3 marks)", "Any three: reduce waste, reuse, recycle, repair, plant trees, save water and electricity.",
  [("m", "Replacing trees that are cut helps to:", "keep resources for the future", ["waste wood", "cause erosion", "pollute water"]), ("t", "Recycling helps save resources.", True), ("m", "A good habit to save electricity is to:", "switch off unused lights", ["leave all lights on", "waste water", "burn plastic"])]),
]
GAME = [("Anything used to produce goods and services", "economic resource"), ("Not enough of a resource for all wants", "scarcity"), ("Using resources so enough is left for the future", "sustainable"), ("A material such as iron or copper", "metal")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
