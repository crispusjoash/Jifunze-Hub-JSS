"""Pre-Technical Studies Grade 7: 5.1 Introduction to Entrepreneurship (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "5-1", "Introduction to Entrepreneurship"
KIQ = ["Why is entrepreneurship important to an individual and the community?", "What makes a business succeed?"]
OUT = [("a", "Explain the importance of entrepreneurship to an individual and the community"), ("b", "Describe the qualities of an entrepreneur"), ("c", "Explore sources of business ideas and the viability of an opportunity"), ("d", "Evaluate the factors that make a business succeed")]
GLOSS = [("Entrepreneur", "A person who identifies a need, starts a business and takes risks to earn a profit."), ("Entrepreneurship", "The process of starting and running a business."), ("Business opportunity", "A chance to meet a need and earn a profit."), ("Viability", "Whether an idea is practical and likely to make a profit."), ("Profit", "Money left after all costs are paid.")]
T = [
 tp("Meaning and Importance of Entrepreneurship",
  "An entrepreneur is a person who sees a need, starts a business to meet it and takes the risk to earn a profit. Entrepreneurship is the process of starting and running a business. A learner who makes and sells handmade bags is practising it.",
  "What entrepreneurship is", ["spots a need", "starts a business", "takes a risk", "aims at profit"],
  "Entrepreneurship helps the individual by giving income, independence, new skills and a sense of achievement. It helps the community by creating jobs, supplying goods and services, paying taxes, using local resources and bringing new ideas. It is a path to development.",
  "Why entrepreneurship matters", ["income and independence for the person", "jobs for others", "goods and services supplied", "taxes and new ideas"],
  [("sort", "Benefit to whom?", [("i", "Individual"), ("c", "Community")], [("Earns income", "i"), ("Creates jobs for others", "c"), ("Builds confidence", "i"), ("Pays taxes", "c"), ("Supplies goods locally", "c"), ("Gains new skills", "i")])],
  "Why is entrepreneurship important?", ["Gives the person <b>income</b> and independence.", "Creates <b>jobs</b>.", "Supplies <b>goods and services</b>.", "Pays <b>taxes</b>."],
  "State two benefits of entrepreneurship to the community. (2 marks)", "Any two: creates jobs, supplies goods and services, pays taxes, brings new ideas.",
  [("m", "A person who starts a business and takes risks is an:", "entrepreneur", ["employee only", "visitor", "tourist"]), ("t", "Entrepreneurship can create jobs.", True), ("m", "Money left after costs are paid is:", "profit", ["loss", "debt", "rent"])]),
 tp("Qualities of an Entrepreneur",
  "Successful entrepreneurs usually have good qualities. They are hardworking, honest and creative. They are determined and do not give up when problems come. They are willing to take sensible risks, can plan and manage money, communicate well, and treat customers politely.",
  "Good qualities", ["hardworking and honest", "creative and determined", "takes sensible risks", "plans and communicates well"],
  "More qualities: they are good at making decisions, solve problems, keep time, learn from mistakes, and work well with others. Do a self-assessment: write down the qualities you have and those you need to grow, then plan how to improve them, for example by practising, asking for feedback and learning from role models.",
  "More qualities and self-assessment", ["good decisions and problem solving", "keeps time; learns from mistakes", "self-assess your own qualities", "plan how to grow"],
  [("match", "Match the quality to what it means", [("Honest", "Truthful with customers"), ("Determined", "Does not give up easily"), ("Creative", "Thinks of new ideas"), ("Risk taker", "Accepts sensible chances")])],
  "What qualities does an entrepreneur have?", ["<b>Hardworking</b> and <b>honest</b>.", "<b>Creative</b> and <b>determined</b>.", "Takes <b>sensible risks</b>.", "<b>Plans</b> and manages money."],
  "State four qualities of a good entrepreneur. (4 marks)", "Any four: hardworking, honest, creative, determined, takes sensible risks, plans well.",
  [("m", "An entrepreneur who does not give up shows:", "determination", ["laziness", "dishonesty", "carelessness"]), ("t", "Honesty helps keep customers.", True), ("m", "Self-assessment helps you to:", "know which qualities to improve", ["avoid learning", "hide mistakes", "stop trying"])]),
 tp("Sources of Business Ideas and Viability",
  "Business ideas come from many sources. Look at your own hobbies and skills, problems in your community that need solving, things people often ask for, shops and markets, newspapers and the internet, talking to elders and other businesspeople, and waste that can be reused. Write all your ideas in a list.",
  "Where ideas come from", ["hobbies and skills", "community problems", "what people ask for", "markets, media, waste"],
  "Not every idea is a good business. Check its viability: Is there a need? Will people buy and at what price? Do you have the money, skills and materials? Who are the competitors? Is it legal and safe? Will it make a profit? Choose the idea that scores best and test it on a small scale first.",
  "Is the idea viable?", ["is there a need", "can I get money, skills, materials", "who are the competitors", "will it make profit"],
  [("sort", "Source of idea?", [("p", "Personal"), ("c", "Community")], [("My skill in sewing", "p"), ("The village lacks a place to repair bicycles", "c"), ("My hobby of gardening", "p"), ("Neighbours often ask where to buy fresh eggs", "c")])],
  "How do I find a good business idea?", ["Look at <b>skills</b> and <b>community needs</b>.", "List <b>all ideas</b>.", "Check <b>viability</b>: need, cost, competitors, profit.", "<b>Test</b> on a small scale."],
  "State two questions to ask when judging a business idea. (2 marks)", "For example: Is there a need? Will it make a profit? Can I get the money, skills and materials?",
  [("m", "Checking whether an idea is likely to make a profit is testing its:", "viability", ["colour", "weight", "shape"]), ("t", "Every idea is automatically a good business.", False), ("m", "A source of business ideas is:", "problems in the community", ["doing nothing", "sleeping", "ignoring people"])]),
 tp("Factors That Make a Business Succeed",
  "Many factors help a business succeed. A good location near customers, quality goods and services, fair prices, enough capital, good record keeping, a trained and honest team, good customer care, and advertising help it grow. Being flexible and adopting new technology also helps.",
  "Factors for success", ["good location and quality", "fair prices and enough capital", "record keeping", "customer care and advertising"],
  "Read a case study of a local business and list what it did right, such as friendly service and neat records, and what went wrong, such as running out of stock. Businesses fail from poor planning, wasting money, poor service, high costs or lack of records. Learn from both and apply it to your own plan.",
  "Learning from a case study", ["what the business did right", "what went wrong", "reasons businesses fail", "apply to your plan"],
  [("sort", "Helps or hurts a business?", [("h", "Helps success"), ("x", "Causes failure")], [("Friendly customer care", "h"), ("Poor record keeping", "x"), ("Quality products", "h"), ("Wasting capital", "x"), ("Good location", "h"), ("Rude service", "x")])],
  "What helps a business succeed?", ["<b>Good location</b> and quality.", "<b>Fair prices</b> and enough capital.", "<b>Records</b> and customer care.", "<b>Planning</b> and honesty."],
  "State three factors that help a business succeed. (3 marks)", "Any three: good location, quality products, fair prices, customer care, record keeping, enough capital.",
  [("m", "A cause of business failure is:", "poor record keeping", ["good service", "quality goods", "fair prices"]), ("t", "Customer care helps a business grow.", True), ("m", "A business near its customers has a good:", "location", ["weather", "mood", "colour"])]),
]
GAME = [("A person who starts a business and takes risks", "entrepreneur"), ("A chance to meet a need and earn money", "opportunity"), ("Money left after costs are paid", "profit"), ("Whether an idea is practical and likely to make profit", "viability")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
