"""Pre-Technical Studies Grade 7: 4.2 Production of Goods and Services (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "4-2", "Production of Goods and Services"
KIQ = ["Why are factors of production important?"]
OUT = [("a", "Explain the meaning and benefits of production to the community"), ("b", "Distinguish between goods and services found in the local market"), ("c", "Describe the factors of production in the community"), ("d", "Analyse ethical and unethical practices in production and take part in production")]
GLOSS = [("Production", "Making goods or providing services to meet people's wants and needs."), ("Goods", "Things we can touch and use, such as food and clothes."), ("Services", "Work done for others, such as teaching and transport."), ("Factors of production", "Resources needed for production: land, labour, capital and entrepreneurship."), ("Ethics", "Rules of right and wrong behaviour.")]
T = [
 tp("Meaning and Benefits of Production",
  "Production is making goods or providing services to meet people's wants and needs. A farmer produces maize, a tailor produces clothes, a teacher produces learning and a driver produces transport. When products reach the people who need them, production has done its job.",
  "What production is", ["making goods or providing services", "farmer: maize", "tailor: clothes", "teacher and driver: services"],
  "Production benefits the community. It meets needs such as food, shelter and clothing. It creates jobs and income, earns tax for roads and schools, brings new skills and ideas, and makes trade possible. Communities that produce more can improve their standard of living.",
  "Benefits to the community", ["meets needs", "creates jobs and income", "earns tax", "better standard of living"],
  [("match", "Match the producer to what they produce", [("Farmer", "Food"), ("Tailor", "Clothes"), ("Teacher", "A service of learning"), ("Carpenter", "Furniture")])],
  "Why is production important?", ["<b>Meets needs</b> and wants.", "<b>Creates jobs</b> and income.", "<b>Earns tax</b> for services.", "Improves <b>living standards</b>."],
  "State two benefits of production to the community. (2 marks)", "Any two: meets needs, creates jobs, provides income and tax, improves living standards.",
  [("m", "Making goods or providing services is called:", "production", ["waste", "borrowing", "storage"]), ("t", "Production creates jobs.", True), ("m", "A benefit of production to a community is:", "jobs and income", ["more hunger", "less learning", "fewer skills"])]),
 tp("Goods and Services",
  "Goods are things we can touch and use. Some are consumer goods bought for use, such as food and shoes. Others are capital goods, such as machines and tools, used to make other goods. Goods can be durable, such as a table, or perishable, such as milk and vegetables. Look for goods in the local market.",
  "Types of goods", ["can be touched", "consumer goods", "capital goods", "durable and perishable"],
  "Services are work done for others and cannot be touched. Examples are teaching, health care, transport, hairdressing, banking and repairs. Goods and services have characteristics: goods are made and can be stored, but services are used as they are given. Both meet needs, and the local market has both.",
  "Services and the differences", ["work done for others", "teaching, transport, health care", "goods can be stored", "services are used as given"],
  [("sort", "Good or service?", [("g", "Good"), ("s", "Service")], [("A pair of shoes", "g"), ("A haircut", "s"), ("A matatu ride", "s"), ("A bag of maize", "g"), ("A doctor's treatment", "s"), ("A chair", "g")])],
  "What are goods and services?", ["<b>Goods</b>: can be touched, e.g. food, shoes.", "<b>Services</b>: work done for others.", "Goods can be <b>stored</b>.", "Both <b>meet needs</b>."],
  "Give two examples of goods and two of services. (4 marks)", "Goods: any two such as shoes, maize, chairs. Services: any two such as teaching, transport, haircuts.",
  [("m", "Which is a service?", "a haircut", ["a chair", "a pair of shoes", "a bag of maize"]), ("t", "Milk is a perishable good.", True), ("m", "A machine used to make other goods is a:", "capital good", ["service", "free gift", "perishable"])]),
 tp("Factors of Production",
  "Four factors are needed for production. Land includes soil, water, minerals and forests, and its reward is rent. Labour is the work of people with their skills, and its reward is wages. Capital is the money, tools and buildings used, and its reward is interest. Entrepreneurship is the idea and effort to organise the others and take risks, and its reward is profit.",
  "The four factors", ["land: rent", "labour: wages", "capital: interest", "entrepreneurship: profit"],
  "Study a case such as a small bakery. The building and flour come from land and capital, bakers provide labour, and the owner who plans and takes the risk is the entrepreneur. Without any one factor, production is hard. Identify these factors in your community, such as a farm, a shop or a workshop.",
  "Factors in a case study", ["land: building site, flour", "labour: the bakers", "capital: oven and money", "entrepreneur: the owner"],
  [("match", "Match the factor to its reward", [("Land", "Rent"), ("Labour", "Wages"), ("Capital", "Interest"), ("Entrepreneurship", "Profit")])],
  "What are the factors of production?", ["<b>Land</b> earns rent.", "<b>Labour</b> earns wages.", "<b>Capital</b> earns interest.", "<b>Entrepreneurship</b> earns profit."],
  "Name the four factors of production and their rewards. (4 marks)", "Land (rent), labour (wages), capital (interest) and entrepreneurship (profit).",
  [("m", "The reward for labour is:", "wages", ["rent", "interest", "profit"]), ("m", "The person who organises production and takes risks is the:", "entrepreneur", ["customer", "visitor", "buyer"]), ("t", "A machine is an example of capital.", True)]),
 tp("Ethical and Unethical Practices in Production",
  "Ethical production is honest and fair. Examples are using safe materials, paying workers fairly, giving true weights and prices, keeping the environment clean, following the law and giving good quality goods. These practices build trust, and customers return.",
  "Ethical practices", ["honest and fair", "safe materials and fair pay", "true weights and prices", "protect the environment"],
  "Unethical practices harm people. Examples are child labour, selling fake or expired goods, cheating on weights, copying other people's work without permission, dumping waste into rivers, and paying unfair wages. They cause harm, loss of trust and punishment under the law. Learners can take part in production activities such as making products for a school sale in an honest and fair way.",
  "Unethical practices", ["child labour", "fake or expired goods", "cheating on weights", "pollution and unfair pay"],
  [("sort", "Ethical or unethical?", [("e", "Ethical"), ("u", "Unethical")], [("Paying workers fairly", "e"), ("Selling expired goods", "u"), ("Giving correct weight", "e"), ("Dumping waste in a river", "u"), ("Using child labour", "u"), ("Keeping the workshop clean", "e")])],
  "What are ethical and unethical practices?", ["<b>Ethical</b>: honest, fair, safe.", "<b>Unethical</b>: cheating, pollution, child labour.", "Ethical practice <b>builds trust</b>.", "Unethical practice <b>harms</b> others."],
  "Give two ethical and two unethical practices in production. (4 marks)", "Ethical: fair pay; correct weights. Unethical: child labour; selling expired goods.",
  [("m", "Selling expired food is:", "unethical", ["ethical", "kind", "legal"]), ("t", "Cheating on weights is unethical.", True), ("m", "An ethical practice is:", "paying workers fairly", ["polluting a river", "using child labour", "selling fakes"])]),
]
GAME = [("Making goods or providing services", "production"), ("Things we can touch and use", "goods"), ("The reward for labour", "wages"), ("Rules of right and wrong behaviour", "ethics")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
