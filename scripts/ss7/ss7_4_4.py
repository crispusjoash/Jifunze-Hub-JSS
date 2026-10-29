"""Social Studies Grade 7: 4.4 Earth and the Solar System"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-4", "Earth and the Solar System"
KIQ = ["Why is it important to understand the solar system?"]
OUT = [('a', 'Describe the origin of the earth'), ('b', 'Explore the size, shape and position of the earth in the solar system'), ('c', 'Examine the effects of rotation and revolution of the earth on human activities and illustrate the internal structure of the earth')]
GLOSS = [("Solar system", "The sun and the planets and other bodies that move around it."), ("Rotation", "The spinning of the earth on its axis once in about 24 hours."), ("Revolution", "The movement of the earth around the sun once in about 365¼ days."), ("Crust", "The thin, hard outer layer of the earth."), ("Mantle", "The thick, hot layer of rock between the crust and the core.")]
T = [
 dict(name="Origin of the Earth",
  beats=[("Many communities have stories about how the earth began, usually saying that God made it. Scientists have also suggested theories. The Nebula Cloud Theory says the sun and planets formed from a huge rotating cloud of gas and dust, which cooled and formed the sun in the centre and planets around it.", "Stories and the Nebula theory", ["community stories: God made it", "scientific theories", "Nebula Cloud Theory", "gas and dust cloud formed the sun and planets"]),
         ("The Passing Star Theory says that a huge star passed close to the sun and pulled out hot gases from it. The gases cooled and broke into pieces that became the planets. Scientists continue to study the origin using telescopes and space missions. We respect both religious beliefs and scientific explanations.", "Passing Star theory", ["a star passed near the sun", "gases pulled out of the sun", "gases cooled into planets", "studied with telescopes"])],
  prac=[("match", "Match the theory to its idea", [("Nebula Cloud Theory", "A cloud of gas and dust formed the sun and planets"), ("Passing Star Theory", "A star pulled gases from the sun"), ("Community stories", "God made the earth"), ("Telescope", "Used to study space")]), ("act", "Share stories", "Share stories from your community on the origin of the earth.", ["Ask elders.", "Write the story.", "Share.", "Compare."])],
  rev=("ul", "What are the theories on the origin of the earth?", ["<b>Nebula Cloud Theory</b>: a cloud of gas and dust.", "<b>Passing Star Theory</b>: a star pulled gases from the sun.", "Communities have <b>stories</b> too."], True),
  ex=("Name two theories of the origin of the earth. (2 marks)", "The Nebula Cloud Theory and the Passing Star Theory."),
  quiz=[("m", "The sun and planets formed from a cloud of gas in the:", "Nebula Cloud Theory", ["Passing Star Theory", "Big Tree Theory", "Ocean Theory"]), ("m", "Which instrument studies space?", "telescope", ["thermometer", "rain gauge", "compass"]), ("t", "We should respect different explanations of the earth's origin.", True)]),
 dict(name="The Earth in the Solar System",
  beats=[("The solar system is the sun and everything that moves around it. It has eight planets in order from the sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune. Earth is the third planet from the sun and is the only one known to have life, because it has water, air and a suitable temperature.", "The planets", ["the sun at the centre", "eight planets", "Earth is the third", "only known planet with life"]),
         ("The earth is nearly round, slightly flattened at the poles; this shape is called a geoid or oblate spheroid. Its circumference at the equator is about 40,000 km and its diameter is about 12,700 km. Proofs of its shape include photographs from space, ships disappearing hull-first over the horizon, and the earth's round shadow on the moon in an eclipse.", "Size and shape", ["almost round", "circumference about 40,000 km", "diameter about 12,700 km", "proofs: space photos, ships, lunar eclipse"])],
  prac=[("order", "Order the first four planets from the sun", ["Mercury", "Venus", "Earth", "Mars"]), ("act", "Model", "Make a model of the solar system and show Earth.", ["Gather materials.", "Place the sun.", "Place planets.", "Label Earth."])],
  rev=("ul", "What is the position, size and shape of the earth?", ["<b>Third planet</b> from the sun.", "Almost <b>round</b>; circumference about 40,000 km.", "The only planet known to have <b>life</b>."], False),
  ex=("Which planet is the earth from the sun? (1 mark)", "The third."),
  quiz=[("m", "The planet closest to the sun is:", "Mercury", ["Earth", "Jupiter", "Neptune"]), ("m", "The earth's shape is nearly:", "round", ["flat", "square", "triangular"]), ("t", "Earth has water and air which support life.", True)]),
 dict(name="Rotation, Revolution and Internal Structure",
  beats=[("Rotation is the earth spinning on its axis from west to east, once in about 24 hours. It causes day and night, and differences in time between places. Revolution is the earth moving round the sun in an orbit once in about 365¼ days (a year). The extra quarter days add up to one day every four years, a leap year with 29 February.", "Rotation and revolution", ["rotation: 24 hours", "causes day and night", "revolution: 365¼ days", "leap year every four years"]),
         ("Because the earth's axis is tilted, revolution causes the changing seasons in places away from the equator and different lengths of day and night. These affect human activities such as farming, clothing, travelling and sports. The inside of the earth has three layers: the crust, the thin rocky outer layer where we live; the mantle, a thick layer of hot rock; and the core, which is very hot and has an outer liquid and inner solid part.", "Effects and structure", ["tilted axis gives seasons", "affects farming and travel", "layers: crust, mantle, core", "core is very hot"])],
  prac=[("sort", "Caused by rotation or revolution?", [("o", "Rotation"), ("v", "Revolution")], [("Day and night", "o"), ("Seasons", "v"), ("A year of 365¼ days", "v"), ("Time differences between places", "o"), ("Spinning on its axis", "o")]), ("act", "Draw it", "Draw and label the three layers of the earth.", ["Draw a circle.", "Add the core.", "Add the mantle.", "Label the crust."])],
  rev=("tb", "Rotation and revolution", ["Movement", "Time taken", "Effect"], [["Rotation", "24 hours", "Day and night"], ["Revolution", "365¼ days", "Seasons, the year"]]),
  ex=("Name the three layers of the earth. (3 marks)", "Crust, mantle and core."),
  quiz=[("m", "The earth spins on its axis in about:", "24 hours", ["12 hours", "7 days", "1 year"]), ("m", "The thin outer layer of the earth is the:", "crust", ["core", "mantle", "axis"]), ("t", "Revolution takes about 365¼ days.", True)])
]
GAME = [("The sun and the bodies that move around it", "solar system"), ("The spinning of the earth on its axis", "rotation"), ("The earth's movement around the sun", "revolution"), ("The thin outer layer of the earth", "crust")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
