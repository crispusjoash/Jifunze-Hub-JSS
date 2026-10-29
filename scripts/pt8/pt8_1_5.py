"""Pre-Technical Studies Grade 8: 1.5 Electrical Safety and First Aid (from the rationalised Grade 8 Pre-Technical notes; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_pt8

ID, TITLE = "1-5", "Electrical Safety and First Aid"
KIQ = ["How can we avoid electrical accidents and give first aid?"]
OUT = [("a", "Identify electrical hazards and the injuries they cause"), ("b", "Describe causes of electrical accidents and safe practices"), ("c", "Describe first aid for electric shock")]
GLOSS = [("Electric shock", "The effect on the body when electric current passes through it."), ("Electrocution", "Death caused by electric shock."), ("Overloading", "Plugging in more load than a circuit can carry, which makes it overheat."), ("Isolate", "To switch off and disconnect equipment from the power supply."), ("Insulation", "A covering that stops current from escaping from a wire.")]
T = [
 dict(name="Electrical Hazards and Injuries",
  beats=[("Electricity is a hazard because it can cause shock and burns, fires from faults, and explosions where flammable gases or dust are present. Injuries include severe pain, heart failure, breathing difficulty, muscle spasms, tissue and nerve damage, burns and death by electrocution.",
          "Hazards and injuries", ["shock and burns", "fires from faults", "explosions near flammable gas", "heart and breathing failure"]),
         ("The harm depends on the voltage and current, the path through the body, how long the contact lasts and the resistance: wet skin lets more current flow. Even a small current at household voltage can be deadly. Arcing also causes burns and eye damage.",
          "What decides how serious a shock is", ["voltage and current", "path through the body", "length of contact", "wet skin lowers resistance"])],
  prac=[("sort", "Is it an electrical hazard?", [("h", "Hazard"), ("s", "Safe")], [("Frayed cable", "h"), ("Wet hands on a socket", "h"), ("Plug with a proper cover", "s"), ("Too many plugs on one socket", "h")])],
  rev=("ul", "What are the main electrical hazards?", ["<b>Electric shock</b> and <b>burns</b>.", "<b>Fires</b> started by electrical faults.", "<b>Explosions</b> where flammable gas or dust is present.", "Harm depends on <b>current, path, time and wet skin</b>."], True),
  ex=("State two injuries caused by electric shock. (2 marks)", "Burns and heart or breathing failure."),
  quiz=[("m", "Wet skin makes an electric shock:", "more dangerous", ["safer", "harmless", "weaker"]), ("t", "A fire can be started by an electrical fault.", True)]),
 dict(name="Causes of Electrical Accidents and Safe Practices",
  beats=[("Most electrical accidents happen when equipment is not isolated before work, live systems are thought to be dead, there is no training, equipment is damaged or poorly maintained, devices are used in wet conditions or sockets are overloaded and overheat.",
          "Causes of electrical accidents", ["no isolation before work", "lack of training", "faulty, damaged equipment", "wet conditions; overloading"]),
         ("Do: have electrical work done by trained people, check equipment before use, switch off and unplug before cleaning or repair, unroll extension reels fully, and label and clear isolators. Do not: overload sockets, force a plug, use equipment with wet hands or near water, daisy-chain extension leads or pull a plug out by its cable.",
          "Do and do not", ["trained people only; pre-use checks", "unplug before cleaning or repair", "no overloading or daisy-chaining", "no wet hands; do not pull the cable"])],
  prac=[("scen", "Safe or not?", "A learner is about to pull a plug out of the wall by tugging the cable. What should happen?", ("Switch off and hold the plug, not the cable.", "Right."), [("Pull harder.", "Pulling the cable damages the wire.")])],
  rev=("tb", "Do and do not with electricity", ["Do", "Do not"], [["Use trained people for repairs", "Do not repair live equipment yourself"], ["Switch off and unplug before cleaning", "Do not use equipment with wet hands"], ["Check cables before use", "Do not overload sockets"], ["Unroll extension reels fully", "Do not daisy-chain extension leads"]]),
  ex=("Give two ways of preventing electrical accidents at home. (2 marks)", "Do not overload sockets; do not touch switches with wet hands."),
  quiz=[("m", "Overloading a socket may cause:", "overheating and fire", ["cooler wires", "free power", "louder sound"]), ("t", "Equipment should be switched off and unplugged before cleaning.", True)]),
 dict(name="First Aid for Electric Shock",
  beats=[("Never touch a person who is still in contact with electricity. First switch off the power at the main switch, or stand on dry insulating material and push the person away with a dry wooden object. Then call for emergency help.",
          "Making the scene safe", ["do not touch the casualty first", "switch off the power", "use a dry wooden object", "call for help"]),
         ("Check breathing and response. If breathing has stopped, start rescue breathing and chest compressions if trained. Cool burns with cool running water, cover them with a clean dry dressing and treat for shock by lying the person down. Everyone who has had an electric shock should see a doctor.",
          "Treating the casualty", ["check breathing", "rescue breathing if trained", "cool and cover burns", "everyone must see a doctor"])],
  prac=[("order", "Put the first-aid steps in order", ["Switch off the power", "Call for emergency help", "Check breathing", "Cool and cover any burns", "Take the person to a doctor"])],
  rev=("ol", "What do we do for a person who has had an electric shock?", ["<b>Do not touch</b> them while they are live.", "<b>Switch off</b> the power.", "<b>Call</b> for help.", "<b>Check</b> breathing; give rescue breathing if trained.", "<b>Cool and cover</b> burns.", "Take them to a <b>doctor</b>."], True),
  ex=("State the first step when someone is being shocked by a live appliance. (1 mark)", "Switch off the power supply."),
  quiz=[("m", "The first step when a person is stuck to a live wire is to:", "switch off the power", ["pull them with your hands", "pour water", "run away"]), ("t", "Everyone who has had an electric shock should see a doctor.", True)]),
]
GAME = [("The effect of current passing through the body", "electric shock"), ("To switch off and disconnect", "isolate"), ("Too much load on a circuit", "overloading"), ("A covering that stops current escaping", "insulation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_pt8.GLOSS.get(ID, []), more_pt8.extend(ID, T), GAME, hero='zuri')
