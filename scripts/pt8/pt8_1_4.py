"""Pre-Technical Studies Grade 8: 1.4 Personal Protective Equipment and Workplace Safety (from the rationalised Grade 8 Pre-Technical notes; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_pt8

ID, TITLE = "1-4", "Personal Protective Equipment and Workplace Safety"
KIQ = ["How does personal protective equipment keep workers safe?"]
OUT = [("a", "Identify types of personal protective equipment and what each protects"), ("b", "Explain the importance of PPE and workplace safety rules"), ("c", "Describe how to check and care for PPE")]
GLOSS = [("PPE", "Personal protective equipment: clothing and gear that protect the wearer from injury or infection."), ("Hazard", "Anything that can cause harm."), ("Respirator", "A mask that protects the lungs from dust, gas or chemicals."), ("Harness", "Straps that hold a worker safe when working at a height."), ("Hard hat", "A helmet that protects the head from falling objects.")]
T = [
 dict(name="Types of PPE",
  beats=[("Personal protective equipment, PPE, is clothing and gear that protects the wearer's body from injury or infection. It guards against physical, electrical, heat, chemical and biological hazards and harmful gases. We wear the right PPE for each job.",
          "What is PPE?", ["protective clothing and gear", "physical, heat, electrical hazards", "chemicals, germs, gases", "right PPE for the right job"]),
         ("Head: hard hats against falling objects. Eyes and face: goggles and face shields. Breathing: masks and respirators. Hearing: ear muffs and plugs. Hands: gloves. Feet and legs: safety boots and knee pads. Body: overalls, aprons and high-visibility vests. Falls from a height: harness and lanyard.",
          "PPE for each part of the body", ["hard hat; goggles and face shield", "respirator; ear muffs", "gloves; safety boots", "overalls; harness"])],
  prac=[("match", "Match the PPE to the hazard", [("Hard hat", "Falling objects"), ("Goggles", "Splashes and dust in the eyes"), ("Ear muffs", "Loud noise"), ("Harness", "Falls from a height"), ("Rubber gloves", "Heat, chemicals and electric shock")])],
  rev=("tb", "Which PPE protects which part of the body?", ["Part", "PPE", "Protects from"], [["Head", "Hard hat", "Falling or hitting objects"], ["Eyes and face", "Goggles, face shield", "Splashes, dust, sparks"], ["Lungs", "Respirator, mask", "Dust, gas, germs"], ["Ears", "Ear muffs, plugs", "Loud noise"], ["Hands", "Gloves", "Cuts, burns, chemicals"], ["Feet", "Safety boots", "Falling objects, hot or wet floors"], ["Body", "Overalls, apron, vest", "Heat, chemicals, being unseen"], ["Whole body at a height", "Harness, lanyard", "Falls"]]),
  ex=("Name the PPE used to protect the head and the ears. (2 marks)", "A hard hat protects the head; ear muffs or plugs protect the ears."),
  quiz=[("m", "A hard hat protects the:", "head", ["feet", "ears", "hands"]), ("m", "Which PPE protects the lungs?", "respirator", ["gloves", "boots", "ear muffs"]), ("t", "Safety harnesses protect workers from falls.", True)]),
 dict(name="Importance of PPE and Workplace Safety Rules",
  beats=[("PPE prevents injuries, protects workers from harmful chemicals, prevents the spread of germs, helps businesses obey safety rules and improves productivity. It supports workers, as safety boots and ropes do, and it must be worn all the time it is needed.",
          "Why wear PPE", ["prevents injuries", "protects from chemicals and germs", "obeys safety regulations", "better productivity"]),
         ("Basic safety rules: follow the dress code, wear the safety gear for the job, keep personal hygiene, take responsibility for your own safety, follow instructions and report hazards, keep the work area tidy, and never use machines without training.",
          "Workplace safety rules", ["follow the dress code", "wear the safety gear", "keep clean and tidy", "report hazards; get trained"])],
  prac=[("sort", "Safe or unsafe?", [("s", "Safe"), ("u", "Unsafe")], [("Wearing goggles when grinding", "s"), ("Using a machine you have not been trained on", "u"), ("Reporting a broken ladder", "s"), ("Wearing sandals in a workshop", "u")])],
  rev=("ul", "Why is PPE and following safety rules important?", ["PPE <b>prevents injury</b> and <b>infection</b>.", "It protects from <b>chemicals, heat, noise, dust</b>.", "It helps businesses <b>obey the law</b> and work better.", "Rules: <b>dress code, safety gear, hygiene, take responsibility, report hazards</b>."], True),
  ex=("State two reasons for wearing PPE at work. (2 marks)", "To prevent injury and to protect against chemicals or germs."),
  quiz=[("m", "A safety rule is to:", "report hazards", ["ignore damage", "run in the workshop", "remove guards"]), ("t", "A worker is responsible for his or her own safety.", True)]),
 dict(name="Checking and Caring for PPE",
  beats=[("Check PPE before every use. Goggles need clear, uncracked lenses and a firm strap. Hard hats must have no dents and must be replaced after any heavy impact. Gloves must fit and be free from cuts and chemicals. Boots need non-slip soles. Harness straps must be free from tears and buckles secure.",
          "Checking PPE", ["goggles: no cracks", "hard hat: no dents; replace after impact", "gloves: no cuts or chemicals", "harness: straps and buckles secure"]),
         ("Care: clean and disinfect after use, store away from sunlight and heat, never share masks or respirators, change filters and disposable masks as advised, replace damaged items at once and train in how to wear each item correctly.",
          "Caring for PPE", ["clean and disinfect", "store out of direct sun", "do not share masks", "replace damaged items"])],
  prac=[("act", "PPE inspection", "Inspect a set of PPE at school or at home and note its condition.", ["List each item.", "Check for damage.", "Say whether it is safe to use.", "Suggest care steps."])],
  rev=("ul", "How do we check and care for PPE?", ["<b>Inspect</b> before each use.", "<b>Replace</b> damaged or impacted items.", "<b>Clean</b> and <b>disinfect</b> after use.", "<b>Store</b> away from heat and sunlight.", "<b>Do not share</b> masks or respirators."], True),
  ex=("State two things to check on a hard hat. (2 marks)", "That it has no dents or cracks and that it has not been in a heavy impact."),
  quiz=[("m", "A hard hat that has taken a heavy blow should be:", "replaced", ["painted", "used again", "shared"]), ("t", "Masks and respirators should be shared to save money.", False)]),
]
GAME = [("Clothing and gear that protects the wearer", "ppe"), ("A helmet for the head", "hard hat"), ("Anything that can cause harm", "hazard"), ("Straps to prevent falls", "harness")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_pt8.GLOSS.get(ID, []), more_pt8.extend(ID, T), GAME, hero='zuri')
