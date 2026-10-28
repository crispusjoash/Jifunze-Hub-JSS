"""Kiswahili Gredi ya 8: Mada 2 Matumizi Yafaayo ya Dawa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Matumizi Yafaayo ya Dawa"
KIQ = ["Kwa nini tutamke sauti /g/ na /gh/ kwa usahihi?", "Unazingatia nini unaposoma matini uliyojichagulia?", "Barua ya kutoa shukrani huandikwaje?", "Viwakilishi vya sifa, vya pekee na viulizi hutumiwaje?"]
OUT = [("a", "Kutamka sauti /g/ na /gh/ kwa usahihi"), ("b", "Kusoma kwa mapana matini ya kujichagulia na kueleza ujumbe wake"), ("c", "Kuandika barua ya kirafiki ya kutoa shukrani"), ("d", "Kutumia viwakilishi vya sifa, vya pekee na viulizi ipasavyo")]
GLOSS = [("Dawa", "Kitu kinachotumiwa kutibu au kuzuia ugonjwa."), ("Kipimo", "Kiasi cha dawa anachopaswa kutumia mgonjwa kwa wakati mmoja."), ("Daktari", "Mtaalamu wa matibabu."), ("Shukrani", "Maneno ya kumshukuru mtu kwa wema alioufanya."), ("Kiwakilishi cha sifa", "Kiwakilishi kinachoonyesha sifa ya nomino, kama kizuri."),
         ("Kiwakilishi cha pekee", "Kiwakilishi chenye maana ya peke yake, kama peke yangu."), ("Kiwakilishi kiulizi", "Kiwakilishi kinachouliza, kama nani, nini, yupi."), ("Kusoma kwa mapana", "Kusoma matini nyingi ulizojichagulia kwa starehe na maarifa.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /g/ na /gh/",
  beats=[("Sauti /g/ hutamkwa kwa kufunga koo la ulimi kisha kufungua kwa ghafla, kama katika gari, goma, gonjwa na gharama. Sauti /gh/ hutamkwa kwa msuguano kooni, kama katika ghali, ghafla, mghahawa na ghorofa.", "Sauti /g/ na /gh/", ["/g/: gari, goma, gonjwa", "/gh/: ghali, ghafla, ghorofa", "/g/ hulipuka", "/gh/ ina msuguano kooni"]),
         ("Kutamka vibaya kunaweza kubadilisha maana: gali na ghali si sawa; gawa na ghawa si maneno yale yale. Fanya mazoezi kwa sentensi za dawa: Dawa hii ni ghali. Daktari aliagiza dawa ghafla. Gonjwa hili ni hatari. Sikiliza, rudia na ulinganishe.", "Mazoezi ya matamshi", ["ghali na gali", "dawa hii ni ghali", "gonjwa hili ni hatari", "sikiliza, rudia, linganisha"])],
  prac=[("sort", "Je, neno lina sauti /g/ au /gh/?", [("g", "/g/"), ("h", "/gh/")], [("gari", "g"), ("ghali", "h"), ("gonjwa", "g"), ("ghafla", "h"), ("goma", "g"), ("ghorofa", "h")]),
        ("act", "Tamka kwa usahihi", "Soma sentensi zenye /g/ na /gh/.", ["Soma: Dawa hii ni ghali.", "Rudia mara tatu.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Kwa nini tutamke sauti /g/ na /gh/ kwa usahihi?", ["Sauti", "Mifano"], [["/g/", "gari, goma, gonjwa, gunia"], ["/gh/", "ghali, ghafla, ghorofa, mghahawa"]], True),
  ex=("Andika maneno mawili yenye sauti /gh/. (alama 2)", "Ghali na ghafla."),
  quiz=[("m", "Neno lenye /gh/ ni:", "ghali", ["gari", "goma", "gunia"]), ("m", "Neno lenye /g/ ni:", "gari", ["ghali", "ghafla", "ghorofa"]), ("t", "Kutamka vibaya kunaweza kubadilisha maana.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Kusoma kwa mapana ni kusoma matini nyingi ulizojichagulia, kama vitabu, magazeti na makala za mtandaoni, kwa starehe na maarifa. Chagua matini kuhusu matumizi mazuri ya dawa, kama jarida la afya, na uisome kwa utulivu.", "Kusoma kwa mapana", ["chagua matini unayopenda", "soma kwa utulivu", "andika maneno mapya", "eleza ujumbe wake"]),
         ("Baada ya kusoma, eleza ujumbe mkuu, mambo muhimu na maneno mapya. Mfano wa ujumbe: dawa itumike kwa kipimo alichoagiza daktari. Pendekeza matini hiyo kwa wenzako. Kusoma kwa mapana hukuza msamiati, ufahamu na mazoea ya kusoma.", "Baada ya kusoma", ["ujumbe mkuu", "mambo muhimu", "msamiati mpya", "pendekeza kwa wenzako"])],
  prac=[("order", "Panga hatua za kusoma kwa mapana", ["Chagua matini", "Isome kwa utulivu", "Andika maneno mapya", "Eleza ujumbe wake", "Pendekeza kwa wenzako"]),
        ("act", "Ripoti ya kusoma", "Soma makala kuhusu dawa na utoe ripoti.", ["Andika jina la makala.", "Eleza ujumbe mkuu.", "Andika maneno mapya matatu.", "Wasilisha darasani."])],
  rev=("ul", "Unazingatia nini unaposoma matini uliyojichagulia?", ["Chagua matini inayokuvutia na uisome kwa <b>utulivu</b>.", "Andika <b>maneno mapya</b> na ueleze ujumbe mkuu.", "Pendekeza matini kwa wenzako."], True),
  ex=("Eleza faida mbili za kusoma kwa mapana. (alama 2)", "Hukuza msamiati na ufahamu."),
  quiz=[("m", "Kusoma kwa mapana ni kusoma:", "matini ulizojichagulia", ["kitabu kimoja tu", "ubaoni tu", "mtihani pekee"]), ("m", "Ujumbe wa makala ya dawa unaweza kuwa:", "tumia dawa kwa kipimo sahihi", ["kunywa dawa zote", "usimwone daktari", "hifadhi dawa wazi"]), ("t", "Kusoma kwa mapana hukuza msamiati.", True)]),
 dict(name="Barua ya Kirafiki ya Kutoa Shukrani",
  beats=[("Barua ya kirafiki ya kutoa shukrani humshukuru rafiki au jamaa kwa wema alioufanya, kwa mfano kukuletea dawa ulipokuwa mgonjwa. Ina anwani ya mwandishi na tarehe, salamu, utangulizi, kiini chenye shukrani, hitimisho, kimalizio na jina.", "Sehemu za barua", ["anwani na tarehe", "salamu: Mpendwa rafiki", "kiini chenye shukrani", "hitimisho, kimalizio, jina"]),
         ("Katika kiini, taja wema aliokufanyia, eleza ulivyonufaika na umshukuru kwa dhati. Mfano: Asante kwa kunitembelea hospitalini na kuniletea dawa. Nimepona. Tumia lugha ya urafiki, sentensi fupi na viakifishi sahihi. Maliza kwa Wako akupendaye, kisha jina lako.", "Kuandika kiini", ["taja wema aliofanya", "eleza ulivyonufaika", "shukuru kwa dhati", "Wako akupendaye"])],
  prac=[("order", "Panga sehemu za barua ya shukrani", ["Anwani ya mwandishi na tarehe", "Salamu", "Utangulizi", "Kiini chenye shukrani", "Hitimisho", "Kimalizio na jina"]),
        ("act", "Andika barua", "Mwandikie rafiki barua ya kumshukuru kwa kukuuguza.", ["Andika anwani na tarehe.", "Andika salamu.", "Eleza shukrani zako.", "Maliza kwa kimalizio."])],
  rev=("ul", "Barua ya kutoa shukrani huandikwaje?", ["<b>Anwani</b>, tarehe na <b>salamu</b>.", "<b>Kiini</b>: taja wema na utoe shukrani.", "<b>Hitimisho</b>, kimalizio na jina."], True),
  ex=("Taja sehemu tatu za barua ya kirafiki. (alama 3)", "Anwani, salamu na kimalizio."),
  quiz=[("m", "Barua ya shukrani humshukuru mtu kwa:", "wema alioufanya", ["ubaya", "kosa", "deni"]), ("m", "Salamu ya barua ya kirafiki ni:", "Mpendwa rafiki", ["Kwa mkurugenzi", "Bwana mkubwa", "Mheshimiwa"]), ("t", "Barua ya kirafiki hutumia lugha ya urafiki.", True)]),
 dict(name="Viwakilishi vya Sifa, vya Pekee na Viulizi",
  beats=[("Viwakilishi vya sifa huwakilisha nomino pamoja na sifa yake: kizuri (kitabu kizuri), vibaya, vikubwa. Mfano: Dawa nzuri ni ipi? Nzuri ni ile ya daktari. Viwakilishi vya pekee ni peke yangu, peke yako, peke yake, peke yetu. Mfano: Usimeze dawa peke yako.", "Sifa na pekee", ["vya sifa: kizuri, vikubwa", "mfano: nzuri ni ile ya daktari", "vya pekee: peke yangu, peke yake", "usimeze dawa peke yako"]),
         ("Viwakilishi viulizi huuliza: nani (mtu), nini (kitu), lipi, yupi, upi, kipi, zipi, ipi, wapi, vipi. Mfano: Nani amemeza dawa? Kipi ni dawa ya homa? Yupi ni daktari? Viwakilishi hivi hubadilika kulingana na ngeli ya nomino.", "Viwakilishi viulizi", ["nani, nini", "lipi, yupi, upi, kipi", "wapi, vipi", "hubadilika kwa ngeli"])],
  prac=[("sort", "Je, ni kiwakilishi cha sifa, cha pekee au kiulizi?", [("s", "Sifa"), ("p", "Pekee"), ("u", "Kiulizi")], [("peke yangu", "p"), ("nani", "u"), ("kizuri", "s"), ("peke yake", "p"), ("kipi", "u"), ("vikubwa", "s")]),
        ("match", "Kamilisha sentensi", [("___ amemeza dawa? (mtu)", "Nani"), ("Usimeze dawa ___ (wewe)", "peke yako"), ("___ ni dawa ya homa? (kitu)", "Kipi"), ("Dawa nzuri ni ___ ya daktari", "ile")])],
  rev=("tb", "Viwakilishi vya sifa, vya pekee na viulizi hutumiwaje?", ["Aina", "Mifano"], [["Sifa", "kizuri, vibaya, vikubwa"], ["Pekee", "peke yangu, peke yako, peke yake"], ["Viulizi", "nani, nini, lipi, yupi, kipi"]], True),
  ex=("Andika viwakilishi viwili viulizi. (alama 2)", "Nani na nini."),
  quiz=[("m", "Kiwakilishi kiulizi ni:", "nani", ["peke yangu", "kizuri", "mimi"]), ("m", "Kiwakilishi cha pekee ni:", "peke yake", ["nani", "kipi", "lipi"]), ("t", "Viwakilishi viulizi huuliza maswali.", True)]),
]
GAME = [("Kitu cha kutibu ugonjwa", "dawa"), ("Kiasi cha dawa cha kumeza", "kipimo"), ("Mtaalamu wa matibabu", "daktari"), ("Maneno ya kumshukuru mtu", "shukrani")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
