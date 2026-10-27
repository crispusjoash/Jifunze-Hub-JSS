"""HRE Grade 9: 1.1 Enlightened Beings"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Enlightened Beings"
KIQ = ["How have the teachings of Enlightened Beings impacted society?", "How do the life histories of Enlightened Beings guide our lives today?"]
OUT = [("a", "State the contributions of the Enlightened Beings for harmonious living"), ("b", "Narrate scriptural stories that portray the teachings of the Enlightened Beings"), ("c", "Desire to implement the teachings of the Enlightened Beings for personal improvement")]
GLOSS = [("Paramatma", "The Supreme Being."), ("Enlightened Being", "A great teacher who has gained deep spiritual wisdom and guides others."), ("Tridev", "The three main Hindu deities: Brahma, Vishnu and Shiva."), ("Tirthankar", "In Jainism, a teacher who shows the path to liberation; there are 24."), ("Ahimsa", "Non-violence; not harming any living being."),
         ("Buddha", "Siddhartha Gautama, the Awakened One, founder of Buddhism."), ("Khalsa Panth", "The community of initiated Sikhs founded by Guru Gobind Singh in 1699."), ("Dharma", "Righteous duty and the path of right living.")]

T = [
 dict(name="Tridev and the Tirthankars",
  beats=[("In Hindu teaching the Tridev are the three main deities who carry out the work of the universe: Brahma, the creator; Vishnu, the preserver; and Shiva, the destroyer who renews. Their stories teach that creation, care and renewal all have their place, and that people should respect all life and live with duty (dharma).", "The Tridev"	, ["Brahma: creator", "Vishnu: preserver", "Shiva: destroyer who renews", "respect life and do your duty"]),
         ("In Jainism the Tirthankars are 24 great teachers who show the path to liberation. The last, Lord Mahavir, taught ahimsa, which means not harming any living being in thought, word or deed. Jains practise non-violence, truthfulness, honesty, self-control and detachment. Ahimsa promotes peace and care for animals and the environment.", "The Tirthankars and ahimsa"	, ["24 Tirthankars", "Lord Mahavir the last", "ahimsa: non-violence", "peace and care for all life"])],
  prac=[("match", "Match the figure to the role or teaching", [("Brahma", "Creator"), ("Vishnu", "Preserver"), ("Shiva", "Destroyer who renews"), ("Mahavir", "Teacher of ahimsa")]),
        ("act", "Ahimsa in practice", "List ways of practising ahimsa at school and home.", ["Write five ways.", "Say how each shows kindness.", "Share one story.", "Make a poster."])],
  rev=("ul", "How have the teachings of Enlightened Beings impacted society?", ["The <b>Tridev</b>: Brahma creates, Vishnu preserves, Shiva renews.", "The <b>Tirthankars</b> taught <b>ahimsa</b>, non-violence to all.", "Their teachings promote peace and care for all life."], True),
  ex=("What is ahimsa? (1 mark)", "Non-violence; not harming any living being."),
  quiz=[("m", "Brahma is the:", "creator", ["preserver", "destroyer", "judge"]), ("m", "Ahimsa means:", "non-violence", ["war", "wealth", "travel"]), ("t", "The Tirthankars are teachers in Jainism.", True)]),
 dict(name="Buddha and the Guru's Way of Life",
  beats=[("Siddhartha Gautama became the Buddha, the Awakened One. He gave humanity the Four Noble Truths: life has suffering, suffering has a cause (craving), suffering can end, and the Eightfold Path leads to its end. He taught compassion, mindfulness, right speech and right action, and a middle way between luxury and hardship.", "Buddha's gift"	, ["the Awakened One", "Four Noble Truths", "Eightfold Path", "compassion and the middle way"]),
         ("The Sikh Gurus taught equality, service and devotion to one God. In 1699 Guru Gobind Singh founded the Khalsa Panth, a community committed to justice and service. Khalsa Sikhs wear the five Ks and follow the Guru's way: remember God, earn an honest living and share with others. Stories of the Gurus teach courage and truth.", "The Guru's way: Khalsa Panth"	, ["equality and service", "Khalsa founded in 1699", "the five Ks", "honest living and sharing"])],
  prac=[("sort", "Which teaching belongs to which tradition?", [("b", "Buddhist"), ("s", "Sikh")], [("Four Noble Truths", "b"), ("Khalsa Panth", "s"), ("Eightfold Path", "b"), ("The five Ks", "s"), ("Sharing with others (vand chhakna)", "s")]),
        ("act", "Essay", "Write an essay on The Guru's way of life.", ["Outline three teachings.", "Give one story.", "Say how you can apply it.", "Share with a partner."])],
  rev=("ul", "How do the life histories of Enlightened Beings guide our lives?", ["<b>Buddha</b> gave the Four Noble Truths and Eightfold Path.", "<b>Guru Gobind Singh</b> founded the Khalsa Panth in 1699.", "They teach compassion, service and justice."], True),
  ex=("Who founded the Khalsa Panth? (1 mark)", "Guru Gobind Singh."),
  quiz=[("m", "The Buddha's title means:", "the Awakened One", ["the King", "the Judge", "the Priest"]), ("m", "The Khalsa was founded in:", "1699", ["1500", "1800", "1950"]), ("t", "The Eightfold Path leads to the end of suffering.", True)]),
 dict(name="Applying the Teachings",
  beats=[("Enlightened Beings teach values that help us to live in harmony: truth, non-violence, compassion, service, equality, humility and self-control. These values apply at school and in the community: be kind to classmates, help those in need, respect other faiths and look after the environment.", "Shared values"	, ["truth and non-violence", "compassion and service", "equality and humility", "respect for all faiths"]),
         ("Write a personal essay on how a teaching has inspired you, or a composition on how you have put one into practice. Set goals: be truthful today, help one person, avoid harming any creature, share what you have. Small acts based on these teachings build a better society.", "My aspirations"	, ["personal essay", "set a goal", "small acts of kindness", "build a better society"])],
  prac=[("sort", "Does the action follow the teachings of Enlightened Beings?", [("y", "Follows"), ("n", "Does not follow")], [("Helping a classmate", "y"), ("Hurting an animal", "n"), ("Telling the truth", "y"), ("Mocking another faith", "n"), ("Sharing food", "y")]),
        ("act", "Personal goal", "Write a personal goal inspired by an Enlightened Being.", ["Choose a teaching.", "Write a goal.", "Plan how to do it.", "Report next week."])],
  rev=("ul", "How can we put the teachings into practice?", ["Be <b>truthful</b> and non-violent.", "Show <b>compassion</b> and serve others.", "Respect <b>all faiths</b> and the environment."], True),
  ex=("Give two values taught by Enlightened Beings. (2 marks)", "Truth and compassion."),
  quiz=[("m", "A value taught by the Enlightened Beings is:", "compassion", ["hatred", "greed", "violence"]), ("m", "We should respect:", "all faiths", ["only our own faith", "no one", "only leaders"]), ("t", "Small acts of kindness matter.", True)]),
]
GAME = [("The Supreme Being", "paramatma"), ("Non-violence", "ahimsa"), ("The Awakened One", "buddha"), ("The three main Hindu deities", "tridev")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
