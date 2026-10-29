"""CRE Grade 7: 6.5 Social Media"""
from c7 import *

ID, TITLE = "6-5", "Social Media"
KIQ = ["How can we use social media responsibly?"]
OUT = [("a", "Identify social media platforms used by young people today and describe ways of using them responsibly"), ("b", "Examine ways in which social media is misused today"), ("c", "Discuss how to respond to cyberbullying and recommend values and life skills for responsible use of social media")]
GLOSS = [("Social media", "Websites and apps where people share content and communicate online."), ("Platform", "A particular social media site or app."), ("Cyberbullying", "Using digital devices to threaten, shame or harass others."), ("Privacy", "Keeping personal information safe."), ("Netiquette", "Good manners when communicating online."), ("Digital footprint", "The trail of information you leave online.")]
T = [
 tp("Social Media Platforms and Responsible Use",
  ("Social media platforms used by young people include WhatsApp, Facebook, Instagram, TikTok, X (Twitter), YouTube, Snapchat and Telegram. They help us to chat with friends and family, share ideas, learn, find information, entertain and run businesses.", "Platforms and uses", ["WhatsApp, Facebook, Instagram", "TikTok, YouTube, X", "chat and share ideas", "learning and business"]),
  ("Using social media responsibly means: following age limits, keeping passwords and personal information private, being honest and respectful, posting only positive and truthful content, limiting screen time, avoiding strangers, and verifying news before sharing. Philippians 4:8 encourages us to think about what is true, noble and pure.", "Responsible use", ["protect passwords and privacy", "post truthful and kind content", "limit screen time", "verify before sharing"]),
  [("sort", "Responsible or irresponsible use?", [("r", "Responsible"), ("i", "Irresponsible")], [("Sharing verified facts", "r"), ("Sharing a friend's private photos", "i"), ("Using strong passwords", "r"), ("Chatting with strangers", "i"), ("Limiting screen time", "r")]), ("act", "List", "List social media platforms you or your peers use.", ["List five platforms.", "Note what each is for.", "Rank safety.", "Share."])],
  "How do we use social media responsibly?", ["Platforms: <b>WhatsApp, Facebook, TikTok, YouTube</b>.", "Keep <b>passwords and information</b> private.", "Post <b>true and kind</b> content (Philippians 4:8).", "<b>Limit</b> screen time."],
  ("Name two social media platforms. (2 marks)", "WhatsApp and Facebook."),
  [("m", "Responsible use means:", "posting truthful content", ["sharing passwords", "spreading rumours", "meeting strangers alone"]), ("m", "YouTube is:", "a social media platform", ["a school", "a bank", "a hospital"]), ("t", "We should keep our passwords private.", True)]),
 tp("Misuse of Social Media",
  ("Social media is misused through cyberbullying, spreading fake news and rumours, sharing immoral and violent content, insulting and hate speech, chatting with strangers and meeting them, fraud and scams, stealing others' identity, sharing private photos and spending too much time online.", "Misuse", ["cyberbullying", "fake news and rumours", "immoral content and hate speech", "fraud and scams"]),
  ("Misuse harms us: wasted study time, addiction, loss of sleep, stress and depression, damaged reputation, danger from strangers, spreading of lies and conflict, and breakdown of family and friend relationships. The Bible says to avoid gossip, slander and corrupt talk (Ephesians 4:29).", "Effects of misuse", ["wasted time and addiction", "stress and depression", "danger from strangers", "conflict and lost reputation"]),
  [("sort", "Misuse or good use?", [("m", "Misuse"), ("g", "Good use")], [("Spreading rumours", "m"), ("Doing research for school", "g"), ("Insulting someone online", "m"), ("Sharing a Bible verse", "g"), ("Meeting online strangers alone", "m")]), ("act", "Slides", "Make PowerPoint slides on how social media is misused.", ["List misuses.", "Add effects.", "Add a Bible verse.", "Present."])],
  "How is social media misused?", ["<b>Cyberbullying</b> and hate speech.", "<b>Fake news</b>, scams and fraud.", "Chatting with <b>strangers</b> is dangerous.", "Misuse causes <b>addiction</b> and stress."],
  ("State two ways social media is misused. (2 marks)", "Cyberbullying and spreading fake news."),
  [("m", "Spreading false information is:", "fake news", ["good news", "a prayer", "a homework"]), ("m", "Meeting online strangers alone is:", "dangerous", ["safe", "recommended", "required"]), ("t", "Ephesians 4:29 warns against corrupt talk.", True)]),
 tp("Responding to Cyberbullying; Values and Life Skills",
  ("To respond to cyberbullying: do not reply in anger, save evidence such as screenshots, block and report the bully on the platform, tell a trusted adult such as a parent or teacher, seek counselling if hurt, and never bully back. We should also stand up for those being bullied.", "Responding", ["do not retaliate", "save evidence", "block and report", "tell a trusted adult"]),
  ("Values and life skills for responsible use are respect, honesty, self-control, empathy, responsibility, critical thinking, decision making, assertiveness and time management. Treat others as you want to be treated (Matthew 7:12). Let our words be kind and build others up (Ephesians 4:29).", "Values and life skills", ["respect and honesty", "self-control and empathy", "critical thinking", "time management"]),
  [("order", "Order the steps to respond to cyberbullying", ["Do not reply in anger", "Save evidence", "Block the bully", "Report to the platform", "Tell a trusted adult"]), ("act", "Posters", "Write sensitisation messages on values and life skills for social media.", ["Pick a value.", "Write a short message.", "Illustrate.", "Display."])],
  "What should we do and be?", ["<b>Do not retaliate</b>; save evidence.", "<b>Block, report</b> and tell an adult.", "Show <b>respect, honesty</b> and empathy.", "<b>Treat others</b> as you want to be treated (Matthew 7:12)."],
  ("State two ways of responding to cyberbullying. (2 marks)", "Block and report the bully and tell a trusted adult."),
  [("m", "When bullied online we should first:", "tell a trusted adult", ["bully back", "hide it forever", "delete all evidence"]), ("m", "The Golden Rule is in:", "Matthew 7:12", ["Genesis 1:1", "Acts 2:1", "Psalm 150"]), ("t", "Empathy is a value for responsible social media use.", True)])
]
GAME = [("Websites and apps where people share content", "social media"), ("Using devices to harass others", "cyberbullying"), ("Keeping personal information safe", "privacy"), ("Good manners online", "netiquette")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
