"""CRE Grade 9: 2.3 Kings: David and Solomon"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "2-3", "Kings: David and Solomon"
KIQ = ["What can we learn from the lives of Kings David and Solomon?", "How can we avoid the mistakes of David and Solomon?"]
OUT = [("a", "Analyse the importance of David as a king and ancestor of Jesus Christ"), ("b", "Outline qualities of a good leader from King David's leadership"), ("c", "Assess the achievements and failures of King Solomon"), ("d", "Appreciate good leadership and learn from past mistakes")]
GLOSS = [("Ancestor", "A person from whom one is descended."), ("Covenant", "A solemn promise between God and people."), ("Messiah", "The promised saviour sent by God, Jesus Christ."), ("Temple", "The house of worship built for God in Jerusalem."), ("Wisdom", "The ability to make good decisions and judge well."), ("Psalm", "A sacred song or poem in the Bible."), ("Repentance", "Turning away from sin and asking God's forgiveness."), ("Idolatry", "Worshipping idols instead of God.")]

T = [
 dict(name="David: King and Ancestor of Jesus",
  beats=[("David was chosen by God to be king of Israel after Saul. He was a shepherd boy from Bethlehem, anointed by Samuel (1 Samuel 16). He defeated Goliath, became king of Judah and then of all Israel, and made Jerusalem the capital.", "David the king", ["shepherd boy from Bethlehem", "anointed by Samuel", "defeated Goliath", "Jerusalem the capital"]),
         ("God made a covenant with David: his house and kingdom would endure for ever (2 Samuel 7:12-16). Jesus Christ was born of David's family line (Matthew 1:1; Luke 1:32-33). David is therefore an ancestor of Jesus, the Messiah. In your family tree, you can show how ancestors link to descendants.", "Ancestor of Jesus", ["covenant with David", "2 Samuel 7:12-16", "Jesus from David's line", "Matthew 1:1; Luke 1:32-33"])],
  prac=[("order", "Put David's story in order", ["Samuel anointed David", "David defeated Goliath", "David became king", "David made Jerusalem the capital", "God promised David an everlasting kingdom"]),
        ("act", "Family tree", "Draw a family tree and link it to Jesus' family line.", ["Write names of your family.", "Draw the lines.", "Show David and Jesus.", "Explain the word ancestor."])],
  rev=("ul", "Why is David important?", ["Chosen and <b>anointed</b> by God.", "Made <b>Jerusalem</b> the capital.", "<b>Ancestor of Jesus Christ</b> (Matthew 1:1)."], True),
  ex=("Who anointed David? (1 mark)", "Samuel."),
  quiz=[("m", "David defeated:", "Goliath", ["Sisera", "Pharaoh", "Herod"]), ("m", "Jesus was born of the line of:", "David", ["Saul", "Aaron", "Esau"]), ("t", "David made Jerusalem the capital.", True)]),
 dict(name="Qualities of David as a Leader",
  beats=[("David showed good qualities. He trusted God (Psalm 23; 1 Samuel 17), was brave, loyal, forgiving (he spared Saul's life), humble, and he cared for his people. He worshipped God and wrote many psalms. He repented when he sinned, as in Psalm 51 after his sin with Bathsheba.", "Good qualities"	, ["trusted God", "brave and loyal", "forgiving and humble", "repented: Psalm 51"]),
         ("David also failed: he committed adultery with Bathsheba and arranged the death of her husband Uriah (2 Samuel 11). Nathan the prophet rebuked him and he repented, but there were consequences. We learn to avoid sin, accept correction and ask God for forgiveness.", "His failures"	, ["adultery with Bathsheba", "Uriah's death", "rebuked by Nathan", "repented but suffered"])],
  prac=[("sort", "Was it a strength or a failure of David?", [("s", "Strength"), ("f", "Failure")], [("Trusting God against Goliath", "s"), ("Sin with Bathsheba", "f"), ("Sparing Saul's life", "s"), ("Arranging Uriah's death", "f"), ("Repenting in Psalm 51", "s")]),
        ("act", "Leader qualities", "List five qualities of a good leader from David.", ["Read 1 Samuel 17.", "List qualities.", "Give an example for each.", "Present to the class."])],
  rev=("ul", "What qualities of a good leader are found in David?", ["<b>Trust</b> in God and bravery.", "<b>Forgiveness</b> and humility.", "<b>Repentance</b> (Psalm 51) when he sinned."], True),
  ex=("Give two qualities of David. (2 marks)", "Bravery and humility."),
  quiz=[("m", "Who rebuked David?", "Nathan", ["Samuel", "Elijah", "Moses"]), ("m", "Psalm 51 is a psalm of:", "repentance", ["war", "travel", "trade"]), ("t", "David spared Saul's life.", True)]),
 dict(name="Solomon: Achievements and Failures",
  beats=[("Solomon became king after David. At Gibeon he asked God for wisdom to rule and God also gave him riches and honour (1 Kings 3). His wise judgement over two women claiming a baby is famous (1 Kings 3:16-28). He built the Temple in Jerusalem (1 Kings 6) and a great palace, wrote proverbs, and expanded trade and wealth.", "Achievements", ["asked God for wisdom", "wise judgement", "built the Temple", "wealth, trade, proverbs"]),
         ("Solomon failed. He married many foreign wives who turned his heart to other gods (1 Kings 11:1-8), he used forced labour and heavy taxes, and God said the kingdom would be divided after his death. His life warns us not to let wealth and pleasure draw us from God.", "Failures"	, ["foreign wives and idols", "forced labour and heavy taxes", "kingdom divided", "wealth drew him from God"])],
  prac=[("sort", "Achievement or failure of Solomon?", [("a", "Achievement"), ("f", "Failure")], [("Asking for wisdom", "a"), ("Worshipping idols", "f"), ("Building the Temple", "a"), ("Heavy taxes", "f"), ("Wise judgement of the baby", "a")]),
        ("act", "Learn from Solomon", "Discuss how to avoid Solomon's mistakes.", ["Read 1 Kings 11:1-8.", "List his mistakes.", "Say how to avoid each.", "Share conclusions."])],
  rev=("tb", "What are Solomon's achievements and failures?", ["Achievements", "Failures"], [["Asked for wisdom", "Married foreign wives who led him to idols"], ["Built the Temple", "Heavy taxes and forced labour"], ["Wisdom, riches, proverbs", "Kingdom divided after his death"]], True),
  ex=("What did Solomon ask God for? (1 mark)", "Wisdom."),
  quiz=[("m", "Solomon built the:", "Temple", ["Ark", "Tower of Babel", "Ship"]), ("m", "Solomon's wives led him to:", "idols", ["faith", "prayer", "peace"]), ("t", "Solomon asked God for wisdom.", True)]),
 dict(name="Lessons for Leaders Today",
  beats=[("From David and Solomon we learn lessons for leaders. Trust and obey God. Ask for wisdom. Be humble and accept correction. Use power to serve, not oppress. Be faithful to God and your family. Avoid sexual sin, greed and idolatry. Repent and make things right when you fail.", "Lessons"	, ["trust and obey God", "ask for wisdom", "be humble; accept correction", "avoid sin; repent"]),
         ("As young people we can lead in class, at home, in clubs and church. Develop honesty, fairness, service and prayer now. Appreciate good leaders and speak out against bad leadership in a respectful way. Pray for leaders to have wisdom as Solomon asked.", "Applying them"	, ["lead where you are", "honesty, fairness, service", "appreciate good leaders", "pray for wisdom"])],
  prac=[("match", "Match each event to the king", [("Repented in Psalm 51", "David the shepherd king"), ("Asked God for wisdom", "Solomon the builder"), ("Spared Saul's life", "David's forgiveness"), ("Married wives who led him to idols", "Solomon's failure")]),
        ("act", "Leadership pledge", "Write a pledge to lead well in your class.", ["Write three promises.", "Link each to a Bible verse.", "Read it to the class.", "Display it."])],
  rev=("ul", "How can we avoid the mistakes of David and Solomon?", ["<b>Trust and obey</b> God.", "Seek <b>wisdom</b>; be humble.", "Avoid <b>sin</b> and idolatry; <b>repent</b> when we fail."], True),
  ex=("Give two lessons for leaders from David and Solomon. (2 marks)", "Ask for wisdom and repent when you fail."),
  quiz=[("m", "A leader should use power to:", "serve", ["oppress", "steal", "boast"]), ("m", "When we fail we should:", "repent", ["hide", "blame", "boast"]), ("t", "Young people can show leadership now.", True)]),
]
GAME = [("A solemn promise between God and people", "covenant"), ("Ability to judge and decide well", "wisdom"), ("The house of worship in Jerusalem", "temple"), ("A person one is descended from", "ancestor")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
