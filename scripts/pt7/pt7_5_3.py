"""Pre-Technical Studies Grade 7: 5.3 Financial Goals (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "5-3", "Financial Goals"
KIQ = ["Why is it important to set financial goals?", "What factors do we consider when setting financial goals?"]
OUT = [("a", "Explain the importance of setting goals in financial management"), ("b", "Analyse the factors to consider when setting financial goals"), ("c", "Formulate SMART financial goals for personal development"), ("d", "Observe financial discipline in managing money")]
GLOSS = [("Financial goal", "Something you plan to achieve with your money."), ("SMART goal", "A goal that is Specific, Measurable, Achievable, Realistic and Time-bound."), ("Financial discipline", "Controlling spending and following your money plan."), ("Short-term goal", "A goal to reach within weeks or a few months."), ("Long-term goal", "A goal that takes a year or more to reach.")]
T = [
 tp("Importance of Financial Goals",
  "A financial goal is something you plan to achieve with your money, such as buying school shoes, saving for a bicycle or paying for training later. Goals give direction. They help you decide what to spend on and what to leave out.",
  "What a financial goal is", ["a plan for your money", "buy shoes, save for a bicycle", "gives direction", "helps choose what to spend on"],
  "Setting goals helps us avoid wasting money, save regularly, prepare for emergencies, stay motivated and measure progress. People with goals are less likely to borrow unnecessarily. Goals also help families and businesses plan for the future and grow.",
  "Why goals help", ["avoid waste", "save regularly", "prepare for emergencies", "measure progress"],
  [("sort", "Is this a financial goal?", [("y", "Yes"), ("n", "No")], [("Save KES 2,000 for a school bag in three months", "y"), ("Spend all pocket money on sweets today", "n"), ("Save for a bicycle by December", "y"), ("Do nothing with my money", "n")])],
  "Why set financial goals?", ["They give <b>direction</b>.", "They help us <b>save</b> and avoid waste.", "They prepare us for <b>emergencies</b>.", "They help us <b>measure progress</b>."],
  "State two reasons for setting financial goals. (2 marks)", "To save regularly and avoid waste; to prepare for emergencies and measure progress.",
  [("m", "A financial goal is a plan for your:", "money", ["shoes", "pencil", "walk"]), ("t", "Goals help us avoid wasting money.", True), ("m", "Which helps you reach a goal?", "saving regularly", ["spending all at once", "ignoring plans", "borrowing for sweets"])]),
 tp("Factors to Consider When Setting Financial Goals",
  "Think carefully before setting a goal. What is the goal for? How much money does it need? When do you need it? How much can you save each week or month? What income do you have, such as pocket money or earnings? Will your needs change? Is the goal important and realistic?",
  "Questions to ask", ["purpose of the goal", "amount needed", "time available", "income and savings per month"],
  "Other factors: your priorities, needs before wants, possible risks such as price rises or emergencies, your values and the advice of trusted adults. Rank goals in order of importance, and divide them into short-term, medium-term and long-term. Review them regularly as things change.",
  "More factors", ["needs before wants", "risks and emergencies", "rank goals by importance", "review regularly"],
  [("sort", "Short-term or long-term goal?", [("s", "Short-term"), ("l", "Long-term")], [("Save for a pen this week", "s"), ("Save for secondary school fees over four years", "l"), ("Save for a school bag in two months", "s"), ("Save to start a business in five years", "l")])],
  "What do we consider when setting financial goals?", ["The <b>purpose</b> and <b>amount</b>.", "The <b>time</b> available.", "<b>Income</b> and savings.", "<b>Needs</b> before wants; review often."],
  "State three factors to consider when setting a financial goal. (3 marks)", "Any three: purpose, amount needed, time, income, needs before wants, risks.",
  [("m", "A goal to be reached in a few weeks is:", "short-term", ["long-term", "impossible", "unwanted"]), ("t", "Needs should come before wants.", True), ("m", "Financial goals should be reviewed:", "regularly", ["never", "only once in a lifetime", "by strangers"])]),
 tp("SMART Financial Goals",
  "A SMART goal is Specific, Measurable, Achievable, Realistic and Time-bound. Specific: say exactly what you want. Measurable: give an amount. Achievable: it can be done. Realistic: it fits your income. Time-bound: set a date. Example: 'I will save KES 100 each week for 10 weeks to buy a KES 1,000 school bag.'",
  "What SMART means", ["Specific: exactly what", "Measurable: how much", "Achievable and Realistic", "Time-bound: by when"],
  "To formulate your own SMART goals, choose a short-term goal such as saving for books, a medium-term goal such as a bicycle, and a long-term goal such as training or starting a business. Write each in one sentence with amount and date, check each letter of SMART, and share with a trusted adult for advice.",
  "Writing your own goals", ["short, medium and long-term goals", "one clear sentence each", "check each SMART letter", "share for advice"],
  [("match", "Match the SMART letter to its meaning", [("Specific", "Say exactly what you want"), ("Measurable", "Give an amount"), ("Achievable", "It can be done"), ("Time-bound", "Set a date")])],
  "What is a SMART financial goal?", ["<b>S</b>pecific, <b>M</b>easurable.", "<b>A</b>chievable, <b>R</b>ealistic.", "<b>T</b>ime-bound.", "Example: save <b>KES 100 for 10 weeks</b>."],
  "Write one SMART financial goal. (3 marks)", "For example: I will save KES 50 each week for 8 weeks to buy a KES 400 geometry set.",
  [("m", "In SMART, the T stands for:", "time-bound", ["tall", "tiny", "tidy"]), ("t", "A goal with an amount and a date is more SMART.", True), ("m", "Which is the most SMART goal?", "Save KES 500 by 30 June for books", ["Save some money someday", "Be rich", "Buy things"])]),
 tp("Financial Discipline",
  "Financial discipline means controlling your spending and following your money plan. Habits: spend on needs first, resist buying on impulse, save before you spend, keep records of money in and money out, avoid unnecessary debt, and compare prices before buying.",
  "Habits of financial discipline", ["needs first", "resist impulse buying", "save before spending", "record money in and out"],
  "Discipline helps you reach your goals. Review your progress often, reward yourself in small ways when you meet a target and learn from mistakes if you overspend. Be honest about what you spend, ask trusted adults for guidance and share good habits with friends. Honest and careful money use builds a good future.",
  "Staying on track", ["review progress", "small rewards for targets", "learn from mistakes", "be honest and ask for guidance"],
  [("sort", "Disciplined or undisciplined?", [("d", "Disciplined"), ("u", "Undisciplined")], [("Saving part of pocket money first", "d"), ("Buying sweets on impulse every day", "u"), ("Writing down what I spend", "d"), ("Borrowing for things I do not need", "u"), ("Comparing prices before buying", "d")])],
  "How do I show financial discipline?", ["<b>Needs</b> before wants.", "<b>Save first</b>, spend later.", "<b>Record</b> money in and out.", "<b>Review</b> and learn from mistakes."],
  "State two habits of financial discipline. (2 marks)", "Any two: spend on needs first, save before spending, keep records, avoid unnecessary debt.",
  [("m", "Buying something suddenly without planning is:", "impulse buying", ["saving", "budgeting", "recording"]), ("t", "Keeping records helps financial discipline.", True), ("m", "Saving before spending is part of:", "financial discipline", ["waste", "luck", "impulse"])]),
]
GAME = [("Something you plan to achieve with your money", "financial goal"), ("A goal that is Specific, Measurable, Achievable, Realistic and Time-bound", "smart"), ("Controlling spending and following a plan", "discipline"), ("A goal reached in a year or more", "long-term")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
