"""HRE Grade 9: 5.1 Knowledge (Gyan/Jnana Yog)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Knowledge (Gyan/Jnana Yog)"
KIQ = ["How does Gyan Yog help in spiritual growth?", "Why should we learn about people who attained spirituality through knowledge?"]
OUT = [("a", "State the key events of four prominent practitioners of Gyan/Jnana Yog"), ("b", "Outline the components of Gyan/Jnana Yog"), ("c", "Interpret the importance of Gyan/Jnana Yog as a spiritual path")]
GLOSS = [("Yog", "A path or discipline that unites a person with the Supreme."), ("Gyan/Jnana Yog", "The path of knowledge: seeking the truth through learning and reflection."), ("Sravana", "Hearing: listening to teachings from a teacher or scripture."), ("Manana", "Thinking: reflecting on what has been heard."), ("Nididhyasana", "Meditation: deep contemplation until truth is realised."),
         ("Nachiketa", "A young seeker in the Katha Upanishad who asked Yama about death."), ("Gautam Swami", "Indrabhuti Gautama, chief disciple of Lord Mahavir."), ("Bhai Gurdas Ji", "A great Sikh scholar who wrote the first copy of the Guru Granth Sahib.")]

T = [
 dict(name="Components of Gyan Yog",
  beats=[("Gyan or Jnana Yog is the path of knowledge. The seeker uses wisdom and understanding to realise truth and be freed from ignorance. It has three components. Sravana: hearing the teachings of the teacher and the scriptures. Manana: thinking over what has been heard. Nididhyasana: meditation, in which the truth is realised.", "Three components"	, ["sravana: hearing", "manana: thinking", "nididhyasana: meditation", "from ignorance to truth"]),
         ("Hear the teachings with attention and respect. Reflect on them, asking questions and removing doubts. Then meditate, so that knowledge becomes experience and changes the life. A student may practise these steps in daily learning: listen in class, think over the lesson and apply it.", "In daily life"	, ["listen with attention", "reflect and ask questions", "meditate on what you learn", "apply it"])],
  prac=[("order", "Put the steps of Gyan Yog in order", ["Sravana: hear the teaching", "Manana: think over it", "Nididhyasana: meditate", "Realise the truth"]),
        ("match", "Match the term to its meaning", [("Sravana", "Hearing"), ("Manana", "Thinking"), ("Nididhyasana", "Meditation"), ("Gyan Yog", "Path of knowledge")])],
  rev=("ol", "How does Gyan Yog help in spiritual growth?", ["<b>Sravana</b>: hearing the teachings.", "<b>Manana</b>: thinking over them.", "<b>Nididhyasana</b>: meditation.", "Result: knowledge frees from <b>ignorance</b>."], True),
  ex=("What is manana? (1 mark)", "Thinking over what has been heard."),
  quiz=[("m", "Sravana means:", "hearing", ["speaking", "eating", "running"]), ("m", "Gyan Yog is the path of:", "knowledge", ["action", "devotion only", "travel"]), ("t", "Nididhyasana is meditation.", True)]),
 dict(name="Four Practitioners of Gyan Yog",
  beats=[("Nachiketa was a young Hindu boy in the Katha Upanishad. His father, in anger, said he would give him to Yama, the god of death. Nachiketa went to Yama's house, waited three days, and asked what happens after death. He refused wealth and pleasure and sought true knowledge. Yama taught him about the Atman, the self.", "Nachiketa"	, ["a young seeker", "went to Yama", "waited three days", "refused wealth; sought the Atman"]),
         ("Gautam Swami (Indrabhuti Gautama) was the chief disciple of Lord Mahavir in Jainism and a great scholar who gave up pride to become a humble disciple. Webu Sayadaw was a Buddhist monk of Myanmar who attained deep insight through meditation and taught mindfulness. Bhai Gurdas Ji, a Sikh scholar, wrote vars (poems) explaining Gurbani and wrote down the Guru Granth Sahib for Guru Arjan Dev ji.", "Other practitioners"	, ["Gautam Swami: Jain disciple of Mahavir", "Webu Sayadaw: Buddhist monk", "Bhai Gurdas Ji: Sikh scholar", "humility and wisdom"])],
  prac=[("match", "Match the person to the faith", [("Nachiketa", "Hindu"), ("Gautam Swami", "Jain"), ("Webu Sayadaw", "Buddhist"), ("Bhai Gurdas Ji", "Sikh")]),
        ("act", "Research", "Research one practitioner and write an essay.", ["Choose one practitioner.", "Note key events.", "Write the essay.", "Share for peer review."])],
  rev=("tb", "Why should we learn about people who attained spirituality through knowledge?", ["Practitioner", "Faith and story"], [["Nachiketa", "Hindu; sought the truth from Yama"], ["Gautam Swami", "Jain; disciple of Mahavir"], ["Webu Sayadaw", "Buddhist; meditation teacher"], ["Bhai Gurdas Ji", "Sikh; scholar and scribe"]], True),
  ex=("Who asked Yama about death? (1 mark)", "Nachiketa."),
  quiz=[("m", "Webu Sayadaw was a:", "Buddhist monk", ["Hindu king", "Jain disciple", "Sikh Guru"]), ("m", "Nachiketa sought:", "true knowledge", ["wealth", "pleasure", "power"]), ("t", "Bhai Gurdas Ji was a Sikh scholar.", True)]),
 dict(name="Importance of Gyan Yog",
  beats=[("Gyan Yog is important because knowledge removes ignorance, the cause of fear and wrong action. It helps people to know themselves, to see the truth, to make wise decisions, to be humble and to respect others. The four faiths all honour wisdom and teachers.", "Why it matters"	, ["removes ignorance", "knowing yourself", "wise decisions", "humility and respect"]),
         ("As a student you can follow this path: listen to teachers and elders, read good books, think about what you learn, ask questions, meditate quietly, and apply knowledge to help others. Write an essay on how Gyan Yog can help you to grow in character and spirit.", "For students"	, ["listen and read", "think and ask", "meditate quietly", "apply knowledge to help others"])],
  prac=[("sort", "Does it follow the path of knowledge?", [("y", "Follows Gyan Yog"), ("n", "Does not")], [("Reading and reflecting", "y"), ("Ignoring teachers", "n"), ("Asking questions", "y"), ("Refusing to learn", "n"), ("Quiet meditation", "y")]),
        ("act", "Essay", "Write an essay on the importance of Gyan Yog.", ["Plan three points.", "Write an introduction.", "Give examples.", "Peer review."])],
  rev=("ul", "How does Gyan Yog help in spiritual growth?", ["Removes <b>ignorance</b> and fear.", "Helps us <b>know ourselves</b> and make wise decisions.", "Builds <b>humility</b> and respect."], True),
  ex=("Give one benefit of Gyan Yog. (1 mark)", "It removes ignorance."),
  quiz=[("m", "Knowledge removes:", "ignorance", ["wisdom", "peace", "joy"]), ("m", "A student can follow Gyan Yog by:", "reading and reflecting", ["sleeping", "cheating", "boasting"]), ("t", "Teachers are honoured in all four faiths.", True)]),
]
GAME = [("The path of knowledge", "gyan yog"), ("Hearing the teaching", "sravana"), ("Thinking over the teaching", "manana"), ("Meditation", "nididhyasana")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
