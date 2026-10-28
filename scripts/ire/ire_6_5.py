"""IRE Grade 9: 6.5 Trade and Finance in Islam"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-5", "Trade and Finance in Islam"
KIQ = ["What are the Islamic rules on borrowing and lending money?", "Why does Islam forbid riba?"]
OUT = [("a", "Explain the Islamic rules on borrowing and lending money"), ("b", "Practise the Islamic teachings on borrowing and lending money to earn rewards"), ("c", "Appreciate the rules of trade in Islam")]
GLOSS = [("Qard hasan", "A good loan given without interest to help someone."), ("Riba", "Interest or unjust increase on a loan, forbidden in Islam."), ("Debt (dayn)", "Money owed to another."), ("Collateral (rahn)", "Something given as security for a loan."), ("Witness", "A person who sees and can confirm an agreement."),
         ("Halal income", "Income earned in a lawful way."), ("Zakat", "Obligatory charity paid on wealth."), ("Fraud", "Dishonest dealing to cheat others.")]

T = [
 dict(name="Rules on Borrowing and Lending",
  beats=[("Islam encourages helping those in need through loans. A loan given for Allah's sake without interest is called qard hasan, a good loan. Allah says: Who is it that will lend Allah a good loan so He will multiply it for him many times over? (Q 2:245). Lending to a person in need is a great act of kindness.", "Lending"	, ["help those in need", "qard hasan: a good loan", "Q 2:245", "a great act of kindness"]),
         ("Rules: write down the loan and its terms and the repayment date, and call witnesses (Q 2:282); lend with a good intention; do not charge interest (riba); if the borrower is in difficulty, give him time or forgive the debt (Q 2:280). The borrower must repay on time, use the money for lawful purposes and thank the lender. Collateral may be taken as security (Q 2:283).", "Rules"	, ["write the loan down; witnesses (Q 2:282)", "no interest (riba)", "give time to a borrower in difficulty", "repay on time"])],
  prac=[("order", "Put the steps of a loan in order", ["The borrower asks and explains his need", "Agree on the terms and the date", "Write down the loan and call witnesses", "The lender gives the loan", "The borrower repays on time"]),
        ("act", "Role play", "Role-play a loan agreement following Islamic rules.", ["Choose lender and borrower.", "Write terms.", "Choose witnesses.", "Discuss."])],
  rev=("ul", "What are the Islamic rules on borrowing and lending money?", ["<b>Write</b> the loan and call <b>witnesses</b> (Q 2:282).", "No <b>interest</b>; give time to those in difficulty (Q 2:280).", "Repay on <b>time</b>."], True),
  ex=("What is qard hasan? (1 mark)", "A good loan without interest."),
  quiz=[("m", "Qard hasan is a:", "loan without interest", ["gift of land", "tax", "fine"]), ("m", "A loan should be:", "written down", ["hidden", "forgotten", "secret"]), ("t", "Giving time to a borrower in difficulty is encouraged.", True)]),
 dict(name="Practising Lending and Borrowing",
  beats=[("Practise these teachings in daily life. Lend books or money to those in need and do not demand more than you gave. Repay what you borrow quickly. The Prophet (S.A.W.) said: Whoever relieves a believer from a worldly difficulty, Allah will relieve him from a difficulty on the Day of Resurrection (Muslim).", "Practice"	, ["lend to those in need", "do not demand more", "repay quickly", "Allah relieves the one who relieves"]),
         ("Avoid taking loans for luxuries. If you cannot repay, ask for more time honestly. Return borrowed items in good condition. Save, give zakat and sadaqah, and seek halal ways of earning. Many Muslims use interest-free options such as Islamic banks, cooperative societies and community funds.", "Wise finance"	, ["avoid loans for luxuries", "be honest if you cannot repay", "return things in good condition", "interest-free options"])],
  prac=[("sort", "Is it good practice for borrowing and lending?", [("y", "Good practice"), ("n", "Poor practice")], [("Repaying on time", "y"), ("Delaying repayment without reason", "n"), ("Lending without interest", "y"), ("Taking a loan for show", "n"), ("Returning borrowed items in good condition", "y")]),
        ("act", "Visit", "Visit an Islamic bank or cooperative to learn about interest-free finance.", ["Prepare questions.", "Visit or invite a speaker.", "Record answers.", "Report."])],
  rev=("ul", "How can Muslims practise Islamic teachings on borrowing and lending?", ["<b>Lend</b> to those in need without interest.", "<b>Repay</b> quickly and honestly.", "Whoever relieves a believer, Allah <b>relieves</b> him (Muslim)."], True),
  ex=("Give two good practices of borrowing. (2 marks)", "Repaying on time and returning items in good condition."),
  quiz=[("m", "The borrower must:", "repay on time", ["delay", "hide", "refuse"]), ("m", "Islamic banks avoid:", "interest", ["saving", "trade", "zakat"]), ("t", "Returning borrowed items in good condition is a duty.", True)]),
 dict(name="Rules of Trade in Islam",
  beats=[("Trade is encouraged in Islam. Allah has made trade lawful and forbidden riba (Q 2:275). The Prophet (S.A.W.) was himself a trader known as honest. A truthful and trustworthy merchant will be with the prophets and the truthful (Tirmidhi). Trade should be done with honesty, fairness and good manners.", "Trade is lawful"	, ["trade is lawful (Q 2:275)", "riba is forbidden", "the Prophet was a trader", "honest traders are honoured"]),
         ("Rules: give full measure and weight; do not cheat, hoard or deal in forbidden goods (alcohol, drugs, stolen goods); describe goods truthfully; do not trade at the time of the Friday prayer (Q 62:9); agree prices freely; pay zakat on wealth. The aim is a halal income and fair profit that helps society.", "Rules"	, ["full measure and weight", "no cheating or hoarding", "no forbidden goods", "halal income; pay zakat"])],
  prac=[("sort", "Is it allowed in Islamic trade?", [("y", "Allowed"), ("n", "Forbidden")], [("Selling honest goods at a fair price", "y"), ("Cheating on weights", "n"), ("Hoarding food to raise prices", "n"), ("Paying zakat", "y"), ("Selling alcohol", "n")]),
        ("act", "Market study", "Visit a market and note which practices are honest.", ["Observe three traders.", "Note honest and dishonest practices.", "Link to Islamic rules.", "Report."])],
  rev=("ul", "What are the rules of trade in Islam?", ["Trade is <b>lawful</b>; riba is forbidden (Q 2:275).", "<b>Full measure</b>; no cheating or hoarding.", "Earn a <b>halal</b> income and pay zakat."], True),
  ex=("Quote a rule of trade in Islam. (1 mark)", "Give full measure and weight."),
  quiz=[("m", "The Prophet was known as an:", "honest trader", ["farmer only", "soldier only", "poet only"]), ("m", "Q 2:275 forbids:", "riba", ["trade", "zakat", "prayer"]), ("t", "Hoarding to raise prices is forbidden.", True)]),
]
GAME = [("Interest, forbidden in Islam", "riba"), ("A good loan without interest", "qard hasan"), ("Obligatory charity", "zakat"), ("Lawful income", "halal")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
