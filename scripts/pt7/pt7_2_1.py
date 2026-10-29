"""Pre-Technical Studies Grade 7: 2.1 Fundamentals of Communication (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "2-1", "Fundamentals of Communication"
KIQ = ["Why is communication in the work environment important?", "How is ICT used in communication?"]
OUT = [("a", "Explain the importance of communication in the work environment"), ("b", "Describe the ICT tools used in communication"), ("c", "Use ICT to improve communication"), ("d", "Acknowledge the role of effective communication at work")]
GLOSS = [("Communication", "Sharing information, ideas or feelings between people."), ("ICT", "Information and Communication Technology: devices and programs used to handle and share information."), ("Email", "A message sent electronically over the internet."), ("Video conferencing", "A live meeting where people see and hear each other over the internet."), ("Internet", "A worldwide network that connects computers and devices.")]
T = [
 tp("Meaning and Importance of Communication",
  "Communication is sharing information, ideas or feelings between a sender and a receiver. The sender gives a message, a channel carries it, and the receiver understands it and gives feedback. When feedback shows the message was understood, communication is effective.",
  "What communication is", ["sender gives a message", "a channel carries it", "receiver understands", "feedback completes it"],
  "Good communication matters at work. It helps people share instructions, avoid mistakes and accidents, work as a team, serve customers well and solve problems. Poor communication causes confusion, delays and loss. Listen carefully, speak clearly and be polite.",
  "Why it matters at work", ["clear instructions, fewer mistakes", "teamwork", "good service", "listen, speak clearly, be polite"],
  [("order", "Put the parts of communication in order", ["Sender", "Message", "Channel", "Receiver", "Feedback"])],
  "Why is communication important at work?", ["It gives <b>clear instructions</b>.", "It prevents <b>mistakes and accidents</b>.", "It builds <b>teamwork</b>.", "It improves <b>service</b>."],
  "State two reasons why communication is important at work. (2 marks)", "It gives clear instructions and prevents mistakes; it builds teamwork and good service.",
  [("m", "The person who gets a message is the:", "receiver", ["sender", "channel only", "printer"]), ("t", "Feedback shows the message was understood.", True), ("m", "Poor communication can cause:", "confusion and delays", ["more teamwork", "fewer mistakes", "better service"])]),
 tp("ICT Tools Used in Communication",
  "ICT tools help us communicate across distance. Mobile phones carry calls and text messages. Email sends written messages and files. Computers and tablets run many communication programs. Video and web conferencing tools allow live meetings. Social networking sites share news and pictures. Online collaboration tools allow people to work on one document together.",
  "Common ICT tools", ["mobile phones and email", "computers and tablets", "video and web conferencing", "social networks; online collaboration"],
  "Choose the tool that suits the task. Use a phone call for something urgent, email for a formal message with a file, video conferencing for a meeting with distant team members, and a shared document for group writing. Use search tools or print resources to find out more about each tool.",
  "Choosing the right tool", ["phone call: urgent", "email: formal message and files", "video call: distant meeting", "shared document: group work"],
  [("match", "Match the task to the best ICT tool", [("Hold a live meeting with people far away", "Video conferencing"), ("Send a formal letter with an attachment", "Email"), ("Write a report together online", "Online collaboration tool"), ("Give an urgent message", "Phone call")])],
  "What ICT tools are used in communication?", ["<b>Phones</b> and <b>email</b>.", "<b>Computers</b> and tablets.", "<b>Video</b> and web conferencing.", "<b>Social networks</b> and collaboration tools."],
  "List three ICT tools used in communication. (3 marks)", "Any three: mobile phone, email, computer, video conferencing, social networking, online collaboration tools.",
  [("m", "A live meeting over the internet uses:", "video conferencing", ["a letter", "a poster", "a drum"]), ("t", "Email can send files.", True), ("m", "Several people writing one report together use:", "an online collaboration tool", ["a radio", "a calculator", "a torch"])]),
 tp("Using ICT to Communicate",
  "To send an email: open your email program, click new message, type the receiver's address, write a clear subject, type the message politely, attach a file if needed, check, and click send. Use proper greetings and endings. Never open attachments or links from people you do not know.",
  "Sending an email", ["open email and click new", "address, subject, message", "attach file; check", "send; avoid unknown links"],
  "Use the internet to search and talk safely. Use a trusted search tool, check facts in more than one place, and keep personal details private. Be respectful in chats and video calls: mute when not speaking, and use polite words. Ask a teacher before sharing any pictures.",
  "Safe and polite use", ["use trusted sites", "check facts", "keep details private", "be polite in chats and calls"],
  [("order", "Put the steps of sending an email in order", ["Open the email program", "Click new message", "Type the address and subject", "Write the message", "Check and send"])],
  "How do I use ICT to communicate well?", ["Write a clear <b>subject</b> and polite message.", "<b>Check</b> before sending.", "Avoid <b>unknown links</b>.", "Keep <b>personal data</b> private."],
  "State two good habits when sending an email. (2 marks)", "Write a clear subject and message; check before sending; do not open links from strangers.",
  [("m", "Before clicking send, you should:", "check the message", ["delete the address", "shout", "close the screen"]), ("t", "It is safe to open attachments from strangers.", False), ("m", "The subject line should be:", "clear", ["empty", "rude", "very long"])]),
 tp("Benefits and Challenges of the Internet",
  "The internet connects the world. Benefits: fast communication, easy research for school, online learning, shopping and banking from home, entertainment, and chances to start a business. It saves time and money and brings people together.",
  "Benefits of the internet", ["fast communication", "research and online learning", "shopping and banking", "business opportunities"],
  "The internet also has challenges. Some content is false or harmful, strangers can be dangerous, personal data can be stolen, too much screen time harms health and study, and some people lack access or cost of data is high. Use it wisely: balance screen time, check facts and protect your data.",
  "Challenges and wise use", ["false or harmful content", "theft of personal data", "too much screen time", "cost and lack of access"],
  [("sort", "Benefit or challenge?", [("b", "Benefit"), ("c", "Challenge")], [("Fast research for homework", "b"), ("Fake news and scams", "c"), ("Online learning", "b"), ("Too much screen time", "c"), ("Messages reach friends far away", "b")])],
  "What are the benefits and challenges of the internet?", ["<b>Benefits</b>: fast communication, research, learning.", "<b>Challenges</b>: false content, data theft.", "Use it <b>wisely</b> and in balance."],
  "State one benefit and one challenge of the internet. (2 marks)", "Benefit: fast communication or research. Challenge: false or harmful content, data theft or too much screen time.",
  [("m", "A challenge of the internet is:", "false or harmful content", ["fast research", "online learning", "easy messages"]), ("t", "Too much screen time can harm health and study.", True), ("m", "To use the internet wisely, we should:", "check facts and protect data", ["believe everything", "share passwords", "stay online all night"])]),
]
GAME = [("Sharing information between people", "communication"), ("A worldwide network of computers", "internet"), ("A message sent electronically", "email"), ("A live meeting over the internet", "video conferencing")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
