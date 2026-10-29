"""Pre-Technical Studies Grade 7: 2.2 Introduction to Drawing (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "2-2", "Introduction to Drawing"
KIQ = ["Why is drawing referred to as a universal way of communication?"]
OUT = [("a", "Explain the importance of drawing as a means of communication"), ("b", "Distinguish between artistic and technical drawings"), ("c", "Print numbers and letters used in drawing"), ("d", "Draw the types of lines used in drawing"), ("e", "Illustrate the symbols and abbreviations used in drawing")]
GLOSS = [("Technical drawing", "An exact drawing with measurements and rules used to make or build something."), ("Artistic drawing", "A drawing made to express ideas or beauty, with no strict rules."), ("Continuous line", "A line without breaks."), ("Dashed line", "A line made of short even dashes, used for hidden parts."), ("Chain line", "A line of long and short dashes, used for centre lines.")]
T = [
 tp("Drawing as a Means of Communication",
  "A drawing shares ideas without words. People who speak different languages can read the same road sign, map or building plan. This is why drawing is called a universal language. Drawings show shape, size and position better than long descriptions.",
  "A universal language", ["shares ideas without words", "understood in any language", "road signs, maps, plans", "shows shape and size clearly"],
  "Drawings are used in many fields. Builders use plans. Tailors use patterns. Engineers use machine drawings. Farmers use sketches of fields. Using drawings reduces mistakes, because everyone sees the same thing. Sharing clear drawings is a kind of effective communication.",
  "Where drawings are used", ["builders: plans", "tailors: patterns", "engineers: machine drawings", "fewer mistakes"],
  [("match", "Match the person to the drawing they use", [("Builder", "Building plan"), ("Tailor", "Pattern"), ("Engineer", "Machine drawing"), ("Traveller", "Map")])],
  "Why is drawing a universal language?", ["Drawings are <b>understood by all</b>.", "They show <b>shape and size</b> clearly.", "They <b>reduce mistakes</b>.", "Used by <b>builders, tailors and engineers</b>."],
  "Give two reasons why drawing is a universal way of communication. (2 marks)", "It can be understood by people of any language; it shows shape and size clearly.",
  [("m", "A road sign is understood by many people because it uses:", "pictures and symbols", ["long essays", "secret codes", "sounds only"]), ("t", "Drawings can reduce mistakes at work.", True), ("m", "A building plan is used by a:", "builder", ["singer", "driver only", "reader of poems"])]),
 tp("Artistic and Technical Drawing",
  "Artistic drawing expresses ideas, feelings or beauty. The artist may draw freely, such as a landscape, a portrait or a pattern. It has no strict rules of size, so it can be different each time. It is a part of Creative Arts.",
  "Artistic drawing", ["expresses ideas and feelings", "drawn freely", "no strict measurements", "a landscape or a portrait"],
  "Technical drawing gives exact information so that something can be made. It uses set rules, drawing tools, standard lines, symbols and exact measurements. A technical drawing of a stool can be read by any carpenter, who can then make it. It is used in engineering, building and manufacturing.",
  "Technical drawing", ["exact measurements", "standard rules and symbols", "drawn with tools", "used to make things"],
  [("sort", "Artistic or technical?", [("a", "Artistic drawing"), ("t", "Technical drawing")], [("A drawing of a sunset", "a"), ("A plan of a classroom with measurements", "t"), ("A free sketch of a flower", "a"), ("A drawing of a bolt to be made in a workshop", "t"), ("A cartoon", "a")])],
  "How do artistic and technical drawings differ?", ["<b>Artistic</b>: ideas and beauty, free.", "<b>Technical</b>: exact, with rules and measurements.", "Technical drawings are used to <b>make things</b>."],
  "State two differences between artistic and technical drawing. (2 marks)", "Artistic drawing is free and expresses ideas; technical drawing follows rules and exact measurements and is used to make things.",
  [("m", "A drawing used to make a stool is:", "technical", ["artistic", "a doodle", "a cartoon"]), ("t", "Artistic drawing follows strict rules of measurement.", False), ("m", "A free drawing of a sunset is:", "artistic", ["technical", "a machine plan", "a map scale"])]),
 tp("Printing Numbers and Letters, and Types of Lines",
  "In technical drawing, letters and numbers are printed in clear capital letters of equal height so everyone can read them. Use light guide lines to keep them even. Keep letters upright or slanted at the same angle, and space them evenly. Practise printing the alphabet and digits 0 to 9 neatly.",
  "Neat printing of letters and numbers", ["clear capital letters", "equal height", "light guide lines", "even spacing"],
  "Different lines have different meanings. A thick continuous line shows outlines and edges you can see. A thin continuous line shows dimensions and projections. A dashed line shows hidden details. A chain line, made of long and short dashes, shows centres. Draw lines with a sharp pencil and a ruler.",
  "Types of lines", ["thick continuous: outlines", "thin continuous: dimensions", "dashed: hidden details", "chain: centre lines"],
  [("match", "Match the line to its use", [("Thick continuous", "Visible outlines"), ("Thin continuous", "Dimensions"), ("Dashed", "Hidden details"), ("Chain", "Centre lines")])],
  "What are the types of lines in drawing?", ["<b>Thick continuous</b>: outlines.", "<b>Thin continuous</b>: dimensions.", "<b>Dashed</b>: hidden details.", "<b>Chain</b>: centre lines."],
  "Name the line used to show hidden details. (1 mark)", "A dashed line.",
  [("m", "A line used to show hidden details is:", "dashed", ["thick continuous", "wavy", "chain"]), ("m", "Visible outlines use a:", "thick continuous line", ["dashed line", "chain line", "dotted wavy line"]), ("t", "Letters in technical drawing should be neat and of equal height.", True)]),
 tp("Symbols and Abbreviations Used in Drawing",
  "Drawings use symbols to save space. Common symbols include diameter, radius, square, degrees, and the plus or minus sign. A circle with a line through it means diameter, R stands for radius, and a small raised circle means degrees. Learners sketch the symbols to learn them.",
  "Common symbols", ["diameter: a circle with a line", "R: radius", "degrees: small raised circle", "square and tolerance signs"],
  "Abbreviations also save space. Examples: DRG for drawing, A/F for across flats, A/C for across corners, DIA for diameter, MM for millimetres, and CL for centre line. Know them so you can read any drawing correctly. Look them up in textbooks or online using safe sources.",
  "Common abbreviations", ["DRG: drawing", "A/F: across flats", "A/C: across corners", "DIA, mm, CL"],
  [("match", "Match the abbreviation to its meaning", [("DRG", "Drawing"), ("A/F", "Across flats"), ("A/C", "Across corners"), ("mm", "Millimetres")])],
  "Why use symbols and abbreviations?", ["They <b>save space</b>.", "They are <b>standard</b> and easy to read.", "<b>DRG, A/F, A/C, DIA</b> are examples.", "<b>Learn them</b> to read drawings."],
  "Write the meaning of the abbreviation DRG. (1 mark)", "Drawing.",
  [("m", "A/F stands for:", "across flats", ["all fruits", "after finish", "angle fixed"]), ("t", "Symbols and abbreviations help save space on a drawing.", True), ("m", "R in a drawing stands for:", "radius", ["rule", "round", "right"])]),
 tp("Putting Drawing Skills into Practice",
  "Prepare to draw. Collect a drawing board, paper, a sharp HB pencil, a ruler, an eraser and a set square. Fix the paper with masking tape, draw a border and a title block, and keep your hands and tools clean. Use a light pencil first, then darken the final lines.",
  "Preparing to draw", ["drawing board and tools", "fix the paper", "border and title block", "light lines first"],
  "Make a simple technical drawing, such as the plan of a classroom or a stool. Use the correct lines, neat printing and standard symbols. Check that outlines are thick, hidden parts are dashed and lettering is even. Compare with a partner and give kind feedback, then improve your work.",
  "Making and checking a drawing", ["use correct lines", "neat lettering", "check against the rules", "give and take feedback"],
  [("act", "Draw a simple plan", "Draw a simple plan of your classroom or a stool using correct lines and lettering.", ["Prepare your tools and paper.", "Draw a border and title block.", "Use thick outlines and thin dimension lines.", "Check and improve with a partner."])],
  "How do I make a good simple drawing?", ["Prepare <b>tools and paper</b>.", "Use <b>correct lines</b>.", "Print <b>neatly</b>.", "<b>Check</b> your work."],
  "State two tools needed for drawing. (2 marks)", "Any two: drawing board, pencil, ruler, set square, eraser.",
  [("m", "Before drawing, we should first:", "prepare tools and fix the paper", ["rush", "tear the paper", "throw the pencil"]), ("t", "Light pencil lines are used first, then darkened.", True), ("m", "A set square is used to draw:", "angles and straight lines", ["songs", "fires", "food"])]),
]
GAME = [("An exact drawing used to make things", "technical drawing"), ("A line used for hidden details", "dashed"), ("A line of long and short dashes", "chain"), ("A drawing that expresses ideas freely", "artistic")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
