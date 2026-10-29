"""CRE Grade 8: 2.1 Faith and God's Promises"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "2-1", "Faith and God's Promises"
KIQ = ["How do you exercise faith in relation to God's promises?"]
OUT = [("a", "Describe the background to the call of Abraham"), ("b", "Examine ways Abraham demonstrated faith in God and apply faith in different situations"), ("c", "Analyse the promises made by God to Abraham and apply God's promises in day-to-day life")]
GLOSS = [("Faith", "Being sure of what we hope for and certain of what we do not see (Hebrews 11:1)."), ("Promise", "A declaration that one will do something."), ("Call of Abraham", "God's command to Abraham to leave his country for a land He would show him."), ("Nation", "A large group of people with a shared origin and land."), ("Blessing", "God's favour and goodness."),
         ("Obedience", "Doing what God commands.")]
T = [
 dict(name="The Background to the Call of Abraham",
  beats=[("Abraham was first called Abram. He was the son of Terah and lived in Ur of the Chaldeans. Terah took Abram, his wife Sarai and his nephew Lot and set out for Canaan, but they settled in Haran, where Terah died (Genesis 11:24-32).", "Abram's family", ["son of Terah, from Ur", "wife Sarai, nephew Lot", "settled in Haran", "Genesis 11:24-32"]),
         ("Then the Lord said to Abram: Leave your country, your people and your father's household and go to the land I will show you (Genesis 12:1). Abram was 75 years old when he obeyed. Sarai was barren and they had no child, yet Abram believed God.", "The call", ["leave your country and family", "go to the land I will show you", "Abram obeyed at 75", "Genesis 12:1"])],
  prac=[("order", "Put in order", ["Terah leaves Ur", "The family settles in Haran", "Terah dies", "God calls Abram", "Abram leaves for Canaan"]), ("act", "Presentation", "Read Genesis 11:24-32 and 12:1 and present the background to the call of Abraham.", ["Read.", "Make notes.", "Prepare a chart.", "Present."])],
  rev=("ul", "What was the background to the call of Abraham?", ["Abram, son of <b>Terah</b>, lived in <b>Ur</b> and moved to <b>Haran</b> (Genesis 11:24-32).", "God told him to <b>leave his country</b> for a land He would show him (Genesis 12:1).", "He was <b>75</b> and had no child, yet he <b>obeyed</b>."], False),
  ex=("Name the places Abram lived before going to Canaan. (2 marks)", "Ur and Haran."),
  quiz=[("m", "Abram's father was:", "Terah", ["Lot", "Isaac", "Nahor the king"]), ("m", "God told Abram to go to:", "a land He would show him", ["Egypt", "Babylon", "Rome"]), ("t", "Abram obeyed God's call.", True)]),
 dict(name="Abraham's Faith",
  beats=[("Faith is being sure of what we hope for and certain of what we do not see (Hebrews 11:1). Without faith it is impossible to please God (Hebrews 11:6). Abraham showed faith by leaving his home without knowing where he was going (Genesis 12:1-4), by believing God's promise of a son (Genesis 15:6) and by being circumcised (Genesis 17:23-26).", "What is faith?", ["Hebrews 11:1 and 11:6", "left home not knowing where", "believed the promise of a son", "obeyed the command of circumcision"]),
         ("Abraham's greatest test was when God asked him to offer Isaac as a sacrifice (Genesis 22:1-14). He obeyed, and God provided a ram instead. Today we show faith by trusting God in exams, sickness and hard times, praying, obeying Him and keeping our promises.", "The test of faith", ["God tests Abraham: Genesis 22", "he obeyed", "God provided a ram", "we trust God in hard times"])],
  prac=[("match", "Match the event to the faith shown", [("Leaving Haran", "Obeyed without knowing the way"), ("Believing God's promise of a son", "Trusted God was able"), ("Offering Isaac", "Obeyed in a great test"), ("Circumcision", "Obeyed God's covenant sign")]), ("act", "Journal", "Write a weekly journal on how you exercise faith in God.", ["Write 3 examples.", "Add prayer.", "Share one.", "Review next week."])],
  rev=("ul", "How did Abraham demonstrate faith in God?", ["He <b>left his home</b> not knowing where he was going (Genesis 12:1-4).", "He <b>believed</b> God's promise of a son (Genesis 15:6).", "He was ready to <b>offer Isaac</b> (Genesis 22:1-14).", "Today we show faith by <b>praying, obeying and trusting</b> God."], True),
  ex=("State two ways Abraham showed faith. (2 marks)", "He left his home and was ready to offer Isaac."),
  quiz=[("m", "Hebrews 11:1 defines:", "faith", ["love", "hope only", "fear"]), ("m", "Which was Abraham's greatest test?", "offering Isaac", ["leaving Ur", "building an altar", "meeting Lot"]), ("t", "Without faith it is impossible to please God.", True)]),
 dict(name="God's Promises to Abraham",
  beats=[("God made several promises to Abraham. He would make him a great nation, bless him and make his name great, bless those who bless him, and bless all peoples on earth through him (Genesis 12:2-3). He promised the land of Canaan to his descendants and descendants as many as the stars (Genesis 15:1-6, 17:1-8).", "The promises", ["a great nation", "a great name and blessing", "the land of Canaan", "descendants like the stars"]),
         ("God also promised that Sarah would bear a son, Isaac (Genesis 17:15-18, 21:1-7). These promises matter to Christians because they point to Jesus, through whom all nations are blessed, and show that God keeps His word. We apply them by trusting God to provide, guide and protect us.", "Why they matter", ["Sarah to bear Isaac", "fulfilled in Jesus", "God keeps His word", "trust God daily"])],
  prac=[("sort", "Was it a promise made to Abraham?", [("y", "Promise to Abraham"), ("n", "Not a promise to Abraham")], [("A great nation", "y"), ("Land of Canaan", "y"), ("Descendants like the stars", "y"), ("Wealth without work", "n"), ("A son through Sarah", "y")]), ("act", "List", "List the promises of God to Abraham and explain how they apply today.", ["Read Genesis 12:2-3, 15, 17.", "List promises.", "Give examples.", "Present."])],
  rev=("tb", "What promises did God make to Abraham?", ["Promise", "Reference"], [["Great nation, blessing and a great name", "Genesis 12:2-3"], ["Descendants as many as the stars", "Genesis 15:1-6"], ["The land of Canaan", "Genesis 17:1-8"], ["A son, Isaac, through Sarah", "Genesis 17:15-18; 21:1-7"]], True),
  ex=("Give three promises God made to Abraham. (3 marks)", "A great nation, the land of Canaan and many descendants."),
  quiz=[("m", "God promised Abraham descendants like:", "the stars", ["the sand only", "the clouds", "the rivers"]), ("m", "Abraham and Sarah's promised son was:", "Isaac", ["Ishmael", "Jacob", "Esau"]), ("t", "All peoples on earth are blessed through Abraham.", True)])
]
GAME = [("Being sure of what we hope for", "faith"), ("A declaration that one will do something", "promise"), ("God's favour and goodness", "blessing"), ("Doing what God commands", "obedience")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
