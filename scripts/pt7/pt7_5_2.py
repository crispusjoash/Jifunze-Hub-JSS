"""Pre-Technical Studies Grade 7: 5.2 Money (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "5-2", "Money"
KIQ = ["Why does the Kenyan currency have security features, themes and symbols?"]
OUT = [("a", "Identify the characteristics of money as a medium of exchange"), ("b", "Explain the uses of money in day-to-day life"), ("c", "Describe the key security features of the Kenyan currency"), ("d", "Analyse the themes and symbols on the Kenyan currency")]
GLOSS = [("Money", "Anything people accept in payment for goods and services."), ("Medium of exchange", "Something accepted when buying and selling."), ("Barter", "Trading goods for goods without using money."), ("Denomination", "The value written on a coin or note."), ("Counterfeit", "A fake note or coin made to look real.")]
T = [
 tp("Characteristics of Money",
  "Before money, people used barter, trading goods for goods. Barter needed a double coincidence of wants: each person must have what the other wants. Money solves this because everyone accepts it as a medium of exchange, so goods can be bought and sold easily.",
  "Barter and money", ["barter: goods for goods", "needs both to want what the other has", "money is accepted by all", "a medium of exchange"],
  "Good money has certain characteristics. It is acceptable to everyone, durable so it lasts, portable so it is easy to carry, divisible into smaller units, uniform so all units of a type are the same, scarce so it keeps value, and difficult to copy. Kenyan coins and notes have these characteristics.",
  "Characteristics of money", ["acceptable and durable", "portable and divisible", "uniform and scarce", "hard to copy"],
  [("match", "Match the characteristic to its meaning", [("Durable", "Lasts a long time"), ("Portable", "Easy to carry"), ("Divisible", "Can be broken into smaller values"), ("Acceptable", "Everyone agrees to take it")])],
  "What are the characteristics of money?", ["<b>Acceptable</b> and <b>durable</b>.", "<b>Portable</b> and <b>divisible</b>.", "<b>Uniform</b> and <b>scarce</b>.", "Hard to <b>copy</b>."],
  "State three characteristics of money. (3 marks)", "Any three: acceptable, durable, portable, divisible, uniform, scarce.",
  [("m", "Trading goods for goods is called:", "barter", ["banking", "saving", "tax"]), ("t", "Money is accepted as a medium of exchange.", True), ("m", "Money that is easy to carry is:", "portable", ["heavy", "fragile", "scarce"])]),
 tp("Uses of Money",
  "Money has many uses. It is a medium of exchange for buying and selling. It is a measure of value, so every item has a price. It is a store of value, so we can save it for later. It is a standard for deferred payment, so we can pay later for what we buy on credit. It is also used to pay wages and taxes.",
  "Main uses of money", ["medium of exchange", "measure of value", "store of value", "deferred payment, wages, taxes"],
  "In daily life we use money to buy food, pay school fees, fare and rent, save for the future, give gifts and help others, and invest in a business. Wise use of money means spending on needs first, saving some, and avoiding waste. Share your own experiences of using money to buy goods and services.",
  "Money in daily life", ["buy food and pay fees", "save for the future", "needs before wants", "avoid waste"],
  [("match", "Match the use to an example", [("Medium of exchange", "Buying a book"), ("Store of value", "Keeping savings in a bank"), ("Measure of value", "A price tag on a shirt"), ("Deferred payment", "Paying for goods later")])],
  "What are the uses of money?", ["<b>Medium of exchange</b>.", "<b>Measure</b> and <b>store</b> of value.", "<b>Deferred payment</b>.", "Wages, taxes and saving."],
  "State three uses of money. (3 marks)", "Any three: medium of exchange, measure of value, store of value, deferred payment.",
  [("m", "Keeping money for later use shows money as a:", "store of value", ["toy", "tree", "medicine"]), ("t", "Prices on goods show money as a measure of value.", True), ("m", "Wise use of money means spending on:", "needs first", ["wants first", "nothing ever", "gifts only"])]),
 tp("Security Features of Kenyan Currency",
  "Kenyan notes have security features that help us tell real money from counterfeit. Hold a note and look and feel. Check the watermark, a faint picture that shows when held to the light. Check the security thread, a thin line inside the paper. Feel the raised print and the texture of the paper. Look for the see-through window and colour-changing ink on some notes.",
  "Checking a note", ["watermark seen in light", "security thread", "raised print, paper feel", "colour-changing ink; windows"],
  "Always check money received, especially notes of large value. Look, feel and tilt. Compare the serial numbers, which should differ between notes. Real money has crisp, clear printing without blurred edges. If you suspect a fake, do not pass it on: tell an adult or the police. Counterfeiting is a crime.",
  "Spotting fake money", ["look, feel, tilt", "clear crisp printing", "do not pass on a fake", "counterfeiting is a crime"],
  [("order", "Put the steps of checking a note in order", ["Feel the paper and raised print", "Hold the note to the light to find the watermark", "Look for the security thread", "Tilt to see colour-changing ink", "Report a suspected fake to an adult"])],
  "How do we check Kenyan money is genuine?", ["Check the <b>watermark</b> and <b>security thread</b>.", "Feel the <b>raised print</b>.", "Tilt for <b>colour-changing ink</b>.", "<b>Report</b> a fake; never pass it on."],
  "State two security features of a Kenyan banknote. (2 marks)", "Any two: watermark, security thread, raised print, colour-changing ink.",
  [("m", "A faint picture seen when a note is held to the light is the:", "watermark", ["serial rubber", "sticker", "tape"]), ("t", "If you receive a fake note, you should pass it on.", False), ("m", "Counterfeiting means:", "making fake money", ["saving money", "counting money", "earning money"])]),
 tp("Themes and Symbols on Kenyan Currency",
  "Kenyan notes and coins carry pictures that tell our story. They show national symbols such as the coat of arms and the national flag colours, wildlife such as the lion, elephant and giraffe, and Kenya's landmarks. These remind citizens of national pride and identity.",
  "Symbols on money", ["coat of arms", "wildlife pictures", "national landmarks", "national pride"],
  "Observe different denominations and study their themes, such as unity, heritage, wildlife and agriculture or development. Look at the denomination figure, the colours that help tell notes apart, and the pictures. Discuss why these were chosen: they celebrate who we are and what we value. Keep notes clean and handle money with respect.",
  "Studying themes", ["denominations and colours", "themes: heritage, wildlife, unity", "why these pictures were chosen", "handle money with respect"],
  [("act", "Study the currency", "Look at coins and notes, or pictures of them, and record the symbols and themes.", ["Observe different denominations.", "List the pictures and symbols you see.", "Explain what each shows about Kenya.", "Share your findings."])],
  "What do symbols on money tell us?", ["They show <b>national identity</b>.", "Pictures of <b>wildlife</b> and landmarks.", "<b>Colours</b> help tell notes apart.", "They build <b>national pride</b>."],
  "State one symbol on Kenyan money and what it represents. (2 marks)", "For example: the coat of arms represents national authority and unity.",
  [("m", "The pictures on money help to show:", "national identity", ["only prices", "weather", "colours of cars"]), ("t", "Different note denominations use different colours.", True), ("m", "A reason for pictures of wildlife on money is to:", "show our heritage", ["hide the value", "confuse people", "make notes heavy"])]),
]
GAME = [("Trading goods for goods", "barter"), ("A fake note or coin", "counterfeit"), ("A faint picture seen when a note is held to the light", "watermark"), ("The value written on a coin or note", "denomination")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
