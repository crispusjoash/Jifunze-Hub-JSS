"""Pre-Technical Studies Grade 7: 1.1 Introduction to Pre-Technical Studies (wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp

ID, TITLE = "1-1", "Introduction to Pre-Technical Studies"
KIQ = ["Why is Pre-Technical Studies important in day-to-day life?"]
OUT = [("a", "Identify the components of Pre-Technical Studies as a learning area"), ("b", "Explain the role of Pre-Technical Studies in day-to-day life"), ("c", "Show interest in Pre-Technical Studies for career development")]
GLOSS = [("Pre-Technical Studies", "A learning area that joins Business, Computer and Technical Studies."), ("Career", "The work a person trains for and does over many years."), ("Technology", "Tools, machines and methods people use to solve problems."), ("Entrepreneur", "A person who starts and runs a business.")]
T = [
 tp("Components of Pre-Technical Studies",
  "Pre-Technical Studies is one learning area made of three parts. Business Studies teaches how to earn, save, spend and run a business. Computer Studies teaches how to use computers and other digital devices. Technical Studies teaches how to use tools and materials to make useful things.",
  "Three parts in one learning area", ["Business Studies: money and business", "Computer Studies: digital devices", "Technical Studies: tools and materials", "all three work together"],
  "The learning area has five strands. Foundations covers safety and computer ideas. Communication covers drawing and sharing information. Materials for Production covers resources and materials. Tools and Production covers measuring tools and making goods. Entrepreneurship covers business and money.",
  "The five strands", ["Foundations", "Communication", "Materials; Tools and Production", "Entrepreneurship"],
  [("match", "Match the part to what it teaches", [("Business Studies", "Earning and saving money"), ("Computer Studies", "Using digital devices"), ("Technical Studies", "Using tools and materials")])],
  "What are the parts of Pre-Technical Studies?", ["<b>Business Studies</b>: money and business.", "<b>Computer Studies</b>: digital devices.", "<b>Technical Studies</b>: tools and materials."],
  "Name the three components of Pre-Technical Studies. (3 marks)", "Business Studies, Computer Studies and Technical Studies.",
  [("m", "Which part teaches the use of computers?", "Computer Studies", ["Business Studies", "Technical Studies", "Social Studies"]), ("m", "Pre-Technical Studies has how many strands?", "five", ["two", "three", "ten"]), ("t", "Technical Studies teaches the use of tools and materials.", True)]),
 tp("The Role of Pre-Technical Studies in Daily Life",
  "We use Pre-Technical Studies every day. We count money when we buy and sell. We use phones and computers to communicate. We use tools to repair a fence, a chair or a tap. We read drawings and measure when we build or sew. The skills help us solve problems at home and in the community.",
  "Using the skills every day", ["handling money wisely", "using phones and computers", "using tools to repair things", "solving problems at home"],
  "Pre-Technical Studies also helps the country. Skilled people make goods, build homes and run businesses, which creates jobs and income. It prepares learners for technical and business careers and for later choices in school. Learners can present and debate its role, listening politely to every view.",
  "Helping people and the country", ["goods and services are made", "jobs and income are created", "prepares for later careers", "debate with respect"],
  [("sort", "Which part helps here?", [("b", "Business"), ("c", "Computer"), ("t", "Technical")], [("Keeping records of sales", "b"), ("Typing a school report", "c"), ("Repairing a broken stool", "t"), ("Saving pocket money", "b"), ("Searching for information online", "c"), ("Measuring and cutting wood", "t")])],
  "How does Pre-Technical Studies help us?", ["It helps us <b>handle money</b> and run businesses.", "It helps us <b>use digital devices</b>.", "It helps us <b>make and repair</b> things.", "It <b>creates jobs</b> and income."],
  "Give two ways you use Pre-Technical Studies at home. (2 marks)", "For example: counting and saving money; using a phone; repairing a broken item.",
  [("m", "A skill from Technical Studies is:", "repairing a chair", ["writing a poem", "singing a song", "running a race"]), ("t", "Pre-Technical Studies can lead to jobs and income.", True), ("m", "When others debate, we should:", "listen politely", ["shout", "ignore them", "leave"])]),
 tp("Pre-Technical Studies and Careers",
  "Many careers use Pre-Technical Studies. A carpenter, mechanic, electrician or welder uses Technical skills. An accountant, trader or shop owner uses Business skills. A technician or programmer uses Computer skills. Many jobs need a mix of all three.",
  "Careers that use these skills", ["carpenter, mechanic, welder", "accountant, trader, shop owner", "computer technician, programmer", "many jobs mix all three"],
  "To plan a career, find out what you enjoy and do well. Look for the school subjects and training it needs. Learn from people in the community who do the work. Keep trying new skills, as a good learner is curious and works hard. Trade and economic activities in Social Studies show where such jobs are found.",
  "Planning for a career", ["find what you enjoy", "learn what training is needed", "talk to people in the work", "keep practising skills"],
  [("match", "Match the career to the skill area", [("Carpenter", "Technical skills"), ("Shop owner", "Business skills"), ("Computer technician", "Computer skills")])],
  "How can Pre-Technical Studies help my career?", ["Many <b>careers</b> use its skills.", "Find your <b>interests</b> and strengths.", "Learn from <b>people at work</b>.", "<b>Practise</b> new skills."],
  "Name two careers that use Technical skills. (2 marks)", "For example: carpenter, mechanic, electrician, welder.",
  [("m", "A shop owner mainly needs:", "business skills", ["welding only", "singing", "sports"]), ("t", "Many jobs need a mix of business, computer and technical skills.", True), ("m", "A good way to learn about a career is to:", "talk to people who do the work", ["guess", "avoid asking", "stay silent"])]),
]
GAME = [("A learning area joining Business, Computer and Technical Studies", "pre-technical"), ("Work a person trains for", "career"), ("A person who runs a business", "entrepreneur"), ("Tools and methods used to solve problems", "technology")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
