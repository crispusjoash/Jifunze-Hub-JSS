"""CRE Grade 9: 3.6 Jesus' Passion, Death and Resurrection"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "3-6", "Jesus' Passion, Death and Resurrection"
KIQ = ["How is the Lord's Supper celebrated by Christians today?", "What is the meaning of Jesus' death and resurrection?"]
OUT = [("a", "Explain the meaning and significance of the Lord's Supper"), ("b", "Describe the events at Mount Olives"), ("c", "Summarise the events between the arrest and the death of Jesus")]
GLOSS = [("Passion", "The suffering of Jesus before and during His death."), ("Lord's Supper", "The meal Jesus shared with His disciples, remembered with bread and wine."), ("Gethsemane", "The garden on the Mount of Olives where Jesus prayed."), ("Betrayal", "Handing someone over to enemies by breaking trust."), ("Crucifixion", "Death by being nailed to a cross."), ("Resurrection", "Jesus rising from the dead on the third day."), ("Sanhedrin", "The Jewish council that tried Jesus."), ("Easter", "The celebration of Jesus' resurrection.")]

T = [
 dict(name="The Lord's Supper",
  beats=[("On the night before He died, Jesus ate the Passover meal with His disciples (Luke 22:7-20). He took bread, gave thanks, broke it and said, This is My body given for you; do this in remembrance of Me. He took the cup and said, This cup is the new covenant in My blood, which is poured out for you.", "The Last Supper"	, ["Passover meal with disciples", "bread: My body", "cup: the new covenant in My blood", "do this in remembrance of Me"]),
         ("Christians celebrate the Lord's Supper, also called Holy Communion, the Eucharist or the Lord's Table. It reminds us of Jesus' sacrifice, unites believers, renews the covenant and looks forward to His return. We prepare by examining ourselves, repenting and forgiving others (1 Corinthians 11:23-29).", "Celebrating today"	, ["Holy Communion, Eucharist", "remember Jesus' sacrifice", "unity of believers", "examine ourselves first"])],
  prac=[("match", "Match the item to its meaning", [("The bread", "Jesus' body given for us"), ("The cup", "The new covenant in His blood"), ("Do this in remembrance", "Repeat the meal as a memorial"), ("Examine yourself", "Prepare with repentance")]),
        ("act", "Share experiences", "Share how the Lord's Supper is celebrated in your church.", ["Describe the steps.", "Say what it means.", "Compare with others.", "Write a short summary."])],
  rev=("ul", "What is the significance of the Lord's Supper?", ["Jesus gave <b>bread</b> (body) and the <b>cup</b> (new covenant).", "We <b>remember</b> His sacrifice.", "It <b>unites</b> believers and looks to His return."], True),
  ex=("Give two other names for the Lord's Supper. (2 marks)", "Holy Communion and the Eucharist."),
  quiz=[("m", "The bread represents Jesus':", "body", ["crown", "robe", "sword"]), ("m", "The Lord's Supper is also called:", "Holy Communion", ["Baptism", "Confirmation", "Ordination"]), ("t", "Jesus said do this in remembrance of Me.", True)]),
 dict(name="Mount Olives and the Arrest",
  beats=[("After the supper Jesus went to the Mount of Olives, as usual, to the garden of Gethsemane (Luke 22:39-46). He told the disciples to pray so that they would not fall into temptation. He knelt and prayed, Father, if you are willing, take this cup from me; yet not my will, but yours be done. An angel strengthened Him and He prayed in agony.", "Gethsemane"	, ["the Mount of Olives", "pray not to fall into temptation", "not my will, but yours", "an angel strengthened Him"]),
         ("Judas, one of the Twelve, came with a crowd, and betrayed Jesus with a kiss (Luke 22:47-48). Peter struck the servant of the high priest with a sword but Jesus healed him, saying, No more of this! (Luke 22:49-51). Jesus was arrested and the disciples fled. Peter followed at a distance and later denied Jesus three times.", "The arrest"	, ["Judas betrayed Him with a kiss", "Peter cut off an ear", "Jesus healed the servant", "Peter denied Him three times"])],
  prac=[("order", "Put the events in order", ["Jesus prayed in Gethsemane", "Judas came with a crowd", "Judas betrayed Jesus with a kiss", "Jesus was arrested", "Peter denied Jesus"]),
        ("act", "Watch and note", "Watch a clip on events at Mount Olives and make notes.", ["Note what Jesus prayed.", "Note who betrayed Him.", "Note what Peter did.", "Discuss the lessons."])],
  rev=("ol", "What happened at Mount Olives?", ["Jesus <b>prayed</b> in Gethsemane: not my will but yours.", "<b>Judas</b> betrayed Him with a kiss.", "Jesus was <b>arrested</b>; the disciples fled.", "<b>Peter</b> denied Him three times."], True),
  ex=("Who betrayed Jesus? (1 mark)", "Judas Iscariot."),
  quiz=[("m", "Jesus prayed at:", "Gethsemane", ["Cana", "Bethlehem", "Nazareth"]), ("m", "Judas betrayed Jesus with a:", "kiss", ["sword", "coin only", "letter"]), ("t", "Jesus said, Not my will, but yours be done.", True)]),
 dict(name="Trial, Death and Resurrection",
  beats=[("Jesus was taken to the high priest's house and tried by the Sanhedrin. They took Him to Pilate, who found no basis for a charge but gave in to the crowd. Barabbas was released. Jesus was beaten, mocked with a crown of thorns, and carried the cross to Golgotha, where He was crucified between two criminals (Luke 22:66-23:49).", "Trial and crucifixion"	, ["tried by the Sanhedrin", "Pilate gave in to the crowd", "carried the cross to Golgotha", "crucified between two criminals"]),
         ("Jesus forgave His killers (Father, forgive them), promised paradise to the repentant criminal and died saying, Father, into your hands I commit my spirit. He was buried in Joseph of Arimathea's tomb. On the third day He rose from the dead; the women found the empty tomb (Luke 24). The resurrection proves He is the Son of God and gives believers hope of eternal life.", "Death and resurrection"	, ["Father, forgive them", "buried in Joseph's tomb", "rose on the third day", "hope of eternal life"])],
  prac=[("order", "Put the events in order", ["Jesus was tried by the Sanhedrin", "Pilate handed Him over", "Jesus was crucified at Golgotha", "He was buried in a tomb", "He rose on the third day"]),
        ("act", "Easter message", "Write an Easter message on the resurrection.", ["Write three sentences.", "Explain the hope it gives.", "Add a Bible verse.", "Share it."])],
  rev=("ul", "What is the meaning of Jesus' death and resurrection?", ["He died for our <b>sins</b> and forgave His killers.", "He rose on the <b>third day</b> (Luke 24).", "It gives <b>hope</b> of eternal life."], True),
  ex=("On which day did Jesus rise? (1 mark)", "The third day."),
  quiz=[("m", "Jesus was crucified at:", "Golgotha", ["Sinai", "Jericho", "Bethel"]), ("m", "Jesus rose on the:", "third day", ["first day", "seventh day", "tenth day"]), ("t", "The resurrection gives believers hope.", True)]),
]
GAME = [("The suffering of Jesus before His death", "passion"), ("Garden where Jesus prayed", "gethsemane"), ("Jesus rising from the dead", "resurrection"), ("Death on a cross", "crucifixion")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
