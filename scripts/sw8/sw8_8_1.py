"""Kiswahili Gredi ya 8: Mada 8 Uhalifu wa Mtandaoni"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "8-1", "Uhalifu wa Mtandaoni"
KIQ = ["Uzungumzaji wa papo kwa hapo ni nini?", "Mandhari na ploti ya shairi hutambuliwaje?", "Mtajo na mshazari hutumiwa wapi?", "Ngeli ya I-ZI hupatana vipi?"]
OUT = [("a", "Kuzungumza papo kwa hapo kuhusu uhalifu wa mtandaoni"), ("b", "Kusoma kwa kina kueleza mandhari na ploti"), ("c", "Kutumia mtajo na mshazari ipasavyo"), ("d", "Kutumia ngeli ya I-ZI na kufanya upatanisho wa kisarufi")]
GLOSS = [("Uhalifu wa mtandaoni", "Makosa ya kisheria yanayofanywa kwa kutumia mtandao, kama udanganyifu na wizi wa taarifa."), ("Papo kwa hapo", "Bila maandalizi ya awali."), ("Mandhari", "Mahali na wakati ambamo matukio hutokea."), ("Ploti", "Mfuatano wa matukio katika kazi ya fasihi."), ("Mtajo", "Alama ( \" \" ) zinazofungia maneno ya mtu yalivyosemwa."),
         ("Mshazari", "Alama ( / ) inayotenganisha chaguo au kuonyesha tarehe."), ("Ngeli", "Makundi ya nomino kulingana na upatanisho wa kisarufi."), ("Nenosiri", "Neno la siri la kuingia kwenye akaunti ya mtandaoni.")]

T = [
 dict(name="Uzungumzaji wa Papo kwa Hapo",
  beats=[("Uzungumzaji wa papo kwa hapo ni kuzungumza bila maandalizi ya awali. Unaweza kuombwa uzungumze kuhusu uhalifu wa mtandaoni. Tulia, fikiria kwa sekunde chache, chagua hoja mbili au tatu na uzipange katika mwanzo, kati na mwisho.", "Kuzungumza bila maandalizi", ["tulia na ufikirie", "chagua hoja mbili au tatu", "mwanzo, kati, mwisho", "tumia lugha ya adabu"]),
         ("Tumia muundo rahisi: tambulisha mada, toa hoja zako kwa mfano mmoja mmoja, kisha hitimisha. Sema kwa sauti wazi, tazama wasikilizaji na uepuke maneno ya kujaza kama aah na mm. Mfano wa hoja: usitoe nenosiri lako kwa mtu yeyote.", "Muundo na mawasiliano", ["tambulisha mada", "hoja na mfano", "hitimisho", "epuka maneno ya kujaza"])],
  prac=[("order", "Panga hatua za hotuba ya papo kwa hapo", ["Tulia na ufikirie", "Chagua hoja mbili au tatu", "Tambulisha mada", "Toa hoja kwa mifano", "Hitimisha"]),
        ("act", "Zungumza dakika moja", "Zungumza dakika moja kuhusu usalama mtandaoni.", ["Chagua mada.", "Fikiria sekunde kumi.", "Zungumza.", "Pokea maoni."])],
  rev=("ul", "Uzungumzaji wa papo kwa hapo ni nini?", ["Kuzungumza <b>bila maandalizi</b> ya awali.", "Chagua <b>hoja mbili au tatu</b> na uzipange.", "Sema kwa sauti wazi na uepuke <b>maneno ya kujaza</b>."], True),
  ex=("Papo kwa hapo inamaanisha nini? (alama 1)", "Bila maandalizi ya awali."),
  quiz=[("m", "Papo kwa hapo ni:", "bila maandalizi", ["kwa maandalizi mengi", "kwa kuimba", "kwa kuandika"]), ("m", "Hotuba ina:", "mwanzo, kati na mwisho", ["mwanzo tu", "kati tu", "hakuna muundo"]), ("t", "Tunapaswa kuepuka maneno ya kujaza.", True)]),
 dict(name="Kusoma kwa Kina: Mandhari na Ploti",
  beats=[("Mandhari ni mahali na wakati ambamo matukio hutokea, pamoja na hali ya mazingira na jamii. Katika kazi kuhusu uhalifu wa mtandaoni, mandhari inaweza kuwa kibanda cha mtandao mjini au nyumbani usiku. Mandhari huathiri hisia na matendo ya wahusika.", "Mandhari", ["mahali na wakati", "hali ya mazingira", "kibanda cha mtandao", "huathiri wahusika"]),
         ("Ploti ni mfuatano wa matukio: mwanzo (utambulisho), mgogoro unaokua, kilele (tukio kuu), kushuka kwa matukio na mwisho. Tambua kila hatua katika kazi unayosoma, eleza sababu na matokeo ya matukio, na ueleze funzo. Chora mchoro wa ploti.", "Ploti", ["mwanzo: utambulisho", "mgogoro unaokua", "kilele", "mwisho na funzo"])],
  prac=[("order", "Panga hatua za ploti", ["Mwanzo", "Mgogoro unaokua", "Kilele", "Kushuka kwa matukio", "Mwisho"]),
        ("match", "Unganisha neno na maana yake", [("Mandhari", "Mahali na wakati"), ("Ploti", "Mfuatano wa matukio"), ("Kilele", "Tukio kuu la kusisimua"), ("Mgogoro", "Mvutano unaoendesha hadithi")])],
  rev=("ul", "Mandhari na ploti ya shairi hutambuliwaje?", ["<b>Mandhari</b>: mahali, wakati na hali ya mazingira.", "<b>Ploti</b>: mwanzo, mgogoro, kilele, mwisho.", "Eleza sababu na matokeo na funzo."], True),
  ex=("Mandhari ni nini? (alama 1)", "Mahali na wakati ambamo matukio hutokea."),
  quiz=[("m", "Kilele ni:", "tukio kuu la kusisimua", ["jina la mhusika", "kichwa", "ukurasa"]), ("m", "Ploti ni:", "mfuatano wa matukio", ["picha", "orodha ya majina", "kipindi cha redio"]), ("t", "Mandhari huathiri hisia za wahusika.", True)]),
 dict(name="Viakifishi: Mtajo na Mshazari",
  beats=[("Mtajo ( \" \" ) hufungia maneno ya mtu yalivyosemwa na pia majina ya vitabu na vyeo vya makala. Mfano: Mwalimu alisema, \"Msitoe nenosiri lenu.\" Alama ya kufungia huwekwa kabla na baada ya maneno halisi, na koma huwekwa kabla ya mtajo.", "Mtajo", ["maneno ya mtu yalivyosemwa", "majina ya vitabu na makala", "koma kabla ya mtajo", "alama kabla na baada ya maneno"]),
         ("Mshazari ( / ) hutenganisha chaguo (mwanamume/mwanamke), huonyesha tarehe (12/05/2025), hutumiwa katika anwani za mtandao na hutenganisha mistari ya shairi inapoandikwa mfululizo. Mfano: Chagua jina la mtumiaji/nenosiri. Tarehe ni 12/05/2025.", "Mshazari", ["chaguo: mwanamume/mwanamke", "tarehe: 12/05/2025", "anwani za mtandao", "mistari ya shairi mfululizo"])],
  prac=[("sort", "Je, mfano unatumia mtajo au mshazari?", [("m", "Mtajo"), ("s", "Mshazari")], [("Alisema, \"Tuwe makini.\"", "m"), ("mwanamume/mwanamke", "s"), ("12/05/2025", "s"), ("Kitabu \"Siku ya Soko\"", "m")]),
        ("act", "Weka viakifishi", "Andika sentensi tatu zenye mtajo na mshazari.", ["Andika sentensi yenye mtajo.", "Andika sentensi yenye mshazari.", "Msomee mwenzako."])],
  rev=("tb", "Mtajo na mshazari hutumiwa wapi?", ["Alama", "Matumizi"], [["Mtajo ( \" \" )", "Maneno ya mtu yalivyosemwa; majina ya vitabu"], ["Mshazari ( / )", "Chaguo, tarehe, anwani za mtandao"]], True),
  ex=("Andika sentensi moja yenye mtajo. (alama 2)", "Mwalimu alisema, \"Tuwe makini mtandaoni.\""),
  quiz=[("m", "Alama ( / ) huitwa:", "mshazari", ["mtajo", "koma", "nukta"]), ("m", "Mtajo hufungia:", "maneno ya mtu yalivyosemwa", ["tarehe", "chaguo", "namba"]), ("t", "Mshazari hutumiwa katika tarehe.", True)]),
 dict(name="Ngeli na Upatanisho wa Kisarufi: Ngeli ya I-ZI",
  beats=[("Ngeli ya I-ZI ina nomino za umoja zenye kiambishi i- na wingi zi-. Nomino nyingi hazibadiliki katika wingi: nyumba-nyumba, meza-meza, barua-barua, simu-simu, kompyuta-kompyuta, ndizi-ndizi. Mfano: Simu yangu ni mpya. Simu zangu ni mpya.", "Ngeli ya I-ZI", ["umoja: i-", "wingi: zi-", "nyumba, meza, simu, kompyuta", "nomino haibadiliki katika wingi"]),
         ("Upatanisho: Simu moja iliharibika. Simu mbili ziliharibika. Barua pepe ile ilifika. Barua pepe zile zilifika. Kiambishi cha umoja ni i-, cha wingi ni zi-. Kiashiria: hii, hiyo, ile; hizi, hizo, zile. Kimilikishi: yangu, yako, yake; zangu, zako, zake.", "Upatanisho", ["i- umoja; zi- wingi", "hii, hiyo, ile; hizi, hizo, zile", "yangu; zangu", "simu hii; simu hizi"])],
  prac=[("sort", "Je, kiambishi hiki ni cha umoja au wingi wa ngeli ya I-ZI?", [("u", "Umoja"), ("w", "Wingi")], [("Simu hii imeharibika", "u"), ("Simu hizi zimeharibika", "w"), ("Meza ile ni kubwa", "u"), ("Meza zile ni kubwa", "w")]),
        ("match", "Kamilisha sentensi", [("Simu ___ ni mpya (yangu)", "yangu"), ("Simu ___ ni mpya (nyingi)", "zangu"), ("Kompyuta ___ imeharibika (hii)", "hii"), ("Kompyuta ___ zimeharibika (hizi)", "hizi")])],
  rev=("tb", "Ngeli ya I-ZI hupatana vipi?", ["Umoja", "Wingi"], [["Simu yangu ni mpya", "Simu zangu ni mpya"], ["Simu hii", "Simu hizi"], ["Meza ile", "Meza zile"]], True),
  ex=("Andika wingi wa: Simu yangu ni mpya. (alama 1)", "Simu zangu ni mpya."),
  quiz=[("m", "Nomino ya ngeli ya I-ZI ni:", "simu", ["mtoto", "kitabu", "jambo"]), ("m", "Wingi wa kiashiria hii ni:", "hizi", ["hii", "hiyo", "hiki"]), ("t", "Nomino nyingi za I-ZI hazibadiliki katika wingi.", True)]),
]
GAME = [("Makosa ya kisheria yanayofanywa mtandaoni", "uhalifu wa mtandaoni"), ("Mahali na wakati wa matukio", "mandhari"), ("Mfuatano wa matukio", "ploti"), ("Alama ( / )", "mshazari")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
