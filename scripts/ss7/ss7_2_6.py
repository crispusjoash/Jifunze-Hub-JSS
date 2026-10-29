"""Social Studies Grade 7: 2.6 Peaceful Coexistence"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-6", "Peaceful Coexistence"
KIQ = ["How can we promote peace for mutual social well-being?", "How can I manage stress and emotion to promote inner peace?"]
OUT = [('a', 'Outline qualities of a peaceful person in the community'), ('b', 'Explore factors that promote peaceful coexistence'), ('c', 'Assess the peaceful conflict resolution process in day-to-day life and value peaceful coexistence in the community')]
GLOSS = [("Peace", "A state of calm, harmony and freedom from conflict."), ("Coexistence", "Living together at the same time in harmony."), ("Conflict", "A disagreement or struggle between people or groups."), ("Mediation", "Helping two sides to settle a dispute using a neutral third person."), ("Inner peace", "A calm state of mind and heart.")]
T = [
 dict(name="Qualities of a Peaceful Person",
  beats=[("A peaceful person lives in harmony with others. Such a person is patient, tolerant, forgiving, honest, respectful, kind, and listens to others. A peaceful person does not bully, insult or fight, and tries to solve problems through talking. Qualities of a peaceful person make the community safe and happy.", "Qualities", ["patient and tolerant", "forgiving and honest", "respectful and kind", "listens and avoids fighting"]),
         ("Inner peace is a calm mind and heart. We get it by managing stress and emotions: breathing deeply, resting, playing, sharing worries with a trusted person, praying or meditating and forgiving. A person at peace within is more able to bring peace to the family, school and community. Learners can write an essay on the qualities of a peaceful person.", "Inner peace", ["calm mind and heart", "manage stress and emotions", "share worries; forgive", "inner peace gives outer peace"])],
  prac=[("sort", "Quality of a peaceful person or not?", [("y", "Peaceful"), ("n", "Not peaceful")], [("Forgiving others", "y"), ("Bullying", "n"), ("Listening to others", "y"), ("Insulting people", "n"), ("Being tolerant", "y")]), ("act", "Essay", "Write a short essay on the qualities of a peaceful person.", ["List qualities.", "Give examples.", "Write.", "Read aloud."])],
  rev=("ul", "What are the qualities of a peaceful person?", ["<b>Patient, tolerant, forgiving, honest, respectful, kind</b>.", "<b>Listens</b> and solves problems by talking.", "Manages <b>stress and emotions</b> to keep inner peace."], True),
  ex=("State two qualities of a peaceful person. (2 marks)", "Tolerance and forgiveness (also patience, respect, honesty)."),
  quiz=[("m", "A peaceful person tends to be:", "forgiving", ["revengeful", "quarrelsome", "violent"]), ("m", "A calm mind and heart is:", "inner peace", ["noise", "stress", "conflict"]), ("t", "A peaceful person solves problems by talking.", True)]),
 dict(name="Factors that Promote Peaceful Coexistence",
  beats=[("Peaceful coexistence is living together in harmony. It is promoted by respect for human rights and the law, justice and fairness, sharing resources fairly, tolerance of differences, good leadership, honest communication, cooperation in work and sports, and cultural and religious exchange. Education on peace also helps.", "Factors", ["human rights and the law", "justice and fair sharing", "tolerance and communication", "good leadership; peace education"]),
         ("Peace is threatened by injustice, discrimination, corruption, poverty, scramble for resources, hatred and negative ethnicity. Everyone can promote peace: greet others, share, avoid gossip and hate speech, report violence, join peace clubs, and plant trees together. A resource person such as a chief or elder can teach us about peace in our community.", "Threats and what we can do", ["threats: injustice, hatred, corruption", "greet and share", "avoid hate speech and gossip", "join peace clubs"])],
  prac=[("match", "Match the factor to what it does", [("Justice", "Treating everyone fairly"), ("Tolerance", "Accepting differences"), ("Dialogue", "Talking to solve problems"), ("Fair sharing", "Prevents quarrels over resources")]), ("act", "Peace club", "Plan an activity for a peace club in your school.", ["Pick an activity.", "List steps.", "Assign roles.", "Present."])],
  rev=("ul", "What promotes peaceful coexistence?", ["<b>Respect for rights and the law, justice, fair sharing</b>.", "<b>Tolerance, dialogue, cooperation</b>.", "Threats: <b>injustice, hatred, corruption</b>."], False),
  ex=("Name two factors that promote peaceful coexistence. (2 marks)", "Justice and tolerance (also dialogue, fair sharing)."),
  quiz=[("m", "Which promotes peace?", "justice", ["corruption", "hate speech", "bullying"]), ("m", "A threat to peace is:", "discrimination", ["cooperation", "sharing", "tolerance"]), ("t", "Everyone can help to promote peace.", True)]),
 dict(name="Peaceful Conflict Resolution",
  beats=[("Conflict is natural when people have different needs or ideas. What matters is how we handle it. Peaceful ways include talking directly, negotiation, mediation by a neutral person such as an elder, teacher or chief, arbitration, and reconciliation. Violence only makes problems worse.", "Ways of resolving conflict", ["talk directly", "negotiation", "mediation by a neutral person", "reconciliation"]),
         ("Steps in peaceful conflict resolution: calm down, listen to each side, state the problem, suggest solutions, agree on one, and apologise or forgive. Role-play helps us to practise. Peace poems and songs remind us of the importance of peaceful coexistence in the family, school and community.", "The steps", ["calm down", "listen to both sides", "suggest and agree on a solution", "apologise and forgive"])],
  prac=[("order", "Put the steps in order", ["Calm down", "Listen to each side", "Suggest solutions", "Agree and forgive"]), ("act", "Role-play", "Role-play a quarrel between two learners solved by a mediator.", ["Choose a quarrel.", "Mediator listens.", "Find a solution.", "Reconcile."])],
  rev=("ol", "Steps in solving a conflict peacefully", ["<b>Calm down</b>.", "<b>Listen</b> to each side.", "Suggest and <b>agree</b> on a solution.", "<b>Apologise and forgive</b>."], False),
  ex=("Name one person who can mediate a conflict. (1 mark)", "An elder, a teacher or a chief."),
  quiz=[("m", "A neutral person who helps two sides is a:", "mediator", ["spectator", "enemy", "judge only"]), ("m", "The first step in resolving a conflict is to:", "calm down", ["fight", "run away", "shout"]), ("t", "Violence is a good way of solving conflict.", False)])
]
GAME = [("A state of calm and harmony", "peace"), ("Living together in harmony", "coexistence"), ("A disagreement between people", "conflict"), ("Helping two sides settle a dispute", "mediation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
