"""Pre-Technical Studies Grade 7: 4.1 Measuring and Marking Out Tools (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "4-1", "Measuring and Marking Out Tools"
KIQ = ["Why are measuring and marking out tools important in the work environment?", "How do we choose the correct tool for a task?"]
OUT = [("a", "Identify measuring tools used in the work environment"), ("b", "Identify marking out tools used in the work environment"), ("c", "Select the correct tool for a given task"), ("d", "Use measuring and marking out tools to perform a task"), ("e", "Care for the tools and recognise their importance")]
GLOSS = [("Measuring tool", "A tool used to find length, mass, time or electrical quantities."), ("Marking out tool", "A tool used to draw lines and points on a material before cutting or shaping."), ("Calliper", "A tool used to measure thickness, diameter or small lengths accurately."), ("Try-square", "A tool for marking and checking right angles."), ("Scriber", "A pointed steel tool for marking lines on metal.")]
T = [
 tp("Measuring Tools",
  "Measuring tools find size and quantity. A tape measure and a steel rule measure length. Callipers measure thickness and diameter accurately. A weighing balance measures mass. A stop watch measures time. An ammeter measures electric current and a voltmeter measures voltage. Each has its own unit.",
  "Common measuring tools", ["tape measure, steel rule: length", "calliper: thickness, diameter", "balance: mass; stop watch: time", "ammeter, voltmeter: electricity"],
  "Use a tool that suits the job. A tape measure is flexible and good for long or curved lengths such as a wall or a waist. A steel rule is rigid and accurate for short straight lengths and for marking. Callipers give more exact readings for round or thin parts such as a pipe or a bolt.",
  "Which measuring tool to use", ["tape: long or curved lengths", "steel rule: short straight lengths", "calliper: exact small sizes", "match tool to task"],
  [("match", "Match the tool to what it measures", [("Tape measure", "Length"), ("Weighing balance", "Mass"), ("Stop watch", "Time"), ("Ammeter", "Electric current")])],
  "What are the measuring tools?", ["<b>Tape measure</b> and <b>steel rule</b>: length.", "<b>Calliper</b>: thickness and diameter.", "<b>Balance</b>: mass; <b>stop watch</b>: time.", "<b>Ammeter</b> and <b>voltmeter</b>: electricity."],
  "Name the tool used to measure mass and the tool used to measure time. (2 marks)", "A weighing balance measures mass and a stop watch measures time.",
  [("m", "Which tool measures time?", "stop watch", ["calliper", "steel rule", "voltmeter"]), ("m", "The diameter of a pipe is best measured with:", "a calliper", ["a stop watch", "a balance", "an ammeter"]), ("t", "A voltmeter measures voltage.", True)]),
 tp("Marking Out Tools",
  "Marking out means drawing lines and points on a material before it is cut or shaped. Tools are the pencil and marking knife for wood, the scriber and dot punch for metal, the marking gauge for lines parallel to an edge, the divider for circles and equal steps, and the try-square for right angles. Marking out gives accurate cuts.",
  "Common marking out tools", ["pencil, marking knife: wood", "scriber, dot punch: metal", "marking gauge: parallel lines", "divider and try-square"],
  "How they work: a try-square has a blade and a stock and marks or checks a right angle (90 degrees). A marking gauge has a stock and a pin and scratches a line at a set distance from an edge. A divider has two sharp points; opening them to a set size lets us step off equal lengths or scribe circles. A dot punch makes small dents to guide a drill. Handle the sharp points carefully.",
  "How each tool works", ["try-square: 90 degree angles", "marking gauge: set distance from edge", "divider: circles, equal steps", "dot punch: dents to guide a drill"],
  [("match", "Match the tool to its job", [("Try-square", "Marking right angles"), ("Scriber", "Marking lines on metal"), ("Marking gauge", "Lines parallel to an edge"), ("Dot punch", "Making small dents to guide a drill")])],
  "What are the marking out tools?", ["<b>Pencil</b> and <b>marking knife</b> for wood.", "<b>Scriber</b> and <b>dot punch</b> for metal.", "<b>Try-square</b>: right angles.", "<b>Divider</b> and <b>marking gauge</b>."],
  "State the use of a try-square. (1 mark)", "Marking and checking right angles (90 degrees).",
  [("m", "Marking lines on metal is done with a:", "scriber", ["pencil only", "stop watch", "balance"]), ("m", "A marking gauge marks:", "lines parallel to an edge", ["circles in the sky", "time", "weight"]), ("t", "Marking out is done before cutting.", True)]),
 tp("Selecting the Right Tool for a Task",
  "Selecting the right tool saves time and prevents waste. First understand the task: what must be measured or marked, and on which material. Then decide how exact it must be. To mark a straight cut on timber, use a try-square and pencil. To scribe a line on steel, use a scriber and steel rule. To measure a bolt diameter, use a calliper.",
  "Choosing a tool", ["understand the task", "consider the material", "consider the accuracy needed", "choose the tool"],
  "Check the tool before using it. Does it have clear markings? Is the blade straight? Is the tip sharp but safe? Is the tool clean and not damaged? A bent rule or a loose try-square gives wrong measurements. Replace or repair faulty tools. Ask your teacher when unsure which tool to use.",
  "Checking a tool", ["clear markings", "straight blade", "no damage or looseness", "repair or replace faulty tools"],
  [("scen", "Choose the best tool", "A learner must find the diameter of a small pipe accurately. Which tool is best?", ("A calliper.", "Right: callipers measure diameter and thickness accurately."), [("A stop watch.", "A stop watch measures time, not size."), ("A weighing balance.", "A balance measures mass, not diameter.")]), ("match", "Match the task to the best tool", [("Mark a right angle on a plank", "Try-square"), ("Measure a long wall", "Tape measure"), ("Scribe a line on steel", "Scriber")])],
  "How do we select a tool?", ["Know the <b>task</b> and <b>material</b>.", "Decide the <b>accuracy</b> needed.", "<b>Check</b> the tool is in good order.", "Ask when <b>unsure</b>."],
  "State two things to check before using a measuring tool. (2 marks)", "That the markings are clear and the tool is straight and undamaged.",
  [("m", "A bent steel rule will give:", "wrong measurements", ["perfect measurements", "music", "colour"]), ("t", "We should choose a tool according to the task and material.", True), ("m", "To measure the length of a wall, the best tool is a:", "tape measure", ["calliper", "scriber", "dot punch"])]),
 tp("Measuring and Marking Out in Practice",
  "Measure accurately. Place the zero end of the rule at the start. Look straight down at the mark to avoid reading errors. Read the number carefully in millimetres or centimetres. Measure twice and cut once. Record the result and the unit. Mark with a sharp pencil so the line is thin and exact.",
  "Taking accurate measurements", ["start at zero", "look straight down", "measure twice, cut once", "record the unit"],
  "A practical task: measure a piece of wood 300 mm long and mark a right-angled line across it. Place the stock of the try-square against the straight edge, draw along the blade with a sharp pencil, check with the tape measure, and compare with a partner. Keep sharp tools away from your face and carry them with points down.",
  "Practical task", ["measure 300 mm", "try-square against the edge", "draw along the blade", "carry tools point down"],
  [("order", "Put the steps of marking out in order", ["Select the correct tools", "Measure the length from the edge", "Mark the point with a sharp pencil", "Place the try-square and draw the line", "Check the measurements"])],
  "How do I measure and mark out well?", ["Start at <b>zero</b>; look straight at the mark.", "<b>Measure twice</b>, cut once.", "Use a <b>sharp pencil</b>.", "<b>Handle sharp tools</b> safely."],
  "State two ways of getting accurate measurements. (2 marks)", "Start from zero and read straight on; measure twice before cutting.",
  [("m", "'Measure twice, cut once' means:", "check before you cut", ["cut twice", "never measure", "measure after cutting"]), ("t", "Reading a measurement from the side can cause errors.", True), ("m", "Sharp tools should be carried:", "with the points down", ["pointing at people", "swung around", "in the mouth"])]),
 tp("Caring for Measuring and Marking Out Tools",
  "Caring for tools keeps them accurate and safe. Clean them after use and wipe metal tools dry. Lightly oil steel tools to prevent rust. Store each tool in its place: rules and squares flat or hanging, dividers and scribers with their points covered, and calliper jaws closed. Do not drop tools or use them for the wrong job.",
  "Cleaning and storing", ["clean and dry after use", "oil steel tools lightly", "cover sharp points", "store in the proper place"],
  "Do not use a rule as a lever or a try-square as a hammer. Keep tools away from heat and water. Check regularly and report damaged tools. Good care also prevents injuries and saves money, because tools last longer. Return tools after use and share them fairly.",
  "Using tools properly", ["do not misuse tools", "keep from heat and water", "report damage", "return and share fairly"],
  [("sort", "Good or poor care of tools?", [("g", "Good care"), ("p", "Poor care")], [("Wiping a steel rule dry", "g"), ("Using a try-square as a hammer", "p"), ("Covering the points of dividers", "g"), ("Leaving a tape measure in the rain", "p"), ("Returning tools to the store", "g")])],
  "How do we care for tools?", ["<b>Clean</b> and <b>dry</b> after use.", "<b>Oil</b> steel tools lightly.", "<b>Cover</b> sharp points; store properly.", "<b>Do not misuse</b> tools."],
  "State two ways of caring for measuring tools. (2 marks)", "Clean and dry them after use; store them properly and do not misuse them.",
  [("m", "To prevent rust on steel tools, we:", "wipe dry and oil lightly", ["leave them wet", "put them in the rain", "scratch them"]), ("t", "Good care makes tools last longer.", True), ("m", "A try-square should not be used as a:", "hammer", ["tool to mark angles", "tool to check angles", "tool kept clean"])]),
]
GAME = [("A tool that measures thickness and diameter", "calliper"), ("A tool for marking right angles", "try-square"), ("A pointed steel tool for marking metal", "scriber"), ("A tool that measures mass", "balance")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
