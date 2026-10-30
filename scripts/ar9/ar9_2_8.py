"""Arabic Grade 9: 2.8 Reading for Information, Visuals (weather and environment)"""
from _h import *

ID, TITLE = "2-8", "Reading for Information: Visuals"
KIQ = ["Why is a picture said to be worth a thousand words?"]
OUT = [("a", "Identify visuals that go with a text on weather and the environment"), ("b", "Summarise a text into a visual"), ("c", "Develop interest in reading for information")]
GLOSS = [("صورة (sura)", "A picture."), ("جدول (jadwal)", "A table."), ("رسم بياني (rasm bayani)", "A chart or graph."), ("Visual", "A picture, chart, table or map that gives information."), ("Mosaic", "A picture made from many small pieces."), ("Caption", "A short line of words under a picture.")]

T = [
 tp("Visuals That Give Information",
    ("A visual shows information without many words. Types: صورة sura, a picture; خريطة kharita, a map; جدول jadwal, a table; رسم بياني rasm bayani, a chart. A weather report may use a map with symbols for sun, cloud and rain.", "Kinds of visuals", "صورة: picture|خريطة: map|جدول: table|رسم بياني: chart"),
    ("Read this text: في نيروبي الطقس بارد وغائم. في مومباسا الطقس حار ومشمس. Draw a small weather map showing a cloud over Nairobi and a sun over Mombasa. Label them in Arabic: نيروبي، غائم، بارد; مومباسا، مشمس، حار.", "Text to map", "نيروبي: غائم وبارد|مومباسا: مشمس وحار|draw symbols|add labels in Arabic"),
    ("Visual", [("صورة", "Picture"), ("خريطة", "Map"), ("جدول", "Table"), ("رسم بياني", "Chart")]),
    ("Weather map", "Draw a weather map from a text.", "Read the text.|List the places.|Draw weather symbols.|Label in Arabic."),
    ("Why is a picture said to be worth a thousand words?", "It shows a lot in <b>one</b> look.|It makes ideas <b>clear</b>.|It helps us <b>remember</b>."),
    ("Write the Arabic word for map. (1 mark)", "خريطة (kharita)."),
    (("A table in Arabic is:", "جدول", "خريطة|صورة|تعليق"), ("In Mombasa, the weather in the text is:", "hot and sunny", "cold and cloudy|snowy|foggy"), ("A caption explains a picture.", True))),
 tp("Summarising a Text into a Visual",
    ("To summarise a text as a visual, pick the key facts and choose the best form. Temperatures suit a chart or table. Places suit a map. Steps suit a flow diagram.", "Choosing a visual", "pick the key facts|choose chart, map or diagram|draw with arrows|label in Arabic"),
    ("Make a table of the weather this week: اليوم day, الطقس weather. الاثنين، مشمس; الثلاثاء، غائم; الأربعاء، ممطر. Then write one sentence to sum up the table: كان الطقس متغيرا هذا الأسبوع, the weather was changing this week.", "A weather table", "اليوم: the day|الطقس: the weather|write one summary sentence|give the visual a title"),
    ("Step", [("Pick facts", "Choose the key points"), ("Choose", "Table, map or diagram"), ("Draw", "Use symbols and labels"), ("Title", "Say what it shows")]),
    ("Make a visual", "Turn a short text into a table.", "Read the text.|Pick the key facts.|Draw a table.|Add a title in Arabic."),
    ("How do you summarise a text into a visual?", "Choose the <b>key</b> facts.|Pick the <b>best form</b>.|Add <b>labels</b> and a title."),
    ("Which visual suits a list of temperatures best? (1 mark)", "A table or chart."),
    (("A flow diagram suits:", "steps in order", "a place|a colour|a name"), ("The Arabic for weather is:", "الطقس", "الشجرة|الجدول|الصورة"), ("A visual should have a title.", True))),
 tp("Mosaics and Reading for Information",
    ("A mosaic is a picture made from many small pieces. In a group, make a mosaic about the environment with tree, sun and water pieces and write a caption, such as نحافظ على بيئتنا, we protect our environment.", "A class mosaic", "cut small pieces|build the picture|write an Arabic caption|display and explain it"),
    ("Reading for information is a habit. Look at the title, the pictures and the captions before you read the text. After reading, ask what the visual added.", "Read visuals and text", "look at title and pictures|read the caption|read the text|ask what the visual adds"),
    ("Caption", [("نحافظ على بيئتنا", "We protect our environment"), ("اغرس شجرة", "Plant a tree"), ("وفر الماء", "Save water"), ("حافظ على النظافة", "Keep clean")]),
    ("Mosaic", "Make a group mosaic with a caption.", "Plan the picture.|Cut and stick pieces.|Write an Arabic caption.|Present it."),
    ("Why do we read visuals with the text?", "They <b>add</b> information.|Captions explain the <b>picture</b>.|Together they give a <b>full</b> idea."),
    ("Say in Arabic: Save water. (1 mark)", "وفر الماء (waffir al-ma')."),
    (("A mosaic is made from:", "small pieces", "one big piece|sound|paper money"), ("نحافظ على بيئتنا means:", "we protect our environment", "we go home|we eat bread|we play"), ("Captions help us understand pictures.", True))),
]
GAME = [("Picture, in Arabic", "sura"), ("Map, in Arabic", "kharita"), ("A picture made from small pieces", "mosaic"), ("Words under a picture", "caption")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
