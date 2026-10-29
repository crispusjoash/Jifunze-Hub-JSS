"""Pre-Technical Studies Grade 7: 3.2 Metallic Materials (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "3-2", "Metallic Materials"
KIQ = ["Why are metallic materials used in production?"]
OUT = [("a", "Identify types of metallic materials used in a work environment"), ("b", "Describe the physical properties of metallic materials"), ("c", "Relate metallic materials to their uses"), ("d", "Appreciate the use of metallic materials in production")]
GLOSS = [("Metal", "A material that is usually hard, shiny and a good conductor of heat and electricity."), ("Ferrous metal", "A metal that contains iron."), ("Non-ferrous metal", "A metal that does not contain iron."), ("Conductivity", "How well a material lets heat or electricity pass through."), ("Magnetism", "The property of attracting iron and steel.")]
T = [
 tp("Types of Metallic Materials",
  "Metals are put into two groups. Ferrous metals contain iron, such as cast iron, mild steel and stainless steel. Non-ferrous metals have no iron, such as aluminium, copper, brass, zinc and lead. Brass is an alloy, which is a mixture of copper and zinc. Steel is an alloy of iron and a little carbon.",
  "Ferrous and non-ferrous metals", ["ferrous: contain iron", "non-ferrous: no iron", "alloys are mixtures of metals", "brass = copper + zinc"],
  "To identify metals, prepare a checklist. Look at the colour: steel is grey, copper is reddish-brown, brass is yellow, aluminium is light silver. Feel the weight, since lead is heavy and aluminium is light. Test with a magnet: steel and iron are attracted, but copper and aluminium are not. Handle metals carefully, since edges are sharp.",
  "Identifying metals", ["colour: grey, red-brown, yellow", "weight: light or heavy", "magnet test", "handle sharp edges carefully"],
  [("sort", "Ferrous or non-ferrous?", [("f", "Ferrous"), ("n", "Non-ferrous")], [("Mild steel", "f"), ("Copper", "n"), ("Cast iron", "f"), ("Aluminium", "n"), ("Brass", "n"), ("Stainless steel", "f")])],
  "What types of metals are there?", ["<b>Ferrous</b>: contain iron.", "<b>Non-ferrous</b>: no iron.", "An <b>alloy</b> is a mixture of metals.", "Identify by <b>colour, weight and magnet</b>."],
  "Differentiate ferrous from non-ferrous metals, with an example of each. (4 marks)", "Ferrous metals contain iron (for example mild steel); non-ferrous metals do not (for example copper or aluminium).",
  [("m", "Copper is a:", "non-ferrous metal", ["ferrous metal", "gas", "wood"]), ("t", "A magnet is attracted to steel.", True), ("m", "Brass is a mixture of copper and:", "zinc", ["wood", "iron", "water"])]),
 tp("Physical Properties of Metals",
  "Physical properties describe how a material looks and behaves. Metals are usually hard and strong. They are shiny when polished and have a metallic lustre. They are heavy for their size, and most are solid at room temperature. They are good conductors of heat and electricity.",
  "Common properties of metals", ["hard and strong", "shiny when polished", "heavy, solid", "good conductors"],
  "Other properties matter too. Ductile metals can be drawn into wires, as copper is. Malleable metals can be hammered into sheets, as aluminium and gold are. Iron and steel are magnetic. Metals have high melting points, and some rust: iron and steel rust when wet, but aluminium and copper do not rust in the same way.",
  "More properties", ["ductile: drawn into wire", "malleable: hammered into sheets", "magnetic: iron and steel", "iron and steel rust"],
  [("match", "Match the property to its meaning", [("Ductile", "Can be drawn into wire"), ("Malleable", "Can be hammered into sheets"), ("Conductor", "Lets heat or electricity pass"), ("Magnetic", "Attracted by a magnet")])],
  "What are the physical properties of metals?", ["<b>Hard</b>, strong and shiny.", "<b>Conduct</b> heat and electricity.", "<b>Ductile</b> and <b>malleable</b>.", "Iron and steel are <b>magnetic</b> and can <b>rust</b>."],
  "State two physical properties of metals. (2 marks)", "Any two: hard, shiny, conduct heat and electricity, ductile, malleable.",
  [("m", "A metal that can be drawn into a wire is:", "ductile", ["brittle", "soft wood", "liquid"]), ("t", "Metals conduct electricity.", True), ("m", "Iron and steel can:", "rust", ["melt in cold", "turn to wood", "float in air"])]),
 tp("Practical Tests on Metals",
  "We can test metal samples safely. For magnetism, bring a magnet near each sample and record which are attracted. For heat conduction, hold a short rod in warm (not boiling) water with a thermometer or touch carefully, and see how fast the other end warms. Use safety gear and have an adult supervise.",
  "Testing for magnetism and heat", ["magnet test", "warm water, not boiling", "record results", "wear safety gear; adult supervises"],
  "For electrical conduction, connect a sample in a circuit with a battery and a small bulb. If the bulb lights, the sample conducts. Never test with mains electricity. Record your results in a table: sample, colour, magnetic or not, conducts or not. Discuss why some results differ and share findings.",
  "Testing for electricity", ["battery and small bulb circuit", "bulb lights: conductor", "never use mains electricity", "record in a table"],
  [("act", "Examine properties of metals", "Test samples of metals for magnetism and conduction and record results.", ["Collect samples such as steel, copper and aluminium.", "Test each with a magnet.", "Test each in a battery-and-bulb circuit.", "Record and discuss the table."])],
  "How do we test metals?", ["<b>Magnet</b> test for magnetism.", "<b>Battery and bulb</b> for conduction.", "Never use <b>mains power</b>.", "<b>Record</b> results."],
  "State a safe way to test whether a metal conducts electricity. (2 marks)", "Place it in a circuit with a battery and a small bulb; if the bulb lights it conducts. Do not use mains electricity.",
  [("m", "A bulb that lights shows the metal is a:", "conductor", ["insulator", "wood", "magnet only"]), ("t", "It is safe to test conduction with mains electricity.", False), ("m", "Results are best recorded in:", "a table", ["a rumour", "nothing", "a song"])]),
 tp("Uses of Metallic Materials",
  "Metals are used according to their properties. Steel is strong, so it is used for nails, roofing sheets, bridges, tools and machines. Copper conducts well and is ductile, so it makes electric wires and cooking pots. Aluminium is light and does not rust easily, so it is used for window frames, utensils and aircraft.",
  "Matching metals to uses", ["steel: nails, bridges, tools", "copper: wires, pots", "aluminium: window frames", "uses follow the properties"],
  "More examples: brass is used for taps and musical instruments, zinc coats iron roofing sheets to protect them from rust (galvanised sheets), and lead is used in some batteries. Using metals in production gives us tools, buildings and transport. We should use them with care and recycle scrap metal.",
  "More uses and care", ["brass: taps; zinc: galvanising", "lead in batteries", "metals give tools and buildings", "recycle scrap metal"],
  [("match", "Match the metal to its use", [("Copper", "Electric wires"), ("Aluminium", "Window frames"), ("Steel", "Bridges and nails"), ("Zinc", "Coating roofing sheets")])],
  "What are metals used for?", ["<b>Steel</b>: strong structures and tools.", "<b>Copper</b>: wires.", "<b>Aluminium</b>: light, rust-free items.", "<b>Recycle</b> scrap metal."],
  "Give a use of copper and explain why it is suitable. (2 marks)", "Electric wires, because copper conducts electricity well and is ductile.",
  [("m", "Electric wires are made from copper because it:", "conducts well", ["floats", "glows", "is made of wood"]), ("m", "Aluminium is used for window frames because it is:", "light and does not rust easily", ["very heavy", "very soft", "breakable"]), ("t", "Scrap metal can be recycled.", True)]),
]
GAME = [("A metal that contains iron", "ferrous"), ("A mixture of metals", "alloy"), ("A metal that can be drawn into a wire", "ductile"), ("A metal that can be hammered into sheets", "malleable")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
