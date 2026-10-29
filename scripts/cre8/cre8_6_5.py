"""CRE Grade 8: 6.5 Work: Talents and Abilities"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "6-5", "Work: Talents and Abilities"
KIQ = ["How do you use your talents and abilities?"]
OUT = [("a", "Identify talents and abilities and their source"), ("b", "Take part in activities that develop talents and apply the parable of the talents"), ("c", "Originate an income-generating enterprise and demonstrate responsible use of talents")]
GLOSS = [("Talent", "A natural ability or gift that can be developed."), ("Ability", "The power to do something."), ("Stewardship", "Looking after what God has given us and using it well."), ("Enterprise", "A business or project that earns income."), ("Parable of the talents", "A story of Jesus about servants who used or buried the money their master gave them."),
         ("Gift", "Something given freely by God, such as a talent.")]
T = [
 dict(name="Talents and Abilities and Their Source",
  beats=[("A talent is a natural ability or gift, such as singing, drawing, writing, sports, speaking, leading, inventing, farming or caring for others. Abilities can be developed through practice. Everyone has at least one talent, and we have different talents.", "What are talents?"	, ["singing, drawing, writing", "sports, speaking, leading", "inventing, farming, caring", "everyone has talents"]),
         ("Talents come from God. Every good and perfect gift is from above, coming down from the Father (James 1:17). God's gifts and His call are irrevocable (Romans 11:29). We should thank God, develop our talents, not envy others and use them to serve God and others. A talent that is hidden or wasted does no good.", "The source of talents"	, ["James 1:17", "Romans 11:29", "thank God and develop them", "do not envy others"])],
  prac=[("sort", "Is it a talent or not?", [("t", "Talent"), ("n", "Not a talent")], [("Singing", "t"), ("Being tall", "n"), ("Drawing", "t"), ("Speaking well", "t"), ("Your phone", "n")]), ("act", "Talent show", "Show a talent or ability to the class.", ["Choose a talent.", "Practise.", "Show it.", "Say who gave it."])],
  rev=("ul", "What are talents and where do they come from?", ["A talent is a <b>natural ability or gift</b>, e.g. singing, sports, drawing, leading.", "Talents come from <b>God</b> (James 1:17; Romans 11:29).", "Everyone has <b>different talents</b>.", "We should <b>develop</b> them, thank God and not <b>envy</b> others."], True),
  ex=("State the source of talents and abilities, with one Bible reference. (2 marks)", "God; James 1:17."),
  quiz=[("m", "James 1:17 says every good gift is from:", "above", ["our parents only", "the world", "the market"]), ("m", "A talent is a:", "natural ability", ["problem", "sin", "debt"]), ("t", "Everyone has different talents.", True)]),
 dict(name="Developing Talents and the Parable of the Talents",
  beats=[("To develop talents: identify them, practise regularly, join clubs, competitions and teams, learn from teachers and mentors, be disciplined and patient, and use them to serve others. Activities such as drawing, singing, drama, sports, public speaking and poetry help young people grow and discover themselves.", "Developing talents"	, ["identify your talent", "practise regularly", "join clubs and competitions", "learn from mentors"]),
         ("Jesus told the parable of the talents (Matthew 25:14-30). A man going on a journey gave five talents to one servant, two to another and one to a third, each according to his ability. The first two traded and doubled theirs and were praised: Well done, good and faithful servant! The third buried his and was called wicked and lazy; it was taken from him.", "The parable"	, ["5, 2 and 1 talents", "two servants doubled theirs", "well done, good and faithful servant", "the lazy servant buried his"])],
  prac=[("match", "Match the servant to what he did", [("Five talents", "Traded and made five more"), ("Two talents", "Traded and made two more"), ("One talent", "Buried it"), ("The master", "Rewarded the faithful")]), ("act", "Dramatise", "Dramatise the parable of the talents.", ["Choose roles.", "Act the story.", "Discuss the lesson.", "Report."])],
  rev=("ol", "What does the parable of the talents teach?", ["A master gave <b>five, two and one talents</b> to his servants (Matthew 25:14-30).", "The first two <b>used and multiplied</b> theirs and were praised.", "The third <b>buried</b> his and was punished.", "We must <b>use and develop</b> our God-given abilities."], False),
  ex=("What happened to the servant who buried his talent? (2 marks)", "The talent was taken away and he was called wicked and lazy."),
  quiz=[("m", "The parable of the talents is in:", "Matthew 25:14-30", ["Genesis 1", "Luke 1", "Acts 2"]), ("m", "The servant who buried his talent was called:", "wicked and lazy", ["faithful", "wise", "rich"]), ("t", "We should use our talents wisely.", True)]),
 dict(name="Income-generating Enterprises and Responsible Use of Talents",
  beats=[("Talents can create income. A learner who sews can make school bags; one who draws can make cards; one who farms can sell vegetables; a writer can write for magazines; a baker can sell cakes. An income-generating enterprise (business) starts with an idea, planning, a small capital, a market, honesty and hard work.", "Enterprise ideas"	, ["sew, draw, bake, farm", "plan and find a market", "start small, save", "honesty and hard work"]),
         ("Use your talents responsibly: serve others, give to the needy, be honest in business, avoid cheating and wasting time, save and invest, and give thanks to God. Do not use talents for harm. Recite James 1:17 and Romans 11:29. Use talents to glorify God and build the community.", "Responsible use"	, ["serve others and give", "be honest", "save and invest", "glorify God"])],
  prac=[("sort", "Is it responsible use of talents?", [("y", "Responsible"), ("n", "Irresponsible")], [("Using a talent to help the needy", "y"), ("Wasting time and burying it", "n"), ("Selling honestly", "y"), ("Cheating customers", "n"), ("Saving profits", "y")]), ("act", "Business plan", "Plan a small income-generating enterprise using your talent.", ["Choose a product.", "List needs and costs.", "Set a price.", "Present."])],
  rev=("ul", "How do we use our talents and abilities responsibly?", ["Turn talents into <b>income-generating enterprises</b> with planning, a market and honesty.", "<b>Serve others</b> and give to the needy.", "Be <b>honest</b>, save and invest.", "<b>Thank God</b> and use talents to glorify Him."], True),
  ex=("Give two ways of using a talent to earn an income. (2 marks)", "Sewing school bags and baking cakes for sale."),
  quiz=[("m", "An enterprise begins with:", "an idea and a plan", ["a quarrel", "a debt", "a rumour"]), ("m", "A responsible business person is:", "honest", ["dishonest", "lazy", "careless"]), ("t", "Talents should be used to glorify God.", True)])
]
GAME = [("A natural ability or gift", "talent"), ("Looking after what God has given us", "stewardship"), ("A business that earns income", "enterprise"), ("The power to do something", "ability")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
