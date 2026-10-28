"""IRE Grade 9: 6.3 Child Custody"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-3", "Child Custody"
KIQ = ["Why does Islam give rules on child custody?", "What are the rights of the child in Islam?"]
OUT = [("a", "Identify the Islamic rules on child custody that safeguard the child's rights"), ("b", "Assess the significance of the Islamic rules on child custody"), ("c", "Appreciate Islamic teachings on child custody")]
GLOSS = [("Custody (hadanah)", "The care and upbringing of a child by the parent or guardian."), ("Guardianship (wilayah)", "Legal responsibility for a child's affairs, usually the father's."), ("Maintenance (nafaqah)", "Financial support for food, clothing, shelter and education."), ("Welfare of the child", "The child's best interests."), ("Divorce", "End of a marriage."),
         ("Guardian", "A person responsible for a child."), ("Right", "Something a person is entitled to."), ("Kafalah", "Care of a child who has no parents.")]

T = [
 dict(name="Islamic Rules on Child Custody",
  beats=[("Child custody (hadanah) means the care and upbringing of a child. In Islam the child's rights come first. After divorce or a parent's death, the child must still be cared for. Generally, the mother has the primary right to look after young children, because of her tenderness and closeness, as in the Hadith: You have more right to him as long as you do not remarry (Abu Dawud).", "Custody"	, ["care and upbringing", "the child's rights come first", "mother cares for young children", "Hadith in Abu Dawud"]),
         ("The father remains the guardian and must provide maintenance (food, clothing, shelter, health care and education), whether or not the child lives with him (Q 2:233). Custody passes to the next suitable relative if the mother cannot care for the child. Older children may be allowed to choose where they live, as long as it serves their welfare. The condition for any custodian is the ability to care for the child well.", "Father's duty and conditions"	, ["father provides maintenance", "next suitable relative if needed", "older child's choice, with welfare", "custodian must be able to care well"])],
  prac=[("match", "Match the duty to the person", [("Primary care of a young child", "Mother"), ("Providing maintenance", "Father"), ("Next in line if the mother cannot care", "Suitable relative"), ("Condition for any custodian", "Ability to care well")]),
        ("act", "Research", "Research Islamic rules on child custody.", ["Find the key rules.", "Note the Qur'anic verse.", "Present on a chart.", "Discuss."])],
  rev=("ul", "What are the Islamic rules on child custody?", ["The <b>child's welfare</b> comes first.", "The <b>mother</b> has primary care of young children.", "The <b>father</b> must provide maintenance (Q 2:233)."], True),
  ex=("Who provides maintenance for the child? (1 mark)", "The father."),
  quiz=[("m", "Hadanah means:", "child custody", ["marriage", "fasting", "trade"]), ("m", "Maintenance includes:", "food, clothing and education", ["only toys", "only trips", "nothing"]), ("t", "The child's welfare comes first.", True)]),
 dict(name="Significance of the Rules",
  beats=[("The rules on child custody protect the child's rights: the right to care, love, protection, a name and identity, food, shelter, health care, education and religious upbringing. They ensure that the child is not neglected or used as a weapon in a dispute between parents.", "Protecting rights"	, ["care and love", "food, shelter, health, education", "identity and religious upbringing", "not a weapon in a dispute"]),
         ("They also give stability to the child after divorce by keeping the child close to a caring parent and relatives. They make the roles of mother and father clear, and they protect the community by raising responsible children. Mistreating or neglecting a child is a grave sin; the Prophet (S.A.W.) loved and was kind to children.", "Stability and responsibility"	, ["stability after divorce", "clear roles of parents", "raise responsible children", "kindness to children"])],
  prac=[("sort", "Is it a right of the child?", [("y", "Right"), ("n", "Not a right")], [("Food and shelter", "y"), ("Being neglected", "n"), ("Education", "y"), ("Being used in a dispute", "n"), ("Love and protection", "y")]),
        ("act", "Group discussion", "Discuss why custody rules matter.", ["List five rights.", "Say how the rules protect them.", "Give an example.", "Report."])],
  rev=("ul", "Why does Islam give rules on child custody?", ["To protect the child's <b>rights</b>: care, health, education.", "To give <b>stability</b> after divorce.", "To raise <b>responsible</b> children."], True),
  ex=("Give two rights of a child. (2 marks)", "Education and health care."),
  quiz=[("m", "The rules protect:", "the child's rights", ["only the father", "only the mother", "only the state"]), ("m", "Neglecting a child is:", "a grave sin", ["a duty", "allowed", "a reward"]), ("t", "The Prophet was kind to children.", True)]),
 dict(name="Appreciating Child Custody Teachings",
  beats=[("Islam shows great concern for children. The Qur'an calls children the adornment of life (Q 18:46) and warns against killing them or neglecting their needs (Q 17:31). It also teaches care for orphans: Do not oppress the orphan (Q 93:9). Kafalah, the care of orphans, brings a great reward: the one who cares for an orphan will be with the Prophet in Paradise (Bukhari).", "Concern for children"	, ["children are the adornment of life", "do not neglect them", "do not oppress the orphan", "reward for caring for an orphan"]),
         ("Appreciate these teachings by respecting parents and guardians, being kind to younger children, supporting children in need, and speaking up against child abuse. When parents separate, remember that children need love from both sides, and avoid speaking ill of the other parent.", "Putting it into practice"	, ["respect parents", "be kind to younger children", "support children in need", "speak against child abuse"])],
  prac=[("match", "Match the verse to the teaching", [("Q 18:46", "Children are the adornment of life"), ("Q 93:9", "Do not oppress the orphan"), ("Q 2:233", "Maintenance and nursing"), ("Q 17:31", "Do not kill your children")]),
        ("act", "Poster", "Make a poster on children's rights in Islam.", ["List five rights.", "Add a verse.", "Add a picture.", "Display."])],
  rev=("ul", "What are the rights of the child in Islam?", ["Care, love and <b>protection</b>.", "<b>Maintenance</b> and education.", "Special care for <b>orphans</b> (Q 93:9)."], True),
  ex=("What reward is promised for caring for an orphan? (1 mark)", "To be with the Prophet in Paradise."),
  quiz=[("m", "Q 93:9 says do not oppress the:", "orphan", ["rich", "strong", "king"]), ("m", "Children are the:", "adornment of life", ["burden", "tools", "enemy"]), ("t", "We should speak against child abuse.", True)]),
]
GAME = [("Child custody", "hadanah"), ("Financial support", "maintenance"), ("A person responsible for a child", "guardian"), ("Care of an orphan", "kafalah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
