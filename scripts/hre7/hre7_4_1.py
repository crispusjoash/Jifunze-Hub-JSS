"""HRE Grade 7: 4.1 Buddhist Practices"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Buddhist Practices"
KIQ = ["How do daily scheduled practices benefit society?", "How do meditation practices affect one's life?"]
OUT = [("a", "Examine paying homage to the Buddha and taking refuge in the Triple Gem"), ("b", "Examine the Five Precepts and offerings"), ("c", "Practise tranquillity and insight meditation"), ("d", "Practise Metta meditation and sharing of merits")]
GLOSS = [("Buddha Vandana", "Paying homage (respect) to the Buddha."), ("Tisarana", "Taking refuge in the Triple Gem: the Buddha, the Dhamma and the Sangha."), ("Panchasila", "The Five Precepts that guide Buddhist behaviour."), ("Puja", "Offerings and respectful ceremony, for example flowers, light and incense."), ("Samatha", "Tranquillity meditation that calms the mind."),
         ("Vipassana", "Insight meditation that sees things as they really are."), ("Metta", "Loving-kindness.")]
T = [
 dict(name="Buddha Vandana and Taking Refuge",
  beats=[("Buddha Vandana means paying homage to the Buddha. Buddhists bow before the Buddha image at the vihara (temple) or home shrine and recite verses in Pali that honour the Buddha's wisdom, purity and compassion. It is done with a respectful and calm mind.", "Buddha Vandana", ["Homage to the Buddha", "Bow at the shrine", "Recite Pali verses", "Calm, respectful mind"]),
         ("Tisarana means taking refuge in the Triple Gem: the Buddha (the teacher), the Dhamma (the teaching) and the Sangha (the community of monks and nuns). It is recited as: I go to the Buddha for refuge, I go to the Dhamma for refuge, I go to the Sangha for refuge. It marks a person as a follower of the Buddha.", "Tisarana", ["The Buddha", "The Dhamma", "The Sangha", "Together the Triple Gem"])],
  prac=[("match", "Match the Gem to its meaning", [("Buddha", "The teacher"), ("Dhamma", "The teaching"), ("Sangha", "The community of monks and nuns"), ("Tisarana", "Taking refuge")]), ("act", "Visit or watch", "Visit a vihara (with permission) or watch a video of Buddha Vandana and note what happens.", ["Prepare questions.", "Observe respectfully.", "Take notes.", "Present to class."])],
  rev=("ul", "Daily practice", ["<b>Buddha Vandana</b> is paying homage to the Buddha.", "<b>Tisarana</b> is taking refuge in the Triple Gem.", "The Triple Gem is <b>Buddha, Dhamma and Sangha</b>.", "Practised with a <b>calm mind</b>."], True),
  ex=("Name the Triple Gem. (3 marks)", "The Buddha, the Dhamma and the Sangha."),
  quiz=[("m", "Tisarana means taking:", "refuge", ["revenge", "a break", "a prize"]), ("m", "The Dhamma is the:", "teaching", ["temple", "king", "food"]), ("t", "The Sangha is the community of monks and nuns.", True)]),
 dict(name="The Five Precepts and Offerings",
  beats=[("Panchasila are five precepts, or training rules. A Buddhist promises to refrain from harming living beings, from taking what is not given, from misuse of the senses (sexual misconduct), from false speech and from intoxicating drink and drugs. They protect the person and others and bring peace.", "Panchasila", ["No harming of beings", "No stealing", "No misuse of the senses", "No lying; no intoxicants"]),
         ("Puja means offerings made at the shrine: flowers, light (a candle or lamp) and incense. Flowers fade, which reminds us that all things change. Light stands for wisdom, and incense for good conduct that spreads like fragrance. The offering is a gesture of gratitude and not a request for rewards.", "Puja", ["Flowers: all things change", "Light: wisdom", "Incense: good conduct", "Given with gratitude"])],
  prac=[("sort", "Does it follow the Five Precepts?", [("y", "Yes"), ("n", "No")], [("Telling the truth", "y"), ("Taking a classmate's pen", "n"), ("Caring for a bird", "y"), ("Lying to a teacher", "n")]), ("match", "What do offerings stand for?", [("Flowers", "All things change"), ("Light", "Wisdom"), ("Incense", "Good conduct spreading")])],
  rev=("ul", "Precepts and puja", ["Panchasila has <b>five</b> precepts.", "They guide <b>behaviour</b> towards others.", "Puja offerings: <b>flowers, light, incense</b>.", "Offering shows <b>gratitude and respect</b>."], True),
  ex=("State two of the Five Precepts. (2 marks)", "Any two: not harming living beings, not stealing, no misuse of the senses, no false speech, no intoxicants."),
  quiz=[("m", "How many precepts are in Panchasila?", "five", ["three", "ten", "one"]), ("m", "Light in puja stands for:", "wisdom", ["anger", "fear", "money"]), ("t", "Telling lies breaks a precept.", True)]),
 dict(name="Tranquillity and Insight Meditation",
  beats=[("Samatha is tranquillity meditation. The meditator sits upright and focuses on one object, usually the breath going in and out. When the mind wanders, we gently bring it back. Samatha calms the mind and reduces worry and anger.", "Samatha", ["Sit upright", "Focus on the breath", "Return when mind wanders", "Calm the mind"]),
         ("Vipassana is insight meditation. The meditator watches body, feelings and thoughts as they arise and pass away, without judging them. This shows that everything changes. Vipassana builds wisdom, patience and understanding of life. Meditation helps learners concentrate and manage stress.", "Vipassana", ["Watch with awareness", "No judging", "All things change", "Builds wisdom"])],
  prac=[("sort", "Samatha or Vipassana?", [("s", "Samatha"), ("v", "Vipassana")], [("Focus on the breath to calm the mind", "s"), ("Watch feelings come and go", "v"), ("Builds concentration", "s"), ("Builds insight into change", "v")]), ("act", "Practise", "Try two minutes of mindful breathing, then say how you feel.", ["Sit upright.", "Breathe naturally.", "Count breaths.", "Share how you feel."])],
  rev=("ul", "Meditation", ["<b>Samatha</b> calms the mind.", "<b>Vipassana</b> gives insight into change.", "Both build <b>concentration</b> and wisdom.", "Daily practice reduces <b>stress</b>."], True),
  ex=("What is the purpose of Samatha meditation? (1 mark)", "To calm and focus the mind."),
  quiz=[("m", "Samatha meditation calms the:", "mind", ["market", "book", "rain"]), ("m", "Vipassana is:", "insight meditation", ["a festival", "a meal", "a dance"]), ("t", "In meditation we usually focus on the breath.", True)]),
 dict(name="Metta Meditation and Sharing Merits",
  beats=[("Metta meditation is the practice of loving-kindness. We begin by wishing ourselves well: may I be happy and free from harm. Then we send the same wish to family, friends, people we find difficult and finally to all beings. Metta softens anger and builds friendship.", "Metta", ["Wish yourself well", "Then family and friends", "Then difficult people", "Then all beings"]),
         ("After good deeds and meditation, Buddhists share the merits (the good result) with others by saying: may all beings share in the goodness I have done. This teaches generosity and care for everyone, living or departed. The daily practices together bring harmony to society.", "Sharing Merits", ["Good deeds create merit", "Share the goodness", "Generous mind", "Harmony in society"])],
  prac=[("order", "Order of Metta wishes", ["Myself", "Family and friends", "People I find difficult", "All beings"]), ("act", "Practise", "Write a Metta wish for your class and read it aloud.", ["Think of your class.", "Write a kind wish.", "Read it aloud.", "Share the meaning."])],
  rev=("ul", "Metta and merit", ["Metta is <b>loving-kindness</b> to all.", "It begins with <b>ourselves</b> and spreads outward.", "Sharing merits shows <b>generosity</b>.", "These practices bring <b>harmony</b>."], True),
  ex=("What is Metta? (1 mark)", "Loving-kindness towards all beings."),
  quiz=[("m", "Metta means:", "loving-kindness", ["hatred", "fear", "envy"]), ("m", "Sharing merits shows:", "generosity", ["greed", "anger", "pride"]), ("t", "Metta wishes are sent only to friends.", False)])
]
GAME = [("Paying homage to the Buddha", "buddha vandana"), ("Taking refuge in the Triple Gem", "tisarana"), ("The Five Precepts", "panchasila"), ("Loving-kindness meditation", "metta")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
