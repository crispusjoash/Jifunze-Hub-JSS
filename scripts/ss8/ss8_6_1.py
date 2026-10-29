"""Social Studies Grade 8: 6.1 Critical Thinking, Creativity and Problem Solving (from the rationalised Grade 8 Social Studies notes; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_ss8

ID, TITLE = "6-1", "Critical Thinking, Creativity and Problem Solving"
KIQ = ["How do thinking skills help us to solve problems in society?"]
OUT = [("a", "Describe the skills of critical thinking and what hinders them"), ("b", "Explain how to develop creative thinking"), ("c", "Apply the rational problem-solving model")]
GLOSS = [("Critical thinking", "Analysing and judging information in a logical and fair way."), ("Creative thinking", "Producing new ideas and solutions."), ("Problem solving", "Understanding a problem, finding its cause and choosing a solution."), ("Rational model", "A step-by-step method for choosing the best solution."), ("Mental block", "Something that stops us from thinking creatively.")]
T = [
 dict(name="Critical Thinking",
  beats=[("Critical thinking is analysing and judging information or situations in a logical and fair way. Its skills are creativity, problem solving, analysis (breaking a problem into parts), open-mindedness and communication.",
          "Skills of critical thinking", ["creativity", "problem solving", "analysis", "open-mindedness and communication"]),
         ("Critical thinking can be blocked by pressure from society and peers, strong emotions, fear of failure and lack of information. It is important because it improves problem solving, helps us make informed decisions, promotes creativity and helps us express ideas clearly.",
          "Hindrances and importance", ["peer and social pressure", "emotions and fear of failure", "lack of information", "better decisions and clear ideas"])],
  prac=[("match", "Match the skill to its meaning", [("Analysis", "Breaking a problem into parts"), ("Open-mindedness", "Considering many solutions"), ("Communication", "Sharing ideas to find solutions"), ("Problem solving", "Using steps to find answers")])],
  rev=("ul", "What are the skills and importance of critical thinking?", ["Skills: <b>creativity, problem solving, analysis, open-mindedness, communication</b>.", "Hindrances: <b>peer pressure, emotions, fear of failure, lack of information</b>.", "Importance: <b>informed decisions</b>, creativity and <b>clear ideas</b>."], True),
  ex=("State two things that can hinder critical thinking. (2 marks)", "Peer pressure and fear of failure."),
  quiz=[("m", "Breaking a problem into smaller parts is:", "analysis", ["gossip", "guessing", "copying"]), ("t", "Lack of information can hinder critical thinking.", True)]),
 dict(name="Creative Thinking",
  beats=[("Creative thinking is the ability to generate new ideas and solutions in an original way. It is not only for art; it is used in problem solving and daily life. Its characteristics are originality, flexibility, fluency, elaboration, risk taking and dealing with complexity.",
          "What creative thinking is", ["new ideas and solutions", "originality and flexibility", "fluency: many ideas", "elaboration and risk taking"]),
         ("Challenges include distractions, mental blocks from stress or fixed ideas, lack of inspiration, peer influence and self-doubt. Overcome them by learning from failure, taking breaks, using positive self-talk, working where there are no distractions and looking for inspiration. Values such as courage, curiosity and perseverance help.",
          "Challenges and how to overcome them", ["distractions, mental blocks, self-doubt", "learn from failure", "take breaks, positive self-talk", "courage, curiosity, perseverance"])],
  prac=[("sort", "Helps or blocks creative thinking?", [("h", "Helps"), ("b", "Blocks")], [("Taking a short break", "h"), ("Fear of making mistakes", "b"), ("Sharing ideas with others", "h"), ("Constant distractions", "b"), ("Trying a new approach", "h")])],
  rev=("ul", "What is creative thinking and how do we develop it?", ["Characteristics: <b>originality, flexibility, fluency, elaboration, risk taking</b>.", "Challenges: <b>distractions, mental blocks, self-doubt</b>.", "Develop it by <b>sharing ideas</b>, <b>experimenting</b>, <b>field trips</b> and <b>working with different people</b>.", "Values: <b>courage, curiosity, perseverance, integrity</b>."], True),
  ex=("Name two characteristics of creative thinking. (2 marks)", "Originality and flexibility."),
  quiz=[("m", "Producing many ideas is called:", "fluency", ["elaboration", "risk", "distraction"]), ("m", "Stress that stops new ideas is a:", "mental block", ["mental map", "mental holiday", "mental ruler"]), ("t", "Creative thinking is used only in art.", False)]),
 dict(name="The Rational Problem-Solving Model",
  beats=[("Problem solving means understanding a problem, finding its cause and choosing a solution that also prevents it from happening again. The rational model follows steps: identify the problem, choose a decision style, develop alternatives, choose the best solution, implement it and evaluate the result.",
          "Steps of the rational model", ["identify the problem", "develop alternatives", "choose the best solution", "implement and evaluate"]),
         ("Obstacles are lack of information, few resources, resistance to new ideas, conflicting interests and limited time. Solutions are research and expert advice, using local resources, involving everyone, collaboration, and breaking tasks into steps. Useful skills are listening, negotiation, conflict resolution, decision making and patience; values include empathy, integrity, respect and responsibility.",
          "Obstacles, skills and values", ["obstacles: information, resources, time", "involve everyone; collaborate", "listening, negotiation, patience", "empathy, integrity, respect, responsibility"])],
  prac=[("order", "Put the steps in order", ["Identify the problem", "Develop alternatives", "Choose the best solution", "Implement the solution", "Evaluate the result"]), ("scen", "Problem to solve", "Your school has too much litter. What is the first step of the rational model?", ("Clearly identify and describe the problem.", "Right: first understand the problem."), [("Buy bins immediately.", "First identify and define the problem.")])],
  rev=("ol", "What are the steps of the rational problem-solving model?", ["<b>Identify</b> the problem clearly.", "Choose a <b>decision style</b>.", "Develop <b>alternatives</b>.", "Choose the <b>best solution</b>.", "<b>Implement</b> the solution.", "<b>Evaluate</b> the decision."], True),
  ex=("List the first three steps of the rational problem-solving model. (3 marks)", "Identify the problem, choose a decision style, develop alternatives."),
  quiz=[("m", "The first step of the rational model is to:", "identify the problem", ["evaluate", "implement", "give up"]), ("t", "We evaluate the decision at the end of the model.", True)]),
]
GAME = [("Analysing information logically", "critical thinking"), ("Producing new ideas", "creative thinking"), ("Something that stops creative thinking", "mental block"), ("A step-by-step method for choosing a solution", "rational model")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_ss8.GLOSS.get(ID, []), more_ss8.extend(ID, T), GAME, hero='amani')
