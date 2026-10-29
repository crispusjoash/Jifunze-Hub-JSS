"""CRE Grade 8: 5.2 Acts of Compassion"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "5-2", "Acts of Compassion"
KIQ = ["Why should Christians care for the needy?"]
OUT = [("a", "Take part in a visit to the needy and describe the responsibility of society"), ("b", "Describe the role of the church in caring for the needy"), ("c", "Practise the teachings of Jesus on caring for the needy")]
GLOSS = [("Compassion", "Feeling pity for others and acting to help them."), ("The needy", "People who lack basics such as food, clothing, shelter, health care or love."), ("Orphan", "A child whose parents have died."), ("Widow", "A woman whose husband has died."), ("Charity", "Giving help to those in need."),
         ("Social responsibility", "A duty to care for the welfare of others in society.")]
T = [
 dict(name="Caring for the Needy and Society's Responsibility",
  beats=[("The needy include orphans, widows, the sick, the elderly, people with disabilities, the poor and the homeless. The Bible says: Stand up in the presence of the aged, show respect for the elderly (Leviticus 19:32). Do not oppress foreigners (Leviticus 19:33). Defend the cause of the weak and fatherless (Psalm 82:3).", "Who are the needy?", ["orphans and widows", "the sick and elderly", "people with disabilities", "Leviticus 19:32-33; Psalm 82:3"]),
         ("Society has a responsibility to care for the needy. Government provides health care, education and social support. Families, communities, schools and organisations give food, clothing, shelter and love. We can visit a children's home or a hospital, bring gifts, share time, encourage and write a report on our visit.", "Society's responsibility", ["government and communities help", "families and schools help", "visit a home or hospital", "write a report of the visit"])],
  prac=[("sort", "Is it an act of caring for the needy?", [("y", "Yes"), ("n", "No")], [("Visiting a children's home", "y"), ("Ignoring a beggar", "n"), ("Giving clothes to the poor", "y"), ("Laughing at a disabled person", "n"), ("Helping an elderly neighbour", "y")]), ("act", "Visit and report", "Visit the needy and write a detailed report.", ["Plan the visit.", "Take gifts.", "Observe and listen.", "Write a report."])],
  rev=("ul", "Who are the needy and what is society's responsibility to them?", ["The needy: <b>orphans, widows, the sick, elderly, disabled, poor</b>.", "The Bible commands <b>respect and justice</b> for them (Leviticus 19:32-33; Psalm 82:3).", "<b>Government, communities, schools and families</b> should give food, shelter, health care and love.", "We can <b>visit</b>, give and write a <b>report</b>."], True),
  ex=("Name three groups of needy people. (3 marks)", "Orphans, widows and the sick."),
  quiz=[("m", "Psalm 82:3 says to defend the cause of the:", "weak and fatherless", ["rich", "powerful", "proud"]), ("m", "A needy person is one who:", "lacks basic needs", ["has too much", "is happy", "is a king"]), ("t", "Society has a duty to care for the needy.", True)]),
 dict(name="The Role of the Church in Caring for the Needy",
  beats=[("The church has a role in caring for the needy. It provides food, clothes, shelter and medical care; runs schools, hospitals and children's homes; gives scholarships; visits the sick and prisoners; and offers counselling, prayer and hope. The early church shared everything they had (Acts 2:44-45).", "What the church does", ["food, clothes, shelter", "schools, hospitals, children's homes", "visits the sick and prisoners", "counselling and prayer"]),
         ("The church also speaks for justice and teaches members to give. Christians give through offerings, tithes and charity. Church groups organise drives to collect food and clothing. The church takes the gospel and practical help together because faith without deeds is dead (James 2:14-17).", "Giving and justice", ["offerings and tithes", "collect food and clothes", "speaks for justice", "faith without deeds is dead"])],
  prac=[("match", "Match the church activity to its use", [("Children's home", "Cares for orphans"), ("Hospital", "Treats the sick"), ("Food drive", "Feeds the hungry"), ("Counselling", "Gives hope")]), ("act", "Plan", "Plan a church or school charity drive.", ["Choose a need.", "Set a goal.", "Collect items.", "Deliver."])],
  rev=("ul", "What is the role of the church in caring for the needy?", ["Gives <b>food, clothes, shelter</b> and medical care.", "Runs <b>schools, hospitals, children's homes</b>.", "<b>Visits</b> the sick and prisoners and offers <b>counselling</b>.", "Teaches members to <b>give</b> and speaks for <b>justice</b> (James 2:14-17)."], False),
  ex=("State two ways the church cares for the needy. (2 marks)", "It runs hospitals and children's homes and provides food."),
  quiz=[("m", "The early church in Acts 2:44-45:", "shared everything", ["kept everything", "sold nothing", "avoided the poor"]), ("m", "James 2 says faith without deeds is:", "dead", ["strong", "loud", "rich"]), ("t", "The church runs schools and hospitals.", True)]),
 dict(name="Practising Jesus' Teaching on Caring for the Needy",
  beats=[("Jesus taught: I was hungry and you gave me something to eat, I was thirsty and you gave me drink, I was a stranger and you invited me in, I needed clothes and you clothed me, I was sick and you looked after me, I was in prison and you came to visit me. Whatever you did for one of the least of these, you did for me (Matthew 25:35-46).", "Matthew 25:35-46", ["hungry: give food", "thirsty: give drink", "stranger: welcome", "sick and in prison: visit"]),
         ("We practise this by giving food, clothes and time; visiting the sick; welcoming strangers; and sharing with classmates in need. Helping the needy is helping Jesus. Those who refused to help were told, Whatever you did not do for one of the least of these, you did not do for me. Let us show compassion every day.", "Putting it into practice", ["give food and clothes", "visit and welcome", "helping the needy is helping Jesus", "show compassion daily"])],
  prac=[("match", "Match the need to the action", [("Hungry", "Give food"), ("Thirsty", "Give drink"), ("Stranger", "Welcome"), ("Sick", "Visit and care")]), ("act", "Act of kindness", "Do one act of compassion this week and report on it.", ["Choose an act.", "Do it.", "Write what happened.", "Share."])],
  rev=("ul", "Why should Christians care for the needy?", ["Jesus said whatever we do for the <b>least of these</b> we do for Him (Matthew 25:40).", "We give <b>food, drink, clothes</b>, welcome and <b>visit</b> the sick and prisoners.", "Not helping is <b>failing</b> Jesus.", "Show <b>compassion</b> daily."], True),
  ex=("According to Matthew 25:35-36, name three ways to help the needy. (3 marks)", "Give food, give drink and visit the sick."),
  quiz=[("m", "Matthew 25:40 says helping the needy is helping:", "Jesus", ["a rich man", "the army", "the governor"]), ("m", "A way to show compassion is to:", "share what you have", ["keep everything", "mock the poor", "avoid them"]), ("t", "Jesus taught us to care for the needy.", True)])
]
GAME = [("Feeling pity and acting to help", "compassion"), ("A child whose parents have died", "orphan"), ("Giving help to those in need", "charity"), ("A woman whose husband has died", "widow")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
