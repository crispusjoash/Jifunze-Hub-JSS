"""Kiswahili Gredi ya 7: Mada 4 Aina za Maliasili"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Aina za Maliasili"
KIQ = ["Nyimbo za watoto na bembelezi zina sifa zipi?", "Unasomaje kwa ufasaha?", "Lugha ya kiubunifu ina umuhimu gani katika insha ya masimulizi?", "Wakati uliopo, uliopita na ujao huonyeshwaje?"]
OUT = [("a", "Kueleza maana na sifa za nyimbo za watoto na bembelezi na kuziwasilisha"), ("b", "Kusoma kifungu kwa ufasaha kwa kuzingatia matamshi, kasi, sauti na ishara"), ("c", "Kuandika insha ya masimulizi kwa lugha ya kiubunifu, wahusika na mandhari"), ("d", "Kutambua na kutumia wakati uliopo, uliopita na ujao")]
GLOSS = [("Maliasili", "Rasilimali za asili, kama misitu, maji, ardhi na madini."), ("Wimbo wa bembelezi", "Wimbo wa kumtuliza mtoto alale."), ("Ufasaha", "Uwezo wa kusoma au kuzungumza kwa urahisi na kwa usahihi."), ("Tamathali ya usemi", "Usemi wenye uzuri wa kisanaa, kama tashbihi."), ("Mandhari", "Mahali na wakati ambapo kisa kinatendeka."), ("Wakati", "Kipindi cha kutendeka kwa jambo: uliopo, uliopita au ujao.")]

T = [
 dict(name="Nyimbo: Nyimbo za Watoto na Bembelezi",
  beats=[("Nyimbo za watoto huimbwa na watoto wakicheza au kujifunza, kwa mfano nyimbo kuhusu mito, misitu na wanyama. Zina maneno mafupi, lugha rahisi, mdundo na marudio. Husaidia kuburudisha na kufundisha.", "Nyimbo za watoto", ["maneno mafupi", "lugha rahisi", "mdundo na marudio", "kuburudisha na kufundisha"]),
         ("Nyimbo za bembelezi huimbwa kumtuliza mtoto alale, kama Lala mtoto lala. Huimbwa kwa sauti ya taratibu na polepole. Waimbaji huweza kuimba kwa pamoja au mmoja mmoja, wakitumia sauti, ishara na mdundo.", "Nyimbo za bembelezi", ["humtuliza mtoto", "sauti ya taratibu", "mdundo wa polepole", "imba kwa pamoja"])],
  prac=[("sort", "Je, huu ni wimbo wa watoto au wa bembelezi?", [("w", "Wa watoto"), ("b", "Wa bembelezi")], [("Wimbo wa kucheza mchezo", "w"), ("Wimbo wa kumlaza mtoto", "b"), ("Wimbo wa kuhesabu miti", "w"), ("Wimbo wa taratibu wa usingizi", "b")]),
        ("act", "Imbeni pamoja", "Imbeni wimbo wa watoto kuhusu misitu au mito.", ["Chagua wimbo.", "Imba kwa mdundo.", "Taja sifa zake.", "Eleza ujumbe wake."])],
  rev=("tb", "Nyimbo za watoto na bembelezi zina sifa zipi?", ["Aina", "Sifa"], [["Nyimbo za watoto", "maneno mafupi, mdundo, marudio, kuburudisha"], ["Nyimbo za bembelezi", "taratibu, humtuliza mtoto alale"]], True),
  ex=("Wimbo wa bembelezi huimbwa kwa nini? (alama 1)", "Kumtuliza mtoto alale."),
  quiz=[("m", "Wimbo wa bembelezi hutumiwa:", "kumlaza mtoto", ["kucheza mpira", "kufanya kazi shambani", "kuombea mvua"]), ("m", "Nyimbo za watoto zina:", "marudio", ["maneno magumu", "sentensi ndefu", "hotuba"]), ("t", "Nyimbo za watoto zinaweza kufundisha.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha ni kusoma kwa urahisi, bila kusita-sita. Tamka maneno vizuri na usome kwa kasi ifaayo, si haraka mno wala polepole mno. Soma kifungu kuhusu maliasili kama misitu na maji.", "Matamshi na kasi", ["tamka maneno vizuri", "kasi ifaayo", "si haraka mno", "si polepole mno"]),
         ("Tumia sauti ipasavyo: inayosikika, ya juu au chini kulingana na ujumbe. Ambatanisha ishara zifaazo kama kuinua mkono au kuonyesha kwa kidole. Zingatia viakifishi, na usimame kwenye kikomo.", "Sauti na ishara", ["sauti inayosikika", "juu au chini", "ishara zifaazo", "zingatia viakifishi"])],
  prac=[("sort", "Je, usomaji huu ni mzuri au mbaya?", [("n", "Mzuri"), ("m", "Mbaya")], [("Kusoma kwa kasi ifaayo", "n"), ("Kusoma kwa kunong'ona isiyosikika", "m"), ("Kutamka maneno vizuri", "n"), ("Kusoma bila kuzingatia viakifishi", "m")]),
        ("act", "Soma kwa ufasaha", "Soma kifungu kifupi kuhusu misitu mbele ya wenzako.", ["Soma kimya kwanza.", "Tamka maneno vizuri.", "Tumia sauti na ishara.", "Pokea maoni."])],
  rev=("ul", "Unasomaje kwa ufasaha?", ["<b>Tamka</b> maneno vizuri.", "Soma kwa <b>kasi</b> ifaayo.", "Tumia <b>sauti</b> na ishara zifaazo."], True),
  ex=("Taja mambo mawili ya kuzingatia unaposoma kwa ufasaha. (alama 2)", "Matamshi bora na kasi ifaayo."),
  quiz=[("m", "Kasi ifaayo ya kusoma ni:", "ya wastani", ["ya haraka mno", "ya polepole mno", "ya kusimama kila neno"]), ("m", "Ishara zifaazo husaidia:", "kuboresha mawasiliano", ["kuficha ujumbe", "kuchelewesha", "kukasirisha"]), ("t", "Tunazingatia viakifishi tunaposoma.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi husimulia kisa kwa mpangilio. Hutumia lugha ya kiubunifu kama tashbihi, methali na nahau. Mfano: Mto ulikuwa mwepesi kama upepo. Lugha ya kiubunifu hufanya insha ivutie na ieleweke.", "Lugha ya kiubunifu", ["tashbihi: kama upepo", "methali na nahau", "hufanya insha ivutie", "hufikisha ujumbe"]),
         ("Wahusika ni watu au wanyama wanaotenda katika kisa. Mandhari ni mahali na wakati wa kisa, kwa mfano msitu wa Kakamega asubuhi. Andika insha kuhusu safari ya kwenda msituni ukitumia lugha, wahusika na mandhari.", "Wahusika na mandhari", ["wahusika: wanaotenda", "mandhari: mahali na wakati", "msitu asubuhi", "andika insha ya safari"])],
  prac=[("match", "Unganisha dhana na maana yake", [("Wahusika", "Wanaotenda katika kisa"), ("Mandhari", "Mahali na wakati wa kisa"), ("Tashbihi", "Ulinganisho kwa kutumia kama"), ("Nahau", "Msemo wenye maana ya mafumbo")]),
        ("act", "Andika masimulizi", "Andika aya moja ya insha: Safari ya kwenda msituni.", ["Taja wahusika.", "Eleza mandhari.", "Tumia tashbihi moja.", "Msomee mwenzako."])],
  rev=("ul", "Lugha ya kiubunifu ina umuhimu gani katika insha ya masimulizi?", ["Hufanya insha <b>ivutie</b>.", "Husaidia <b>kufikisha</b> ujumbe.", "Hujenga <b>picha</b> akilini mwa msomaji."], True),
  ex=("Taja mfano mmoja wa lugha ya kiubunifu. (alama 1)", "Tashbihi, kama mwepesi kama upepo."),
  quiz=[("m", "Mandhari ya kisa ni:", "mahali na wakati", ["wahusika tu", "jina la mwandishi", "alama ya kikomo"]), ("m", "Mwepesi kama upepo ni:", "tashbihi", ["methali", "kitendawili", "wimbo"]), ("t", "Insha ya masimulizi huwa na wahusika.", True)]),
 dict(name="Nyakati na Hali: Wakati Uliopo, Uliopita na Ujao",
  beats=[("Wakati uliopo hutumia kiambishi -na-: anatunza, tunalinda. Wakati uliopita hutumia -li-: alitunza, tulilinda. Wakati ujao hutumia -ta-: atatunza, tutalinda. Mfano wa maliasili: Tunatunza misitu. Tulipanda miti. Tutalinda mito.", "Viambishi vya nyakati", ["uliopo: -na-", "uliopita: -li-", "ujao: -ta-", "Tunatunza misitu"]),
         ("Tambua wakati wa kitenzi kwa kiambishi chake. Badilisha wakati wa sentensi: Anachimba kisima (uliopo), alichimba kisima (uliopita), atachimba kisima (ujao). Andika sentensi tatu kuhusu maji, ardhi na misitu.", "Kubadilisha nyakati", ["tambua kiambishi", "anachimba (uliopo)", "alichimba (uliopita)", "atachimba (ujao)"])],
  prac=[("sort", "Je, kitenzi hiki kiko katika wakati gani?", [("o", "Uliopo"), ("l", "Uliopita"), ("j", "Ujao")], [("tunalinda", "o"), ("walipanda", "l"), ("tutatunza", "j"), ("anakata", "o"), ("alimwagilia", "l"), ("atapanda", "j")]),
        ("match", "Badilisha kitenzi", [("Tunatunza (uliopita)", "Tulitunza"), ("Walipanda (ujao)", "Watapanda"), ("Atalinda (uliopo)", "Analinda"), ("Alikata (ujao)", "Atakata")])],
  rev=("tb", "Wakati uliopo, uliopita na ujao huonyeshwaje?", ["Wakati", "Kiambishi na mfano"], [["Uliopo", "-na-: anatunza"], ["Uliopita", "-li-: alitunza"], ["Ujao", "-ta-: atatunza"]], True),
  ex=("Andika sentensi hii katika wakati ujao: Wanapanda miti. (alama 1)", "Watapanda miti."),
  quiz=[("m", "Kiambishi cha wakati ujao ni:", "-ta-", ["-li-", "-na-", "-me-"]), ("m", "Alitunza ni wakati:", "uliopita", ["uliopo", "ujao", "timilifu"]), ("t", "Kiambishi -na- hutumiwa katika wakati uliopo.", True)]),
]
GAME = [("Rasilimali za asili", "maliasili"), ("Wimbo wa kumlaza mtoto", "bembelezi"), ("Mahali na wakati wa kisa", "mandhari"), ("Kiambishi cha wakati ujao", "ta")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
