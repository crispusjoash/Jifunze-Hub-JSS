"""Kiswahili Gredi ya 7: Mada 2 Lishe Bora"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Lishe Bora"
KIQ = ["Sauti /dh/ na /th/ hutofautianaje?", "Unasomaje matini ya kujichagulia?", "Barua ya kirafiki ya kutoa mwaliko ina sehemu zipi?", "Vihusishi vya -a unganifu na vya sababu hutumiwaje?"]
OUT = [("a", "Kutambua, kutamka na kutumia sauti /dh/ na /th/ ipasavyo"), ("b", "Kusoma matini ya kujichagulia na kueleza ujumbe wake"), ("c", "Kuandika barua ya kirafiki ya kutoa mwaliko kwa muundo ufaao"), ("d", "Kutambua na kutumia vihusishi vya -a unganifu na vya sababu")]
GLOSS = [("Lishe bora", "Kula vyakula vya aina mbalimbali vinavyoupa mwili virutubisho vyote."), ("Kirutubisho", "Kitu kwenye chakula kinachoupa mwili nguvu na afya."), ("Mwaliko", "Ombi la kumkaribisha mtu kwenye tukio."), ("Kihusishi", "Neno linalounganisha nomino na neno lingine katika sentensi."), ("Matini", "Maandishi, kama kitabu au makala."), ("Msamiati", "Maneno yanayotumiwa katika lugha au kifungu.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /dh/ na /th/",
  beats=[("Sauti /dh/ hutamkwa kwa kuweka ncha ya ulimi kati ya meno na kutoa sauti. Mifano ni dhahabu, dhaifu, dhibiti na dhoruba. Mfano: Mtoto dhaifu alipewa chakula chenye virutubisho.", "Sauti /dh/", ["ulimi kati ya meno", "dhahabu, dhaifu", "dhibiti, dhoruba", "sauti hutolewa"]),
         ("Sauti /th/ hutamkwa kwa kuweka ncha ya ulimi kati ya meno bila kutoa sauti. Mifano ni thamani, thawabu, thelathini na thabiti. Mfano: Chakula bora kina thamani kubwa. Soma maneno kwa sauti ili kuyatofautisha.", "Sauti /th/", ["bila kutoa sauti", "thamani, thawabu", "thelathini, thabiti", "soma kwa sauti"])],
  prac=[("sort", "Je, neno hili lina sauti /dh/ au /th/?", [("d", "/dh/"), ("t", "/th/")], [("dhahabu", "d"), ("thamani", "t"), ("dhaifu", "d"), ("thelathini", "t"), ("dhoruba", "d"), ("thawabu", "t")]),
        ("act", "Tamka maneno", "Tamka maneno yenye /dh/ na /th/ kisha utunge sentensi mbili kuhusu chakula.", ["Soma dhahabu na thamani.", "Soma dhaifu na thabiti.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Sauti /dh/ na /th/ hutofautianaje?", ["Sauti", "Mifano"], [["/dh/ (hutolewa sauti)", "dhahabu, dhaifu, dhoruba"], ["/th/ (bila sauti)", "thamani, thawabu, thabiti"]], True),
  ex=("Taja neno moja lenye sauti /th/. (alama 1)", "Thamani."),
  quiz=[("m", "Neno lenye sauti /dh/ ni:", "dhaifu", ["thamani", "thabiti", "thawabu"]), ("m", "Neno lenye sauti /th/ ni:", "thelathini", ["dhahabu", "dhoruba", "dhibiti"]), ("t", "Sauti /dh/ na /th/ hutamkwa ulimi ukiwa kati ya meno.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Kusoma kwa mapana ni kusoma matini uliyojichagulia mwenyewe, kama kitabu, makala au kitabu cha kidijitali kuhusu lishe bora. Chagua matini inayokuvutia na uisome kwa ukamilifu.", "Kuchagua matini", ["chagua matini unayopenda", "soma yote", "tumia kamusi", "jifunze msamiati mpya"]),
         ("Baada ya kusoma, eleza ujumbe wa matini kwa maneno yako. Andika ujumbe huo kwenye kijitabu chako kwa marejeleo ya baadaye. Mfano wa ujumbe: Kula matunda na mboga kila siku huimarisha afya.", "Ujumbe wa matini", ["eleza ujumbe", "andika kijitabuni", "andika msamiati", "mweleze mwenzako"])],
  prac=[("order", "Panga hatua za kusoma kwa mapana", ["Chagua matini", "Soma matini yote", "Tafuta maana za maneno mapya", "Eleza ujumbe wa matini", "Andika ujumbe kijitabuni"]),
        ("match", "Unganisha neno na maana yake", [("Virutubisho", "Vitu vya kuupa mwili nguvu na afya"), ("Matunda", "Vyakula vitokanavyo na miti"), ("Mboga", "Majani yaliyopikwa kuliwa"), ("Kamusi", "Kitabu cha kutafutia maana za maneno")])],
  rev=("ul", "Unasomaje matini ya kujichagulia?", ["<b>Chagua</b> matini inayokuvutia.", "Soma yote na utumie <b>kamusi</b>.", "<b>Eleza</b> ujumbe na uandike kijitabuni."], True),
  ex=("Taja kitabu au makala unayoweza kusoma kuhusu lishe bora. (alama 1)", "Makala kuhusu faida za matunda."),
  quiz=[("m", "Kamusi hutumiwa kutafuta:", "maana ya maneno", ["majina ya watu", "ramani", "hesabu"]), ("m", "Baada ya kusoma tunaeleza:", "ujumbe wa matini", ["jina la duka", "bei ya kitabu", "rangi ya jalada"]), ("t", "Katika kusoma kwa mapana unajichagulia matini.", True)]),
 dict(name="Barua ya Kirafiki ya Kutoa Mwaliko",
  beats=[("Barua ya kirafiki ya kutoa mwaliko humkaribisha rafiki kwenye tukio, kama chakula cha mchana cha vyakula vya asili. Humsaidia mwandikiwa kujua tukio, siku, saa na mahali. Lugha huwa ya kirafiki na ya heshima.", "Barua ya mwaliko", ["humkaribisha rafiki", "tukio, siku, saa, mahali", "lugha ya kirafiki", "huonyesha heshima"]),
         ("Muundo wake: anwani ya mwandishi na tarehe kulia juu, salamu, utangulizi, ujumbe wa mwaliko, hitimisho na kimalizio kama Rafiki yako wa dhati, kisha jina. Mfano wa mwili: Nakukaribisha kwenye chakula cha mchana nyumbani kwetu Jumamosi.", "Muundo", ["anwani na tarehe", "salamu na utangulizi", "ujumbe wa mwaliko", "kimalizio na jina"])],
  prac=[("order", "Panga sehemu za barua ya kirafiki", ["Anwani ya mwandishi na tarehe", "Salamu", "Utangulizi", "Ujumbe wa mwaliko", "Kimalizio na jina"]),
        ("act", "Andika mwaliko", "Andika barua fupi kumwalika rafiki kwenye chakula cha mchana cha vyakula vya asili.", ["Andika anwani na tarehe.", "Msalimie rafiki.", "Mwalike taja siku na saa.", "Malizia kwa jina lako."])],
  rev=("ol", "Barua ya kirafiki ya kutoa mwaliko ina sehemu zipi?", ["Anwani ya mwandishi na tarehe", "Salamu na utangulizi", "Ujumbe wa mwaliko", "Hitimisho na kimalizio"]),
  ex=("Taja mambo mawili ya kutaja kwenye mwaliko. (alama 2)", "Siku na mahali."),
  quiz=[("m", "Barua ya mwaliko humkaribisha:", "rafiki kwenye tukio", ["adui", "mgeni asiyejulikana", "mnyama"]), ("m", "Kimalizio cha barua ya kirafiki ni:", "Rafiki yako wa dhati", ["Wako mtiifu", "Mkuu wa shule", "Ndugu mpendwa"]), ("t", "Barua ya kirafiki hutumia lugha ya heshima.", True)]),
 dict(name="Vihusishi: Vya -a Unganifu na Vya Sababu",
  beats=[("Kihusishi cha -a unganifu hubadilika kulingana na ngeli ya nomino: wa, ya, la, cha, vya, za, pa. Mifano: mtoto wa mkulima, mboga ya majani, tunda la kijani, chakula cha mchana, vyakula vya asili, matunda ya msimu.", "-a unganifu", ["mtoto wa mkulima", "chakula cha mchana", "vyakula vya asili", "tunda la kijani"]),
         ("Vihusishi vya sababu hutoa sababu ya jambo. Mifano ni kwa sababu ya, kwa ajili ya, kutokana na na kwa maana. Mfano: Alikula mboga kwa ajili ya afya yake. Mtoto alidhoofika kutokana na njaa.", "Vya sababu", ["kwa sababu ya", "kwa ajili ya", "kutokana na", "kwa maana"])],
  prac=[("sort", "Je, kihusishi hiki ni cha -a unganifu au cha sababu?", [("u", "-a unganifu"), ("s", "Cha sababu")], [("cha", "u"), ("kwa sababu ya", "s"), ("vya", "u"), ("kutokana na", "s"), ("kwa ajili ya", "s"), ("wa", "u")]),
        ("match", "Kamilisha kwa kihusishi sahihi", [("Chakula ___ mchana (chakula)", "cha"), ("Matunda ___ msimu (matunda)", "ya"), ("Vyakula ___ asili (vyakula)", "vya"), ("Mtoto ___ mkulima (mtoto)", "wa")])],
  rev=("tb", "Vihusishi vya -a unganifu na vya sababu hutumiwaje?", ["Aina", "Mifano"], [["-a unganifu", "chakula cha mchana; vyakula vya asili"], ["Vya sababu", "kwa sababu ya, kwa ajili ya, kutokana na"]], True),
  ex=("Andika sentensi moja yenye kihusishi cha sababu. (alama 2)", "Alikula mboga kwa ajili ya afya yake."),
  quiz=[("m", "Kihusishi sahihi ni: chakula ___ mchana", "cha", ["wa", "la", "za"]), ("m", "Kihusishi cha sababu ni:", "kwa sababu ya", ["cha", "vya", "wa"]), ("t", "Kihusishi cha -a unganifu hubadilika kulingana na ngeli.", True)]),
]
GAME = [("Sauti inayotolewa ulimi ukiwa kati ya meno", "dhahabu"), ("Kitu kinachoupa mwili nguvu", "kirutubisho"), ("Ombi la kumkaribisha mtu", "mwaliko"), ("Kitabu cha kutafutia maana", "kamusi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
