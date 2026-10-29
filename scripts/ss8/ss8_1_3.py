"""Social Studies Grade 8: 1.3 Emotional Care and Resilience (from the rationalised Grade 8 Social Studies notes; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_ss8

ID, TITLE = "1-3", "Emotional Care and Resilience"
KIQ = ["How can we manage our emotions and bounce back from difficulties?"]
OUT = [("a", "Explain how to deal with difficult emotions and show emotional intelligence"), ("b", "Describe the characteristics of a resilient person and ways of building resilience"), ("c", "Value emotional care and resilience in daily life")]
GLOSS = [("Emotional care", "Looking after our feelings and coping well with challenges."), ("Emotional intelligence", "Recognising, understanding and managing our own emotions and those of others."), ("Resilience", "The ability to bounce back from difficulty."), ("Empathy", "Understanding and sharing the feelings of another person."), ("Self-regulation", "Controlling our emotions and staying calm under pressure.")]
T = [
 dict(name="Dealing with Difficult Emotions",
  beats=[("Emotional care means looking after our feelings so that we cope with life. Difficult emotions such as anger, sadness, fear, loneliness, guilt, anxiety and shame are a natural part of being human, but they can overwhelm us and lower self-esteem if we handle them badly.",
          "Difficult emotions", ["anger, sadness, fear", "loneliness, guilt, anxiety, shame", "natural for everyone", "handle them in a healthy way"]),
         ("Ways to deal with difficult emotions: accept that you feel them, name the emotion, find what triggered it, talk to a trusted person, exercise or play, write in a journal, and ask for guidance and counselling. Never hurt yourself or others because of a feeling.",
          "Handling emotions in a healthy way", ["accept and name the emotion", "find the trigger", "talk to someone you trust", "exercise, journal, seek counselling"])],
  prac=[("sort", "Healthy or harmful way of handling anger?", [("h", "Healthy"), ("x", "Harmful")], [("Take deep breaths and walk away", "h"), ("Talk to a trusted friend", "h"), ("Hit someone", "x"), ("Shout at everyone", "x"), ("Write in a journal", "h")]), ("act", "Emotion diary", "For three days, write the emotion you felt, what triggered it and how you handled it.", ["Name the emotion.", "Find the trigger.", "Write how you handled it.", "Think of a better way."])],
  rev=("ul", "How do we deal with difficult emotions?", ["Difficult emotions: <b>anger, sadness, fear, loneliness, guilt, anxiety, shame</b>.", "<b>Accept</b> and <b>name</b> the feeling.", "Find the <b>trigger</b>.", "<b>Talk</b> to someone you trust; seek <b>counselling</b>.", "<b>Exercise</b> or write in a <b>journal</b>."], True),
  ex=("State two healthy ways of dealing with anger. (2 marks)", "Talking to a trusted person and doing physical exercise."),
  quiz=[("m", "Which of these is a difficult emotion?", "anxiety", ["gratitude", "joy", "contentment"]), ("m", "A healthy way of handling sadness is to:", "talk to a trusted person", ["hurt someone", "keep it all inside", "skip school"]), ("t", "It is normal to feel difficult emotions sometimes.", True)]),
 dict(name="Emotional Intelligence",
  beats=[("Emotional intelligence is the ability to recognise, understand and manage our own emotions and the emotions of others. It is needed at school, at home and in the community, and it helps us to make better decisions and keep healthy relationships.",
          "What is emotional intelligence?", ["recognise our emotions", "understand and manage them", "understand other people's emotions", "needed at school, home, community"]),
         ("A person with emotional intelligence shows self-awareness, self-regulation, self-motivation, empathy and social skills. We build it by knowing our triggers, finding positive ways to cope with stress, keeping a journal, and listening to and appreciating the feelings of others.",
          "Qualities of emotional intelligence", ["self-awareness", "self-regulation", "self-motivation", "empathy and social skills"])],
  prac=[("match", "Match the quality to its meaning", [("Self-awareness", "Knowing your own feelings and strengths"), ("Self-regulation", "Staying calm under pressure"), ("Empathy", "Understanding others' feelings"), ("Social skills", "Building healthy relationships")])],
  rev=("tb", "What are the qualities of emotional intelligence?", ["Quality", "Meaning", "Example"], [["Self-awareness", "Knowing own emotions and strengths", "I know I am nervous before a test"], ["Self-regulation", "Controlling emotions", "Counting to ten before replying"], ["Self-motivation", "Staying focused on goals", "Studying even when tired"], ["Empathy", "Understanding others", "Comforting a sad friend"], ["Social skills", "Healthy communication", "Listening carefully in a group"]]),
  ex=("Name two qualities of an emotionally intelligent person. (2 marks)", "Self-awareness and empathy."),
  quiz=[("m", "Understanding another person's feelings is called:", "empathy", ["anger", "pride", "jealousy"]), ("m", "Controlling your emotions in a stressful situation is:", "self-regulation", ["self-doubt", "shyness", "boasting"]), ("t", "Emotional intelligence helps us to keep healthy relationships.", True)]),
 dict(name="Building Resilience",
  beats=[("Resilience is the ability to bounce back from adversity such as illness, grief, failure, losses in business, rejection or discrimination. Resilient people are problem solvers with a positive attitude, are flexible, persevere, are confident, see challenges as chances to grow, and communicate well.",
          "Resilience and resilient people", ["bounce back from difficulty", "problem solver, positive, flexible", "perseverance and confidence", "growth attitude, good communicator"]),
         ("Values that support resilience are courage, patience, integrity, humility (asking for help) and gratitude. We build resilience by knowing when to ask for help, keeping a positive mindset, embracing change, building self-esteem, managing stress and improving problem-solving.",
          "Values and ways of building resilience", ["courage, patience, integrity", "humility and gratitude", "ask for help; embrace change", "manage stress; solve problems"])],
  prac=[("sort", "Is it a sign of resilience?", [("y", "Resilient"), ("n", "Not resilient")], [("Trying again after failing a test", "y"), ("Giving up at the first problem", "n"), ("Asking for help when stuck", "y"), ("Blaming others for every mistake", "n")]), ("act", "Resilience story", "Write a short story of someone who overcame a problem and show the qualities that helped.", ["Describe the problem.", "Show the qualities used.", "Say what was learned."])],
  rev=("ul", "What is resilience and how do we build it?", ["Resilience is <b>bouncing back</b> from adversity.", "Resilient people are <b>positive, flexible, persevering</b> problem solvers.", "Values: <b>courage, patience, integrity, humility, gratitude</b>.", "Build it by <b>asking for help</b>, a <b>positive mindset</b>, <b>embracing change</b> and <b>managing stress</b>."], True),
  ex=("Give two characteristics of a resilient person. (2 marks)", "Perseverance and a positive attitude."),
  quiz=[("m", "Resilience means:", "bouncing back from difficulty", ["avoiding all problems", "being rich", "being the strongest"]), ("m", "Asking for help when needed shows:", "humility", ["weakness only", "laziness", "anger"]), ("t", "A resilient person sees challenges as chances to grow.", True)]),
]
GAME = [("Looking after our feelings", "emotional care"), ("Understanding the feelings of others", "empathy"), ("The ability to bounce back", "resilience"), ("Controlling our emotions under pressure", "self-regulation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_ss8.GLOSS.get(ID, []), more_ss8.extend(ID, T), GAME, hero='amani')
