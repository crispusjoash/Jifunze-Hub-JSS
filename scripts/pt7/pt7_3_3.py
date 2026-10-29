"""Pre-Technical Studies Grade 7: 3.3 Non-Metallic Materials (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "3-3", "Non-Metallic Materials"
KIQ = ["Why are non-metallic materials used in production?"]
OUT = [("a", "Identify non-metallic materials found in the locality"), ("b", "Categorise non-metallic materials as natural or synthetic"), ("c", "Describe the physical properties of non-metallic materials"), ("d", "Relate non-metallic materials to their uses and appreciate them")]
GLOSS = [("Natural material", "A material that comes from plants, animals or the earth."), ("Synthetic material", "A material made by people from chemicals."), ("Insulator", "A material that does not let heat or electricity pass easily."), ("Hardness", "How well a material resists scratching or denting."), ("Texture", "How the surface of a material feels.")]
T = [
 tp("Non-Metallic Materials in the Locality",
  "Non-metallic materials do not come from metals. Around us we find wood, stone, sand, clay, paper, cotton, leather, rubber, plastics, glass, cement and ceramics. Look at your home, school and market to identify them and name where each is used.",
  "Examples around us", ["wood, stone, sand, clay", "paper, cotton, leather", "rubber, plastics, glass", "cement and ceramics"],
  "Prepare a list of the non-metallic materials you find. Note the object, the material and its source. A desk may be wood, a window glass, a bucket plastic, a sufuria handle plastic or wood, and a classroom floor cement. Sharing lists helps us see how many materials there are.",
  "Making a list", ["object, material, source", "desk: wood", "window: glass", "share lists in class"],
  [("match", "Match the object to its material", [("Window pane", "Glass"), ("Bucket", "Plastic"), ("Shirt", "Cotton"), ("Floor", "Cement")])],
  "What non-metallic materials are found around us?", ["<b>Wood</b>, stone, clay, sand.", "<b>Paper</b>, cotton, leather.", "<b>Rubber</b>, plastics, glass.", "<b>Cement</b> and ceramics."],
  "List four non-metallic materials found in your school. (4 marks)", "For example: wood, glass, plastic, cement, paper.",
  [("m", "Which of these is non-metallic?", "glass", ["copper", "steel", "aluminium"]), ("t", "A bucket can be made of plastic.", True), ("m", "A classroom floor is often made of:", "cement", ["gold", "silver", "ice"])]),
 tp("Natural and Synthetic Materials",
  "Natural materials come from nature. From plants: wood, cotton, paper and rubber from latex. From animals: leather, wool and silk. From the earth: stone, sand, clay and cement raw materials such as limestone. They are often renewable or can be replaced.",
  "Natural materials", ["plants: wood, cotton", "animals: leather, wool", "earth: stone, sand, clay", "often renewable"],
  "Synthetic materials are made by people from chemicals, often from oil. Examples are plastics, nylon, polyester and synthetic rubber. They can be strong, light, waterproof and cheap. But many do not rot, so waste plastic can pollute the land and water. We should reduce, reuse and recycle them.",
  "Synthetic materials", ["made by people", "plastic, nylon, polyester", "strong, light, waterproof", "plastic waste pollutes"],
  [("sort", "Natural or synthetic?", [("n", "Natural"), ("s", "Synthetic")], [("Cotton", "n"), ("Nylon", "s"), ("Wool", "n"), ("Plastic", "s"), ("Clay", "n"), ("Polyester", "s")])],
  "How do we classify non-metallic materials?", ["<b>Natural</b>: wood, cotton, leather, stone, clay.", "<b>Synthetic</b>: plastic, nylon, polyester.", "Waste <b>plastic</b> pollutes.", "<b>Reduce, reuse, recycle</b>."],
  "Give two examples each of natural and synthetic materials. (4 marks)", "Natural: any two of wood, cotton, wool, stone. Synthetic: any two of plastic, nylon, polyester.",
  [("m", "Nylon is a:", "synthetic material", ["natural material", "metal", "food"]), ("t", "Wool is a natural material.", True), ("m", "A problem of waste plastic is that it:", "pollutes land and water", ["rots quickly", "is food", "grows into trees"])]),
 tp("Physical Properties of Non-Metallic Materials",
  "Properties of non-metals differ from one material to another. Colour and texture can be seen and felt: wood is brown and grainy, glass is smooth and clear. Hardness differs: stone and glass are hard, rubber is soft and flexible. Many non-metals are poor conductors of heat and electricity.",
  "Looking at properties", ["colour and texture", "hard or soft", "flexible or brittle", "poor conductors"],
  "Test samples safely. Scratch gently to compare hardness. Bend to see if flexible or brittle: glass and pottery break, rubber bends. Float samples in water to see which float. Test fire resistance only with adult supervision and a small piece in a safe place, as some plastics burn and give off harmful fumes. Record your results in a table.",
  "Practical tests", ["compare hardness", "bend: flexible or brittle", "float or sink", "fire test only with an adult"],
  [("act", "Examine physical properties", "Examine samples of wood, plastic, glass, rubber and cloth and record their properties.", ["Collect samples.", "Compare colour, texture and hardness.", "Test flexibility and floating.", "Record in a table and discuss."])],
  "What are the properties of non-metals?", ["<b>Colour</b> and <b>texture</b> differ.", "Some are <b>hard</b>, some <b>soft</b>.", "Many are <b>insulators</b>.", "Test with <b>care</b> and record."],
  "State two ways to test the properties of non-metallic materials safely. (2 marks)", "Compare hardness by gentle scratching; bend to check if flexible or brittle; float in water.",
  [("m", "A material that breaks easily when bent is:", "brittle", ["flexible", "stretchy", "soft"]), ("t", "Fire tests should be done only with adult supervision.", True), ("m", "Rubber is:", "flexible", ["brittle like glass", "a metal", "a liquid"])]),
 tp("Uses of Non-Metallic Materials",
  "Uses depend on properties. Wood is strong and easy to shape, so it is used for furniture, doors and roofs. Glass is clear, so it is used for windows. Plastic is light, waterproof and cheap, so it is used for buckets, pipes and containers. Rubber is flexible and grips, so it is used for tyres and shoe soles.",
  "Matching materials to uses", ["wood: furniture, doors", "glass: windows", "plastic: pipes, buckets", "rubber: tyres, soles"],
  "More examples: cement and sand make concrete for buildings, clay makes bricks, pots and tiles, paper is used for books and packaging, cotton for clothes, leather for shoes and bags, and plastic covers on electric wires protect users because plastic is an insulator. Choose the right material for each job and use it wisely.",
  "More uses", ["cement and sand: concrete", "clay: bricks and tiles", "cotton and leather: clothes", "plastic covers insulate wires"],
  [("match", "Match the material to its use", [("Glass", "Window panes"), ("Rubber", "Tyres"), ("Clay", "Bricks and pots"), ("Cotton", "Clothes")])],
  "What are non-metals used for?", ["<b>Wood</b>: furniture and buildings.", "<b>Glass</b>: windows.", "<b>Plastic</b> and <b>rubber</b>: pipes, tyres.", "<b>Cement</b> and <b>clay</b>: building."],
  "Give two non-metallic materials and one use for each. (4 marks)", "For example: wood for furniture; glass for windows.",
  [("m", "Tyres are made from:", "rubber", ["glass", "paper", "stone"]), ("m", "Clay is used to make:", "bricks and pots", ["wires", "needles", "magnets"]), ("t", "The plastic covering on wires protects users because plastic is an insulator.", True)]),
]
GAME = [("A material made by people from chemicals", "synthetic"), ("A material from plants, animals or the earth", "natural"), ("A material that does not let electricity pass easily", "insulator"), ("How the surface of a material feels", "texture")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
