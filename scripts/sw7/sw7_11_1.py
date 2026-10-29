"""Kiswahili Gredi ya 7: Mada 11 Majukumu ya Watoto"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "11-1", "Majukumu ya Watoto"
KIQ = ["Kuzungumza kwa kuambatanisha na vitendo au ishara kuna umuhimu gani?", "Unasomaje matini ya kujichagulia kwa mapana?", "Insha ya maelezo hupangwaje?", "Kauli ya kutenda, kutendea na kutendwa huundwaje?"]
OUT = [("a", "Kueleza umuhimu wa kuzungumza kwa kuambatanisha na vitendo au ishara na kuutumia"), ("b", "Kusoma matini ya kujichagulia na kueleza ujumbe wake"), ("c", "Kuandika insha ya maelezo kwa mpangilio ufaao"), ("d", "Kutambua na kutumia vitenzi katika kauli ya kutenda, kutendea na kutendwa")]
GLOSS = [("Majukumu ya watoto", "Kazi na wajibu wa watoto nyumbani, shuleni na katika jamii."), ("Ishara", "Mwendo wa mwili unaoeleza ujumbe, kama kuinua mkono."), ("Kauli ya kutenda", "Kitenzi kinachoonyesha mtendaji, kama soma."), ("Kauli ya kutendea", "Kitenzi kinachoonyesha kitendo kwa ajili ya mtu, kama somea."), ("Kauli ya kutendwa", "Kitenzi kinachoonyesha kitendo kilichofanyiwa mtu, kama somwa."), ("Mpangilio", "Namna mawazo yanavyopangwa kwa mfuatano.")]

T = [
 dict(name="Kuzungumza kwa Kuambatanisha na Vitendo au Ishara",
  beats=[("Kuzungumza kwa kuambatanisha na vitendo au ishara ni kutumia mwili unapozungumza. Mifano ni kuinua mkono, kutikisa kichwa, kuonyesha kwa kidole na kutumia sura ya uso. Mfano: unapozungumza kuhusu kufagia, unaonyesha jinsi ya kufagia.", "Maana na mifano", ["tumia mwili unapozungumza", "kuinua mkono, kutikisa kichwa", "sura ya uso", "kuonyesha kwa kidole"]),
         ("Umuhimu wake ni kusisitiza ujumbe, kuvutia wasikilizaji na kufanya ujumbe uelekee wazi. Tumia ishara zinazolingana na maneno, si nyingi mno. Igiza kazi za watoto nyumbani, kama kuosha vyombo, kwa maneno na vitendo.", "Umuhimu", ["husisitiza ujumbe", "huvutia wasikilizaji", "ishara zinazolingana na maneno", "usizidishe"])],
  prac=[("sort", "Je, ishara hii inafaa?", [("f", "Inafaa"), ("h", "Haifai")], [("Kuinua mkono kuomba nafasi", "f"), ("Kuonyesha kwa kidole mtu kwa dharau", "h"), ("Kutikisa kichwa kukubali", "f"), ("Kukunja uso bila sababu", "h")]),
        ("act", "Igiza kwa ishara", "Igiza kazi unayofanya nyumbani huku ukieleza kwa maneno.", ["Chagua kazi.", "Zungumza na utumie ishara.", "Zingatia sura ya uso.", "Pokea maoni."])],
  rev=("ul", "Kuzungumza kwa kuambatanisha na vitendo au ishara kuna umuhimu gani?", ["Husisitiza <b>ujumbe</b>.", "Huvutia <b>wasikilizaji</b>.", "Hufanya ujumbe uwe <b>wazi</b>."], True),
  ex=("Taja ishara mbili za mwili. (alama 2)", "Kuinua mkono na kutikisa kichwa."),
  quiz=[("m", "Ishara ya kuomba nafasi ni:", "kuinua mkono", ["kupiga kelele", "kuondoka", "kunyamaza tu"]), ("m", "Ishara hutumiwa pamoja na:", "maneno", ["mchezo wa mpira", "hesabu", "ramani"]), ("t", "Ishara huvutia wasikilizaji.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Kusoma kwa mapana ni kusoma matini uliyoichagua mwenyewe, kama kitabu, gazeti au makala kuhusu majukumu ya watoto. Chagua matini unayoipenda na usome kwa wakati wako wa ziada. Tumia kamusi kutafuta maana za maneno magumu.", "Kuchagua na kusoma", ["chagua matini unayopenda", "soma wakati wa ziada", "tumia kamusi", "andika maneno mapya"]),
         ("Baada ya kusoma, eleza ujumbe wa matini kwa maneno yako. Andika kwenye kijitabu chako msamiati mpya na ujumbe wake kwa marejeleo ya baadaye. Mfano: ujumbe wa makala ni kwamba watoto wanapaswa kusaidia kazi nyumbani.", "Kueleza ujumbe", ["eleza ujumbe", "kijitabu cha marejeleo", "msamiati mpya", "mweleze mwenzako"])],
  prac=[("order", "Panga hatua za kusoma kwa mapana", ["Chagua matini", "Soma kwa wakati wako", "Tafuta maana za maneno mapya", "Eleza ujumbe wa matini", "Andika kijitabuni"]),
        ("match", "Unganisha neno na maana yake", [("Jukumu", "Kazi unayopaswa kufanya"), ("Wajibu", "Jambo ulilolazimika kutenda"), ("Makala", "Maandishi mafupi ya gazeti au jarida"), ("Kijitabu", "Kitabu kidogo cha kuandikia")])],
  rev=("ul", "Unasomaje matini ya kujichagulia kwa mapana?", ["<b>Chagua</b> matini unayoipenda.", "Tumia <b>kamusi</b> kwa maneno magumu.", "<b>Eleza</b> ujumbe na uandike kijitabuni."], True),
  ex=("Taja matini mbili unazoweza kuchagua kusoma. (alama 2)", "Kitabu na gazeti."),
  quiz=[("m", "Katika kusoma kwa mapana, matini huchaguliwa na:", "msomaji", ["polisi", "fundi", "mtu mwingine tu"]), ("m", "Baada ya kusoma tunaandika:", "ujumbe wa matini", ["jina la duka", "bei", "tarehe ya kuzaliwa"]), ("t", "Tunaandika msamiati mpya kijitabuni.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo huelezea kitu, mahali au tukio kwa mpangilio ufaao. Mpangilio huu una utangulizi unaotaja kinachoelezwa, mwili wenye sehemu zilizopangwa na hitimisho. Mfano wa mada: Nyumbani kwetu.", "Mpangilio wa insha", ["utangulizi", "mwili wenye sehemu", "hitimisho", "mfano: Nyumbani kwetu"]),
         ("Panga maelezo kwa mfuatano unaoeleweka, kwa mfano kutoka nje hadi ndani, au kutoka juu hadi chini. Kila aya ielezee sehemu moja, kama sebule, jiko na chumba cha kulala. Tumia vivumishi na vielezi ili msomaji aone picha kamili.", "Kupanga maelezo", ["nje hadi ndani", "juu hadi chini", "aya moja kwa sehemu", "vivumishi na vielezi"])],
  prac=[("order", "Panga sehemu za insha ya maelezo Nyumbani kwetu", ["Utangulizi: jina na mahali pa nyumba", "Maelezo ya nje ya nyumba", "Maelezo ya sebule", "Maelezo ya jiko na vyumba", "Hitimisho"]),
        ("act", "Andika maelezo", "Andika aya mbili za kueleza nyumbani kwenu.", ["Anza kwa utangulizi.", "Eleza sehemu moja kwa aya.", "Tumia vivumishi.", "Msomee mwenzako."])],
  rev=("ol", "Insha ya maelezo hupangwaje?", ["Utangulizi unaotaja kinachoelezwa", "Mwili wenye aya za sehemu", "Maelezo kwa mfuatano", "Hitimisho"]),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, mwili na hitimisho."),
  quiz=[("m", "Insha ya maelezo huanza na:", "utangulizi", ["hitimisho", "kichwa cha kitabu", "jina la mwalimu"]), ("m", "Kila aya ya mwili huelezea:", "sehemu moja", ["kila kitu", "hakuna kitu", "majina tu"]), ("t", "Maelezo hupangwa kwa mfuatano.", True)]),
 dict(name="Mnyambuliko wa Vitenzi: Kauli ya Kutenda, Kutendea na Kutendwa",
  beats=[("Kauli ya kutenda huonyesha mtendaji wa kitendo: soma, pika, fagia. Kauli ya kutendea huonyesha kitendo kwa ajili ya mtu au mahali, kwa kuongeza -ia au -ea: somea, pikia, fagia (fagilia). Mfano: Mama anapika. Mama ananipikia chakula.", "Kutenda na kutendea", ["kutenda: soma, pika", "kutendea: somea, pikia", "-ia au -ea", "Mama ananipikia chakula"]),
         ("Kauli ya kutendwa huonyesha kitendo kilichofanyiwa mtu au kitu, kwa kuongeza -wa: somwa, pikwa, fagiwa. Mfano: Chakula kimepikwa. Darasa limefagiwa. Badilisha: Mtoto anafagia darasa - Darasa linafagiwa na mtoto.", "Kutendwa", ["kuongeza -wa", "somwa, pikwa", "fagiwa", "Darasa linafagiwa na mtoto"])],
  prac=[("sort", "Je, kitenzi hiki kiko katika kauli ya kutenda, kutendea au kutendwa?", [("t", "Kutenda"), ("e", "Kutendea"), ("w", "Kutendwa")], [("pika", "t"), ("pikia", "e"), ("pikwa", "w"), ("soma", "t"), ("somea", "e"), ("somwa", "w")]),
        ("match", "Badilisha kitenzi", [("pika (kutendwa)", "pikwa"), ("soma (kutendea)", "somea"), ("andika (kutendwa)", "andikwa"), ("fagia (kutendwa)", "fagiwa")])],
  rev=("tb", "Kauli ya kutenda, kutendea na kutendwa huundwaje?", ["Kauli", "Mfano"], [["Kutenda", "pika, soma"], ["Kutendea (-ia, -ea)", "pikia, somea"], ["Kutendwa (-wa)", "pikwa, somwa"]], True),
  ex=("Andika kauli ya kutendwa ya: andika. (alama 1)", "Andikwa."),
  quiz=[("m", "Kauli ya kutendwa ya pika ni:", "pikwa", ["pikia", "pikisha", "pikika"]), ("m", "Kauli ya kutendea ya soma ni:", "somea", ["somwa", "somesha", "somana"]), ("t", "Kauli ya kutendwa hutumia -wa.", True)]),
]
GAME = [("Kazi unayopaswa kufanya", "jukumu"), ("Mwendo wa mwili unaoeleza ujumbe", "ishara"), ("Kauli ya kitenzi pika kwa kutendwa", "pikwa"), ("Kitabu cha kutafutia maana", "kamusi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
