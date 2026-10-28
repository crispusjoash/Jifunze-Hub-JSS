"""Kiswahili Gredi ya 8: Mada 1 Usafi wa Sehemu za Umma"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Usafi wa Sehemu za Umma"
KIQ = ["Mahojiano yana umuhimu gani?", "Unafanya nini ili kupata habari katika kifungu cha simulizi?", "Alama ya hisi na ritifaa hutumiwa wapi?", "Viwakilishi vya nafsi, vionyeshi na vya idadi hutumiwaje?"]
OUT = [("a", "Kushiriki mahojiano kwa kuuliza na kujibu maswali ipasavyo"), ("b", "Kusoma kifungu cha simulizi na kujibu maswali ya ufahamu"), ("c", "Kutumia alama ya hisi na ritifaa ipasavyo"), ("d", "Kutumia viwakilishi vya nafsi, vionyeshi na vya idadi ipasavyo")]
GLOSS = [("Mahojiano", "Mazungumzo ambapo mtu mmoja huuliza maswali na mwingine hujibu."), ("Mhojiwa", "Mtu anayejibu maswali katika mahojiano."), ("Mhoji", "Mtu anayeuliza maswali katika mahojiano."), ("Alama ya hisi", "Alama ( ! ) inayoonyesha mshangao au hisia kali."), ("Ritifaa", "Alama ( ' ) inayoonyesha herufi iliyoachwa au umilikaji."),
         ("Kiwakilishi", "Neno linalosimama badala ya nomino."), ("Kiwakilishi cha nafsi", "Kiwakilishi kinachowakilisha mtu, kama mimi, wewe, yeye."), ("Sehemu za umma", "Mahali panapotumiwa na watu wengi, kama soko na kituo cha basi.")]

T = [
 dict(name="Kusikiliza na Kujibu: Mahojiano",
  beats=[("Mahojiano ni mazungumzo ambapo mhoji huuliza maswali na mhojiwa hujibu. Mfano ni mahojiano na mfanyakazi wa usafi wa soko. Mhoji hujiandaa kwa kuandika maswali, humsalimu mhojiwa, huuliza kwa adabu na husikiliza kwa makini.", "Mahojiano", ["mhoji huuliza", "mhojiwa hujibu", "andika maswali kabla", "salimu na uliza kwa adabu"]),
         ("Maswali mazuri huanza na nini, kwa nini, vipi na lini, kwa sababu huhitaji maelezo marefu. Mhojiwa hujibu kwa ukweli na kwa sauti inayosikika. Mwishoni mhoji humshukuru mhojiwa. Fanya mahojiano kuhusu usafi wa sehemu za umma kama soko na kituo cha basi.", "Maswali na majibu", ["nini, kwa nini, vipi, lini", "jibu kwa ukweli", "sauti inayosikika", "mshukuru mhojiwa"])],
  prac=[("sort", "Je, ni swali la maelezo au la ndiyo au hapana?", [("m", "Swali la maelezo"), ("n", "Ndiyo au hapana")], [("Kwa nini taka hutupwa ovyo?", "m"), ("Je, soko ni safi?", "n"), ("Unasafishaje kituo cha basi?", "m"), ("Je, unapenda usafi?", "n")]),
        ("act", "Fanya mahojiano", "Fanya mahojiano kuhusu usafi wa soko.", ["Andika maswali manne.", "Mhoji mwenzako.", "Andika majibu.", "Wasilisha darasani."])],
  rev=("ul", "Mahojiano yana umuhimu gani?", ["Husaidia kupata <b>habari</b> kutoka kwa mtu.", "Mhoji huuliza <b>maswali</b> kwa adabu na husikiliza.", "Mhojiwa hujibu kwa <b>ukweli</b> na kwa sauti inayosikika."], True),
  ex=("Taja watu wawili katika mahojiano. (alama 2)", "Mhoji na mhojiwa."),
  quiz=[("m", "Mhoji ni mtu anayeuliza:", "maswali", ["majibu", "hadithi", "nyimbo"]), ("m", "Maswali mazuri huanza na:", "kwa nini", ["nenda", "kimya", "kesho"]), ("t", "Mhoji anapaswa kumshukuru mhojiwa.", True)]),
 dict(name="Kusoma kwa Ufahamu: Simulizi",
  beats=[("Kifungu cha simulizi husimulia matukio yanayofuatana. Soma kifungu kizima, kisha usome maswali na urudie kifungu ukitafuta majibu. Dondoa habari mahususi kama nani, wapi, lini na nini kilitendeka, na ujibu kwa sentensi kamili.", "Kupata habari", ["soma kifungu kizima", "soma maswali", "dondoa nani, wapi, lini, nini", "jibu kwa sentensi kamili"]),
         ("Panga matukio kwa mfuatano, tabiri yatakayofuata kwa kutumia vidokezo, na ueleze maana ya maneno kulingana na matumizi yake katika kifungu. Soma kifungu kuhusu usafi wa kituo cha basi, kisha utunge sentensi kwa msamiati mpya kama taka, ufagio na pipa.", "Matukio na msamiati", ["panga matukio kwa mfuatano", "tabiri yanayofuata", "eleza maana kimuktadha", "tunga sentensi za msamiati"])],
  prac=[("order", "Panga matukio ya usafi wa kituo cha basi", ["Wanafunzi walifika kituoni", "Walipewa mifuko na glavu", "Walizoa taka zote", "Walitupa taka kwenye pipa", "Waliondoka kwa furaha"]),
        ("match", "Unganisha neno na maana yake", [("Taka", "Uchafu unaotupwa"), ("Ufagio", "Chombo cha kufagia"), ("Pipa", "Chombo cha kutupia taka"), ("Kutabiri", "Kusema kitakachotokea")])],
  rev=("ul", "Unafanya nini ili kupata habari katika kifungu cha simulizi?", ["Soma kifungu kizima na maswali.", "<b>Dondoa</b> nani, wapi, lini na nini.", "<b>Panga</b> matukio na ueleze maana ya msamiati."], True),
  ex=("Taja hatua mbili za kusoma kwa ufahamu. (alama 2)", "Kusoma kifungu kizima na kutafuta majibu."),
  quiz=[("m", "Kifungu cha simulizi husimulia:", "matukio yanayofuatana", ["majina tu", "hesabu", "ramani"]), ("m", "Pipa ni chombo cha:", "kutupia taka", ["kupikia", "kulalia", "kuchezea"]), ("t", "Tunajibu kwa sentensi kamili.", True)]),
 dict(name="Viakifishi: Alama ya Hisi na Ritifaa",
  beats=[("Alama ya hisi ( ! ) huonyesha mshangao, furaha, hasira au amri kali. Huwekwa mwishoni mwa sentensi au baada ya kihisishi. Mifano: Safi sana! Tupa taka kwenye pipa! Lo! Mahali pachafu kweli!", "Alama ya hisi", ["mshangao na furaha", "hasira na amri kali", "mwishoni mwa sentensi", "baada ya kihisishi: Lo!"]),
         ("Ritifaa ( ' ) huonyesha herufi iliyoachwa katika neno, kama ng'ombe, ng'ambo na ng'aa. Pia hutumiwa kuonyesha umilikaji katika Kiingereza, lakini katika Kiswahili hutumiwa hasa kwa maneno yenye ng. Ng'ombe hawali taka. Mwalimu alisema, Nitakuona kesho.", "Ritifaa", ["herufi iliyoachwa", "ng'ombe, ng'ambo, ng'aa", "tofauti na ng: ngoma", "Ng'ombe hawali taka"])],
  prac=[("sort", "Je, alama inayofaa ni ya hisi au ritifaa?", [("h", "Alama ya hisi"), ("r", "Ritifaa")], [("Safi sana__", "h"), ("Ng__ombe", "r"), ("Lo__ Mahali pachafu", "h"), ("Ng__ambo", "r")]),
        ("act", "Weka alama", "Andika sentensi tatu zenye alama ya hisi na maneno mawili yenye ritifaa.", ["Andika sentensi na alama ya hisi.", "Andika ng'ombe na ng'ambo.", "Msomee mwenzako."])],
  rev=("tb", "Alama ya hisi na ritifaa hutumiwa wapi?", ["Alama", "Matumizi"], [["Alama ya hisi ( ! )", "Mshangao, furaha, hasira, amri kali"], ["Ritifaa ( ' )", "Herufi iliyoachwa, kama ng'ombe"]], True),
  ex=("Andika sentensi moja yenye alama ya hisi. (alama 1)", "Safi sana!"),
  quiz=[("m", "Alama ( ! ) huitwa:", "alama ya hisi", ["koma", "nukta", "mkato"]), ("m", "Neno lenye ritifaa ni:", "ng'ombe", ["ngoma", "nguo", "ngazi"]), ("t", "Alama ya hisi huonyesha mshangao.", True)]),
 dict(name="Viwakilishi vya Nafsi, Vionyeshi na vya Idadi",
  beats=[("Kiwakilishi ni neno linalosimama badala ya nomino. Viwakilishi vya nafsi ni mimi, wewe, yeye (umoja) na sisi, nyinyi, wao (wingi). Mfano: Mimi nasafisha soko. Wewe unafagia. Yeye anazoa taka.", "Viwakilishi vya nafsi", ["umoja: mimi, wewe, yeye", "wingi: sisi, nyinyi, wao", "husimama badala ya nomino", "Mimi nasafisha soko"]),
         ("Viwakilishi vionyeshi huonyesha mahali: huyu, huyo, yule; hiki, hicho, kile; hizi, hizo, zile. Viwakilishi vya idadi huonyesha kiasi: mmoja, wawili, watatu, wote, kila mmoja, wengi, wachache. Mfano: Hicho ni chafu. Wote walisaidia. Wawili walifagia.", "Vionyeshi na vya idadi", ["huyu, huyo, yule", "hiki, hicho, kile", "mmoja, wawili, wote", "wengi, wachache"])],
  prac=[("sort", "Je, kiwakilishi hiki ni cha nafsi, kionyeshi au cha idadi?", [("n", "Nafsi"), ("v", "Kionyeshi"), ("i", "Idadi")], [("mimi", "n"), ("hicho", "v"), ("wawili", "i"), ("sisi", "n"), ("yule", "v"), ("wote", "i")]),
        ("match", "Kamilisha sentensi", [("___ nasafisha soko (nafsi ya kwanza)", "Mimi"), ("___ ni chafu (kionyeshi cha kitu)", "Hicho"), ("___ walifagia (idadi)", "Wawili"), ("Nyinyi mnasaidia, na ___ wanatazama", "wao")])],
  rev=("tb", "Viwakilishi vya nafsi, vionyeshi na vya idadi hutumiwaje?", ["Aina", "Mifano"], [["Nafsi", "mimi, wewe, yeye; sisi, nyinyi, wao"], ["Vionyeshi", "huyu, hiki, hizi; yule, kile, zile"], ["Idadi", "mmoja, wawili, wote, wengi"]], True),
  ex=("Taja viwakilishi viwili vya nafsi. (alama 2)", "Mimi na wewe."),
  quiz=[("m", "Kiwakilishi cha nafsi ya kwanza umoja ni:", "mimi", ["wewe", "yeye", "wao"]), ("m", "Kiwakilishi cha idadi ni:", "wote", ["huyu", "mimi", "hicho"]), ("t", "Kiwakilishi husimama badala ya nomino.", True)]),
]
GAME = [("Mazungumzo ya maswali na majibu", "mahojiano"), ("Alama ( ! )", "alama ya hisi"), ("Neno linalosimama badala ya nomino", "kiwakilishi"), ("Mahali panapotumiwa na watu wengi", "sehemu za umma")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
