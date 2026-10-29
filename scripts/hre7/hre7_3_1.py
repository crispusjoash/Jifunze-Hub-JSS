"""HRE Grade 7: 3.1 Fundamental Principles of Dharma"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Fundamental Principles of Dharma"
KIQ = ["Why is it important to learn the principles of Dharma?", "How can the principles of Dharma be practised in our daily lives?"]
OUT = [("a", "Describe compassion (Pranidaya) and hard work (Purusharth)"), ("b", "Describe the Jain principles of non-violence and non-stealing"), ("c", "Describe the Sikh principles of compassion and humility"), ("d", "Practise the principles for a balanced life")]
GLOSS = [("Dharma", "The right way of living; duty and moral law."), ("Pranidaya", "Compassion for all living beings."), ("Purusharth", "Hard work and effort to reach worthy goals."), ("Ahimsa", "Non-violence in thought, word and action."), ("Asteya", "Non-stealing."),
         ("Daya", "Compassion (Sikh teaching)."), ("Nimrata", "Humility.")]
T = [
 dict(name="Compassion and Hard Work",
  beats=[("Pranidaya means compassion for all living beings. A compassionate person feels the pain of others and acts to help: feeding the hungry, caring for the sick, protecting animals and comforting survivors of accidents. Compassion makes a community caring and united.", "Pranidaya", ["Feel others' pain", "Act to help", "Care for animals too", "Builds unity"]),
         ("Purusharth means hard work and effort. Dharma teaches that success comes through honest work, not through luck, laziness or cheating. A learner shows Purusharth by studying regularly, finishing tasks and not giving up. Compassion and hard work together give a balanced and useful life.", "Purusharth", ["Honest effort", "Study regularly", "Do not give up", "Works with compassion"])],
  prac=[("sort", "Which principle?", [("p", "Pranidaya"), ("u", "Purusharth")], [("Helping a road crash survivor", "p"), ("Studying daily for exams", "u"), ("Feeding a stray animal", "p"), ("Working honestly to earn", "u")]), ("act", "Plan", "Make a game or a poster on compassion and hard work.", ["Choose a principle.", "Design rules or a slogan.", "Test it with peers.", "Share it."])],
  rev=("ul", "Two principles", ["<b>Pranidaya</b> is compassion for all beings.", "<b>Purusharth</b> is hard work and effort.", "Both help us live a <b>balanced life</b>.", "We practise them in <b>school, home and community</b>."], True),
  ex=("Define Purusharth. (1 mark)", "Hard work and effort to reach worthy goals."),
  quiz=[("m", "Pranidaya means:", "compassion", ["anger", "pride", "greed"]), ("m", "Purusharth means:", "hard work", ["laziness", "luck", "wealth"]), ("t", "A compassionate person helps others in need.", True)]),
 dict(name="Non-violence and Non-stealing (Jain)",
  beats=[("Ahimsa, non-violence, is the highest Jain principle. It means not hurting any living being in thought, word or action. Jains are careful about their speech, their food and the way they treat animals and the environment. Ahimsa brings peace between people and respect for life.", "Ahimsa", ["No harm in thought", "No harm in words", "No harm in actions", "Respect for all life"]),
         ("Asteya is non-stealing. It means not taking what is not given, not cheating and not wasting what belongs to others, such as time, money, food or ideas. A person who practises Asteya is honest and trusted, and society is safer.", "Asteya", ["Do not take others' things", "Do not cheat", "Respect others' time", "Be honest and trusted"])],
  prac=[("sort", "Ahimsa or Asteya?", [("a", "Ahimsa"), ("s", "Asteya")], [("Speaking gently", "a"), ("Returning a found wallet", "s"), ("Not copying homework", "s"), ("Protecting an insect", "a")]), ("act", "Role-play", "Role-play a case where a learner finds money and returns it.", ["Choose roles.", "Act the finding.", "Show the honest choice.", "Discuss how it feels."])],
  rev=("ul", "Jain principles", ["<b>Ahimsa</b> is non-violence in thought, word and action.", "<b>Asteya</b> is non-stealing and honesty.", "Both teach <b>respect</b> for others.", "They keep society <b>peaceful and safe</b>."], True),
  ex=("What is Asteya? (2 marks)", "Non-stealing: not taking what is not given, and not cheating."),
  quiz=[("m", "Ahimsa means:", "non-violence", ["anger", "stealing", "pride"]), ("m", "Asteya means:", "non-stealing", ["non-violence", "hard work", "prayer"]), ("t", "Ahimsa covers only physical harm.", False)]),
 dict(name="Compassion and Humility (Sikh)",
  beats=[("Daya means compassion. In Sikh teaching, God is merciful and followers should show mercy and kindness to all. Sikhs serve others through seva and langar, the free community meal open to everyone regardless of faith, status or wealth.", "Daya", ["Compassion and mercy", "Seva, service", "Langar feeds all", "No rich or poor"]),
         ("Nimrata means humility. The Gurus taught that pride separates people from God and others, while humility brings us close. A humble person listens, accepts correction and serves without boasting. Guru Nanak lived this teaching and saw all people as equal.", "Nimrata", ["Not proud", "Listens and learns", "Serves quietly", "All people are equal"])],
  prac=[("match", "Match", [("Daya", "Compassion"), ("Nimrata", "Humility"), ("Langar", "Free meal for all"), ("Seva", "Selfless service")]), ("act", "Visit or discuss", "Plan a visit to an animal shelter, children's home or home for the elderly to practise compassion.", ["Plan with your teacher.", "Choose what to share.", "Visit with permission.", "Reflect on the day."])],
  rev=("ul", "Sikh principles", ["<b>Daya</b> is compassion and mercy.", "<b>Nimrata</b> is humility.", "<b>Langar</b> shows equality in action.", "We practise them through <b>seva</b>."], True),
  ex=("Give one way to show humility in school. (1 mark)", "Listen to others, accept correction and help without boasting."),
  quiz=[("m", "Nimrata means:", "humility", ["pride", "anger", "wealth"]), ("m", "Langar is a:", "free community meal", ["school", "battle", "prayer book"]), ("t", "Langar is only for members of one group.", False)]),
 dict(name="Practising the Principles",
  beats=[("The principles of Dharma can be practised every day. Show compassion by helping others, be honest and non-violent, work hard and stay humble. A person who follows these principles has a balanced life: kind to others, responsible in work and peaceful in mind.", "Daily Practice", ["Help others", "Be honest", "Work hard", "Stay humble"]),
         ("We can also learn by visiting places of worship and talking to leaders about how they teach these principles, and by dramatising scriptural stories. Practise them as a community: caring for animals, the elderly and orphans. Spiritual growth comes from doing, not only knowing.", "Learn and Serve", ["Visit places of worship", "Dramatise stories", "Help the vulnerable", "Grow by doing"])],
  prac=[("sort", "Is it a Dharma principle in action?", [("y", "Yes"), ("n", "No")], [("Sharing lunch with a hungry friend", "y"), ("Bullying a classmate", "n"), ("Working hard at homework", "y"), ("Boasting about yourself", "n")]), ("act", "Pledge", "Write a personal pledge to practise one principle for one week.", ["Choose a principle.", "Write what you will do.", "Do it daily.", "Report back."])],
  rev=("ul", "Balanced life", ["Combine <b>compassion, honesty, hard work and humility</b>.", "Practise at <b>home, school and community</b>.", "Learn from <b>stories and leaders</b>.", "Result: <b>balanced spiritual life</b>."], True),
  ex=("Name two principles that make a balanced life. (2 marks)", "Any two of: compassion, hard work, non-violence, non-stealing, humility."),
  quiz=[("m", "Spiritual growth comes from:", "practising the principles", ["only reading", "boasting", "ignoring others"]), ("t", "Dharma principles can be practised at school.", True), ("t", "Visiting animal shelters can practise compassion.", True)])
]
GAME = [("Compassion for all living beings", "pranidaya"), ("Hard work", "purusharth"), ("Jain principle of non-violence", "ahimsa"), ("Sikh humility", "nimrata")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
