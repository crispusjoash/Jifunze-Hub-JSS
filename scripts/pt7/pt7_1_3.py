"""Pre-Technical Studies Grade 7: 1.3 Computer Concepts (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "1-3", "Computer Concepts"
KIQ = ["Why are there different classes of computers?"]
OUT = [("a", "Explain the meaning and characteristics of a computer"), ("b", "Classify computers by functionality, purpose and size"), ("c", "Use a computer to perform tasks"), ("d", "Acknowledge the importance of different computers")]
GLOSS = [("Computer", "An electronic device that accepts data, processes it, stores it and gives out information."), ("Data", "Raw facts and figures that have not yet been processed."), ("Information", "Data that has been processed and has meaning."), ("Analogue computer", "A computer that works with measured quantities such as temperature or speed."), ("Digital computer", "A computer that works with data in the form of numbers.")]
T = [
 tp("Computer, Data and Information",
  "A computer is an electronic device that accepts data, processes it, stores it and gives out information. Data is raw facts and figures, such as marks like 45, 60 and 72. Information is data that has been processed so it has meaning, such as the class average or the top learner.",
  "Computer, data and information", ["computer processes data", "data: raw facts", "information: processed data", "example: marks to average"],
  "A computer works in steps. Input is entering data using a keyboard or mouse. Processing is working on the data. Storage keeps it for later. Output shows the result on a screen or printer. Every computer follows this cycle.",
  "The computer cycle", ["input", "processing", "storage", "output"],
  [("match", "Match the term to its meaning", [("Data", "Raw facts and figures"), ("Information", "Processed data with meaning"), ("Input", "Entering data into a computer"), ("Output", "The result shown to the user")])],
  "What do computer, data and information mean?", ["A <b>computer</b> processes data into information.", "<b>Data</b> is raw facts.", "<b>Information</b> is processed data.", "Cycle: <b>input, processing, storage, output</b>."],
  "Differentiate between data and information. (2 marks)", "Data is raw facts and figures; information is data that has been processed and has meaning.",
  [("m", "Processed data is called:", "information", ["raw facts", "input", "a keyboard"]), ("t", "A screen shows output.", True), ("m", "Typing marks into a computer is:", "input", ["output", "storage", "printing"])]),
 tp("Characteristics of a Computer",
  "Computers have special strengths. Speed: they work very quickly. Accuracy: they give correct results if the data is correct. Versatility: they can do many kinds of tasks. Reliability: they can work for long hours without failing. Diligence: they do not get tired or bored. Storage: they keep large amounts of data. Consistency: they give the same result for the same input.",
  "Strengths of computers", ["speed and accuracy", "versatility and reliability", "diligence: no tiredness", "storage and consistency"],
  "Computers also have limits. They cannot think for themselves, they follow instructions given by people, and wrong data gives wrong results. This is why we say 'garbage in, garbage out'. They need electric power and can be harmed by viruses, dust and water.",
  "Limits of computers", ["follow instructions only", "wrong data, wrong result", "need electric power", "can be damaged by dust or water"],
  [("match", "Match the characteristic to its meaning", [("Speed", "Works very quickly"), ("Diligence", "Does not get tired"), ("Versatility", "Can do many kinds of tasks"), ("Storage", "Keeps large amounts of data")])],
  "What are the characteristics of a computer?", ["<b>Speed</b> and <b>accuracy</b>.", "<b>Versatility</b> and <b>reliability</b>.", "<b>Diligence</b> and <b>consistency</b>.", "Large <b>storage</b>."],
  "State three characteristics of a computer. (3 marks)", "Any three: speed, accuracy, versatility, reliability, diligence, storage, consistency.",
  [("m", "A computer that does not get tired shows:", "diligence", ["storage", "speed", "limits"]), ("t", "A computer can think for itself without instructions.", False), ("m", "Wrong data given to a computer produces:", "wrong results", ["correct results", "no electricity", "music"])]),
 tp("Classes of Computers",
  "Computers can be classified in three ways. By functionality: analogue computers work with measured quantities such as temperature, digital computers work with numbers, and hybrid computers combine both. By purpose: special-purpose computers do one job, such as a calculator or a ticket machine, while general-purpose computers do many jobs.",
  "By functionality and purpose", ["analogue, digital, hybrid", "special purpose: one job", "general purpose: many jobs", "example: a calculator, a laptop"],
  "By size: supercomputers are the largest and fastest, used for weather and science. Mainframe computers serve many users at big companies and banks. Minicomputers are smaller and serve several users. Microcomputers are the personal ones: desktops, laptops, tablets and smartphones. Each class suits a different user and task.",
  "By size", ["supercomputer: largest", "mainframe: many users", "minicomputer: medium", "microcomputer: personal"],
  [("sort", "Which class of computer?", [("m", "Microcomputer"), ("l", "Large computer")], [("A tablet", "m"), ("A supercomputer", "l"), ("A laptop", "m"), ("A mainframe in a bank", "l"), ("A smartphone", "m")])],
  "How are computers classified?", ["By <b>functionality</b>: analogue, digital, hybrid.", "By <b>purpose</b>: special or general.", "By <b>size</b>: super, mainframe, mini, micro."],
  "Name the three ways of classifying computers. (3 marks)", "By functionality, by purpose and by size.",
  [("m", "A laptop is a:", "microcomputer", ["supercomputer", "mainframe", "hybrid of nothing"]), ("m", "A calculator is a:", "special-purpose computer", ["supercomputer", "mainframe", "analogue clock"]), ("t", "Supercomputers are the largest and fastest.", True)]),
 tp("Using Computers to Perform Tasks",
  "Use a computer carefully. Wash and dry your hands first, keep food and drink away, and sit properly. Switch on the device and log in with your own details. Open the program needed, such as a word processor, calculator or web browser, and do the task, such as typing a short paragraph. Save your work with a clear name.",
  "Using a computer step by step", ["clean hands; no food or drink", "switch on and log in", "open the right program", "do the task and save"],
  "When you finish, close all programs and log out or shut down the correct way. Never pull the plug or switch off while the computer is working. Different computers suit different tasks: a calculator for sums, a laptop for a report, a phone for calls and messages. Help classmates kindly when they get stuck.",
  "Finishing and choosing the right device", ["close programs", "shut down correctly", "pick the device for the task", "help others kindly"],
  [("order", "Put the steps of using a computer in order", ["Switch on the computer", "Log in", "Open the program", "Do and save the task", "Close programs and shut down"])],
  "How do I use a computer properly?", ["Keep <b>hands clean</b> and food away.", "<b>Switch on</b>, log in, open the program.", "<b>Save</b> your work.", "<b>Shut down</b> correctly."],
  "State two safe habits when using a computer. (2 marks)", "Keep food and drink away; shut down properly; keep your login private.",
  [("m", "Before switching off, you should:", "save your work and close programs", ["pull the plug", "press keys hard", "spill water"]), ("t", "Different devices suit different tasks.", True), ("m", "A device best for doing sums quickly is a:", "calculator", ["television", "radio", "torch"])]),
]
GAME = [("An electronic device that processes data", "computer"), ("Raw facts and figures", "data"), ("Processed data with meaning", "information"), ("The largest and fastest computer", "supercomputer")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
