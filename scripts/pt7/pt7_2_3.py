"""Pre-Technical Studies Grade 7: 2.3 Plane Geometry (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "2-3", "Plane Geometry"
KIQ = ["How are combined shapes applied in day-to-day life?"]
OUT = [("a", "Describe methods of dimensioning drawings"), ("b", "Construct combined shapes used in a work environment"), ("c", "Dimension combined shapes"), ("d", "Appreciate plane geometry in the work environment")]
GLOSS = [("Dimensioning", "Adding sizes to a drawing using lines, arrows and numbers."), ("Combined shape", "A shape made by joining two or more simple shapes."), ("Extension line", "A thin line that extends from the object to show where a dimension is taken."), ("Dimension line", "A thin line with arrowheads that shows the measurement."), ("Arc", "A part of the edge of a circle.")]
T = [
 tp("Methods of Dimensioning",
  "Dimensioning gives the sizes of an object on a drawing. A dimension has an extension line, a dimension line with arrowheads, and the number. Dimensions are written in millimetres, and the unit is not repeated on each one. Write the number above the dimension line so it can be read easily.",
  "Parts of a dimension", ["extension lines", "dimension line with arrows", "number in millimetres", "written above the line"],
  "There are four kinds of dimensions. Linear dimensions show straight lengths and heights. Radial dimensions show the radius of an arc or circle with R. Angular dimensions show angles in degrees. Arc dimensions show the length of a curved edge. Choose the kind that suits the part you are measuring.",
  "Kinds of dimensions", ["linear: length and height", "radial: radius, R", "angular: degrees", "arc: curved length"],
  [("match", "Match the dimension type to what it shows", [("Linear", "A straight length"), ("Radial", "The radius of a circle or arc"), ("Angular", "An angle in degrees"), ("Arc", "The length of a curved edge")])],
  "How do we dimension a drawing?", ["Use <b>extension</b> and <b>dimension</b> lines.", "Write numbers in <b>millimetres</b>.", "Types: <b>linear, radial, angular, arc</b>."],
  "Name two parts of a dimension. (2 marks)", "Any two: extension line, dimension line with arrowheads, number.",
  [("m", "A dimension line has:", "arrowheads", ["flowers", "stars", "wheels"]), ("m", "The radius of a circle is shown with:", "R", ["L", "H", "W"]), ("t", "Dimensions are normally given in millimetres.", True)]),
 tp("Constructing Combined Shapes",
  "A combined shape is made by joining simple shapes, such as a square and a semicircle to make a window or a door with an arch. Combined shapes are found in doors, tables, tiles, logos and tools. To draw one, break it into simple shapes first.",
  "What a combined shape is", ["join simple shapes", "square plus semicircle", "found in windows, doors, tools", "break it into simple shapes"],
  "To draw a combined shape: draw a light centre line, construct the main shape such as a rectangle with a ruler and set square, find the centre of the top edge, then use compasses to draw the semicircle. Check all measurements, then darken the outline and rub out the light construction lines.",
  "Steps in drawing", ["draw the main shape", "find the centre", "draw the arc with compasses", "darken the outline"],
  [("order", "Put the steps of drawing a door with an arched top in order", ["Draw a light centre line", "Draw the rectangle", "Mark the centre of the top edge", "Draw the semicircle with compasses", "Darken the outline"])],
  "How do we construct combined shapes?", ["Split into <b>simple shapes</b>.", "Draw the <b>main shape</b> first.", "Use <b>compasses</b> for arcs.", "<b>Darken</b> the final outline."],
  "What is a combined shape? (2 marks)", "A shape made by joining two or more simple shapes.",
  [("m", "A door with an arched top is a combination of a rectangle and a:", "semicircle", ["triangle", "star", "cross"]), ("t", "Compasses are used to draw arcs.", True), ("m", "Before drawing a combined shape, we should:", "break it into simple shapes", ["guess the size", "skip the plan", "use no tools"])]),
 tp("Dimensioning Combined Shapes",
  "After drawing, we dimension. There are three ways of showing dimensions on combined shapes. In parallel dimensioning, all dimensions start from one baseline and run in parallel. In chain dimensioning, dimensions follow one another in a line. In combined dimensioning, both are used on the same drawing.",
  "Three forms of dimensioning", ["parallel: from one baseline", "chain: one after another", "combined: both together", "choose the clearest"],
  "Dimension carefully. Put dimensions outside the shape where possible. Do not cross dimension lines. Place the smaller dimensions nearer the shape and the larger ones further out. Give every size needed to make the object and do not repeat any. Check your drawing against a partner's.",
  "Rules for neat dimensions", ["place outside the shape", "do not cross dimension lines", "small near, large far", "no repeats"],
  [("match", "Match the method to its description", [("Parallel", "All dimensions run from one baseline"), ("Chain", "Dimensions follow one another in a line"), ("Combined", "Parallel and chain used together")])],
  "How do we dimension combined shapes?", ["<b>Parallel</b>, <b>chain</b> or <b>combined</b>.", "Place <b>outside</b> the shape.", "Do not <b>cross</b> lines.", "Give <b>every size</b> needed."],
  "Name the three forms of dimensioning. (3 marks)", "Parallel, chain and combined.",
  [("m", "Dimensions running from one baseline are:", "parallel", ["chain", "wavy", "hidden"]), ("t", "Dimension lines should not cross each other.", True), ("m", "Dimensions that follow one another in a row are:", "chain dimensions", ["parallel dimensions", "radius only", "angle only"])]),
 tp("Plane Geometry in the Work Environment",
  "Plane geometry is used in many jobs. Carpenters draw door and window shapes. Tailors cut cloth in shapes. Masons lay out floors and tiles. Welders cut metal shapes. Designers make logos and signs. Mathematics skills of geometry and measurement are the same ones used in drawing.",
  "Where geometry is used", ["carpenters: doors and windows", "masons: floors and tiles", "tailors and welders", "designers: logos and signs"],
  "Accurate drawing saves materials and time because mistakes are found on paper before cutting. Work neatly, check measurements twice and share ideas with others. In groups, draw and dimension a combined shape found around you, such as a window, and present it to the class.",
  "Accuracy and teamwork", ["saves materials and time", "check twice", "share ideas", "draw a shape from your surroundings"],
  [("act", "Draw and dimension a shape", "Choose a combined shape in your surroundings, draw it and add dimensions.", ["Choose a shape such as a window.", "Break it into simple shapes.", "Draw it with correct lines.", "Dimension it and share it."])],
  "Why is plane geometry useful at work?", ["Used by <b>carpenters, masons, tailors, welders</b>.", "Accuracy <b>saves materials</b>.", "Checks <b>mistakes early</b>.", "Learn together by <b>sharing</b>."],
  "State one reason why accurate drawing saves materials. (2 marks)", "Mistakes are found on the drawing before cutting, so less material is wasted.",
  [("m", "Mistakes found on paper before cutting save:", "materials and time", ["nothing", "only noise", "colour"]), ("t", "A mason uses geometry to lay out tiles.", True), ("m", "Geometry in drawing is linked to the learning area of:", "Mathematics", ["Dance only", "Music only", "Sleep"])]),
]
GAME = [("Adding sizes to a drawing", "dimensioning"), ("A shape made by joining simple shapes", "combined shape"), ("Part of the edge of a circle", "arc"), ("Dimensions that all start from one baseline", "parallel")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
