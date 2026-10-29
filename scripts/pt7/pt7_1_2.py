"""Pre-Technical Studies Grade 7: 1.2 Safety in the Work Environment (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "1-2", "Safety in the Work Environment"
KIQ = ["Why is safety in the work environment important?", "How can online threats be safeguarded against?"]
OUT = [("a", "Identify potential safety threats in a work environment, physical and online"), ("b", "Outline safety rules and regulations in the work environment"), ("c", "Protect personal data and observe safety when working"), ("d", "Appreciate the importance of safety at work")]
GLOSS = [("Hazard", "Anything that can cause harm."), ("Phishing", "A trick that uses fake messages to steal personal information."), ("Hacking", "Getting into a device or account without permission."), ("Impersonation", "Pretending to be someone else."), ("Cyberbullying", "Using digital devices to hurt or frighten someone.")]
T = [
 tp("Physical Safety Threats",
  "A work environment is any place where work is done, such as a workshop, classroom, laboratory, farm or office. Physical hazards there include sharp tools, moving machines, wet or cluttered floors, electric faults, fire, noise, dust and heavy loads. Knowing the hazards is the first step to staying safe.",
  "Hazards in a work place", ["sharp tools and machines", "wet or cluttered floors", "electric faults and fire", "noise, dust and heavy loads"],
  "Digital devices also face physical threats. A computer can be stolen, damaged by floods, fire or lightning, or fail because of faulty hardware. We protect them with locked rooms, surge protectors, backups and careful handling. Tell a teacher or supervisor about any hazard you see.",
  "Physical threats to devices", ["theft", "natural disasters", "hardware failure", "lock up, back up, report"],
  [("sort", "Which hazard is physical?", [("p", "Physical hazard"), ("n", "Not a physical hazard")], [("A wet floor", "p"), ("A sharp saw left on a bench", "p"), ("A kind greeting", "n"), ("A bare electric wire", "p"), ("A tidy shelf", "n")])],
  "What are the physical threats at work?", ["<b>Sharp tools</b> and moving machines.", "<b>Wet floors</b> and clutter.", "<b>Fire</b> and electric faults.", "<b>Theft</b>, disasters and hardware failure for devices."],
  "State two physical hazards in a workshop. (2 marks)", "For example: sharp tools, moving machines, wet floors, dust, noise, electric faults.",
  [("m", "A hazard is anything that can cause:", "harm", ["music", "profit", "sleep"]), ("t", "A computer can be damaged by floods or fire.", True), ("m", "If you see a hazard, you should:", "report it", ["ignore it", "hide it", "play with it"])]),
 tp("Online Threats",
  "Online threats can hurt us too. Cyberbullying is using devices to hurt or scare someone. Impersonation is pretending to be another person. Phishing uses fake messages or links to steal information. Hacking is getting into a device or account without permission. Friend requests from strangers can also be dangerous.",
  "Common online threats", ["cyberbullying", "impersonation", "phishing", "hacking and unknown friend requests"],
  "Keep safe online. Do not accept requests from people you do not know. Do not click strange links. Use strong passwords and never share them. Keep personal details such as your address, phone number and photos private. Tell a trusted adult if something online makes you afraid or uncomfortable.",
  "Staying safe online", ["do not accept strangers", "do not click strange links", "strong secret passwords", "tell a trusted adult"],
  [("match", "Match the threat to its meaning", [("Phishing", "Fake messages that steal information"), ("Impersonation", "Pretending to be someone else"), ("Cyberbullying", "Using devices to hurt someone"), ("Hacking", "Entering an account without permission")])],
  "How do I stay safe online?", ["Do not accept <b>unknown</b> friend requests.", "Do not click <b>strange links</b>.", "Keep <b>passwords and personal data</b> private.", "<b>Tell an adult</b> about worrying messages."],
  "State two ways of keeping personal data safe online. (2 marks)", "Keep passwords secret; do not share personal details such as address and phone number with strangers.",
  [("m", "A fake message that tries to steal your information is:", "phishing", ["a diary", "a recipe", "a map"]), ("t", "You should share your password with friends.", False), ("m", "A stranger sends a friend request. You should:", "not accept it", ["accept at once", "send your address", "share your password"])]),
 tp("Safety Rules and Regulations",
  "Safety rules protect everyone at work. Follow instructions from the teacher or supervisor. Wear the right clothes and safety gear. Do not run or play in a workshop. Keep floors and benches tidy. Return tools to their places. Never use a tool or machine that you have not been shown how to use.",
  "Rules for a safe workshop", ["follow instructions", "wear safety gear", "no running or playing", "tidy; return tools"],
  "There are rules for computers and the internet too. Use only the devices you are allowed to use. Keep your login private and log out when you finish. Respect other people online. Report anything unsafe. We practise by role playing safe and unsafe behaviour for ourselves and for others.",
  "Rules for digital work", ["use only allowed devices", "keep logins private", "be respectful online", "role play safe behaviour"],
  [("sort", "Safe or unsafe?", [("s", "Safe"), ("u", "Unsafe")], [("Wearing the right gear for the job", "s"), ("Running in the workshop", "u"), ("Putting tools back after use", "s"), ("Using a machine without training", "u"), ("Logging out of your account", "s")])],
  "What are the main safety rules?", ["<b>Follow instructions</b> and wear safety gear.", "<b>No running</b> or playing in a workshop.", "Keep the area <b>tidy</b>.", "<b>Do not</b> use tools you are not trained for.", "Keep <b>logins private</b>."],
  "State three safety rules to follow in a workshop. (3 marks)", "Follow instructions; wear the right gear; do not run or play; keep the area tidy; return tools.",
  [("m", "In a workshop, you should:", "wear the right safety gear", ["run quickly", "play with tools", "leave tools on the floor"]), ("t", "You may use a machine without being trained if it looks easy.", False), ("m", "After using a shared computer, you should:", "log out", ["leave it logged in", "share the password", "pull out the plug while it is working"])]),
 tp("Observing Safety at Work",
  "Safety is everyone's duty. Plan before you start a task. Check tools and the work area for hazards. Use the correct tool for the job. Keep calm and do not rush. If someone is hurt, call a teacher or adult at once and do not move them unless it is dangerous to stay. Care for others as you do for yourself.",
  "Safe working habits", ["plan and check first", "use the correct tool", "do not rush", "call an adult if someone is hurt"],
  "Safe work protects people, tools and the environment. It reduces injuries and loss of property, and it helps work to be done better and faster. Safe behaviour also prepares us for emergencies such as fire or floods, where we follow the plan, stay calm and move to the assembly point.",
  "Why safety matters", ["fewer injuries", "protects property", "better and faster work", "ready for emergencies"],
  [("order", "Put the safe working steps in order", ["Plan the task", "Check tools and area for hazards", "Wear the right safety gear", "Do the work calmly", "Clean up and store tools"])],
  "Why do we work safely?", ["It prevents <b>injury</b>.", "It protects <b>tools and property</b>.", "It helps us work <b>well</b>.", "It prepares us for <b>emergencies</b>."],
  "Give two reasons why safety at work matters. (2 marks)", "It prevents injuries and protects property; it prepares us for emergencies.",
  [("m", "The first step of a safe task is to:", "plan and check hazards", ["rush in", "ignore the area", "skip the gear"]), ("t", "Safety is the duty of everyone.", True), ("m", "In a fire emergency, move to the:", "assembly point", ["storeroom", "workshop", "roof"])]),
]
GAME = [("Anything that can cause harm", "hazard"), ("A trick using fake messages to steal information", "phishing"), ("Pretending to be someone else", "impersonation"), ("Getting into an account without permission", "hacking")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
